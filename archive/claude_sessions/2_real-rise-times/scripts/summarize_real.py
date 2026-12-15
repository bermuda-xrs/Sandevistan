"""Summarise REAL HS02 rise results: out/rise_real_reps.csv + out/rise_real_fits.csv -> stdout (markdown)."""
import csv, sys, numpy as np
from collections import defaultdict
from scipy import stats
D = sys.argv[1]
reps = [r for r in csv.DictReader(open(f"{D}/rise_real_reps.csv"))]
fits = [r for r in csv.DictReader(open(f"{D}/rise_real_fits.csv"))]
FRAC = 0.6083999  # placeholder replaced below
import os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); import rise_lib as R
def desc(v):
    v = np.asarray([x for x in v if np.isfinite(x)], float)
    if v.size == 0: return "n=0"
    q1, md, q3 = np.percentile(v, [25, 50, 75])
    return (f"n={v.size} | {md:.1f} | {q1:.1f}–{q3:.1f} | {q3-q1:.1f} | {v.min():.1f}–{v.max():.1f} | "
            f"{v.mean():.1f} ± {v.std(ddof=1):.1f}")
def band(v):
    v = np.asarray([x for x in v if np.isfinite(x)], float)
    return f"{(v<=20).sum()}/{v.size} ≤20, {((v>20)&(v<30)).sum()} in (20,30), {(v>=30).sum()}/{v.size} ≥30"
print("## A. 10–90% envelope rise, by low-pass cutoff (REAL, HS02 biceps)\n")
print("Onsets: coarse 10 Hz-envelope threshold (baseline mean + 6 SD, 30 ms hold) relative to Events.Start:",
      desc([float(r["onset_rel_start_ms"]) for r in reps if r["fc"] == "40" and r["top_s"] == "0.2"]), "ms\n")
for sub, keep in (("all 30 reps", lambda r: True), ("rep 1 only (documented pre-task rest)", lambda r: r["rep"] == "1")):
    print(f"### {sub}\n")
    print("| cutoff Hz | plateau window s | 10–90% span ms: n | median | IQR | IQR width | min–max | mean ± SD | smoothstep-equivalent full rise (span/0.6084) median [IQR] | band count on smoothstep-equivalent | top/base median |")
    print("|---|---|---|---|---|---|---|---|---|---|---|")
    for fc in ("10", "20", "40", "80", "120"):
        for top in ("0.1", "0.2", "0.3"):
            rr = [r for r in reps if r["fc"] == fc and r["top_s"] == top and keep(r)]
            v = [float(r["rise1090_ms"]) for r in rr]; s = [x / R.FRAC_SMOOTH for x in v]
            sv = np.array([x for x in s if np.isfinite(x)])
            tb = np.median([float(r["top_over_base"]) for r in rr])
            print(f"| {fc} | {top} | {desc(v)} | {np.median(sv):.1f} [{np.percentile(sv,25):.1f}–{np.percentile(sv,75):.1f}] | {band(s)} | {tb:.1f} |")
    print()
print("## B. Shape fits (REAL). Fit window: coarse onset −250 ms to +200 ms; onset grid −250..+50 ms, 1 ms; 10–90% span grid 1–200 ms\n")
by = defaultdict(dict)
for r in fits: by[(r["method"], r["task"], r["rep"])][r["shape"]] = r
methods = list(dict.fromkeys(r["method"] for r in fits))
print("| method | shape | median R² (env) or median Δloglik vs no-burst (ML) | wins (of n) | median paired gap to best other shape | fitted 10–90% span ms: median [IQR] (min–max) | at span-grid edge |")
print("|---|---|---|---|---|---|---|")
for m in methods:
    keys = [k for k in by if k[0] == m]
    score = (lambda d: float(d["r2"])) if m != "ml_bp" else (lambda d: float(d["loglik"]))
    for sh in R.SHAPES:
        sc = np.array([score(by[k][sh]) for k in keys])
        wins = sum(score(by[k][sh]) >= max(score(by[k][o]) for o in R.SHAPES) for k in keys)
        gap = np.array([score(by[k][sh]) - max(score(by[k][o]) for o in R.SHAPES if o != sh) for k in keys])
        sp = np.array([float(by[k][sh]["span1090_ms"]) for k in keys])
        edge = int(np.sum(sp >= (197 if m == "ml_bp" else 200)))
        print(f"| {m} | {sh} | {np.median(sc):.4g} | {wins}/{len(keys)} | {np.median(gap):+.4g} | "
              f"{np.median(sp):.0f} [{np.percentile(sp,25):.0f}–{np.percentile(sp,75):.0f}] ({sp.min():.0f}–{sp.max():.0f}) | {edge} |")
print("\n### Paired shape comparisons (sign test over reps; reps are NOT independent subjects)\n")
print("| method | comparison | A better in | two-sided sign-test p | median difference |")
print("|---|---|---|---|---|")
for m in methods:
    keys = [k for k in by if k[0] == m]
    score = (lambda d: float(d["r2"])) if m != "ml_bp" else (lambda d: float(d["loglik"]))
    for a, b in (("smoothstep", "exponential"), ("smoothstep", "linear"), ("linear", "exponential")):
        d = np.array([score(by[k][a]) - score(by[k][b]) for k in keys])
        k = int((d > 0).sum()); n = int((d != 0).sum())
        p = stats.binomtest(k, n, 0.5).pvalue if n else float("nan")
        print(f"| {m} | {a} vs {b} | {k}/{n} | {p:.3g} | {np.median(d):+.4g} |")
print("\n### Fitted 10–90% span by method (best-fitting shape per rep), ms\n")
print("| method | span of the best shape: n | median | IQR | IQR width | min–max | mean ± SD | smoothstep-fit full rise R median [IQR] | band count on smoothstep-fit R |")
print("|---|---|---|---|---|---|---|---|---|")
for m in methods:
    keys = [k for k in by if k[0] == m]
    score = (lambda d: float(d["r2"])) if m != "ml_bp" else (lambda d: float(d["loglik"]))
    best = [float(by[k][max(R.SHAPES, key=lambda s: score(by[k][s]))]["span1090_ms"]) for k in keys]
    Rs = np.array([float(by[k]["smoothstep"]["span1090_ms"]) / R.FRAC_SMOOTH for k in keys])
    print(f"| {m} | {desc(best)} | {np.median(Rs):.1f} [{np.percentile(Rs,25):.1f}–{np.percentile(Rs,75):.1f}] | {band(Rs)} |")
