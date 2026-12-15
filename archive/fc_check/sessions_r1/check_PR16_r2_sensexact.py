"""FC PR #16 round 2/3: how good is the author's margin-shift approximation (sensitivity.md)?
For 12/4/10 at margin 8.0 ms and 8/6/10 at margin 5.5 ms, re-detect the IMU onset of every trial (16000 subjects x 30)
with the true lead actually changed (my own angle generator + package IMU detector at fed38af), keep the stored EMG
onsets (EMG does not depend on the lead), then score power at 16 subjects (10 ms rise) with my own gate and compare
with the shifted-lead approximation. SYNTHETIC. Read-only; the raw chunks are not modified."""
import sys
from multiprocessing import Pool
import numpy as np
sys.argv = ["x"]; sys.path.insert(0, "/workspace/fc_check/sessions_r1")
import check_PR16_r2 as C
sys.path.insert(0, f"{C.REPO}/src")
from emg_onset_lead.detect import ImuOnsetDetector, ImuParams
import check_PR16_r2_resim as RS  # my own seed tree / design draws (no author code)
TI = np.arange(600) / 150.0
def minjerk(x): x = np.clip(x, 0, 1); return x**3 * (10 - 15 * x + 6 * x * x)
def onset(res): return res.onset_s if res.baseline_rest_ok and res.onset_s is not None else np.nan
def subj(args):
    s, i, ci, L = args
    so, se, gain, eps, ton = RS.design(s, i); of = RS.offs((s, i))[ci]
    out = np.full((3, 10), np.nan)
    for j in range(3):
        for k in range(10):
            an = RS.rng(s, i, 1 + j, 1 + k, 2).normal(0, 0.3, 600)
            a = 20 + 60 * minjerk((TI - (ton[j, k] + (L + of[j, k]) / 1e3)) / 0.5) + an
            out[j, k] = onset(ImuOnsetDetector.run(a, 150.0, ImuParams(), max(1, round(0.05 * 150.0))))
    return out
if __name__ == "__main__":
    ids = np.arange(1000, 2000)
    for ci, margin in ((0, 8.0), (1, 5.5), (0, 6.0)):
        L = 68.67 + margin
        with Pool(7) as p:
            imu = np.array(p.map(subj, [(int(s), i, ci, L) for s in ids for i in range(16)], chunksize=64))
        exact = (imu - C.EMG[:, 0]) * 1000.0
        approx = C.lead(ci, 0, 0) + (margin - 6.0)
        me, qe = C.subj(exact); ma, qa = C.subj(approx)
        pe, pa = C.gate_fast(me, qe, 16), C.gate_fast(ma, qa, 16)
        d = exact - approx
        print(f"{C.CFG[ci]} margin {margin}: exact power {pe.sum()}/1000 = {pe.mean():.3f} CP {tuple(round(v, 3) for v in C.cp(pe.sum(), 1000))}; "
              f"approx {pa.sum()}/1000 = {pa.mean():.3f}; studies differing {int((pe != pa).sum())}; "
              f"per-trial exact-approx lead: mean {np.nanmean(d):+.3f} ms, SD {np.nanstd(d):.3f} ms, max |.| {np.nanmax(np.abs(d)):.2f} ms; "
              f"missed exact {int(np.isnan(exact).sum())} vs approx {int(np.isnan(approx).sum())}")
