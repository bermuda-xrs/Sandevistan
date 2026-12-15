"""REAL DATA diagnostic: HS02 biceps 40 Hz envelope around each Events.Start (6 tasks x 5 reps)."""
import sys, numpy as np, scipy.io as sio, matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt
from scipy import signal
st = sio.loadmat(sys.argv[1], squeeze_me=True, struct_as_record=False)["s"]; fe, fk = float(st.EmgFreq), float(st.KinFreq)
bp = signal.butter(2, [20, 450], btype="bandpass", fs=fe, output="sos"); lp = signal.butter(2, float(sys.argv[3]), btype="lowpass", fs=fe, output="sos")
fig, ax = plt.subplots(6, 5, figsize=(16, 14), sharex=True)
for ti, t in enumerate(np.atleast_1d(st.DataULdom)):
    x = np.asarray(t.EMG)[4].astype(float); env = signal.sosfiltfilt(lp, np.abs(signal.sosfiltfilt(bp, x))) * 1e3
    for r, s in enumerate(np.atleast_1d(t.Events.Start).astype(float) / fk):
        i0, i1 = int((s - 0.6) * fe), int((s + 1.6) * fe); tt = np.arange(i0, i1) / fe - s
        a = ax[ti, r]; a.plot(tt, env[i0:i1], color="#2a78d6", lw=1); a.axvline(0, color="#888", lw=0.8, ls="--")
        a.set_title(f"task {ti+1} rep {r+1}", fontsize=9); a.grid(alpha=0.2)
for a in ax[-1]: a.set_xlabel("s from Events.Start")
for a in ax[:, 0]: a.set_ylabel("µV")
fig.suptitle(f"HS02 BICEP envelope (BP 20-450 Hz, rectify, {sys.argv[3]} Hz zero-phase LP) — REAL DATA; dashed = marker Start", fontsize=11)
fig.tight_layout(); fig.savefig(sys.argv[2], dpi=70)
