"""Explore HS02 biceps (row index 4) per task/rep: Events, baseline and burst levels. REAL DATA."""
import sys, numpy as np, scipy.io as sio
from scipy import signal
m = sio.loadmat(sys.argv[1], squeeze_me=True, struct_as_record=False); st = m["s"]
fe, fk = float(st.EmgFreq), float(st.KinFreq); print("EmgFreq", fe, "KinFreq", fk)
bp = signal.butter(2, [20, 450], btype="bandpass", fs=fe, output="sos")
lp = signal.butter(2, 40, btype="lowpass", fs=fe, output="sos")
for ti, t in enumerate(np.atleast_1d(st.DataULdom)):
    x = np.asarray(t.EMG)[4].astype(float); ev = t.Events
    S = np.atleast_1d(ev.Start).astype(float) / fk; E = np.atleast_1d(ev.End).astype(float) / fk
    env = signal.sosfiltfilt(lp, np.abs(signal.sosfiltfilt(bp, x)))
    b0 = env[int(0.2*fe):int((S[0]-0.3)*fe)]
    print(f"task{ti+1} n={x.size} evfields={ev._fieldnames} base med={np.median(b0)*1e3:.2f}uV sd={b0.std()*1e3:.2f}")
    for r,(s,e) in enumerate(zip(S,E)):
        pre = env[max(0,int((s-1.0)*fe)):int((s-0.3)*fe)]
        w = env[int((s-0.3)*fe):int(min(e, s+1.5)*fe)]
        pk = int(np.argmax(w)); 
        print(f"  rep{r+1} start={s:.2f} end={e:.2f} dur={e-s:.2f} pre med={np.median(pre)*1e3:.2f} max={pre.max()*1e3:.1f}  burst max={w.max()*1e3:.1f}uV at {s-0.3+pk/fe-s:+.3f}s rel start")
