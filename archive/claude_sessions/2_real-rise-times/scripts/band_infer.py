"""Band inference for REAL HS02 (30 reps) against SYNTHETIC smoothstep calibration (out/calib2/R*.csv).
(1) single-R compatibility: where the REAL median/IQR-width fall in the distribution of 30-rep SYNTHETIC medians.
(2) two-sample KS per R.  (3) EM mixture over the R grid; bootstrap over REAL reps AND over tasks."""
import csv, glob, sys
from collections import defaultdict
import numpy as np
from scipy import stats
D = sys.argv[1]; rng = np.random.default_rng(7)
syn = defaultdict(lambda: defaultdict(list)); miss = defaultdict(int); nt = defaultdict(set)
for f in glob.glob(f"{D}/calib2/R*.csv"):
    for r in csv.DictReader(open(f)):
        R = float(r["R_ms"]); nt[R].add(r["k"])
        if r["est"] == "none": miss[R] += 1
        elif r["val"] not in ("", "nan"): syn[r["est"]][R].append(float(r["val"]))
grid = sorted(nt); print("SYNTHETIC trials per R:", {int(R): len(nt[R]) for R in grid}, "coarse-onset misses:", dict(miss) or "none")
real = {}; task = {}
for fc in (10, 20, 40, 80, 120):
    rr = [r for r in csv.DictReader(open(f"{D}/rise_real_reps.csv")) if r["fc"] == str(fc) and r["top_s"] == "0.2"]
    real[f"rise1090_fc{fc}"] = np.array([float(r["rise1090_ms"]) for r in rr]); task[f"rise1090_fc{fc}"] = np.array([r["task"] for r in rr])
rr = [r for r in csv.DictReader(open(f"{D}/rise_real_fits.csv")) if r["method"] == "ml_bp" and r["shape"] == "smoothstep"]
real["ml_bp_span"] = np.array([float(r["span1090_ms"]) for r in rr]); task["ml_bp_span"] = np.array([r["task"] for r in rr])
print("\n## Single-R compatibility. Cell = SYNTHETIC median of estimate (95% range of a 30-rep median) | KS p vs REAL; * = REAL median inside range")
print("| estimator | REAL median [IQR] | " + " | ".join(f"R={R:g}" for R in grid) + " |\n|---|---|" + "---|" * len(grid))
for e, v in real.items():
    c = []
    for R in grid:
        s = np.array(syn[e][R]); m = np.median(rng.choice(s, (4000, v.size)), axis=1); lo, hi = np.percentile(m, [2.5, 97.5])
        c.append(f"{np.median(s):.1f} ({lo:.1f}-{hi:.1f}){'*' if lo <= np.median(v) <= hi else ''} / KS {stats.ks_2samp(v, s).pvalue:.2g}")
    print(f"| {e} | {np.median(v):.1f} [{np.percentile(v,25):.1f}-{np.percentile(v,75):.1f}] | " + " | ".join(c) + " |")
def em(v, e, edges, it=400):
    L = np.array([np.histogram(syn[e][R], edges)[0] + 0.5 for R in grid], float); L /= L.sum(1, keepdims=True)
    b = np.clip(np.digitize(v, edges) - 1, 0, len(edges) - 2); P = L[:, b]; w = np.full(len(grid), 1 / len(grid))
    for _ in range(it):
        g = w[:, None] * P; w = (g / g.sum(0)).mean(1)
    return w
G = np.array(grid); le, ge = G <= 20, G >= 30
print("\n## EM mixture over the R grid (share of reps, one subject). 95% CI: bootstrap over reps | over tasks (6 clusters)")
print("| estimator | share R<=20 | CI reps | CI tasks | share R>=30 |\n|---|---|---|---|---|")
for e, v in real.items():
    edges = np.unique(np.r_[0, np.percentile(np.concatenate([syn[e][R] for R in grid]), np.arange(10, 100, 10)), 1e9])
    f = lambda x: em(x, e, edges)[le].sum()
    b1 = [f(rng.choice(v, v.size)) for _ in range(300)]
    T = np.unique(task[e]); b2 = [f(np.concatenate([v[task[e] == t] for t in rng.choice(T, T.size)])) for _ in range(300)]
    p = f(v); print(f"| {e} | {p:.2f} | {np.percentile(b1,2.5):.2f}-{np.percentile(b1,97.5):.2f} | {np.percentile(b2,2.5):.2f}-{np.percentile(b2,97.5):.2f} | {1-p:.2f} |")
print("\n## Resolving power (SYNTHETIC): chance a single rep at true R=20 reads below a rep at true R=30 (0.5 = cannot tell); same for 10 vs 40")
for e in real:
    auc = lambda a, b: (np.array(syn[e][a])[:, None] < np.array(syn[e][b])[None]).mean() + .5 * (np.array(syn[e][a])[:, None] == np.array(syn[e][b])[None]).mean()
    print(f"- {e}: 20 vs 30 {auc(20.,30.):.2f}; 10 vs 40 {auc(10.,40.):.2f}; 10 vs 80 {auc(10.,80.):.2f}")
