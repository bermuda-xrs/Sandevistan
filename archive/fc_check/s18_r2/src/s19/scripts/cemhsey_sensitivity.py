"""Sensitivity of the MMD^2 numbers to the kernel bandwidth and the z-scoring (FC #15, #27, #36), plus a SYNTHETIC power
simulation for the day-trend test (FC #38). Reads the feature cache of a cemhsey_drift.py run (rms per window per channel).
Primary settings (z='ref', bw=1) must reproduce summary.json; that is asserted.
z modes: 'ref'    = per channel, mean/SD of the reference side (what cemhsey_drift.py does)
         'window' = per window, z over channels, both sides (the literal 'per-window z-score' reading of the session-18 text)
         'pooled' = per channel, mean/SD of reference+current pooled
         'none'   = ln-RMS as is
kernel: k(x,y)=exp(-||x-y||^2 / (bw^2 * median pairwise squared distance of the pooled sample)); bw=1 is the session-18 kernel.
usage: python -I cemhsey_sensitivity.py RESDIR   -> RESDIR/sensitivity.txt, sensitivity.json"""
import glob, json, os, re, sys
import numpy as np
from scipy import stats
R = sys.argv[1].rstrip("/"); PAT = re.compile(r"S(\d+)_Day(\d+)_Session(\d+)_Task(\d+)_Trial(\d+)")
F, F2 = {}, {}
for p in sorted(glob.glob(R + "/features/*.npz")):
    s, d, ses, t, tr = map(int, PAT.search(p).groups()); z = np.load(p)
    if "qc_fail" in z.files: continue
    (F if tr == 1 else F2)[(s, d, ses, t)] = {k: z[k] for k in ("rms", "bad")}
def mmd2(X, Y, bw):
    Z = np.vstack([X, Y]); sq = (Z ** 2).sum(1); D = np.maximum(sq[:, None] + sq[None, :] - 2 * Z @ Z.T, 0)
    med = np.median(D[np.triu_indices_from(D, 1)]); K = np.exp(-D / (bw ** 2 * med)); n, m = len(X), len(Y)
    Kxx, Kyy, Kxy = K[:n, :n], K[n:, n:], K[:n, n:]
    return (Kxx.sum() - np.trace(Kxx)) / (n * (n - 1)) + (Kyy.sum() - np.trace(Kyy)) / (m * (m - 1)) - 2 * Kxy.mean()
def zs(lr, lc, mode):
    if mode == "ref": mu, sd = lr.mean(0), lr.std(0, ddof=1) + 1e-9; return (lr - mu) / sd, (lc - mu) / sd
    if mode == "window":
        f = lambda A: (A - A.mean(1, keepdims=True)) / A.std(1, keepdims=True); return f(lr), f(lc)
    if mode == "pooled":
        P = np.vstack([lr, lc]); mu, sd = P.mean(0), P.std(0, ddof=1) + 1e-9; return (lr - mu) / sd, (lc - mu) / sd
    return lr, lc
def comp(ref, cur, mode, bw):
    tasks = sorted(set(ref) & set(cur)); good = np.ones(320, bool)
    for d in list(ref.values()) + list(cur.values()): good &= ~d["bad"]
    v = []
    for t in tasks:
        lr, lc = np.log(ref[t]["rms"][:, good]), np.log(cur[t]["rms"][:, good]); X, Y = zs(lr, lc, mode); v.append(mmd2(X, Y, bw))
    return float(np.mean(v))
def half(v, i):
    n = len(v["rms"]) // 2; return dict(v, rms=v["rms"][:n] if i == 0 else v["rms"][n:2 * n])
out, L = {}, []
def P(*a):
    s = " ".join(str(x) for x in a); L.append(s); print(s)
summ = json.load(open(R + "/summary.json")); days = np.arange(2, 12)
P("== MMD^2 sensitivity (median over 60 subject-days vs Day 1; floor A n=6; reference B n=6; S6 Spearman(day, mmd2) n=10)")
P("  z-mode  bw | vs_day1 | floorA | refB | vsD1/floorA | vsD1/refB | S6 rho (p) | S1..S6 rho")
for mode in ("ref", "window", "pooled", "none"):
    for bw in (0.5, 1.0, 2.0):
        vs = {}; fa, fb = [], []
        for s in range(1, 7):
            base = {k[3]: v for k, v in F.items() if k[:3] == (s, 1, 1)}
            fa.append(comp({t: half(v, 0) for t, v in base.items()}, {t: half(v, 1) for t, v in base.items()}, mode, bw))
            r2 = {k[3]: v for k, v in F2.items() if k[:3] == (s, 1, 1)}; fb.append(comp(base, r2, mode, bw))
            for d in range(2, 12):
                cur = {k[3]: v for k, v in F.items() if k[:3] == (s, d, 1)}; vs[(s, d)] = comp(base, cur, mode, bw)
        allv = np.array(list(vs.values())); rhos = []
        for s in range(1, 7):
            rr, pp = stats.spearmanr(days, [vs[(s, d)] for d in days]); rhos.append((rr, pp))
        if mode == "ref" and bw == 1.0:
            for a, b, nm in ((np.median(allv), summ["vs_day1"]["mmd2"]["median"], "vs_day1"), (np.median(fa), summ["within_trial_halves"]["mmd2"]["median"], "floorA"), (np.median(fb), summ["trial1_vs_trial2"]["mmd2"]["median"], "refB")):
                assert abs(a - b) < 1e-6, (nm, a, b)
        P(f"  {mode:7s} {bw:3.1f} | {np.median(allv):6.3f} | {np.median(fa):6.3f} | {np.median(fb):6.3f} | {np.median(allv)/np.median(fa):6.2f} | {np.median(allv)/np.median(fb):5.2f} | {rhos[5][0]:+.2f} (p={rhos[5][1]:.3f}) | " + " ".join(f"{r:+.2f}" for r, _ in rhos))
        out[f"{mode}|{bw}"] = dict(vs=float(np.median(allv)), floorA=float(np.median(fa)), refB=float(np.median(fb)), s6_rho=float(rhos[5][0]), s6_p=float(rhos[5][1]), rhos=[float(r) for r, _ in rhos])
# ---- power (SYNTHETIC) ----
import csv
D = [r for r in csv.DictReader(open(R + "/per_day.csv")) if r["kind"] == "vs_day1"]
resid = []
for s in (1, 3, 4):  # subjects with no clear trend, as in session 18's reading
    y = np.array([float(r["rms_dlog"]) for r in sorted([r for r in D if int(r["subject"]) == s], key=lambda r: int(r["day"]))])
    fit = np.polyval(np.polyfit(days, y, 1), days); resid.append(y - fit)
sd = float(np.sqrt(np.sum(np.concatenate(resid) ** 2) / (30 - 2 * 3)))  # 3 fits x 2 params
P(f"== SYNTHETIC power simulation: linear rise + Gaussian day noise, SD {sd:.4f} (pooled detrended residual SD of S1,S3,S4 rms_dlog, df=24); Spearman, n=10 days, 4000 sims per cell")
rng = np.random.default_rng(np.random.SeedSequence([19, 1, 7]))  # no trailing zeros in the seed list
pw = {}
for rise in (0.05, 0.10, 0.20, 0.40):
    ps = np.array([stats.spearmanr(days, rise * (days - 2) / 9 + rng.normal(0, sd, 10))[1] for _ in range(4000)])
    pw[rise] = dict(power_p05=float((ps < 0.05).mean()), power_p05_over_12=float((ps < 0.05 / 12).mean()))
    P(f"  total 10-day rise {rise:.2f} ln units (~{100*(np.exp(rise)-1):.0f}% amplitude): SYNTHETIC power at p<0.05 {pw[rise]['power_p05']:.2f}; at p<0.05/12 {pw[rise]['power_p05_over_12']:.2f}")
out["power_SYNTHETIC"] = dict(resid_sd=sd, power=pw)
json.dump(out, open(R + "/sensitivity.json", "w"), indent=1); open(R + "/sensitivity.txt", "w").write("\n".join(L) + "\n")
