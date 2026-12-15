"""FC: AG1 80 ms burst at t_on, silence, AG2 (300 ms) starting at t_on+gap. SNR 15, 20 ms rise, 40 trials. Usage: <tree>"""
import sys, os, numpy as np
sys.path.insert(0, os.path.join(sys.argv[1], "src"))
from emg_onset_lead.detect import EmgOnsetDetector
FE=2000.
for g in (0.15,0.2,0.25,0.3):
    errs=[];miss=0
    for k in range(40):
        rng=np.random.default_rng([37,int(g*1e3),k]); ton=rng.uniform(1.5,2.3); t=np.arange(int(4*FE))/FE; a=np.ones_like(t)
        m1=(t>=ton)&(t<ton+.08); a[m1]=1+14*np.clip((t[m1]-ton)/.02,0,1)
        m2=(t>=ton+g)&(t<ton+g+.3); a[m2]=1+14*np.clip((t[m2]-ton-g)/.02,0,1)
        r=EmgOnsetDetector.run(a*rng.normal(0,1,t.size),FE,chunk=100)
        if r.onset_s is None: miss+=1
        else: errs.append((r.onset_s-ton)*1e3)
    e=np.array(errs); print(f"AG2 at +{g*1e3:.0f} ms: n={e.size} miss={miss} median err {np.median(e):+.1f} ms, frac onset >50 ms late {np.mean(e>50):.2f}, max {e.max():+.1f}")
