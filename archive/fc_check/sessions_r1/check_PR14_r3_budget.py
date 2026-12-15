"""FC round 3 (rerun of round-2 code), PR #14 @ 38b65ed: exact (brute-force) worst case of the joint - pivot chain through PR #9's chain,
per k and swept over k, plus the listed options. Own code: own drop model (Radau), PR #9 budget from
`git show 335d4e58:docs/ba15_numbers.json`. Skew fixed at the edge that reads late (as the PR)."""
import json, math, subprocess, sys
import numpy as np
from scipy.integrate import solve_ivp
FC = "/workspace/fc_check/sessions_r1"; REPO = f"{FC}/src_PR14_r3/repo"
I = json.load(open(f"{FC}/PR9_inputs.json")); O = json.load(open("/workspace/exo/benchC_rules_out.json"))
BUD = json.loads(subprocess.check_output(["git", "-C", REPO, "show", "335d4e586dd51cf818e0153672a31d0e37d90ea0:docs/ba15_numbers.json"]))["syn"]["hw"]["budget"]
k_hi, T0, J, G = O["revD"]["k_hi"], O["chain_nom"]["T_cl_lim"], I["J"], I["Mr"] * 9.80665
Q17 = 360 / 2**17; LAT = BUD["enc_lat_ms"] * 1e-3; SK = (BUD["trigger_ms"] + BUD["release_ms"]) * 1e-3
U_t = BUD["u_t_ms"]; GU = BUD["ang_unc_deg"]
print(f"PR #9 @335d4e58: budget {BUD['budget_ms']:.5f} ms, U_t {U_t:.7f} ms, guard {GU:.7f} deg, fs {BUD['fs_khz']} kHz, bits {BUD['bits']}")
def T(t): return 0.0 if t >= 0.148 else max(T0 - 21.0 * t, 0.0)
segs = []; y = [0, 0]
for a, b in ((0, 0.148), (0.148, 0.3)):
    s = solve_ivp(lambda t, x: [x[1], (G * math.cos(x[0]) - k_hi * T(t)) / J], (a, b), y, method="Radau", rtol=1e-12, atol=1e-14, dense_output=True)
    segs.append(s); y = s.y[:, -1]
tg = np.arange(0, 0.3, 1e-7); dg = np.empty_like(tg)
for s in segs:
    m = (tg >= s.t[0]) & (tg <= s.t[-1]); dg[m] = np.degrees(s.sol(tg[m])[0])
D = lambda x: np.interp(x, tg, dg)
i = np.argmax(dg >= 10); t10 = np.interp(10, dg[i-1:i+1], tg[i-1:i+1]); d200 = float(D(0.2)); w10 = float(np.interp(t10, tg, np.gradient(dg, tg)))
def worst(k, fs=15000.0, qj=Q17, qp=Q17, lat=LAT, interp=False, pivot=True, nph=2001, nm=128):
    """sup over phase x mount_j x mount_p (grids) of crossing error (ms) and inf of drop-at-200 error (deg)."""
    m1 = np.linspace(0, qj, nm, endpoint=False)[:, None, None]
    m2 = np.linspace(0, qp, nm, endpoint=False)[None, :, None] if pivot else None
    wt, wd = -9.0, 9.0
    j0 = int(math.floor((t10 - 0.0004 + 0.05) * fs)); jc = np.arange(j0, j0 + int(0.0009 * fs) + 3)
    for p in np.linspace(0, 1 / fs, nph, endpoint=False):
        def dm_at(js):
            ts = -0.05 + p + js / fs; ang = -D(ts - lat)[None, None, :]
            v = -np.floor((k * ang + m1) / qj) * qj
            if pivot: v = v + np.floor(((k - 1) * ang + m2) / qp) * qp
            return ts + SK, (v if pivot else v / k)
        tm, dm = dm_at(jc)
        hit = dm >= 10.0
        i1 = np.argmax(hit, axis=2)
        if interp:
            d0 = np.take_along_axis(dm, (i1 - 1)[..., None], 2)[..., 0]; d1 = np.take_along_axis(dm, i1[..., None], 2)[..., 0]
            fr = np.where(d1 > d0, (10.0 - d0) / np.where(d1 > d0, d1 - d0, 1.0), 1.0); tc = tm[i1 - 1] + fr / fs
        else:
            tc = tm[i1]
        wt = max(wt, float((tc - t10).max() * 1e3))
        i2 = int(np.floor((0.2 - SK + 0.05 - p) * fs)); i2 = i2 if (-0.05 + p + (i2 + 1) / fs + SK) > 0.2 else i2 + 1
        while -0.05 + p + i2 / fs + SK > 0.2: i2 -= 1
        tm2, dm2 = dm_at(np.array([i2, i2 + 1]))
        dd = dm2[..., 0] + ((0.2 - tm2[0]) * fs) * (dm2[..., 1] - dm2[..., 0]) if interp else dm2[..., 0]
        wd = min(wd, float((dd - d200).min()))
    return wt, wd
tpart = (1 / 15000 + LAT + SK) * 1e3
n_up = math.ceil(10 / Q17)
print(f"model t10 {t10*1e3:.6f} ms, d200 {d200:.6f}, w10 {w10:.3f}; timing part {tpart:.5f} ms")
print(f"lattice-free two-channel bound: crossing {tpart + ((n_up+1)*Q17-10)/w10*1e3:.5f} ms (dm in q*Z, dm > d-2q); one channel {tpart + (n_up*Q17-10)/w10*1e3:.5f}")
print(f"drop at 200 ms: d(200 ms - {tpart:.5f} ms) = {float(D(0.2 - tpart*1e-3)):.6f}; two-channel min multiple of q above d-2q -> err {(math.floor((float(D(0.2-tpart*1e-3))-2*Q17)/Q17)+1)*Q17 - d200:.5f}; one channel {(math.floor((float(D(0.2-tpart*1e-3))-Q17)/Q17)+1)*Q17 - d200:.5f}")
res = {}
for lab, kv in (("k_lo 0.7344681", 0.7344681196147431), ("k 1.0001", 1.0001), ("k_hi 1.2655319", 1.2655318803852569), ("k 1.5862287", k_hi)):
    wt, wd = worst(kv); res[lab] = (wt, wd)
    print(f"  {lab}: exact crossing {wt:.5f} ms ({'FAIL' if wt > U_t else 'pass'} vs {U_t:.5f}); drop-at-200 {wd:.5f} ({'FAIL' if -wd > GU else 'pass'} vs {GU:.5f})")
wt, wd = worst(1.0, pivot=False); print(f"  one channel: exact crossing {wt:.5f} ms; drop-at-200 {wd:.5f}")
print("k sweep (coarser grid 401 phases x 64 mounts):")
ks = np.linspace(0.7344681196147431, 1.2655318803852569, 41)
sw = [(kv,) + worst(kv, nph=401, nm=64) for kv in ks]
for kv, a, b in sw[::5]: print(f"   k {kv:.4f}: {a:.5f} ms, {b:.5f} deg")
print(f"  over 41 k in [k_lo, k_hi]: crossing max {max(a for _, a, _ in sw):.5f} ms at k {max(sw, key=lambda r: r[1])[0]:.4f}; min {min(a for _, a, _ in sw):.5f}; fail count {sum(a > U_t for _, a, _ in sw)}/41; drop-at-200 min {min(b for *_, b in sw):.5f}, max {max(b for *_, b in sw):.5f}")
print("options (exact, k_lo / 1.0001 / k_hi):")
for lab, kw in (("pivot 18 bit", dict(qp=Q17 / 2)), ("both 18 bit", dict(qj=Q17 / 2, qp=Q17 / 2)), ("20 kHz", dict(fs=20000.0)), ("latency 0", dict(lat=0.0)), ("interp", dict(interp=True))):
    r = [worst(kv, nph=1001, nm=96, **kw) for kv in (0.7344681196147431, 1.0001, 1.2655318803852569)]
    print(f"  {lab:14s}: crossing max {max(a for a, _ in r):.5f} ms, drop-at-200 min {min(b for _, b in r):.5f} -> {'passes' if max(a for a,_ in r) <= U_t and -min(b for _,b in r) <= GU else 'fails'}   rows {[(round(a,5), round(b,5)) for a,b in r]}")
print(f"loosen: U_t + q/w10(gov 165.046) = {U_t + Q17/w10*1e3:.5f} ms; U_t + q/w10_min(PR9 160.373) = {U_t + Q17/BUD['w10_min']*1e3:.5f} ms; guard + q = {GU + Q17:.5f}")
print("why 0.16004 (FC r1) vs 0.16025 (PR r2): k value and MC")
for kv in (0.7345, 0.7344681196147431):
    a, b = worst(kv); print(f"  exact at k {kv}: crossing {a:.5f} ms, drop-at-200 {b:.5f}")
print("lattice-free bounds for the options (two channels; dm on the q_min lattice; errors > -(q_j + q_p)):")
for lab, fs, qj, qp, lat in (("17/17 bit 15 kHz", 15000.0, Q17, Q17, LAT), ("pivot 18 bit", 15000.0, Q17, Q17/2, LAT), ("both 18 bit", 15000.0, Q17/2, Q17/2, LAT), ("20 kHz", 20000.0, Q17, Q17, LAT), ("latency 0", 15000.0, Q17, Q17, 0.0)):
    tp = (1 / fs + lat + SK) * 1e3
    tb = tp + (qj + qp) / w10 * 1e3                       # simple bound: true drop may exceed 10 by < q_j + q_p
    db = tp * 1e-3 * float(np.interp(0.2, tg, np.gradient(dg, tg))) + (qj + qp)
    print(f"  {lab:18s}: crossing <= {tb:.5f} ms ({'ok' if tb <= U_t else 'over'}), drop-at-200 >= -{db:.5f} ({'ok' if db <= GU else 'over'})")
