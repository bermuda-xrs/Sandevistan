"""FC independent feature extraction for CEMHSEY (written from REPORT.md method text, not from author code).
Per file: QC stats; preprocessing (Butterworth-4 20-500 Hz, 50 Hz harmonic notches Q=10, bad channels mean+-3SD of raw RMS);
plateau = 0.25 s moving-average force >= 0.8*p95; 250 ms non-overlapping EMG windows inside plateau;
per-window per-channel RMS for two filter variants (causal lfilter like PreProcess.m = 'c', zero-phase = 'z').
Read-only on the data."""
import numpy as np, scipy.io as sio, scipy.signal as ss, sys, os, re, json, glob
from concurrent.futures import ProcessPoolExecutor
FS, WIN = 2048.0, 0.25
FSF_MODE = os.environ.get("FC_FSF", "200")  # "200" (fixed Hz) or "len" (len(force)/EMG duration, author rule)
BASE = "/workspace/datasets/cemhsey/raw-data"; OUT = os.environ.get("FC_OUT", "/workspace/fc_check/s18_r2/scratch/feat")
def filters():
    sos = ss.butter(4, [20, 500], btype="bandpass", fs=FS, output="sos")
    notches = [ss.iirnotch(f, 10, fs=FS) for f in range(50, 501, 50)]
    return sos, notches
def proc(path):
    name = os.path.basename(path)[:-4]; out = f"{OUT}/{name}.npz"
    if os.path.exists(out): return name, "cached"
    d = sio.loadmat(path, squeeze_me=True); emg = np.asarray(d["data_sEMG"], float); force = np.asarray(d["data_force"], float).ravel()
    mvc = float(d["MVC"])
    FSF = len(force) / (emg.shape[1] / FS) if FSF_MODE == "len" else float(FSF_MODE)
    qc = dict(n_force=len(force), nonzero_emg_frac=float(np.mean(emg != 0)), emg_shape=list(emg.shape),
              finite=bool(np.isfinite(emg).all() and np.isfinite(force).all()), mvc=mvc, fsf=FSF)
    raw_rms = np.sqrt(np.mean(emg ** 2, axis=1)); nz = raw_rms[raw_rms != 0]
    m, s = nz.mean(), nz.std(ddof=1)
    good = (raw_rms != 0) & (raw_rms <= m + 3 * s) & (raw_rms > max(m - 3 * s, 0))
    sos, notches = filters(); res = {}
    for tag in ("c", "z"):
        if tag == "c":
            y = ss.sosfilt(sos, emg, axis=1)
            for b, a in notches: y = ss.lfilter(b, a, y, axis=1)
        else:
            y = ss.sosfiltfilt(sos, emg, axis=1)
            for b, a in notches: y = ss.filtfilt(b, a, y, axis=1)
        res[tag] = y
    # force plateau
    k = int(round(WIN * FSF)); fsm = np.convolve(force, np.ones(k) / k, mode="same")
    thr = 0.8 * np.percentile(fsm, 95); pl = fsm >= thr
    # longest contiguous run (sensitivity) and all-samples (literal)
    idx = np.flatnonzero(pl); runs = np.split(idx, np.flatnonzero(np.diff(idx) > 1) + 1) if idx.size else [idx]
    lr = max(runs, key=len) if idx.size else idx
    wl = int(round(WIN * FS)); nwin_total = emg.shape[1] // wl
    def wins(mask_f):
        sel = []
        for w in range(nwin_total):
            t0, t1 = w * wl / FS, (w + 1) * wl / FS
            i0, i1 = int(np.floor(t0 * FSF)), int(np.ceil(t1 * FSF))
            if i1 <= len(mask_f) and mask_f[i0:i1].all(): sel.append(w)
        return np.array(sel, int)
    lrmask = np.zeros_like(pl); lrmask[lr] = True
    W_all, W_lr = wins(pl), wins(lrmask)
    def wrms(y, W): return np.stack([np.sqrt(np.mean(y[:, w * wl:(w + 1) * wl] ** 2, axis=1)) for w in W], 0) if len(W) else np.zeros((0, emg.shape[0]))
    np.savez_compressed(out, good=good, raw_rms=raw_rms, W_all=W_all, W_lr=W_lr,
                        wr_c=wrms(res["c"], W_all), wr_z=wrms(res["z"], W_all), wr_c_lr=wrms(res["c"], W_lr),
                        force_pl_mean=float(force[pl].mean()) if pl.any() else np.nan, force_p95=float(np.percentile(fsm, 95)),
                        force_lr_mean=float(force[lr].mean()) if lr.size else np.nan, qc=json.dumps(qc))
    return name, f"ok nwin={len(W_all)} lr={len(W_lr)} good={good.sum()} nforce={len(force)}"
if __name__ == "__main__":
    if len(sys.argv) > 2:
        assert os.environ.get("FC_OUT") == sys.argv[2], "set FC_OUT=<outdir> too"; os.makedirs(sys.argv[2], exist_ok=True)
        files = sorted(glob.glob(f"{sys.argv[1]}/*.mat") + glob.glob(f"{sys.argv[1]}/S*/*.mat"))
    else:
        files = sorted(glob.glob(f"{BASE}/S*/*.mat"))
    with ProcessPoolExecutor(3) as ex:
        for n, r in ex.map(proc, files): print(n, r, flush=True)
