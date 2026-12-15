"""FC: exact worst case of the PR #9 requirement chain (crossing time and drop at 200 ms), brute force over
sampling phase x mount phase x skew in {-edge,+edge}; own drop model from check_PR14.py logic (re-solved here)."""
import json, math, subprocess
import numpy as np
from scipy.integrate import solve_ivp
FC = "/workspace/fc_check/sessions_r1"; REPO = f"{FC}/src_PR14_r2/repo"
I = json.load(open(f"{FC}/PR9_inputs.json")); O = json.load(open("/workspace/exo/benchC_rules_out.json"))
BUD = json.loads(subprocess.check_output(["git", "-C", REPO, "show", "58cce8d:docs/ba15_numbers.json"]))["syn"]["hw"]["budget"]
k, T0, J, G = O["revD"]["k_hi"], O["chain_nom"]["T_cl_lim"], I["J"], I["Mr"] * 9.80665
fs = 15000.0; q = 360 / 2**17; lat = BUD["enc_lat_ms"] * 1e-3; sk = (BUD["trigger_ms"] + BUD["release_ms"]) * 1e-3
U_t = BUD["u_t_ms"]; GU = BUD["ang_unc_deg"]
def T(t): return 0.0 if t >= 0.148 else max(T0 - 21.0 * t, 0.0)
segs = []; y = [0, 0]
for a, b in zip([0, T0 / 21.0, 0.148][:2] + [0.148], [T0 / 21.0, 0.148, 0.3]) if T0 / 21.0 < 0.148 else zip([0, 0.148], [0.148, 0.3]):
    s = solve_ivp(lambda t, x: [x[1], (G * math.cos(x[0]) - k * T(t)) / J], (a, b), y, method="Radau", rtol=1e-12, atol=1e-14, dense_output=True)
    segs.append(s); y = s.y[:, -1]
tg = np.arange(0, 0.3, 1e-7); dg = np.empty_like(tg)
for s in segs:
    m = (tg >= s.t[0]) & (tg <= s.t[-1]); dg[m] = np.degrees(s.sol(tg[m])[0])
D = lambda x: np.interp(x, tg, dg)
i = np.argmax(dg >= 10); t10 = np.interp(10, dg[i-1:i+1], tg[i-1:i+1]); d200 = D(0.2)
print(f"T0/rate = {T0/21*1e3:.2f} ms (ramp end vs STO 148); t10 {t10*1e3:.6f} ms d200 {d200:.6f}")
ph = np.linspace(0, 1 / fs, 2001, endpoint=False); mn = np.linspace(0, q, 1001, endpoint=False)
res = {}
for s_ in (-sk, sk):
    bt_hi, bt_lo, bd_lo, bd_hi = -9, 9, 9, -9
    for p in ph:
        js = np.arange(int(0.235 * fs), int(0.265 * fs)); ts = -0.05 + p + js / fs; tm = ts - s_
        dm = -np.floor((-D(ts - lat)[None, :] + mn[:, None]) / q) * q   # baseline floor(mount/q)*q = 0
        hit = dm >= 10; i1 = np.argmax(hit, 1); e = (tm[i1] - t10) * 1e3
        bt_hi, bt_lo = max(bt_hi, e.max()), min(bt_lo, e.min())
        i2 = np.sum(tm <= 0.2) - 1; ed = dm[:, i2] - d200; bd_lo, bd_hi = min(bd_lo, ed.min()), max(bd_hi, ed.max())
    res[s_] = (bt_lo, bt_hi, bd_lo, bd_hi)
    print(f"skew {s_*1e3:+.4f} ms: crossing err {bt_lo:+.5f}..{bt_hi:+.5f} ms; drop-at-200 err {bd_lo:+.5f}..{bd_hi:+.5f} deg")
wt = max(max(abs(v[0]), abs(v[1])) for v in res.values()); wd = max(max(abs(v[2]), abs(v[3])) for v in res.values())
print(f"worst |crossing err| {wt:.5f} ms vs U_t {U_t:.5f}: room {U_t-wt:.5f} ms (PR14 MC 0.1399, room 0.0201)")
print(f"worst |drop-at-200 err| {wd:.5f} deg vs guard {GU:.5f}: room {GU-wd:.5f} deg (PR14 MC 0.0236, room 0.0027)")
