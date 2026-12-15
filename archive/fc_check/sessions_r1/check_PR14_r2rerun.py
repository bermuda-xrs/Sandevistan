"""FC independent check of PR #14 (angle-detector risk, session 13) at head 1df8a94. ALL SYNTHETIC.
Own code: drop model (Radau, inputs from PR9_inputs.json / benchC_rules_out.json, units via pint),
own catch model, own measurement-chain simulator, own P+R vector geometry, exact worst-case bounds,
Monte Carlo with Clopper-Pearson CIs and seed sensitivity. Nothing is imported from the PR.
Quoted PR #9 budget values are read from `git show 58cce8d:docs/ba15_numbers.json`."""
import json, math, re, subprocess, sys
import numpy as np
from scipy.integrate import solve_ivp
from scipy.optimize import brentq
from scipy.stats import beta
import pint

U = pint.UnitRegistry(); Q = U.Quantity
FC = "/workspace/fc_check/sessions_r1"
REPO = f"{FC}/src_PR14_r2/repo"
I = json.load(open(f"{FC}/PR9_inputs.json"))
O = json.load(open("/workspace/exo/benchC_rules_out.json"))
B9 = json.loads(subprocess.check_output(["git", "-C", REPO, "show", "58cce8d:docs/ba15_numbers.json"]))
BUD = B9["syn"]["hw"]["budget"]
OUT = {}

def cp(x, n, a=0.05):
    lo = 0.0 if x == 0 else beta.ppf(a / 2, x, n - x + 1)
    hi = 1.0 if x == n else beta.ppf(1 - a / 2, x + 1, n - x)
    return lo, hi

# ---------------------------------------------------------------- A. inputs
print("== A. inputs (PR #9 58cce8d, Rev C) vs PR #14 constants ==")
src = open(f"{REPO}/scripts/angle_detector_risk.py").read()
def const(name):
    m = re.search(rf"^{name}\s*=\s*([0-9.e\-]+)", src, re.M); return float(m.group(1))
k_hi = O["revD"]["k_hi"]; T0 = O["chain_nom"]["T_cl_lim"]
J = I["J"]; G = (Q(I["Mr"], "kg*m") * Q(9.80665, "m/s^2")).to("N*m").magnitude
fs = BUD["fs_khz"] * 1e3; bits = BUD["bits"]; q = 360.0 / 2**bits
lat = BUD["enc_lat_ms"] * 1e-3; trig = BUD["trigger_ms"] * 1e-3; rel = BUD["release_ms"] * 1e-3
U_t = BUD["u_t_ms"] * 1e-3; GUARD = BUD["ang_unc_deg"]; skew_max = trig + rel
for nm, mine in (("ENC_LAT_S", lat), ("TRIG_SKEW_S", trig), ("REL_SKEW_S", rel), ("U_T_S", U_t), ("GUARD_DEG", GUARD), ("FS_REQ", fs)):
    print(f"  {nm}: PR9 {mine!r}  PR14 {const(nm)!r}  equal={abs(mine-const(nm))<=1e-15*max(1,abs(mine))}")
print(f"  k_hi {k_hi!r} T0 {T0!r}; J {J:.12f} G {G:.10f} (PR14 PR9_REF J 0.33313727020800005, G 10.297060953199999)")
ut_sum = BUD["period_ms"] + BUD["trigger_ms"] + BUD["release_ms"] + BUD["enc_lat_ms"] + BUD["ang_time_ms"]
print(f"  PR9 U_t = period+trig+rel+lat+ang_time = {ut_sum:.10f} ms (json {BUD['u_t_ms']:.10f}); q = {q:.8f} deg; guard {GUARD:.6f} = U_t*w200_max {BUD['u_t_ms']*1e-3*BUD['w200_max']:.6f}")
revc = open("/workspace/exo/EMG_Exo_Package_RevC.md").read()
h_B = (Q(I["P0_r_fa"], "m") + Q(I["P0_shell_t"], "m") + Q(I["P0_rail_h"], "m")).to("m").magnitude
s_mid = I["R0_s_mid"]; L = math.hypot(s_mid, h_B); e_src = I["P0_e_src"]
ecap_txt = float(re.search(r"e_cap = ([0-9.]+) mm", revc).group(1)); e_cap = ecap_txt / 1.5 * 1e-3
print(f"  h_B {h_B*1e3:.3f} mm (r_fa+shell+rail_h), s_mid {s_mid*1e3:.1f} mm, L {L:.6f} m, e_src {e_src*1e3:.0f} mm, e_cap/1.5 = {e_cap*1e3:.4f} mm (PR14 uses 46.3 mm exactly)")
OUT["inputs"] = dict(U_t_ms=U_t*1e3, guard=GUARD, q=q, skew_max_ms=skew_max*1e3)

# ---------------------------------------------------------------- B. drop model (own, Radau)
print("\n== B. drop model, governing cell (b) e-stop 21 N*m/s, STO 148 ms, hold 0 ==")
RATE, STO = 21.0, 0.148
def Tdev(t): return 0.0 if t >= STO else max(T0 - RATE * t, 0.0)
def traj(t_on=None, Th=0.0, end=0.45, dt=1e-6):
    """theta = drop angle (rad, + down). J theta'' = G cos theta - k*Tdev - Th*[t>=t_on]. Catch ends at theta' = 0 (then held)."""
    bps = sorted({0.0, end, T0 / RATE, STO} | ({t_on} if t_on else set()))
    y = np.array([0.0, 0.0]); segs = []; tc = math.inf
    for a, b in zip(bps[:-1], bps[1:]):
        h = Th if (t_on is not None and a >= t_on - 1e-15) else 0.0
        f = lambda t, x, h=h: [x[1], (G * math.cos(x[0]) - k_hi * Tdev(t) - h) / J]
        ev = None
        if h > 0:
            ev = lambda t, x: x[1]; ev.terminal = True; ev.direction = -1
        s = solve_ivp(f, (a, b), y, method="Radau", rtol=1e-12, atol=1e-14, dense_output=True, events=ev)
        segs.append((a, s.t[-1], s.sol)); y = s.y[:, -1]
        if ev is not None and s.t_events[0].size:
            tc = s.t_events[0][0]; y = s.y_events[0][0]; break
    t = np.arange(0.0, end + dt / 2, dt); d = np.full(t.size, math.degrees(y[0]))
    for a, b, sol in segs:
        m = (t >= a) & (t <= b); d[m] = np.degrees(sol(t[m])[0])
    return t, d, tc, math.degrees(y[0])
t, dff, _, _ = traj()
i = np.argmax(dff >= 10.0); t10 = np.interp(10.0, dff[i-1:i+1], t[i-1:i+1])
w = np.gradient(dff, t); w10 = np.interp(t10, t, w); d200 = np.interp(0.2, t, dff); d100 = np.interp(0.1, t, dff); w200 = np.interp(0.2, t, w)
print(f"  t10 {t10*1e3:.6f} ms (PR14 201.904848, PR9 verdict 201.9048), drop200 {d200:.6f} deg (9.688777), w10 {w10:.3f} deg/s (165.046), drop100 {d100:.4f} (1.210), w200 {w200:.3f}")
OUT["model"] = dict(t10_ms=t10*1e3, d200=d200, w10=w10, d100=d100)
DD = lambda tt, d=dff: np.interp(tt, t, d, left=0.0, right=d[-1])

# ---------------------------------------------------------------- C. catch model
print("\n== C. catch model (ASSUMPTION constant arrest torque T_h from t_on until speed zero) ==")
def peak_of(t_on, Th): return traj(t_on, Th, dt=1e-4)[3]
def tc_of(t_on, Th): return traj(t_on, Th, dt=1e-4)[2]
CATCH = {}
for Th in (15.0, 20.0, 30.0, 50.0):
    ton = brentq(lambda x: peak_of(x, Th) - 10.0, 0.05, 0.30, xtol=1e-12); tc = tc_of(ton, Th)
    a_dec = math.degrees((Th - G * math.cos(math.radians(10))) / J)
    edge_rows = {}
    for lab, edge in (("201.90-U_t", 0.20190 - U_t), ("201.9048-U_t", t10 - U_t)):
        te = brentq(lambda x: tc_of(x, Th) - edge, 0.02, 0.2019, xtol=1e-12); edge_rows[lab] = peak_of(te, Th)
    CATCH[Th] = dict(ton=ton, tc=tc, a=a_dec)
    print(f"  T_h {Th:>4.0f}: decel near 10 deg {a_dec:.0f} deg/s^2, onset for 10 deg peak {ton*1e3:.2f} ms, arrest complete {tc*1e3:.2f} ms; "
          f"peak if arrest completes at edge: {edge_rows['201.90-U_t']:.3f} (author edge) / {edge_rows['201.9048-U_t']:.3f} (exact edge) deg")
    CATCH[Th]["edge_peak"] = edge_rows["201.90-U_t"]

# ---------------------------------------------------------------- chain simulator (own)
TB0, TEND = -0.050, 0.40
def chain(tt, dd, n, rng, fs_=fs, q_=q, lat_=lat, skew=("u", skew_max), sigma=0.0, gain=0.0, zero=0.0, kdev=None,
          pivot=False, stuck=None, stuck_pivot=None, glitch=0.0, med3=False, tc=None, chunk=1000, alim=50000.0, keep=False):
    """Returns per-trial dict: peak, t10, d200, motion_bad, maxdec. Floor quantizer with uniform mount phase (PR A4)."""
    D = lambda x: np.interp(x, tt, dd, left=0.0, right=dd[-1])
    npts = int(round((TEND - TB0) * fs_)); res = {k: [] for k in ("peak", "t10", "d200", "dm100", "maxdec", "tstuck")}
    for c0 in range(0, n, chunk):
        m = min(chunk, n - c0)
        ph = rng.uniform(0, 1 / fs_, m)
        ts = TB0 + ph[:, None] + np.arange(npts)[None, :] / fs_
        ang = -D(ts - lat_)                      # forearm angle (up +), deg
        jt = ang * (kdev if kdev is not None else 1.0)
        rd = (1 + gain) * jt
        if sigma > 0: rd = rd + rng.normal(0, sigma, ts.shape)
        def qz(x, mnt): return np.floor((x + mnt) / q_) * q_ if q_ > 0 else x
        v = qz(rd, rng.uniform(0, q_, (m, 1)) if q_ > 0 else 0)
        if stuck is not None:                   # joint reading frozen at last value before t_s
            tsk = stuck(rng, m) if callable(stuck) else np.full(m, stuck)
            fr = ts >= tsk[:, None]; f0 = np.maximum(np.argmax(fr, 1) - 1, 0)
            v = np.where(fr, v[np.arange(m), f0][:, None], v); res["tstuck"].append(tsk)
        if pivot:
            pv = qz((1 + gain) * (kdev - 1.0) * ang, rng.uniform(0, q_, (m, 1)))
            if stuck_pivot is not None:
                fr = ts >= stuck_pivot; f0 = np.maximum(np.argmax(fr, 1) - 1, 0)
                pv = np.where(fr, pv[np.arange(m), f0][:, None], pv)
            v = v - pv
        sk = rng.uniform(-skew[1], skew[1], m) if skew[0] == "u" else np.full(m, skew[1])
        tm = ts - sk[:, None]
        bm = (tm >= -0.05) & (tm < 0)
        base = (v * bm).sum(1) / bm.sum(1) + zero
        dm = base[:, None] - v
        if glitch:
            j0 = np.argmax(tm >= 0, 1) + rng.integers(0, int(0.3 * fs_), m); dm[np.arange(m), j0] += glitch
        if med3:
            dm2 = dm.copy(); dm2[:, 1:-1] = np.median(np.stack([dm[:, :-2], dm[:, 1:-1], dm[:, 2:]]), 0); dm = dm2
        post = tm >= 0
        dp = np.where(post, dm, -np.inf)
        res["peak"].append(dp.max(1))
        hit = dp >= 10.0; has = hit.any(1); i10 = np.argmax(hit, 1)
        res["t10"].append(np.where(has, tm[np.arange(m), i10], np.nan))
        i200 = (tm <= 0.2).sum(1) - 1; res["d200"].append(dm[np.arange(m), i200])
        i100 = (tm <= 0.1).sum(1) - 1; res["dm100"].append(dm[np.arange(m), i100])
        W = max(1, int(round(1e-3 * fs_))); vc = (dm[:, W:] - dm[:, :-W]) * fs_ / W; dec = -(vc[:, W:] - vc[:, :-W]) * fs_ / W
        res["maxdec"].append(dec.max(1))
    out = {k: np.concatenate(v) if v else None for k, v in res.items()}
    out["motion_bad"] = out["dm100"] < 0.5 * d100
    return out
score = lambda pk: pk + GUARD > 10.0

# ---------------------------------------------------------------- D. crossing channel: exact sup + MC
print("\n== D. crossing / drop-at-200 channel at the PR #9 requirement chain ==")
w10_exact = w10
n_up = math.ceil(10.0 / q); late_q = (n_up * q - 10.0) / w10_exact * 1e3; early_q = (10.0 - (n_up - 1) * q) / w10_exact * 1e3
sup_late = (1 / fs + lat + skew_max) * 1e3 + late_q; sup_early = (lat - skew_max) * 1e3 - early_q
print(f"  10/q = {10/q:.4f} counts -> measured >= 10 deg at true {(n_up-1)*q:.6f}..{n_up*q:.6f} deg; quant time late <= {late_q:.5f} ms, early <= {early_q:.5f} ms")
print(f"  analytic sup of crossing error: late +{sup_late:.4f} ms, early {sup_early:.4f} ms  (U_t {U_t*1e3:.4f}; PR14 MC max 0.1399, 'room 0.020')")
dlow = -(1 / fs + lat + skew_max) * w200 - q  # 200-ms sample up to period+lat+skew early, quantization up to -q
print(f"  approx sup of drop-at-200 error (low): {dlow:.5f} deg (guard {GUARD:.5f}; PR14 MC -0.0236, 'room 0.0027')")
# exact grid search: skew at -edge, phase grid, mount grid
ph = np.linspace(0, 1 / fs, 801, endpoint=False); mnt = np.linspace(0, q, 401, endpoint=False)
best_t, best_d = -1, 1
for skv in (-skew_max,):
    tsamp = 0.2 + skv - lat  # not used directly; brute force below
for p in ph:
    js = np.arange(int(0.19 * fs), int(0.21 * fs))
    ts = TB0 + p + js / fs; tm = ts + skew_max
    dtrue = DD(ts - lat)
    dm = -np.floor((-dtrue[None, :] + mnt[:, None]) / q) * q + np.floor(mnt / q)[:, None] * q
    hit = dm >= 10.0; i1 = np.argmax(hit, 1); t10m = tm[i1]
    best_t = max(best_t, (t10m.max() - t10) * 1e3)
    i2 = np.sum(tm <= 0.2) - 1; best_d = min(best_d, (dm[:, i2] - d200).min())
print(f"  brute-force (801 phases x 401 mounts, skew -edge): max crossing error {best_t:.5f} ms; min drop-at-200 error {best_d:.5f} deg")
print(f"  room: U_t - sup = {U_t*1e3-best_t:.5f} ms (PR14 0.0201); guard - |worst d200| = {GUARD+best_d:.5f} deg (PR14 0.0027)")
OUT["cross"] = dict(sup_ms=best_t, d200_min=best_d)
# MC like the author (400 trials, uniform skew) x 5 seeds
rows = []
for s in range(5):
    r = chain(t, dff, 400, np.random.default_rng(np.random.SeedSequence(777 + s)))
    rows.append(((np.nanmax(r["t10"]) - t10) * 1e3, (r["d200"] - d200).min()))
print("  my MC (400 trials, 5 seeds): max crossing err ms / min d200 err:", [(round(a, 4), round(b, 4)) for a, b in rows])
r = chain(t, dff, 400, np.random.default_rng(np.random.SeedSequence(901)), skew=("c", -skew_max))
print(f"  my MC skew -edge: crossing err {np.nanmin(r['t10']-t10)*1e3:.4f}..{np.nanmax(r['t10']-t10)*1e3:.4f} ms; d200 err min {(r['d200']-d200).min():.4f}")
r = chain(t, dff, 400, np.random.default_rng(np.random.SeedSequence(902)), q_=0.1)
print(f"  0.1 deg steps: crossing err {np.nanmin(r['t10']-t10)*1e3:.4f}..{np.nanmax(r['t10']-t10)*1e3:.4f} ms; d200 err {(r['d200']-d200).min():.4f}..{(r['d200']-d200).max():.4f}")
r = chain(t, dff, 400, np.random.default_rng(np.random.SeedSequence(903)), fs_=150.0)
print(f"  150 Hz: crossing err {np.nanmin(r['t10']-t10)*1e3:.4f}..{np.nanmax(r['t10']-t10)*1e3:.4f} ms (period {1e3/150:.4f}); d200 err {(r['d200']-d200).min():.4f}..{(r['d200']-d200).max():.4f}; margin {t10*1e3-200:.4f}")

# ---------------------------------------------------------------- E. P+R geometry (own vector construction)
print("\n== E. P+R interface (Rev C 3.7), own vector geometry ==")
def device(phi, e):
    """Human elbow at origin, device joint at e (upper-arm frame). Forearm dir u(phi), normal n(phi).
    Pivot B = s u + h_B n on the rail with |B - e| = L (root near s_mid). Returns psi (link angle), alpha (link vs rail), s."""
    u = np.array([math.cos(phi), math.sin(phi)]); nrm = np.array([-math.sin(phi), math.cos(phi)])
    ex_, ey_ = e @ u, e @ nrm
    s = ex_ + math.sqrt(L**2 - (h_B - ey_) ** 2)
    BJ = s * u + h_B * nrm - e
    return math.atan2(BJ[1], BJ[0]), math.atan2(BJ @ nrm, BJ @ u), s
def kk(e, h=1e-7):
    return (device(h, e)[0] - device(-h, e)[0]) / (2 * h)
def sweep(emax, nr=41, na=721, clip=False):
    ks, hum = [], []
    for rr in np.linspace(0, emax, nr):
        for th in np.linspace(0, 2 * math.pi, na):
            e = rr * np.array([math.cos(th), math.sin(th)])
            sB = device(0.0, e)[2]
            if clip and not (I["P0_rail_lo"] <= sB <= I["P0_rail_hi"]): continue
            p0 = device(0.0, e)[0]
            ks.append(kk(e)); hum.append(brentq(lambda x: math.degrees(p0 - device(-math.radians(x), e)[0]) - 10.0, 0.5, 60, xtol=1e-12))
    return min(ks), max(ks), min(hum), max(hum)
for lab, em, nr, na, cl in (("46.3 mm", 0.0463, 41, 721, False), ("e_cap/1.5 exact", e_cap, 41, 721, False), ("46.3 mm fine", 0.0463, 81, 1441, False),
                             ("100 mm", 0.100, 41, 721, False), ("100 mm clip rail", 0.100, 41, 721, True)):
    a = sweep(em, nr, na, cl)
    print(f"  {lab:18s}: k {a[0]:.6f}..{a[1]:.6f}; forearm drop when device reads 10 deg {a[2]:.4f}..{a[3]:.4f}; 10/k {10/a[1]:.4f}..{10/a[0]:.4f}")
    OUT[f"pr_{lab}"] = a
e = np.array([0.03, -0.02]); _, _, sB = device(0.0, e); ey = -0.02; d = math.sqrt(L**2 - (h_B - ey) ** 2)
print(f"  k=s_B/d vs dpsi/dphi at e=(30,-20) mm (author frame convention may differ): s_B/d {sB/d:.9f}; dpsi/dphi {kk(e):.9f}")
ids = [abs(device(p, ee)[0] - device(p, ee)[1] - p) for p in np.radians([0, -5, -10, -15]) for ee in (np.zeros(2), np.array([0.0463, 0]), np.array([0, -0.0463]), np.array([0.07, 0.07]))]
print(f"  identity psi - alpha = phi (joint minus pivot = forearm): max |residual| {max(ids):.2e} rad")
# torque virtual work: k_torque = dpsi/dphi
print(f"  Rev C k_hi {k_hi:.10f} vs my 100 mm k_max {OUT['pr_100 mm'][1]:.10f}")

# ---------------------------------------------------------------- F. faults: stuck encoder
print("\n== F. stuck encoder, plausibility checks (motion at 100 ms >= 0.5*model; max decel 1-ms windows <= A_lim) ==")
def mk(delta, Th):
    ton = brentq(lambda x: peak_of(x, Th) - (10.0 + delta), 0.05, 0.30, xtol=1e-12)
    tt, dd, tc, pk = traj(ton, Th); return tt, dd, tc, pk
def stuck_case(delta=0.01, Th=30.0, n=20000, seed=0, alim=50000.0, window="tc", sigma=0.0):
    tt, dd, tc, pk = mk(delta, Th)
    hi = {"tc": tc, "tend": TEND, "t10": None}[window]
    if window == "t10":
        i_ = np.argmax(dd >= 10.0); hi = tt[i_]
    st = lambda rng, m: rng.uniform(0.0, hi, m)
    r = chain(tt, dd, n, np.random.default_rng(np.random.SeedSequence(seed)), stuck=st, sigma=sigma)
    miss = ~score(r["peak"]); flag = r["motion_bad"] | (r["maxdec"] > alim)
    ma = miss & ~flag
    return dict(n=n, miss=miss.mean(), miss_ci=cp(miss.sum(), n), flag=flag.mean(), ma=ma.mean(), ma_ci=cp(ma.sum(), n),
                tc=tc, pk=pk, r=r, missafter_tst=r["tstuck"][ma], missafter_pk=r["peak"][ma])
base = stuck_case(n=20000, seed=11)
print(f"  base (delta 0.01, T_h 30, U[0,t_c={base['tc']*1e3:.2f} ms], n 20000): missed {base['miss']:.4f} CI {base['miss_ci'][0]:.4f}-{base['miss_ci'][1]:.4f}; "
      f"flagged {base['flag']:.4f}; missed after checks {base['ma']:.4f} CI {base['ma_ci'][0]:.4f}-{base['ma_ci'][1]:.4f}  (PR14 0.975 / 0.712 / 0.262 at n=400)")
x = base["missafter_tst"] * 1e3; y_ = base["missafter_pk"]
print(f"  missed-after-checks set: freeze time {x.min():.1f}-{x.max():.1f} ms; frozen peak reading {y_.min():.3f}-{y_.max():.3f} deg; "
      f"share with reading < 5 deg {np.mean(y_ < 5):.3f}; share frozen within 5 ms of arrest {np.mean(x > base['tc']*1e3 - 5):.3f}")
OUT["stuck_base"] = dict(miss=base["miss"], miss_ci=base["miss_ci"], ma=base["ma"], ma_ci=base["ma_ci"], flag=base["flag"])
print("  seed sensitivity (n 4000, 4 seeds): missed / after checks:",
      [(round(c["miss"], 4), round(c["ma"], 4)) for c in (stuck_case(n=4000, seed=s) for s in (1, 2, 3, 4))])
# same seed via short list [s] vs [s,0]: confirm zero-padding is not relevant here (spawn used by author)
print(f"  SeedSequence([5]) == SeedSequence([5,0]) entropy pool: {np.array_equal(np.random.SeedSequence([5]).generate_state(4), np.random.SeedSequence([5,0]).generate_state(4))}")
print("  sensitivity: true peak delta (T_h 30, n 4000):")
for dl in (0.01, 0.1, 1.0, 3.0):
    c = stuck_case(delta=dl, n=4000, seed=21)
    print(f"    delta {dl:>5}: missed {c['miss']:.3f}  after checks {c['ma']:.3f} (CI {c['ma_ci'][0]:.3f}-{c['ma_ci'][1]:.3f})")
print("  sensitivity: arrest torque (delta 0.01, n 4000):")
for Th in (15.0, 20.0, 50.0):
    c = stuck_case(Th=Th, n=4000, seed=22); print(f"    T_h {Th:>4.0f}: missed {c['miss']:.3f}  after checks {c['ma']:.3f}")
print("  sensitivity: A_lim (base draws):")
for al in (20000.0, 30000.0, 50000.0, 100000.0):
    flag = base["r"]["motion_bad"] | (base["r"]["maxdec"] > al); ma = (~score(base["r"]["peak"]) & ~flag).mean()
    print(f"    A_lim {al:>8.0f}: missed after checks {ma:.4f}")
print("  sensitivity: freeze-time window (delta 0.01, n 4000):")
for wdw in ("t10", "tc", "tend"):
    c = stuck_case(window=wdw, n=4000, seed=23); print(f"    U[0,{wdw}]: missed {c['miss']:.3f} after checks {c['ma']:.3f}")
# clean noisy trials: max decel (noise-limited design of the decel check)
tt, dd, tc30, _ = mk(0.0, 30.0)
cl = chain(tt, dd, 2000, np.random.default_rng(np.random.SeedSequence(31)), sigma=q)
print(f"  clean, 1 count noise: max decel {cl['maxdec'].max():.0f} deg/s^2 (PR14 38452); flagged at 50000 {(cl['motion_bad']|(cl['maxdec']>5e4)).mean():.4f}; at 20000 {(cl['motion_bad']|(cl['maxdec']>2e4)).mean():.4f}")
# frozen-output signature (FC probe, not a proposal): longest run of identical counts after onset
def longest_run(tt, dd, n, seed, **kw):
    rng = np.random.default_rng(np.random.SeedSequence(seed)); npts = int(round((TEND - TB0) * fs))
    ph = rng.uniform(0, 1 / fs, n); ts = TB0 + ph[:, None] + np.arange(npts)[None, :] / fs
    v = np.floor((-np.interp(ts - lat, tt, dd, left=0, right=dd[-1]) + rng.normal(0, kw.get("sigma", 0), ts.shape) + rng.uniform(0, q, (n, 1))) / q)
    if "stuck" in kw:
        tsk = rng.uniform(0.1, kw["stuck"], n); fr = ts >= tsk[:, None]; f0 = np.maximum(np.argmax(fr, 1) - 1, 0)
        v = np.where(fr, v[np.arange(n), f0][:, None], v)
    same = np.diff(v, axis=1) == 0; same[:, : int(0.05 * fs)] = False
    runs = np.zeros(n)
    for i_ in range(n):
        s_ = np.concatenate([[0], same[i_].astype(int), [0]]); dd_ = np.diff(s_); st_ = np.where(dd_ == 1)[0]; en_ = np.where(dd_ == -1)[0]
        runs[i_] = (en_ - st_).max() / fs * 1e3 if st_.size else 0
    return runs
rc = longest_run(tt, dd, 300, 41, sigma=q); rs = longest_run(tt, dd, 300, 42, sigma=q, stuck=tc30)
print(f"  FC probe, 1 count noise: longest constant-count run after onset: clean {rc.max():.3f} ms max; stuck (100 ms..t_c) {rs.min():.1f} ms min")
# pivot channel stuck (requirement 1 scores joint - pivot)
tt1, dd1, _, _ = mk(0.01, 30.0)
for lab, kv in (("k_lo 0.7345", 0.7345), ("k_hi 1.2655", 1.2655)):
    r = chain(tt1, dd1, 2000, np.random.default_rng(np.random.SeedSequence(51)), kdev=kv, pivot=True, stuck_pivot=0.0)
    miss = ~score(r["peak"]); flag = r["motion_bad"] | (r["maxdec"] > 5e4)
    print(f"  pivot encoder stuck from onset, {lab}: read peak {r['peak'].min():.3f}-{r['peak'].max():.3f} deg (true 10.01); missed {miss.mean():.3f}, missed after checks {(miss & ~flag).mean():.3f}")
r = chain(tt1, dd1, 2000, np.random.default_rng(np.random.SeedSequence(52)), kdev=0.7345, pivot=True)
print(f"  joint - pivot, healthy, k_lo: peak err {r['peak'].min()-10.01:+.4f}..{r['peak'].max()-10.01:+.4f}")
r = chain(tt1, dd1, 2000, np.random.default_rng(np.random.SeedSequence(53)), gain=-0.005)
print(f"  gain -0.5%: missed {(~score(r['peak'])).mean():.3f}, flagged {(r['motion_bad']|(r['maxdec']>5e4)).mean():.3f}")
for lab, kw in (("stuck from onset", dict(stuck=0.0)),):
    r = chain(tt1, dd1, 2000, np.random.default_rng(np.random.SeedSequence(54)), **kw)
    print(f"  {lab}: missed {(~score(r['peak'])).mean():.3f}, flagged {(r['motion_bad']|(r['maxdec']>5e4)).mean():.3f}")

# ---------------------------------------------------------------- G. analytic items
print("\n== G. analytic items ==")
print(f"  gain limit simple -(guard+0.002)/10.002 = {-(GUARD+0.002)/10.002*100:.4f} %; zero limit {-(GUARD+0.002):.5f} deg")
tte, dde, _, _ = mk(0.002, 30.0)
def worst(g=0.0, z=0.0, seed=61): return chain(tte, dde, 200, np.random.default_rng(np.random.SeedSequence(seed)), gain=g, zero=z)["peak"].min()
gl = brentq(lambda g: worst(g=g) + GUARD - 10.0, -0.02, 0.0, xtol=1e-7); zl = brentq(lambda z: worst(z=z) + GUARD - 10.0, -0.1, 0.0, xtol=1e-7)
print(f"  my chain (200 draws, CRN): gain {gl*100:.4f} %, zero {zl:.5f} deg (PR14 -0.2641 %, -0.02658)")
print(f"  bits for step < guard: ceil(log2(360/guard)) = {math.ceil(math.log2(360/GUARD))}  (log2 = {math.log2(360/GUARD):.3f})")
for n_ in (59, 330):
    print(f"  plan n {n_}: p for 5% = {1-0.95**(1/n_):.4e}; P(any) at p 1e-3 = {1-(1-1e-3)**n_:.4f}")
for Th in (15.0, 20.0, 30.0, 50.0):
    a = CATCH[Th]["a"]; flat = math.sqrt(2 * q / a) * 1e3; ang = 0.5 * a * U_t**2
    print(f"  T_h {Th:>4.0f}: flat time 1 count {flat:.3f} ms; angle for U_t {ang:.3e} deg -> bits {math.ceil(math.log2(360/ang))}")
a30 = CATCH[30.0]["a"]; print(f"  gap rebound under-read 2 ms {0.5*a30*(1e-3)**2:.5f} deg; max gap within guard {2*math.sqrt(2*GUARD/a30)*1e3:.3f} ms")

# ---------------------------------------------------------------- H. noise bias, glitch, record-length sensitivity
print("\n== H. noise / glitch ==")
for dl in (-0.03, -0.05):
    tt2, dd2, _, pk2 = mk(dl, 30.0)
    for sg, lab in ((q, "1 count"), (4 * q, "4 counts")):
        r = chain(tt2, dd2, 1000, np.random.default_rng(np.random.SeedSequence(71)), sigma=sg)
        print(f"  delta {dl}: {lab}: P(DROP) {score(r['peak']).mean():.3f} (CI {cp(score(r['peak']).sum(),1000)[0]:.3f}-{cp(score(r['peak']).sum(),1000)[1]:.3f}); peak err {r['peak'].min()-pk2:+.4f}..{r['peak'].max()-pk2:+.4f}")
tt3, dd3, _, _ = mk(-0.05, 30.0)
r = chain(tt3, dd3, 4000, np.random.default_rng(np.random.SeedSequence(81)), glitch=0.1); x_ = score(r["peak"]).sum()
print(f"  glitch 0.1 deg on 9.95: false trip {x_/4000:.4f} CI {cp(x_,4000)[0]:.4f}-{cp(x_,4000)[1]:.4f} (PR14 0.295); glitch window is 0..0.3 s after onset (ASSUMPTION)")
r = chain(tt3, dd3, 2000, np.random.default_rng(np.random.SeedSequence(82)), glitch=0.1, med3=True); print(f"  glitch + median-3: false trip {score(r['peak']).mean():.4f}")
json.dump({k: (v if not isinstance(v, tuple) else list(v)) for k, v in OUT.items()}, open(f"{FC}/check_PR14_r2rerun_out.json", "w"), indent=1, default=float)
