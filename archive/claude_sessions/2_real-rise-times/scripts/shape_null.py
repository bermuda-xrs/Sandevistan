"""Pairwise shape wins: REAL (30 reps) next to the SYNTHETIC rate at which A beats B when the truth is known
(out/calib/*_24.336_{real,white}.csv, 40 trials). Exact two-sample Fisher p: REAL wins vs SYNTHETIC wins."""
import csv, glob, sys, os
from collections import defaultdict
import numpy as np
from scipy import stats
D = sys.argv[1]; fl = float
real = defaultdict(dict)
for r in csv.DictReader(open(f"{D}/rise_real_fits.csv")):
    real[(r["method"], r["task"], r["rep"])][r["shape"]] = fl(r["loglik"] if r["method"] == "ml_bp" else r["r2"])
syn = defaultdict(dict)
for f in glob.glob(f"{D}/calib/*_24.336_*.csv"):
    for r in csv.DictReader(open(f)):
        if r["fit_shape"]: syn[(r["method"], r["carrier"], r["shape"], r["k"])][r["fit_shape"]] = fl(r["score"])
print("Cells: A beats B, count/n. Synthetic = 10-90% span 24.3 ms, carrier 'real' spectrum.  p = Fisher exact, REAL vs that SYNTHETIC truth.")
print("| method | comparison | REAL | SYN truth smoothstep | SYN truth exponential | SYN truth linear |\n|---|---|---|---|---|---|")
for m in ("env20_naive", "env20_aware", "env40_naive", "env40_aware", "env80_naive", "env80_aware", "ml_bp"):
    for a, b in (("smoothstep", "exponential"), ("smoothstep", "linear"), ("linear", "exponential")):
        d = [v[a] > v[b] for k, v in real.items() if k[0] == m]; w, n = sum(d), len(d); cells = []
        for tr in ("smoothstep", "exponential", "linear"):
            e = [v[a] > v[b] for k, v in syn.items() if k[:3] == (m, "real", tr)]
            p = stats.fisher_exact([[w, n - w], [sum(e), len(e) - sum(e)]])[1]
            cells.append(f"{sum(e)}/{len(e)} (p={p:.2g})")
        print(f"| {m} | {a} > {b} | {w}/{n} | " + " | ".join(cells) + " |")
r2 = [max(v.values()) for k, v in real.items() if k[0] == "env40_naive"]
sp = [max(v.values()) - min(v.values()) for k, v in real.items() if k[0] == "env40_naive"]
print(f"\nREAL env40_naive: best-shape R2 median {np.median(r2):.3f} (IQR {np.percentile(r2,25):.3f}-{np.percentile(r2,75):.3f}); best-minus-worst shape R2 median {np.median(sp):.4f}, max {max(sp):.4f}")
