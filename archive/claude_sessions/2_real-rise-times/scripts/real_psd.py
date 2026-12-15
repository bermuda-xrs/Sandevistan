"""REAL: Welch PSD of HS02 biceps raw EMG in burst segments [onset, onset+0.3 s] and baseline [Start-1.0, Start-0.2],
averaged over the 30 reps (onsets from out/rise_real_reps.csv).  Saves out/real_psd.npz."""
import csv, sys, numpy as np, scipy.io as sio
from scipy import signal
st = sio.loadmat(sys.argv[1], squeeze_me=True, struct_as_record=False)["s"]; fs, fk = float(st.EmgFreq), float(st.KinFreq)
on = {(int(r["task"]), int(r["rep"])): float(r["onset_rel_start_ms"]) for r in csv.DictReader(open(sys.argv[2])) if r["fc"] == "40" and r["top_s"] == "0.2"}
Pb, Pq = [], []
for ti, t in enumerate(np.atleast_1d(st.DataULdom)):
    x = np.asarray(t.EMG)[4].astype(float)
    for r, s in enumerate(np.atleast_1d(t.Events.Start).astype(float) / fk):
        i = round(s * fs + on[(ti + 1, r + 1)])
        f, p = signal.welch(x[i:i + 300] - x[i:i + 300].mean(), fs, nperseg=128); Pb.append(p / p.sum())
        q = x[round((s - 1) * fs):round((s - .2) * fs)]; f, p2 = signal.welch(q - q.mean(), fs, nperseg=128); Pq.append(p2 / p2.sum())
Pb, Pq = np.mean(Pb, 0), np.mean(Pq, 0)
np.savez(sys.argv[3], f=f, burst=Pb, base=Pq)
mf = lambda p: f[np.searchsorted(np.cumsum(p), 0.5)]
print(f"burst median freq {mf(Pb):.0f} Hz, baseline median freq {mf(Pq):.0f} Hz; frac power >250 Hz burst {Pb[f>250].sum():.3f} base {Pq[f>250].sum():.3f}")
