"""FC: triphasic-like pattern on one EMG channel: AG1 burst (dur d1) at t_on, quiet gap, AG2 burst from t_on+0.15 s (300 ms).
Reports the onset each tree returns relative to AG1 onset. Synthetic, SNR 15, 20 ms linear rise. Usage: <tree>"""
import sys, os, numpy as np
sys.path.insert(0, os.path.join(sys.argv[1], "src"))
from emg_onset_lead.detect import EmgOnsetDetector
FE=2000.
for d1 in (0.05, 0.07, 0.09, 0.11):
    errs=[]; miss=0
    for k in range(40):
        rng=np.random.default_rng([31,int(d1*1e3),k]); ton=rng.uniform(1.5,2.3); t=np.arange(int(4*FE))/FE
        a=np.ones_like(t)
        on1=(t>=ton)&(t<ton+d1); a[on1]=1+14*np.clip((t[on1]-ton)/0.02,0,1)
        on2=(t>=ton+0.15)&(t<ton+0.45); a[on2]=1+14*np.clip((t[on2]-ton-0.15)/0.02,0,1)
        r=EmgOnsetDetector.run(a*rng.normal(0,1,t.size),FE,chunk=100)
        if r.onset_s is None: miss+=1
        else: errs.append((r.onset_s-ton)*1e3)
    e=np.array(errs); print(f"AG1 {d1*1e3:.0f} ms: n={e.size} miss={miss} median err {np.median(e):+.1f} ms, frac onset on AG2 (err>100 ms) {np.mean(e>100):.2f}")
