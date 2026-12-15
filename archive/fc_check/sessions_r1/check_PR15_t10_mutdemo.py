"""FC: show each non-equivalent surviving mutant (check_PR15_t10_mut.py) changes a status vs the head guard. SYNTHETIC."""
import importlib.util, numpy as np
from scipy import signal
B = "/workspace/fc_check/sessions_r1/src_PR15"
def load(p, n):
    s = importlib.util.spec_from_file_location(n, p); m = importlib.util.module_from_spec(s); s.loader.exec_module(m); return m
H = load(f"{B}/wt_head/scripts/t10_protocol.py", "h")
tm, T0, FS = H.tm, H.T0, H.FS; N = tm.size
def mut(name): return load(f"{B}/mut/{''.join(c if c.isalnum() else '_' for c in name)}/scripts/t10_protocol.py", "m" + str(abs(hash(name))))
def ramp(d, r, s=1.0): return s * np.clip((tm - T0 - d / 1e3) / (r / 1e3), 0, 1)
def step(a, s=1.0): return s * (tm >= T0 + a / 1e3)
def rep(tr, sd=0.01, seed=1): return np.tile(tr, (10, 1)) + np.random.default_rng(seed).standard_normal((10, N)) * sd
def spike(x, at_ms, amp=8.0, n=1):
    x = x.copy(); i = int(round((T0 + at_ms / 1e3) * FS)); x[0, i:i + n] = amp; return x
cases = [
    ("N QUIET_TOL 0.10 -> 0.06", "ramp -8/100 (T0 offset 0.081)", rep(ramp(-8, 100))),
    ("N tail tol 0.15 -> 0.10", "0.86 at 20 + 0.14 at 560", rep(step(20, .86) + step(560, .14), 0)),
    ("N tail one-sided", "step 1 at 20, then -0.6 drop at 560 (torque falls away)", rep(step(20) - step(560, .6))),
    ("N TAIL starts 20 samples later", "step 1 at 20 + pulse +1.0 550-558 ms", rep(step(20) + 1.0 * ((tm >= T0 + .55) & (tm < T0 + .558)))),
    ("N CONFIRM_LEVEL 0.75 -> 0.5", "ramp 40/140 (true 110, FAIL) + spike at 80 ms", spike(rep(ramp(40, 140)), 80)),
    ("N CONFIRM_LEVEL 0.75 -> 0.25", "ramp 40/140 + spike at 70 ms", spike(rep(ramp(40, 140)), 70)),
    ("N CONFIRM_MS 10 -> 5", "slow ramp 150/150 + 3 ms burst 8x at 10 ms", spike(rep(ramp(150, 150)), 10, 8.0, 6)),
    ("N CONFIRM_MS 10 -> 20", "slow ramp 150/150 + 6 ms burst 8x at 10 ms", spike(rep(ramp(150, 150)), 10, 8.0, 12)),
    ("N median -> mean", "slow ramp 150/150 + 1-sample spike 80x at 10 ms", spike(rep(ramp(150, 150)), 10, 80.0)),
    ("N held frac 0.5 -> 0.4", "ramp 40/140 + spike at 85 ms", spike(rep(ramp(40, 140)), 85)),
    ("R2 floor > -> >=", "clean step of exactly 0.5 at 20 ms", rep(step(20, 0.5), 1e-4)),
]
for name, lab, x in cases:
    M = mut(name); rh = H.assist_arrived(x); rm = M.assist_arrived(x)
    print(f"{name:32s} | {lab:58s} | head {rh['status']:7s} t50 {rh['t50']:7.2f} | mutant {rm['status']:7s} | differs {rh['status'] != rm['status']}")
# CONFIRM_LEVEL 0.9: false rejects of valid synthetic-chain assists at 10 % sensor noise, M=10 (same generator as check_PR15_t10 K)
sos = signal.butter(2, [20, 450], btype="bandpass", fs=FS, output="sos"); W, D = 200, 14; a = np.exp(-2 * np.pi * 30.0 / FS)
env = 1 + 14 * (tm >= T0)
def my_chain(x):
    s = signal.lfilter(np.ones(W), [1.0], np.abs(x), axis=1) / np.minimum(np.arange(1, N + 1), W)
    e = np.hstack([np.repeat(s[:, :1], D, 1), s[:, :-D]]); zi = signal.lfiltic([1 - a], [1, -a], y=[1.0])
    return signal.lfilter([1 - a], [1, -a], e, axis=1, zi=zi[0] * e[:, :1])[0]
M9 = mut("N CONFIRM_LEVEL 0.75 -> 0.9")
for sn in (0.05, 0.10):
    ih = im = tot = 0
    for seed in (77, 78, 79, 80, 81):
        rr = np.random.default_rng(seed); ys = []
        for _ in range(10):
            c = signal.sosfilt(sos, rr.standard_normal((300, N + 400)), axis=1)[:, 400:]
            y = my_chain(c / c[:, :600].std(1, keepdims=True) * env); st = (y[:, 1500:].mean(1) - y[:, :800].mean(1)).mean()
            ys.append(y + rr.standard_normal(y.shape) * sn * st)
        e = np.mean(ys, 0); ih += int((~H.guard(e)["valid"]).sum()); im += int((~M9.guard(e)["valid"]).sum()); tot += 300
    print(f"CONFIRM_LEVEL 0.9 vs 0.75, M=10 noise {sn:.0%}: INVALID head {ih}/{tot}, mutant {im}/{tot}")
