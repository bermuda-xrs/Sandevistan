"""T10 bench-protocol check (ANALYSIS ONLY, SYNTHETIC). Same S0 chain as latency_chain.py
(MAV 100 ms -> 7 ms delay -> 1st-order 30 Hz; no AAF term), 2 kHz.
Compares estimators of t50 (time to 50 % of the step change in torque):
  (a) single trial, band-limited Gaussian carrier (EMG-like), first crossing
  (b) ensemble mean of M trials (M = 10, 20), then first crossing of the averaged torque
  (c) deterministic 150 Hz sine-burst carrier (MAV ripple-free because 100 ms holds 30 half-periods),
      single trial
Torque-sensor noise SD = 2 % or 5 % of the step. Reports mean, SD, and fraction of estimates above 68.67 ms
(the protected gate value, used here only as a reference line).
Usage: python3 t10_protocol.py <out_dir>
"""
import sys, os, json
import numpy as np
from scipy import signal

OUT = sys.argv[1] if len(sys.argv) > 1 else "out"; os.makedirs(OUT, exist_ok=True)
FS = 2000.0; T0 = 0.4; TL = 1.0; SNR = 15.0
tm = np.arange(int(TL * FS)) / FS
BP = signal.butter(2, [20, 450], btype="bandpass", fs=FS, output="sos")
tau = 1 / (2 * np.pi * 30.0); alpha = np.exp(-1 / (FS * tau))
n = int(0.1 * FS); d = int(round(0.007 * FS))
rng = np.random.default_rng(7)
GATE = 68.67

def chain(emg):
    cs = np.cumsum(np.abs(emg), axis=1)
    env = np.empty_like(cs); env[:, :n] = cs[:, :n] / np.arange(1, n + 1); env[:, n:] = (cs[:, n:] - cs[:, :-n]) / n
    env = np.concatenate([np.repeat(env[:, :1], d, axis=1), env[:, :-d]], axis=1)
    return signal.lfilter([1 - alpha], [1, -alpha], env, axis=1, zi=env[:, :1] * alpha)[0]

def t50(y):
    base = y[:, int(0.15 * FS): int(T0 * FS)].mean(axis=1)
    ss = y[:, int((T0 + 0.35) * FS): int((T0 + 0.55) * FS)].mean(axis=1)
    thr = base + 0.5 * (ss - base)
    hit = (y >= thr[:, None]) & (tm >= T0)[None, :]
    return (tm[hit.argmax(axis=1)] - T0) * 1e3

amp = 1 + (SNR - 1) * (tm >= T0)
def noise_trials(N):
    car = signal.sosfilt(BP, rng.standard_normal((N, tm.size + 400)), axis=1)[:, 400:]
    car /= car[:, : int(0.3 * FS)].std(axis=1, keepdims=True)
    return car * amp
def sine_trials(N):
    ph = rng.uniform(0, 2 * np.pi, (N, 1))
    car = np.sqrt(2) * np.sin(2 * np.pi * 150 * tm[None, :] + ph)   # unit RMS like the noise carrier
    return car * amp

lines = ["# t10_protocol.py output (ALL SYNTHETIC)", f"Step EMG amplitude x{SNR:.0f}; reference line {GATE} ms",
         "| estimator | sensor noise | n estimates | t50 mean ms | t50 SD ms | frac > 68.67 |", "|---|---|---|---|---|---|"]
res = {}
for sn in (0.02, 0.05):
    for name, M, gen in (("single trial, noise carrier", 1, noise_trials), ("mean of 10, noise carrier", 10, noise_trials),
                         ("mean of 20, noise carrier", 20, noise_trials), ("single trial, 150 Hz sine carrier", 1, sine_trials)):
        K = 1000
        ys = []
        for _ in range(M):
            y = chain(gen(K))
            step = (y[:, int((T0 + 0.35) * FS):].mean(axis=1) - y[:, :int(T0 * FS)].mean(axis=1)).mean()
            ys.append(y + rng.standard_normal(y.shape) * sn * step)
        est = t50(np.mean(ys, axis=0))
        res[f"{name}|{sn}"] = dict(mean=float(est.mean()), sd=float(est.std(ddof=1)), frac_gt=float((est > GATE).mean()))
        lines.append(f"| {name} | {sn*100:.0f} % | {K} | {est.mean():.2f} | {est.std(ddof=1):.2f} | {(est > GATE).mean():.3f} |")
print("\n".join(lines))
open(os.path.join(OUT, "t10_protocol.md"), "w").write("\n".join(lines) + "\n")
json.dump(res, open(os.path.join(OUT, "t10_protocol.json"), "w"), indent=1)
