"""SYNTHETIC. Per-trial lead-error SD at SNR 15 vs 4.7 on the SAME seeds (author's 100-115 and FC's 500-515),
with the sizes and SD convention of S2 final_checks.py / FC check_S2.py (SyntheticSource 4x3x6, 2000/150 Hz).
Copy of 8_seedfix-prs/scripts/snr_gap_same_seeds.py with 1 worker.
Usage: python -I snr_gap_same_seeds.py <repo tree>   (a git archive: 31bf3c4 = old seeding, afafe8b = seeding after #7)"""
import sys
sys.path.insert(0, sys.argv[1] + "/src")
import numpy as np
from multiprocessing import Pool
from emg_onset_lead import Harness, SyntheticSource
import emg_onset_lead
def job(a):
    snr, s = a
    return [r.lead_ms - r.true_lead_ms for r in Harness.run(SyntheticSource(n_subjects=4, n_sessions=3, n_trials=6, seed=s, emg_snr=snr))]
if __name__ == "__main__":
    print("code:", emg_onset_lead.__file__)
    with Pool(1) as p:
        for lo in (100, 500):
            for snr in (15.0, 4.7):
                x = np.array(p.map(job, [(snr, s) for s in range(lo, lo + 16)]))
                print(f"seeds {lo}-{lo+15} SNR {snr:g}: mean err {np.nanmean(x):+.2f} SD {np.nanstd(x, ddof=1):.2f} misses {np.isnan(x).sum()}/{x.size}", flush=True)
