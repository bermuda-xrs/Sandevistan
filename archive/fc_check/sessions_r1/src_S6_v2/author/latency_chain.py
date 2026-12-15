"""Latency-chain model for the EMG -> proportional torque path (ANALYSIS ONLY, SYNTHETIC).

Chain (RevC 3.12 assumptions, A18): EMG analog AAF (4th-order Butterworth 500 Hz) -> rectified moving
average over t_win = 100 ms (proportional decoder, MAV; RMS variant also run) -> t_proc + t_comm
pure delay (5 + 2 ms) -> torque loop (first-order with -3 dB at f_bw = 30 Hz; second-order zeta 0.7
variant) -> joint torque.

Outputs (all numbers SYNTHETIC model output, not measurements):
  part A: analytic centroid (mean) delays of each linear element and their sum
  part B: deterministic step / ramp responses: time for torque to reach 10/50/63.2/90 % of the
          step change, per scenario (budget assumptions and literature-derived hardware variants)
  part C: Monte Carlo of a T10-style bench measurement (gated band-limited noise "EMG" step or
          smoothstep ramp, torque sensor noise) -> mean/SD of measured t10/t50/t90 per cell

Usage: python3 latency_chain.py <out_dir>        (single process; ~1-2 min)
"""
import sys, os, json
import numpy as np
from scipy import signal

OUT = sys.argv[1] if len(sys.argv) > 1 else "out"
os.makedirs(OUT, exist_ok=True)

# ---------------- protected / project values (read only) ----------------
T_WIN = 0.100          # s, RevC A18 EMG window (t_win/2 = 50 ms term)
T_PROC, T_COMM = 0.005, 0.002   # s, RevC calc t_proc, t_comm (assumed, unsourced)
F_BW = 30.0            # Hz, RevC torque loop bandwidth (T7: -3 dB >= 30 Hz)
BUDGET_MS = 68.67      # protected gate value; only compared against, never changed
F_AAF, N_AAF = 500.0, 4

def first_order_tau(fbw):
    return 1.0 / (2 * np.pi * fbw)

def second_order_wn(fbw, zeta):
    # -3 dB bandwidth of wn^2/(s^2+2 zeta wn s+wn^2) is wn*sqrt(1-2z^2+sqrt(4z^4-4z^2+2))
    k = np.sqrt(1 - 2 * zeta**2 + np.sqrt(4 * zeta**4 - 4 * zeta**2 + 2))
    return 2 * np.pi * fbw / k

lines = []
def out(s=""):
    print(s); lines.append(s)

# ---------------- part A: centroid delays ----------------
out("# latency_chain.py output (ALL SYNTHETIC MODEL OUTPUT)")
out("## A. Centroid (first-moment) delay of each linear element; centroids add exactly under convolution")
b, a = signal.butter(N_AAF, 2 * np.pi * F_AAF, analog=True)
w = 2 * np.pi * np.linspace(20, 450, 200)
_, h = signal.freqs(b, a, worN=w)
ph = np.unwrap(np.angle(h)); gd = -np.gradient(ph, w)
aaf_dc_ms = a[-2] / a[-1] * 1e3   # centroid of all-pole TF = a3/a4 (-H'(0)/H(0))
aaf_band_ms = (gd.min() * 1e3, gd.max() * 1e3)
tau30 = first_order_tau(F_BW)
wn = second_order_wn(F_BW, 0.7)
cent = {
    "MA window t_win/2 (continuous)": T_WIN / 2 * 1e3,
    "MA window, 200 taps at 2 kHz ((N-1)/2/fs)": (200 - 1) / 2 / 2000 * 1e3,
    "t_proc + t_comm (pure delay)": (T_PROC + T_COMM) * 1e3,
    "torque loop 1st order 30 Hz (tau)": tau30 * 1e3,
    "torque loop 2nd order zeta 0.7, -3 dB 30 Hz (2 zeta/wn)": 2 * 0.7 / wn * 1e3,
    "AAF 4th-order Butterworth 500 Hz (DC centroid)": aaf_dc_ms,
}
for k, v in cent.items():
    out(f"- {k}: {v:.3f} ms")
out(f"- AAF group delay range over 20-450 Hz: {aaf_band_ms[0]:.3f}-{aaf_band_ms[1]:.3f} ms")
out(f"- 10-90 % rise of 1st-order 30 Hz loop (ln9*tau = 0.3497/f_bw; RevC uses 0.35/f_bw): "
    f"{np.log(9) * tau30 * 1e3:.3f} ms (RevC term {0.35 / F_BW * 1e3:.3f} ms)")
sum1 = T_WIN / 2 * 1e3 + (T_PROC + T_COMM) * 1e3 + tau30 * 1e3
out(f"- Sum (MA + delay + 1st-order loop): {sum1:.3f} ms; + AAF: {sum1 + aaf_dc_ms:.3f} ms; "
    f"budget (RevC/repo) {BUDGET_MS} ms")

# ---------------- part B: deterministic responses ----------------
FS = 20000.0
def chain_response(amp, fs, win=T_WIN, delay=T_PROC + T_COMM, loop=("1st", F_BW), env="mav",
                   update=None, phase=0.0, aaf=True):
    """amp: expected EMG amplitude envelope a(t) (deterministic). Returns torque (arbitrary units)."""
    n = int(round(win * fs))
    if env == "mav":
        e = np.convolve(amp, np.ones(n) / n)[: amp.size]
    elif env == "rms":
        e = np.sqrt(np.convolve(amp**2, np.ones(n) / n)[: amp.size])
    else:
        raise ValueError(env)
    if aaf:  # AAF acts on the carrier; on the expected envelope it is (to first order) its centroid delay
        delay = delay + aaf_dc_ms / 1e3
    if update:  # controller output updated every `update` s (zero-order hold), sample phase `phase`
        idx = np.arange(e.size)
        k = np.floor((idx / fs - phase) / update)
        hold_t = np.clip(k * update + phase, 0, None)
        e = e[np.clip(np.round(hold_t * fs).astype(int), 0, e.size - 1)]
    d = int(round(delay * fs))
    e = np.concatenate([np.full(d, e[0]), e[: e.size - d]])
    kind, fbw = loop[0], loop[1]
    if kind == "1st":
        tau = first_order_tau(fbw); sys_ = signal.TransferFunction([1], [tau, 1])
    elif kind == "2nd":
        z = loop[2] if len(loop) > 2 else 0.7
        w0 = second_order_wn(fbw, z); sys_ = signal.TransferFunction([w0**2], [1, 2 * z * w0, w0**2])
    elif kind == "delay":       # measured pure delay replacing driver + loop (e.g. 27 ms)
        dd = int(round(fbw * fs)); return np.concatenate([np.full(dd, e[0]), e[: e.size - dd]])
    t = np.arange(e.size) / fs
    _, y, _ = signal.lsim(sys_, e, t)
    return y

def crossings(t, y, t0, fracs=(0.1, 0.5, 0.632, 0.9)):
    base = y[t < t0].mean() if np.any(t < t0) else y[0]
    ss = y[-int(0.05 * FS):].mean()
    res = {}
    for f in fracs:
        thr = base + f * (ss - base)
        i = np.argmax((y >= thr) & (t >= t0))
        # linear interpolation
        if i > 0:
            ti = t[i - 1] + (thr - y[i - 1]) / (y[i] - y[i - 1]) * (t[i] - t[i - 1])
        else:
            ti = t[i]
        res[f] = (ti - t0) * 1e3
    return res

def smoothstep(x):
    x = np.clip(x, 0, 1); return 3 * x * x - 2 * x**3

t = np.arange(int(1.2 * FS)) / FS
T0 = 0.2
def amp_profile(rise_s, shape="step"):
    if rise_s == 0:
        return (t >= T0).astype(float)
    x = (t - T0) / rise_s
    return smoothstep(x) if shape == "smooth" else np.clip(x, 0, 1)

scen = [
    ("S0 RevC assumptions: MAV 100 ms, 7 ms, 1st-order 30 Hz, AAF", dict()),
    ("S0b same, no AAF term (RevC formula elements only)", dict(aaf=False)),
    ("S1 S0 with 2nd-order zeta 0.7 loop, -3 dB 30 Hz", dict(loop=("2nd", 30.0, 0.7))),
    ("S2 S0 with RMS envelope instead of MAV", dict(env="rms")),
    ("S3 S0 + output update every 5 ms (mean over phase)", dict(update=0.005)),
    ("S4 S0 + output update every 10 ms (mean over phase)", dict(update=0.010)),
    ("S5 measured ExoBoot cmd->current 27 ms (Beck 2023) replaces t_comm+driver+loop; t_proc 5 ms kept",
     dict(delay=T_PROC, loop=("delay", 0.027))),
    ("S6 same, 27+5 = 32 ms (Beck mean+1 SD)", dict(delay=T_PROC, loop=("delay", 0.032))),
    ("S7 single-SEA bandwidth 9.6 Hz (Chen 2019), 1st-order", dict(loop=("1st", 9.6))),
    ("S8 elbow-exo SEA system bandwidth 3.7 Hz (Chen 2019), 1st-order", dict(loop=("1st", 3.7))),
]
out("")
out("## B. Deterministic step response of the chain (EMG amplitude step at t0): ms to reach X % of step change")
out("| scenario | t10 | t50 | t63.2 | t90 | t50 margin vs 68.67 | t90 vs 100 ms |")
out("|---|---|---|---|---|---|---|")
detB = {}
for name, kw in scen:
    kw = dict(kw)
    if "update" in kw:
        acc = []
        for ph in np.linspace(0, kw["update"], 10, endpoint=False):
            y = chain_response(amp_profile(0), FS, phase=ph, **kw)
            acc.append(crossings(t, y, T0))
        c = {f: float(np.mean([a_[f] for a_ in acc])) for f in acc[0]}
    else:
        y = chain_response(amp_profile(0), FS, **kw)
        c = crossings(t, y, T0)
    detB[name] = c
    out(f"| {name} | {c[0.1]:.2f} | {c[0.5]:.2f} | {c[0.632]:.2f} | {c[0.9]:.2f} | "
        f"{BUDGET_MS - c[0.5]:+.2f} | {100 - c[0.9]:+.2f} |")

out("")
out("## B2. Ramp EMG onsets (S0 chain): ms from EMG onset (ramp start) to X % of plateau torque")
out("| EMG amplitude rise | shape | t10 | t50 | t90 | t50 minus amplitude-50% time |")
out("|---|---|---|---|---|---|")
detB2 = {}
for R in (0.010, 0.040, 0.080, 0.150):
    for shape in ("linear", "smooth"):
        ap = amp_profile(R, shape)
        y = chain_response(ap, FS)
        c = crossings(t, y, T0)
        a50 = (t[np.argmax((ap >= 0.5) & (t >= T0))] - T0) * 1e3
        detB2[f"{int(R*1e3)}ms_{shape}"] = dict(c, a50=a50)
        out(f"| {R*1e3:.0f} ms | {shape} | {c[0.1]:.2f} | {c[0.5]:.2f} | {c[0.9]:.2f} | {c[0.5]-a50:.2f} |")

# ---------------- part C: Monte Carlo of the bench measurement ----------------
FSM = 2000.0
rng = np.random.default_rng(20261122)
BP = signal.butter(2, [20, 450], btype="bandpass", fs=FSM, output="sos")
tau = first_order_tau(F_BW)
alpha = np.exp(-1 / (FSM * tau))          # exact ZOH discretisation of the 1st-order loop
NT = 2000
TL = 1.0; T0M = 0.4
tm = np.arange(int(TL * FSM)) / FSM
def mc_cell(rise_s, snr, sensor_noise=0.01, shape="smooth"):
    car = signal.sosfilt(BP, rng.standard_normal((NT, tm.size + 400)), axis=1)[:, 400:]
    car /= car[:, : int(0.3 * FSM)].std(axis=1, keepdims=True)
    if rise_s == 0:
        s = (tm >= T0M).astype(float)
    else:
        x = (tm - T0M) / rise_s; s = smoothstep(x) if shape == "smooth" else np.clip(x, 0, 1)
    amp = 1 + (snr - 1) * s
    emg = car * amp
    n = int(T_WIN * FSM)
    cs = np.cumsum(np.abs(emg), axis=1)
    env = np.empty_like(cs); env[:, :n] = cs[:, :n] / np.arange(1, n + 1); env[:, n:] = (cs[:, n:] - cs[:, :-n]) / n
    d = int(round((T_PROC + T_COMM) * FSM))
    env = np.concatenate([np.repeat(env[:, :1], d, axis=1), env[:, :-d]], axis=1)
    y = signal.lfilter([1 - alpha], [1, -alpha], env, axis=1, zi=(env[:, :1] * 1.0) * alpha)[0]
    # torque sensor noise, SD = sensor_noise * nominal step size
    step_nom = (snr - 1) * np.sqrt(2 / np.pi)
    y = y + rng.standard_normal(y.shape) * sensor_noise * step_nom
    base = y[:, int(0.15 * FSM): int(T0M * FSM)].mean(axis=1)
    ss = y[:, int((T0M + 0.35) * FSM): int((T0M + 0.55) * FSM)].mean(axis=1)
    res = {}
    for f in (0.1, 0.5, 0.9):
        thr = base + f * (ss - base)
        after = tm >= T0M
        hit = (y >= thr[:, None]) & after[None, :]
        i = hit.argmax(axis=1)
        tt = (tm[i] - T0M) * 1e3
        # robust variant: last time below threshold before the first sample at >= 95% of change
        hi = (y >= (base + 0.95 * (ss - base))[:, None]) & after[None, :]
        j = hi.argmax(axis=1)
        rob = np.array([ (tm[np.where(y[k, :j[k]] < thr[k])[0][-1] + 1] - T0M) * 1e3 for k in range(NT)])
        res[f] = dict(first_mean=float(tt.mean()), first_sd=float(tt.std(ddof=1)),
                      first_p2_5=float(np.percentile(tt, 2.5)), first_p97_5=float(np.percentile(tt, 97.5)),
                      robust_mean=float(rob.mean()), robust_sd=float(rob.std(ddof=1)))
    return res

out("")
out(f"## C. Monte Carlo T10 bench measurement (SYNTHETIC; {NT} trials/cell; 2 kHz; band-limited Gaussian carrier;")
out("##    S0 chain without AAF; torque-sensor noise SD 1 % of step; baseline = 0.15-0.40 s, plateau = t0+0.35..0.55 s)")
out("##    first = first upward crossing after t0; robust = last below-threshold sample before torque first reaches 95 %")
out("| EMG rise (smoothstep) | SNR | X | first-crossing mean (SD) [2.5-97.5 %] ms | robust mean (SD) ms |")
out("|---|---|---|---|---|")
mc = {}
for R in (0.0, 0.040, 0.150):
    for snr in (3.0, 15.0):
        r = mc_cell(R, snr)
        mc[f"rise{int(R*1e3)}_snr{int(snr)}"] = {str(k): v for k, v in r.items()}
        for f, v in r.items():
            out(f"| {R*1e3:.0f} ms | {snr:.0f} | {int(f*100)} % | {v['first_mean']:.2f} ({v['first_sd']:.2f}) "
                f"[{v['first_p2_5']:.1f}-{v['first_p97_5']:.1f}] | {v['robust_mean']:.2f} ({v['robust_sd']:.2f}) |")
# sensor-noise sensitivity at the step
out("")
out("## C2. Step (bench) case, SNR 15: sensitivity of first-crossing t10/t50/t90 to torque-sensor noise")
out("| sensor noise SD (% of step) | t10 mean (SD) | t50 mean (SD) | t90 mean (SD) |")
out("|---|---|---|---|")
for sn in (0.0, 0.02, 0.05, 0.10):
    r = mc_cell(0.0, 15.0, sensor_noise=sn)
    mc[f"step_snr15_sensor{sn}"] = {str(k): v for k, v in r.items()}
    out("| " + f"{sn*100:.0f} % | " + " | ".join(f"{r[f]['first_mean']:.2f} ({r[f]['first_sd']:.2f})" for f in (0.1, 0.5, 0.9)) + " |")

with open(os.path.join(OUT, "latency_chain.md"), "w") as fh:
    fh.write("\n".join(lines) + "\n")
with open(os.path.join(OUT, "latency_chain.json"), "w") as fh:
    json.dump(dict(centroids_ms=cent, aaf_band_ms=aaf_band_ms, det_step=
                   {k: {str(f): v for f, v in c.items()} for k, c in detB.items()},
                   det_ramp={k: {str(f): v for f, v in c.items()} for k, c in detB2.items()}, mc=mc,
                   note="ALL SYNTHETIC"), fh, indent=1)
print("wrote", OUT)
