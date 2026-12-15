"""Side-by-side of the primary run (force rate = len/duration, session-18 rule) and the 201 Hz run (cemhsey_force201), plus the plateau windows
of the files whose force trace is outside 6016-6048 samples. usage: python -I force_rate_compare.py > results/force_rate_compare.txt"""
import json, numpy as np
A, B = "results/cemhsey/", "results/cemhsey_force201/"
sa, sb = [json.load(open(d + "summary.json")) for d in (A, B)]; xa, xb = [json.load(open(d + "s19_analysis.json")) for d in (A, B)]
print("metric | primary (len/dur) | 201 Hz")
for k, lab in (("within_trial_halves", "floor A"), ("trial1_vs_trial2", "ref B"), ("vs_day1", "vs Day 1"), ("vs_prev_day", "day-to-day")):
    for m in ("rms_dlog", "mmd2"):
        a, b = sa[k][m], sb[k][m]; print(f"{lab} {m} median [min-max] | {a['median']:.3f} [{a['min']:.3f}-{a['max']:.3f}] | {b['median']:.3f} [{b['min']:.3f}-{b['max']:.3f}]")
print("subject-level median of medians |", round(xa["subject_median_of_medians"], 3), "|", round(xb["subject_median_of_medians"], 3))
print("per-subject median rms_dlog |", {s: round(v, 3) for s, v in xa["subject_medians"].items()}, "|", {s: round(v, 3) for s, v in xb["subject_medians"].items()})
print("n subject-days <= own floor A |", xa["floors"]["n_le_ownA"], "|", xb["floors"]["n_le_ownA"]); print("n subject-days <= own ref B |", xa["floors"]["n_le_ownB"], "|", xb["floors"]["n_le_ownB"])
for agg in ("mean", "median"):
    print(f"S6 rms_dlog Holm12 task-{agg} |", round(xa["trend"][agg]["S6_rms_dlog"]["holm12"], 4), "|", round(xb["trend"][agg]["S6_rms_dlog"]["holm12"], 4),
          f"; S6 mmd2 Holm12 | {xa['trend'][agg]['S6_mmd2']['holm12']:.4f} | {xb['trend'][agg]['S6_mmd2']['holm12']:.4f}")
print("S6 subject-day Day-11 amplitude (exp gain_log) |", round(xa["s6"]["amp_day11"], 3), "|", round(xb["s6"]["amp_day11"], 3))
print("plateau windows (s) t0-t1, primary vs 201 Hz, files with n_force outside 6016-6048:")
import glob, os
for p in sorted(glob.glob(A + "features/*Trial1.npz")):
    z = np.load(p)
    if "qc_fail" in z.files or 6016 <= int(z["n_force"]) <= 6048: continue
    w = np.load(B + "features/" + os.path.basename(p))
    print(f"  {os.path.basename(p)[:-4]} n_force {int(z['n_force'])}: {float(z['t0']):.2f}-{float(z['t1']):.2f} | {float(w['t0']):.2f}-{float(w['t1']):.2f}")
