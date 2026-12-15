"""Derived numbers for REPORT.md from results/cemhsey/per_task.csv and per_day.csv.
usage: /workspace/venvs/py312/bin/python -I cemhsey_report_numbers.py [RESDIR] > ../results/cemhsey/report_numbers.txt"""
import csv, sys
import numpy as np
R = (sys.argv[1] if len(sys.argv) > 1 else "/workspace/claude_sessions/19_s18-report-fixes/results/cemhsey").rstrip("/") + "/"
T = list(csv.DictReader(open(R + "per_task.csv"))); D = list(csv.DictReader(open(R + "per_day.csv")))
v = [r for r in T if r["kind"] == "vs_day1"]
rel = [abs(float(r["force_cur"]) / float(r["force_ref"]) - 1) for r in v]
print("vs_day1 task rows", len(v), "max |plateau force ratio - 1| %.4f median %.4f" % (max(rel), np.median(rel)))
for s in sorted({r["subject"] for r in D}, key=int):
    rows = [r for r in D if r["kind"] == "vs_day1" and r["subject"] == s]
    print("S" + s, "vs_day1 n_days", len(rows), "median rms_dlog %.3f mmd2 %.3f map_r %.3f auc %.3f" %
          tuple(np.median([float(r[k]) for r in rows]) for k in ["rms_dlog", "mmd2", "map_r", "auc"]))
print("channels used per comparison: min", min(int(r["n_ch"]) for r in D), "max", max(int(r["n_ch"]) for r in D))
# per-subject medians for vs_prev_day, pooled vs_day1 split S1-S3 vs S4-S6, and noise floor ratio
for kind in ["vs_day1", "vs_prev_day"]:
    rows = [r for r in D if r["kind"] == kind]
    for grp, ss in [("S1-S3", "123"), ("S4-S6", "456"), ("all", "123456")]:
        g = [r for r in rows if r["subject"] in ss]
        print(kind, grp, "n", len(g), "median rms_dlog %.3f mmd2 %.3f map_r %.3f" %
              tuple(np.median([float(r[k]) for r in g]) for k in ["rms_dlog", "mmd2", "map_r"]))
fl = [r for r in D if r["kind"] == "within_trial_halves"]
print("noise floor n", len(fl), "median rms_dlog %.3f mmd2 %.3f" %
      tuple(np.median([float(r[k]) for r in fl]) for k in ["rms_dlog", "mmd2"]))
# trend: Spearman of rms_dlog and mmd2 (vs_day1) against day, per subject
from scipy.stats import spearmanr
for s in sorted({r["subject"] for r in D}, key=int):
    g = [r for r in D if r["kind"] == "vs_day1" and r["subject"] == s]
    d = [int(r["day"]) for r in g]
    print("S" + s, "Spearman(day, rms_dlog) %.2f p=%.3f; (day, mmd2) %.2f p=%.3f" %
          (*spearmanr(d, [float(r["rms_dlog"]) for r in g]), *spearmanr(d, [float(r["mmd2"]) for r in g])))
t12 = [r for r in D if r["kind"] == "trial1_vs_trial2"]
print("trial1_vs_trial2 n", len(t12), "median rms_dlog %.3f mmd2 %.3f" % tuple(np.median([float(r[k]) for r in t12]) for k in ["rms_dlog", "mmd2"]))
