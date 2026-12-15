"""FC: effect of the author's force-rate assumption (len/30 s) vs ~200 Hz on plateau windows, using the author's own
extract() code imported read-only from the scratch copy (no modification), with the plateau rate swapped."""
import sys, numpy as np, scipy.io as sio
sys.path.insert(0, "src/s19/scripts"); import cemhsey_drift as C
from scipy import signal
B = "/workspace/datasets/cemhsey/raw-data"
import glob
for n in [p.split("raw-data/")[1][:-4] for p in sorted(glob.glob(B + "/S*/*.mat")) if not (6016 <= np.asarray(sio.loadmat(p, variable_names=["data_force"])["data_force"]).size <= 6048) and np.asarray(sio.loadmat(p, variable_names=["data_force"])["data_force"]).size > 3000]:
    m = sio.loadmat(f"{B}/{n}.mat"); raw = np.asarray(m["data_sEMG"], float); force = np.asarray(m["data_force"], float).ravel()
    sos = signal.butter(4, [20, 500], btype="bandpass", fs=2048, output="sos"); x = signal.sosfilt(sos, raw, axis=1)
    b, a = signal.iircomb(2048 / 41, 10, ftype="notch", fs=2048); x = signal.lfilter(b, a, x, axis=1)
    good = ~C.bad_channels(raw); R = {}
    for lab, fsf in [("author_len/30", len(force) / (raw.shape[1] / 2048)), ("200Hz", 200.0), ("201Hz", 201.0)]:
        t0, t1, _ = C.plateau(force, fsf); i0, i1 = int(np.ceil(t0 * 2048)), int(np.floor(t1 * 2048)); nw = (i1 - i0) // 512
        seg = x[:, i0:i0 + nw * 512].reshape(320, nw, 512); R[lab] = (t0, t1, np.median(np.sqrt(np.mean(seg ** 2, 2)), 1))
    d = np.log(R["author_len/30"][2][good] / R["200Hz"][2][good])
    print(n, "201Hz %.2f-%.2f s;" % R["201Hz"][:2], "author %.2f-%.2f s, 200Hz %.2f-%.2f s; ln RMS(author/200Hz): median %.4f, median|.| %.4f" % (R["author_len/30"][0], R["author_len/30"][1], R["200Hz"][0], R["200Hz"][1], np.median(d), np.median(np.abs(d))))
