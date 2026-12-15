"""Force sample-rate check (FC finding #12, #57). For each CEMHSEY Session-1/2 Trial-1 file, find the force
sampling rate fs in [180, 240] Hz (step 0.25) that maximises the Pearson r between the force trace (interpolated at t=i/fs)
and a ~0.1 s EMG envelope (mean over channels of 20-500 Hz band-passed RMS in 205-sample bins). Read-only on the data.
Compares: len(force)/(n_emg/2048)  [session-18 rule, 'len/dur']  vs the best-fit rate  vs fixed 201.0 Hz.
usage: python -I force_rate_check.py OUT.tsv   (stdout: summary)"""
import glob, os, sys
import numpy as np, scipy.io as sio
from scipy import signal
B = "/workspace/datasets/cemhsey/raw-data"
sos = signal.butter(4, [20, 500], btype="bandpass", fs=2048, output="sos")
rows = []
for p in sorted(glob.glob(f"{B}/S*/S*_Trial1.mat")):
    n = os.path.basename(p)[:-4]
    m = sio.loadmat(p); e = np.asarray(m["data_sEMG"], float); f = np.asarray(m["data_force"], float).ravel()
    if len(f) < 3000 or np.mean(e != 0) < 0.5:
        rows.append((n, len(f), np.nan, np.nan, np.nan, np.nan, np.nan)); continue
    y = signal.sosfilt(sos, e, axis=1)
    env = np.sqrt(np.mean(y[:, :61500].reshape(320, -1, 205) ** 2, axis=2)).mean(0)
    t = (np.arange(len(env)) + 0.5) * 205 / 2048
    def r_at(fs):
        fi = np.interp(t, np.arange(len(f)) / fs, f, right=np.nan); ok = ~np.isnan(fi)
        return float(np.corrcoef(env[ok], fi[ok])[0, 1])
    grid = np.arange(180, 240.01, 0.25); rr = np.array([r_at(g) for g in grid]); bi = int(np.argmax(rr))
    dur = e.shape[1] / 2048
    rows.append((n, len(f), len(f) / dur, grid[bi], rr[bi], r_at(len(f) / dur), r_at(201.0)))
with open(sys.argv[1], "w") as fo:
    fo.write("file\tn_force\tfs_len_over_dur\tfs_best\tr_best\tr_len_over_dur\tr_201\n")
    for r in rows: fo.write("\t".join(f"{v:.4f}" if isinstance(v, float) else str(v) for v in r) + "\n")
R = np.array([r[1:] for r in rows if np.isfinite(r[2])], float)
nrm = (R[:, 0] >= 6016) & (R[:, 0] <= 6048)
print("files", len(R), "normal-length", int(nrm.sum()), "out-of-range", int((~nrm).sum()))
for lab, mk in (("normal (6016-6048)", nrm), ("out-of-range", ~nrm)):
    print(f"{lab}: n={int(mk.sum())} best fs median {np.median(R[mk,2]):.2f} [{R[mk,2].min():.2f}-{R[mk,2].max():.2f}];"
          f" len/dur median {np.median(R[mk,1]):.2f} [{R[mk,1].min():.2f}-{R[mk,1].max():.2f}];"
          f" r(best) median {np.median(R[mk,3]):.3f}, r(len/dur) median {np.median(R[mk,4]):.3f} min {R[mk,4].min():.3f}, r(201) median {np.median(R[mk,5]):.3f} min {R[mk,5].min():.3f}")
print("overall median best fs %.2f; median len/dur of normal files %.3f" % (np.median(R[:, 2]), np.median(R[nrm, 1])))
