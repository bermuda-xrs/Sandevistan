"""FC add-on for PR #14: (1) two-channel (joint - pivot) scoring vs PR #9 U_t and guard (requirement 1 + PR #9 budget);
(2) A_lim values between the clean-noise max (~38.5k) and 50k; (3) noise on stuck trials before the freeze. Own code."""
import json, math, subprocess
import numpy as np
from scipy.integrate import solve_ivp
from scipy.optimize import brentq
main = open("/workspace/fc_check/sessions_r1/check_PR14_r3rerun.py").read()
exec(main.split("# ---------------------------------------------------------------- D.")[0])
print("\n== add-1: joint - pivot scoring (two 17-bit floor quantizers, independent mounts), skew at -edge, governing free-fall ==")
rng = np.random.default_rng(np.random.SeedSequence(1414))
for kv in (0.7345, 1.0001, 1.2655, 1.5862):
    worst_t, worst_d = -1, 1
    for rep in range(40):
        m = 5000; ph = rng.uniform(0, 1 / fs, m); js = np.arange(int(0.235 * fs), int(0.262 * fs))
        ts = -0.05 + ph[:, None] + js[None, :] / fs; tm = ts + skew_max
        ang = -np.interp(ts - lat, t, dff)
        m1 = rng.uniform(0, q, (m, 1)); m2 = rng.uniform(0, q, (m, 1))
        v = np.floor((kv * ang + m1) / q) * q - np.floor(((kv - 1) * ang + m2) / q) * q
        base = np.floor(m1 / q) * q - np.floor(m2 / q) * q
        dm = base - v
        hit = dm >= 10; i1 = np.argmax(hit, 1); e = (tm[np.arange(m), i1] - t10) * 1e3
        i2 = (tm <= 0.2).sum(1) - 1; ed = dm[np.arange(m), i2] - d200
        worst_t = max(worst_t, e.max()); worst_d = min(worst_d, ed.min())
    print(f"  k {kv}: max crossing err {worst_t:.5f} ms (U_t {U_t*1e3:.5f}) -> within={worst_t <= U_t*1e3}; min drop-at-200 err {worst_d:.5f} deg (guard {GUARD:.5f}) -> within={-worst_d <= GUARD}  [200k trials]")
print("  single channel, same 200k-trial MC for reference:")
worst_t, worst_d = -1, 1
for rep in range(40):
    m = 5000; ph = rng.uniform(0, 1 / fs, m); js = np.arange(int(0.235 * fs), int(0.262 * fs))
    ts = -0.05 + ph[:, None] + js[None, :] / fs; tm = ts + skew_max
    ang = -np.interp(ts - lat, t, dff); m1 = rng.uniform(0, q, (m, 1))
    dm = np.floor(m1 / q) * q - np.floor((ang + m1) / q) * q
    hit = dm >= 10; i1 = np.argmax(hit, 1); e = (tm[np.arange(m), i1] - t10) * 1e3
    i2 = (tm <= 0.2).sum(1) - 1; ed = dm[np.arange(m), i2] - d200
    worst_t = max(worst_t, e.max()); worst_d = min(worst_d, ed.min())
print(f"  k 1 (one channel): max crossing err {worst_t:.5f} ms; min drop-at-200 err {worst_d:.5f} deg")

print("\n== add-2: stuck during drop, A_lim between clean-noise max and 50k (delta 0.01, T_h 30, n 8000) ==")
ton = brentq(lambda x: traj(x, 30.0, dt=1e-4)[3] - 10.01, 0.05, 0.30, xtol=1e-12); tt, dd, tc, pk = traj(ton, 30.0)
for sg in (0.0, q):
    r = chain(tt, dd, 8000, np.random.default_rng(np.random.SeedSequence(77)), stuck=lambda g, m: g.uniform(0, tc, m), sigma=sg)
    out = []
    for al in (38500.0, 40000.0, 45000.0, 50000.0):
        ma = (~score(r["peak"]) & ~(r["motion_bad"] | (r["maxdec"] > al))); out.append((al, round(ma.mean(), 4), [round(x, 4) for x in cp(ma.sum(), 8000)]))
    print(f"  noise {sg/q:.0f} count(s) before freeze: missed {(~score(r['peak'])).mean():.4f}; missed after checks by A_lim: {out}")
