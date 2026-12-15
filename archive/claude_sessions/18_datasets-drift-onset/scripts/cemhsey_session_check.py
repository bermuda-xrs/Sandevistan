"""Check the Day-1 Session1 vs Session2 amplitude drop: rest-period RMS (0.5-4.5 s, before the force ramp),
plateau force, MVC field. Uses the same 20-500 Hz band-pass. Output: results/cemhsey/session_check.csv
usage: /workspace/venvs/py312/bin/python -I cemhsey_session_check.py"""
import glob, os, re
import numpy as np, scipy.io as sio
from scipy import signal
D = "/workspace/datasets/cemhsey/raw-data"; OUT = "/workspace/claude_sessions/18_datasets-drift-onset/results/cemhsey/session_check.csv"
sos = signal.butter(4, [20, 500], btype="bandpass", fs=2048, output="sos")
rows = []
for p in sorted(glob.glob(f"{D}/S*/S*_Day1_Session*_Task*_Trial1.mat")) + sorted(glob.glob(f"{D}/S*/S*_Day2_Session1_Task*_Trial1.mat")):
    s, d, ses, t = map(int, re.search(r"S(\d+)_Day(\d+)_Session(\d+)_Task(\d+)", p).groups())
    m = sio.loadmat(p); x = signal.sosfilt(sos, m["data_sEMG"].astype(float), axis=1)
    rest = np.median(np.sqrt(np.mean(x[:, int(0.5 * 2048):int(4.5 * 2048)] ** 2, 1)))
    act = np.median(np.sqrt(np.mean(x[:, int(12 * 2048):int(18 * 2048)] ** 2, 1)))
    f = m["data_force"].ravel(); fs = len(f) / (m["data_sEMG"].shape[1] / 2048)
    fp = np.median(f[int(12 * fs):int(18 * fs)])
    rows.append((s, d, ses, t, float(m["MVC"].ravel()[0]), fp, rest, act))
with open(OUT, "w") as fo:
    fo.write("subject,day,session,task,MVC,force_12_18s,rest_rms_med,active_rms_12_18s_med\n")
    for r in rows: fo.write(",".join(f"{v:.6g}" for v in r) + "\n")
print(open(OUT).read())
