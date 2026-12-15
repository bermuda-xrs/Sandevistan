"""FC r2 direct data checks for claims in REPORT_revised.md (independent code, read-only)."""
import glob, os, numpy as np, scipy.io as sio, scipy.signal as ss, re, json
B = "/workspace/datasets/cemhsey/raw-data"; T2 = "/workspace/datasets/cemhsey/raw-data-trial2"
files = sorted(glob.glob(B + "/S*/*.mat")); print("n_files", len(files), "bytes", sum(os.path.getsize(f) for f in files), "GB", sum(os.path.getsize(f) for f in files)/1e9, "GiB", sum(os.path.getsize(f) for f in files)/2**30)
t2 = sorted(glob.glob(T2 + "/S*/*.mat")); print("n_trial2", len(t2), "bytes", sum(os.path.getsize(f) for f in t2), "GB", sum(os.path.getsize(f) for f in t2)/1e9)
tot = sum(os.path.getsize(os.path.join(r, f)) for r, _, fs in os.walk("/workspace/datasets") for f in fs)
print("datasets total bytes", tot, "GB", tot/1e9, "GiB", tot/2**30)
info = []
for f in files:
    d = sio.loadmat(f, variable_names=["data_force", "data_sEMG", "MVC"], squeeze_me=True)
    n = np.asarray(d["data_force"]).size; ne = np.asarray(d["data_sEMG"]).shape[1] if np.asarray(d["data_sEMG"]).ndim == 2 else 0
    info.append((os.path.basename(f)[:-4], n, ne, float(d["MVC"]), float(np.mean(np.asarray(d["data_sEMG"]) != 0))))
ok = [i for i in info if i[2] == 61500 and i[4] > 0.5]
print("analysed (QC ok)", len(ok), "excluded", [i[0] for i in info if i not in ok])
rate = np.array([i[1] / (i[2] / 2048) for i in ok]); inr = np.array([6016 <= i[1] <= 6048 for i in ok])
print("rate in-range files", inr.sum(), "median %.2f min %.2f max %.2f" % (np.median(rate[inr]), rate[inr].min(), rate[inr].max()))
print("rate of the 10 outside:", [(i[0], i[1], round(i[1] / (i[2] / 2048), 2)) for i, k in zip(ok, inr) if not k])
print("outside count", (~inr).sum(), "max rate", rate.max())
# percentile range of the in-range rate
print("in-range 2.5-97.5 pct", np.percentile(rate[inr], [2.5, 97.5]), "rate all-ok median", np.median(rate))
# MVC session
for ses in (1, 2):
    v = [i[3] for i in ok if re.search(r"S[123]_Day1_Session%d_" % ses, i[0])]
    print("MVC S1-3 Day1 Session", ses, "n", len(v), "min %.2f max %.2f median %.2f" % (min(v), max(v), np.median(v)))
v1 = np.median([i[3] for i in ok if re.search(r"S[123]_Day1_Session1_", i[0])]); v2 = np.median([i[3] for i in ok if re.search(r"S[123]_Day1_Session2_", i[0])]); print("ratio medians", v1 / v2)
# envelope correlation S5 D1 T3
def envcorr(n, fsl):
    d = sio.loadmat(f"{B}/{n}.mat", squeeze_me=True); e = np.asarray(d["data_sEMG"], float); f = np.asarray(d["data_force"], float).ravel()
    y = ss.sosfilt(ss.butter(4, [20, 500], btype="bandpass", fs=2048, output="sos"), e, axis=1)
    env = np.sqrt(np.mean(y[:, :61500].reshape(320, -1, 205) ** 2, axis=2)).mean(0); t = (np.arange(len(env)) + .5) * 205 / 2048
    out = {}
    for lab, fs in fsl(f).items():
        fi = np.interp(t, np.arange(len(f)) / fs, f, right=np.nan); m = ~np.isnan(fi); out[lab] = round(float(np.corrcoef(env[m], fi[m])[0, 1]), 4)
    return out
for n in ("S5/S5_Day1_Session1_Task3_Trial1", "S5/S5_Day3_Session1_Task3_Trial1", "S4/S4_Day1_Session1_Task3_Trial1"):
    print(n, envcorr(n, lambda f: {"len/dur(%.2f)" % (len(f) / (61500 / 2048)): len(f) / (61500 / 2048), "201": 201.0, "200": 200.0}))
