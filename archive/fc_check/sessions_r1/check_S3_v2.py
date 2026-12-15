"""FC independent check of S3 (ML-ramp onset KILL). SYNTHETIC. No author code imported.
Reads the author's stored raw simulation output (out/raw/*.npz: off, imu, fit) read-only, re-derives
the design from FC's own implementation of the SeedSequence spawn tree, applies FC's own gate, CP,
Holm, bootstrap, control-variate and sensitivity code, and runs an independent mini-simulation of a
linear-ramp ML onset fit written from scratch (white noise, no band-pass) to test the bias mechanism."""
import glob, sys, time
from multiprocessing import Pool
import numpy as np
from scipy import stats, optimize
import pint
U = pint.UnitRegistry(); ms = U.ms; s_ = U.s
D = '/workspace/claude_sessions/3_ml-ramp-onset'
def P(*a): print(*a, flush=True)
GATE = (18.67 * ms + 50.0 * ms).to(ms).magnitude          # 68.67 ms
LEADS = (GATE + 6.0, GATE)                                # 74.67 (6 ms margin), 68.67
SHAPES, RISES, SNRS = ("smooth", "exp"), (10, 20, 30, 40, 80), (3, 5)
CELLS = [(a, r, q) for a in SHAPES for r in RISES for q in SNRS]
PS = (0.0, 0.05, 0.10, 0.25, 0.50)
N_SUB, N_SES, N_TR = 16, 3, 10
ROOT = 20261122

P("== 1. Shape constants (own) ==")
def smooth_x(p):                     # root of 3x^2-2x^3 = p in [0,1] via polynomial roots
    if p <= 0: return 0.0
    r = np.roots([-2, 3, 0, -p]); r = r[np.isreal(r)].real
    return float(r[(r >= 0) & (r <= 1)][0])
span = smooth_x(0.9) - smooth_x(0.1)
tau_per_R = span / np.log(9)
P(f"smoothstep 10-90% span = {span:.5f} R (claim 0.6084); exp 10-90% = tau ln9 -> tau = {tau_per_R:.5f} R")
for r in RISES: P(f"  R={r} ms: tau = {(tau_per_R*r*ms):.2f}")
def q_cross(shape, p):
    return smooth_x(p) if shape == "smooth" else -tau_per_R * np.log(1 - p)
for p in PS: P(f"  P={p}: smooth crossing {smooth_x(p):.4f} R, exp crossing {q_cross('exp', p):.4f} R")
sd_sub = np.sqrt(8**2 + 6**2/3 + 10**2/30)
P(f"design subject-mean SD = {sd_sub:.4f} ms (claim 8.907)")

P("\n== 2. Seed tree (own re-implementation) and zero-padding check ==")
def rng(*k): return np.random.default_rng(np.random.SeedSequence(ROOT, spawn_key=k))
a = np.random.default_rng([5, 2]).integers(1 << 62); b = np.random.default_rng([5, 2, 0]).integers(1 << 62)
P(f"control: default_rng([5,2]) == default_rng([5,2,0]): {a == b}  (the legacy bug form)")
k1 = np.random.SeedSequence(ROOT, spawn_key=(7, 3, 0)).generate_state(4)
k2 = np.random.SeedSequence(ROOT, spawn_key=(7, 3)).generate_state(4)
k3 = np.random.SeedSequence(ROOT, spawn_key=(7, 3, 1, 0)).generate_state(4)
P(f"spawn-key form: (7,3,0) vs (7,3) equal: {np.array_equal(k1, k2)}; (7,3,0) vs (7,3,1,0) equal: {np.array_equal(k1, k3)}")
t = time.time(); seen = set(); nkeys = 0
for st in range(1000):
    for i in range(N_SUB):
        keys = [(st, i, 0)] + [(st, i, 1 + j, 0) for j in range(N_SES)] + \
               [(st, i, 1 + j, 1 + k, c) for j in range(N_SES) for k in range(N_TR) for c in range(3)]
        for kk in keys:
            seen.add(np.random.SeedSequence(ROOT, spawn_key=kk).generate_state(4, np.uint64).tobytes()); nkeys += 1
P(f"seed streams (studies 0-999, all design/EMG/IMU nodes): {nkeys}, distinct states: {len(seen)}  [{time.time()-t:.0f} s]")
del seen
F = sorted(glob.glob(D + "/out/raw/raw_*.npz"))
Z = [dict(np.load(f)) for f in F]
off, imu, fit, gain, ids = (np.concatenate([z[k] for z in Z]) for k in ("off", "imu", "fit", "gain", "studies"))
n = len(ids)
P(f"raw: {len(F)} files, studies {n}, unique {len(set(ids.tolist()))}, range {ids.min()}-{ids.max()}")
so = np.empty((n, N_SUB)); se = np.empty((n, N_SUB, N_SES)); ep = np.empty((n, N_SUB, N_SES, N_TR)); gn = np.empty_like(se)
t = time.time()
for s_i, st in enumerate(ids):
    st = int(st)
    for i in range(N_SUB):
        so[s_i, i] = rng(st, i, 0).normal(0, 8.0)
        for j in range(N_SES):
            r = rng(st, i, 1 + j, 0); se[s_i, i, j] = r.normal(0, 6.0); gn[s_i, i, j] = r.uniform(0.7, 1.3)
            for k in range(N_TR):
                ep[s_i, i, j, k] = rng(st, i, 1 + j, 1 + k, 0).normal(0, 10.0)
off_fc = so[:, :, None, None] + se[:, :, :, None] + ep
P(f"own redraw vs stored off: max |diff| = {np.abs(off_fc - off).max():.2e} ms; gain max |diff| = {np.abs(gn - gain).max():.2e}  [{time.time()-t:.0f} s]")
subm = off_fc.mean(axis=(2, 3))
P(f"realised SD subject {so.std(ddof=1):.3f} session {se.std(ddof=1):.3f} trial {ep.std(ddof=1):.3f} subject-mean {subm.std(ddof=1):.3f} (design {sd_sub:.3f})")
P("corr(subject, session j): " + ", ".join(f"{np.corrcoef(so.ravel(), se[:, :, j].ravel())[0,1]:+.4f}" for j in range(3)))
P("corr(subject, session-0) under the LEGACY bug would be ~0.6 (session0 = 0.75*subject draw); here it is ~0 -> S3 not affected")

P("\n== 3. Own gate on stored estimates: false pass / power per cell ==")
tcrit = stats.t.ppf(0.95, N_SUB - 1)
def gate_pass(lead):          # lead (n,16,3,10) with NaN = missed
    sm = np.nanmean(lead, axis=3)                       # session means
    subj = np.nanmean(sm, axis=2)                       # mean of session means
    lb = subj.mean(1) - tcrit * subj.std(1, ddof=1) / np.sqrt(N_SUB)
    miss = np.isnan(lead).mean(axis=(1, 2, 3))
    return (lb > GATE) & (miss <= 0.10), lb
def emg_err(c, p):
    sh, r, _ = CELLS[c]
    f = fit[:, c].astype(float)
    return f[..., 0] + p * f[..., 1] - q_cross(sh, p) * r
def cp2(k, n_, a=0.05):
    lo = 0 if k == 0 else stats.beta.ppf(a/2, k, n_-k+1); hi = 1 if k == n_ else stats.beta.ppf(1-a/2, k+1, n_-k); return lo, hi
def cp_lb1(k, n_):   # one-sided 95% via root of binomial tail (no beta identity)
    return 0.0 if k == 0 else optimize.brentq(lambda p: stats.binom.sf(k-1, n_, p) - 0.05, 1e-12, 1 - 1e-12)
REP = {  # report primary table: (power k, false-pass k, LB, lead bias)
 ("smooth",10,3):(892,79,.0654,.65),("smooth",10,5):(875,69,.0563,.42),("smooth",20,3):(823,44,.0338,-.02),
 ("smooth",20,5):(842,51,.0401,.11),("smooth",30,3):(789,34,.0251,-.36),("smooth",30,5):(827,46,.0356,-.00),
 ("smooth",40,3):(764,28,.0200,-.54),("smooth",40,5):(823,45,.0347,-.03),("smooth",80,3):(733,26,.0183,-.74),
 ("smooth",80,5):(832,43,.0330,.08),("exp",10,3):(939,135,.1175,1.32),("exp",10,5):(921,101,.0857,.93),
 ("exp",20,3):(923,109,.0932,1.05),("exp",20,5):(902,88,.0737,.75),("exp",30,3):(920,100,.0848,.98),
 ("exp",30,5):(901,83,.0691,.70),("exp",40,3):(918,103,.0876,1.00),("exp",40,5):(902,84,.0700,.73),
 ("exp",80,3):(944,145,.1270,1.39),("exp",80,5):(920,101,.0857,.97)}
FPI = {}; PWI = {}; BIAS = {}
mism = 0
P("cell | power k | FP k | FP (2-s CP) | 1-s LB (beta / binom-root) | lead bias ± MCSE | spread | EMG bias | match report")
for c, cell in enumerate(CELLS):
    ee = emg_err(c, 0.10)
    l0 = LEADS[0] + off + imu[:, 0] - ee; l1 = LEADS[1] + off + imu[:, 1] - ee
    p0, _ = gate_pass(l0); p1, _ = gate_pass(l1)
    FPI[cell], PWI[cell] = p1, p0
    e = np.nanmean((l0 - (LEADS[0] + off)).reshape(n, -1), axis=1); BIAS[cell] = e.mean()
    kf, kp = int(p1.sum()), int(p0.sum()); lo, hi = cp2(kf, n)
    lbb = stats.beta.ppf(0.05, kf, n - kf + 1); lbr = cp_lb1(kf, n)
    rk = REP[cell]; ok = (kp == rk[0]) and (kf == rk[1]) and abs(lbb - rk[2]) < 5e-5 and abs(round(e.mean(), 2) - rk[3]) < 0.0051
    mism += not ok
    P(f"{cell[0]:6s} {cell[1]:2d} {cell[2]} | {kp} | {kf} | {kf/n:.3f} ({lo:.3f}-{hi:.3f}) | {lbb:.4f} / {lbr:.4f} | {e.mean():+.3f} ± {e.std(ddof=1)/np.sqrt(n):.3f} | {e.std(ddof=1):.2f} | {np.nanmean(np.nanmean(ee.reshape(n,-1),axis=1)):+.2f} | {'OK' if ok else 'DIFF'}")
over = [c for c in CELLS if cp_lb1(int(FPI[c].sum()), n) > 0.05]
worst = max(CELLS, key=lambda c: FPI[c].sum())
P(f"cells over limit: {len(over)}/20; worst {worst} {int(FPI[worst].sum())}/{n}; report mismatches: {mism}")
P(f"smallest count tripping LB>0.05 at n=1000: {next(k for k in range(n) if cp_lb1(k, n) > 0.05)}")
pv = {c: stats.binom.sf(int(FPI[c].sum()) - 1, n, 0.05) for c in CELLS}
order = sorted(CELLS, key=lambda c: pv[c]); holm = {}; run = 0
for i_, c in enumerate(order): run = max(run, min(1, (20 - i_) * pv[c])); holm[c] = run
P(f"Holm p<0.05: {sum(holm[c] < 0.05 for c in CELLS)}; smooth10 SNR5 p={pv[('smooth',10,5)]:.2g} Holm={holm[('smooth',10,5)]:.3f}; exp80 SNR3 p={pv[('exp',80,3)]:.2g}")

P("\n== 4. Oracle floor (own) ==")
miss = np.isnan(fit[:, 0, ..., 0])
for lab, extra in (("no EMG/IMU error", 0), ("IMU error only", imu[:, 1]), ):
    lead = LEADS[1] + off + extra; lead = np.where(miss, np.nan, lead)
    k = int(gate_pass(lead)[0].sum()); P(f"{lab}: false pass {k}/{n} = {k/n:.3f} (CP {cp2(k,n)[0]:.3f}-{cp2(k,n)[1]:.3f}); theory for no-error t-test = 0.050")
ORC = gate_pass(np.where(miss, np.nan, LEADS[1] + off))[0]
lead = LEADS[1] + off + np.where(np.abs(imu[:, 1]) > 100, np.nan, imu[:, 1]); lead = np.where(miss, np.nan, lead)
P(f"IMU error, >100 ms dropped: {int(gate_pass(lead)[0].sum())}/{n}")
for lab, lead in (("no EMG/IMU error, no miss mask", LEADS[1] + off + 0*imu[:, 1]), ("IMU error only, no miss mask", LEADS[1] + off + imu[:, 1]),
                  ("IMU >100 dropped, no miss mask", LEADS[1] + off + np.where(np.abs(imu[:, 1]) > 100, np.nan, imu[:, 1]))):
    P(f"{lab}: {int(gate_pass(lead)[0].sum())}/{n}")
P(f"IMU |err|>100 ms: {int((np.abs(imu) > 100).sum())} of {imu.size}, all early: {bool((imu[np.abs(imu) > 100] < 0).all())}; EMG missed trials per cell: {int(miss.sum())}; max per-study miss {miss.mean(axis=(1,2,3)).max():.4f}")

P("\n== 5. MC robustness ==")
FP = np.array([FPI[c] for c in CELLS]).T.astype(float)  # (n,20)
rg = np.random.default_rng(12345); B = 4000
lbtab = np.array([cp_lb1(k, n) for k in range(n + 1)])
cnt = np.empty(B, int); wst = np.empty(B)
for b_ in range(B):
    ix = rg.integers(0, n, n); ks = FP[ix].sum(0).astype(int); cnt[b_] = (lbtab[ks] > 0.05).sum(); wst[b_] = ks.max() / n
P(f"study bootstrap (B={B}): cells over limit median {np.median(cnt):.0f}, 95% range {np.percentile(cnt,2.5):.0f}-{np.percentile(cnt,97.5):.0f}, P(count>=1) = {(cnt>=1).mean():.4f}, P(count==12) = {(cnt==12).mean():.3f}")
P(f"  worst-cell FP: 95% range {np.percentile(wst,2.5):.3f}-{np.percentile(wst,97.5):.3f}")
exp_cnt = sum(stats.binom.sf(62, n, FP[:, i].mean()) for i in range(20))
P(f"expected count over limit in an independent 1000-study replicate (plug-in p): {exp_cnt:.2f}")
for c in CELLS:
    k = int(FPI[c].sum()); post = stats.beta.cdf(0.05, k + .5, n - k + .5)
    if 0.01 < post < 0.99 or c in over and post > 1e-3:
        P(f"  fragile: {c} k={k}: Jeffreys P(fp<=0.05) = {post:.3f}; P(replicate trips) = {stats.binom.sf(62, n, k/n):.2f}")
P("control variate (paired with the no-error oracle, E=0.05 exactly for an iid-normal t-test):")
ncv = 0
for i, c in enumerate(CELLS):
    d = FP[:, i] - ORC; est = d.mean() + 0.05; se_ = d.std(ddof=1) / np.sqrt(n); lb = est - stats.norm.ppf(.95) * se_
    ncv += lb > 0.05
    P(f"  {c[0]:6s} {c[1]:2d} {c[2]}: raw {FP[:, i].mean():.3f}  CV {est:.4f} ± {se_:.4f}  1-s LB {lb:.4f} {'OVER' if lb > 0.05 else ''}")
P(f"cells over limit with control variate: {ncv}/20")

P("\n== 6. Analytic check: noncentral t at constant bias ==")
for b_ in (0, .42, .65, .70, 1.0, 1.39):
    P(f"  bias {b_:+.2f}: fp = {stats.nct.sf(tcrit, 15, b_ / (sd_sub / 4)):.3f}")
bstar = optimize.brentq(lambda b_: stats.nct.sf(tcrit, 15, b_ / (sd_sub / 4)) - 0.063, 0, 5)
P(f"bias at which expected FP = 0.063 (the trip count/1000): {bstar:.3f} ms; at FP=0.0565 (median trip): {optimize.brentq(lambda b_: stats.nct.sf(tcrit,15,b_/(sd_sub/4))-0.0565,0,5):.3f} ms")

P("\n== 7. Onset-definition sweep (own) and other sensitivity on stored trials ==")
for p in PS:
    ks = []; bs = []; pw = []
    for c, cell in enumerate(CELLS):
        ee = emg_err(c, p)
        ks.append(int(gate_pass(LEADS[1] + off + imu[:, 1] - ee)[0].sum()))
        l0 = LEADS[0] + off + imu[:, 0] - ee; pw.append(gate_pass(l0)[0].mean())
        bs.append(np.nanmean((l0 - LEADS[0] - off).reshape(n, -1), axis=1).mean())
    P(f"P={p:.2f}: over {sum(cp_lb1(k, n) > 0.05 for k in ks)}/20, max FP {max(ks)/n:.3f}, bias {min(bs):+.2f}..{max(bs):+.2f}, power {min(pw):.3f}..{max(pw):.3f}, power>=0.8 {sum(x >= .8 for x in pw)}")
def sweep(lab, fn):
    ks = [int(gate_pass(fn(c))[0].sum()) for c in range(20)]
    P(f"{lab}: over {sum(cp_lb1(k, n) > 0.05 for k in ks)}/20, worst {max(ks)}/{n}, KILL={'yes' if any(cp_lb1(k,n)>0.05 for k in ks) else 'NO'}")
sweep("IMU error zeroed", lambda c: LEADS[1] + off - emg_err(c, .1))
sweep("IMU |err|>100 dropped", lambda c: LEADS[1] + off + np.where(np.abs(imu[:, 1]) > 100, np.nan, imu[:, 1]) - emg_err(c, .1))
for lab, (a1, a2, a3) in (("variance 12/4/10 (S4 recommended)", (12, 4, 10)), ("variance 20/6/20", (20, 6, 20)), ("variance 8/2.5/5", (8, 2.5, 5))):
    o2 = so[:, :, None, None] * a1 / 8 + se[:, :, :, None] * a2 / 6 + ep * a3 / 10
    sweep(lab + " (errors reused)", lambda c, o2=o2: LEADS[1] + o2 + imu[:, 1] - emg_err(c, .1))
ks = [int(FPI[c].sum()) for c in CELLS]
for conf in (0.99, 0.999):
    thr = next(k for k in range(n) if stats.beta.ppf(1 - conf, k, n - k + 1) > 0.05)
    P(f"rule at one-sided {conf}: trip count {thr}, cells over {sum(k >= thr for k in ks)}/20")
for dk in (0.25, 0.5, 1.0):
    P(f"EMG bias shrunk to {dk:.2f}x per cell (study-mean shift): over "
      f"{sum(cp_lb1(int(gate_pass(LEADS[1]+off+imu[:,1]-(emg_err(c,.1)-(1-dk)*np.nanmean(emg_err(c,.1)))) [0].sum()),n)>0.05 for c in range(20))}/20")

P("\n== 8. Independent mini-simulation: linear-ramp ML fit written from scratch ==")
FS = 2000.0; NW = 1000; TC = 0.35; tt = np.arange(NW) / FS
def env(shape, R, G):
    t0 = TC - q_cross(shape, .1) * R if shape != "lin" else TC - .1 * R
    if shape == "smooth": u = np.clip((tt - t0) / R, 0, 1); b_ = u*u*(3-2*u)
    elif shape == "exp": b_ = np.where(tt >= t0, 1 - np.exp(-np.maximum(tt - t0, 0) / (tau_per_R * R)), 0)
    else: b_ = np.clip((tt - t0) / R, 0, 1)
    return 1 + (G - 1) * b_
def nll(th, z2):
    t0, R, G = th[0], abs(th[1]), 1 + abs(th[2])
    a = 1 + (G - 1) * np.clip((tt - t0) / max(R, 1e-6), 0, 1)
    return np.sum(np.log(a) + z2 / (2 * a * a))
RG = np.array([0, 5, 10, 15, 20, 30, 40, 60, 80, 120]) / 1e3; GG = np.geomspace(1.5, 14, 10)
def fit1(z):
    z2 = z * z; best = (np.inf, None)
    t0g = np.arange(0.20, 0.45, 0.002)
    for R in RG:
        for G in GG:
            a = 1 + (G - 1) * np.clip((tt[None] - t0g[:, None]) / max(R, 1e-6), 0, 1)
            v = (np.log(a) + z2[None] / (2 * a * a)).sum(1); i = int(np.argmin(v))
            if v[i] < best[0]: best = (v[i], (t0g[i], R, G - 1))
    r = optimize.minimize(nll, np.array(best[1]), args=(z2,), method="Nelder-Mead",
                          options=dict(xatol=1e-5, fatol=1e-4, initial_simplex=None, maxiter=2000))
    t0, R = r.x[0], abs(r.x[1]); return (t0 + .1 * R - TC) * 1e3
def job(args):
    shape, R, G, seed, m = args; g = np.random.default_rng(seed); out = []
    a = env(shape, R / 1e3, G)
    for _ in range(m): out.append(fit1(g.normal(size=NW) * a))
    return shape, R, G, out
MC = [("exp", 10, 3), ("exp", 10, 5), ("exp", 80, 3), ("exp", 80, 5), ("smooth", 10, 3), ("smooth", 10, 5),
      ("smooth", 40, 3), ("smooth", 40, 5), ("exp", 40, 10), ("exp", 80, 10), ("exp", 80, 20), ("lin", 10, 3), ("lin", 10, 5), ("lin", 40, 3)]
M_PER = 600; CH = 100
jobs = [(sh, R, G, 7000 + 97 * ci + j, CH) for ci, (sh, R, G) in enumerate(MC) for j in range(M_PER // CH)]
t = time.time()
with Pool(6) as pool: res = pool.map(job, jobs)
agg = {}
for sh, R, G, o in res: agg.setdefault((sh, R, G), []).extend(o)
P(f"[{time.time()-t:.0f} s] {M_PER} fits per cell; white noise, fixed gain, window 0.5 s, true 10% crossing at 0.35 s")
P("cell | own crossing error mean ± SE (ms) | SD | lead bias | implied FP (nct, 8/6/10) | author EMG bias (band-passed sim)")
AUTH = {("exp",10,3):-1.39,("exp",10,5):-0.99,("exp",80,3):-1.46,("exp",80,5):-1.03,("smooth",10,3):-0.71,
        ("smooth",10,5):-0.48,("smooth",40,3):0.48,("smooth",40,5):-0.04}
for k in MC:
    e = np.array(agg[k]); e = e[np.isfinite(e)]
    tr = np.mean(e); trim = stats.trim_mean(e, 0.01)
    sdm = np.sqrt(8**2 + 6**2/3 + (10**2 + e.std()**2 + 2**2)/30)
    fp = stats.nct.sf(tcrit, 15, -tr / (sdm / 4))
    P(f"{k[0]:6s} {k[1]:2d} SNR {k[2]:2d} | {tr:+.2f} ± {e.std(ddof=1)/np.sqrt(e.size):.2f} (1% trim {trim:+.2f}) | {e.std():.2f} | {-tr:+.2f} | {fp:.3f} | {AUTH.get(k, 'n/a')}")
