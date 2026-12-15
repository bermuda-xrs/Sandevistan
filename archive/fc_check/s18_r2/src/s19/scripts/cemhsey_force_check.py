"""Force-match check for vs_day1 task rows: list rows with |plateau force ratio - 1| > 0.10, and recompute the
per-subject median rms_dlog / mmd2 using only force-matched task rows (|ratio-1| <= 0.10).
usage: /workspace/venvs/py312/bin/python -I cemhsey_force_check.py [RESDIR] > ../results/cemhsey/force_check.txt"""
import csv, sys
import numpy as np
R = (sys.argv[1] if len(sys.argv) > 1 else "/workspace/claude_sessions/19_s18-report-fixes/results/cemhsey").rstrip("/") + "/"
T = [r for r in csv.DictReader(open(R + "per_task.csv")) if r["kind"] == "vs_day1"]
for r in T:
    r["ratio"] = float(r["force_cur"]) / float(r["force_ref"])
bad = [r for r in T if abs(r["ratio"] - 1) > 0.10]
print(f"vs_day1 task rows {len(T)}, force-mismatched (>10%) {len(bad)}")
for r in bad:
    print(f"  S{r['subject']} day {r['day']} task {r['task']}: force ref {float(r['force_ref']):.3f} cur {float(r['force_cur']):.3f}"
          f" ratio {r['ratio']:.3f} gain_log {float(r['gain_log']):.3f}")
print("per-subject medians over task rows (all rows | force-matched rows only):")
for s in sorted({r["subject"] for r in T}, key=int):
    a = [r for r in T if r["subject"] == s]; m = [r for r in a if abs(r["ratio"] - 1) <= 0.10]
    f = lambda g, k: np.median([float(r[k]) for r in g]) if g else float("nan")
    print(f"  S{s}: rms_dlog {f(a,'rms_dlog'):.3f} | {f(m,'rms_dlog'):.3f} (n {len(a)}|{len(m)});"
          f" mmd2 {f(a,'mmd2'):.3f} | {f(m,'mmd2'):.3f}; gain_log {f(a,'gain_log'):.3f} | {f(m,'gain_log'):.3f}")
