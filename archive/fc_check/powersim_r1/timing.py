import sys,time,numpy as np
sys.path.insert(0,"tree/src")
from emg_onset_lead.sources import Trial
from emg_onset_lead.harness import Harness
FE,FI=2000.,150.
def mj(s): s=np.clip(s,0,1); return s**3*(10-15*s+6*s*s)
rng=np.random.default_rng(1)
tr=[]
for k in range(40):
    lead=74.67; ton=rng.uniform(1.5,2.5); tm=ton+lead/1e3
    te=np.arange(int(4*FE))/FE; r=np.clip((te-ton)/0.02,0,1); r=r*r*(3-2*r)
    emg=(1+14*r)*rng.normal(0,1,te.size); ti=np.arange(int(4*FI))/FI; ang=20+60*mj((ti-tm)/.5)+rng.normal(0,.3,ti.size)
    tr.append(Trial("S0","D0",f"T{k}",FE,emg,FI,ang,{"true_lead_ms":lead}))
t=time.time(); res=Harness.run(tr); print((time.time()-t)/40,"s/trial")
print(np.mean([r.lead_ms-r.true_lead_ms for r in res]))
