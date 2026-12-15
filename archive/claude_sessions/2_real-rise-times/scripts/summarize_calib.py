"""Summarise SYNTHETIC calibration CSVs (out/calib/*.csv). ALL NUMBERS HERE ARE SYNTHETIC."""
import csv, glob, sys, os, numpy as np
from collections import defaultdict
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); import rise_lib as R
rows = [r for f in sorted(glob.glob(f"{sys.argv[1]}/*.csv")) for r in csv.DictReader(open(f))]
fl = lambda x: float(x) if x not in ("", None) else np.nan
print("# SYNTHETIC calibration of the REAL-data estimators (fs 1000 Hz, envelope ratio 4.7, 40 trials/cell)\n")
miss = defaultdict(int); n = defaultdict(set)
for r in rows:
    n[(r["shape"], r["true_span_ms"], r["carrier"])].add(r["k"])
    if r["method"] == "none": miss[(r["shape"], r["true_span_ms"], r["carrier"])] += 1
print("Coarse-onset misses per cell:", {"/".join(k): v for k, v in miss.items()} or "none", "\n")
ss = sorted({float(r["true_span_ms"]) for r in rows if r["shape"] == "smoothstep"})
print("## 1. 10–90% envelope-rise estimator vs true smoothstep rise (median [IQR] of the estimated 10–90% span, ms)\n")
for car in ("real", "white"):
    print(f"### carrier: {car}\n")
    print("| estimator | " + " | ".join(f"true R {s / R.FRAC_SMOOTH:.0f} ms (span {s:.1f})" for s in ss) + " | median top/base (R 40) |")
    print("|---|" + "---|" * (len(ss) + 1))
    for fc in (10, 20, 40, 80, 120):
        for top in ("0.1", "0.2", "0.3"):
            m = f"rise1090_fc{fc}_top{top}"; cells = []
            for s in ss:
                v = np.array([fl(r["span_est_ms"]) for r in rows if r["method"] == m and r["carrier"] == car
                              and r["shape"] == "smoothstep" and float(r["true_span_ms"]) == s])
                ok = v[np.isfinite(v)]
                cells.append(f"{np.median(ok):.1f} [{np.percentile(ok,25):.1f}–{np.percentile(ok,75):.1f}]" + (f" ({v.size-ok.size} NaN)" if v.size > ok.size else ""))
            tb = np.median([fl(r["top_over_base"]) for r in rows if r["method"] == m and r["carrier"] == car and abs(float(r["true_span_ms"]) - 24.336) < 1e-6 and r["shape"] == "smoothstep"])
            print(f"| fc {fc} Hz, plateau {top} s | " + " | ".join(cells) + f" | {tb:.2f} |")
    print()
print("## 2. Fit estimators: fitted 10–90% span of the TRUE shape's model vs truth (median [IQR], ms), smoothstep bursts\n")
fits = [r for r in rows if r["method"].startswith(("env", "ml"))]
meths = list(dict.fromkeys(r["method"] for r in fits))
for car in ("real", "white"):
    print(f"### carrier: {car}\n")
    print("| method | " + " | ".join(f"true span {s:.1f}" for s in ss) + " |"); print("|---|" + "---|" * len(ss))
    for m in meths:
        cells = []
        for s in ss:
            v = np.array([fl(r["span_est_ms"]) for r in fits if r["method"] == m and r["carrier"] == car and r["shape"] == "smoothstep"
                          and r["fit_shape"] == "smoothstep" and float(r["true_span_ms"]) == s])
            cells.append(f"{np.median(v):.1f} [{np.percentile(v,25):.1f}–{np.percentile(v,75):.1f}]")
        print(f"| {m} | " + " | ".join(cells) + " |")
    print()
print("## 3. Shape discrimination at 10–90% span 24.3 ms: how often each fitted shape scores best, by TRUE shape\n")
print("| carrier | method | true shape | wins smoothstep / exponential / linear (of 40) | median score(true) − best other |")
print("|---|---|---|---|---|")
for car in ("real", "white"):
    for m in meths:
        for true in R.SHAPES:
            by = defaultdict(dict)
            for r in fits:
                if r["method"] == m and r["carrier"] == car and r["shape"] == true and abs(float(r["true_span_ms"]) - 24.336) < 1e-6:
                    by[r["k"]][r["fit_shape"]] = fl(r["score"])
            if not by: continue
            w = [max(R.SHAPES, key=lambda s: d[s]) for d in by.values()]
            gap = [d[true] - max(d[o] for o in R.SHAPES if o != true) for d in by.values()]
            print(f"| {car} | {m} | {true} | {w.count('smoothstep')} / {w.count('exponential')} / {w.count('linear')} (n={len(w)}) | {np.median(gap):+.4g} |")
