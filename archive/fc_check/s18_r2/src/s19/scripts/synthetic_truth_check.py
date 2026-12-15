"""SYNTHETIC only. Realised true lead of the generated trials (nominal 80 ms) and md5 of the lead_ms column (loader check).
usage: python -I synthetic_truth_check.py > results/ultra-mocap/synthetic_truth_check.txt"""
import csv, hashlib, numpy as np
for d in ("synthetic_minjerk", "synthetic_cd", "synthetic_npz_loader"):
    rows = list(csv.DictReader(open(f"results/ultra-mocap/{d}/trials.csv")))
    tl = np.array([float(r["true_lead_ms"]) if r["true_lead_ms"] not in ("", "nan") else np.nan for r in rows]); ok = np.array([r["lead_ms"] not in ("", "nan") for r in rows])
    lead = [r["lead_ms"] for r in rows]
    if np.isnan(tl).all(): print(f"{d} (SYNTHETIC): n {len(rows)}; npz files carry no truth column (n/a); md5(lead_ms column) {hashlib.md5(chr(10).join(lead).encode()).hexdigest()}"); continue
    print(f"{d} (SYNTHETIC): n {len(rows)}; realised true lead mean {np.nanmean(tl):.2f} ms, median {np.nanmedian(tl):.2f}, min {np.nanmin(tl):.2f}, max {np.nanmax(tl):.2f} (nominal 80); md5(lead_ms column) {hashlib.md5(chr(10).join(lead).encode()).hexdigest()}")
