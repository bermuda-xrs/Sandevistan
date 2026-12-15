"""Check: detector error (meas-true) is invariant to a -6 ms shift of the true lead (same noise)."""
import sys,numpy as np; sys.path.insert(0,"tree/src")
import fc_sim as F
from emg_onset_lead.sources import Trial
from emg_onset_lead.harness import Harness
out={}
for rise in (10,80):
  for shift in (0.0,-6.0):
    tr=[]
    for k in range(150):
        rng=np.random.default_rng([5,rise,k]); lead=74.67+rng.normal(0,13.8)+shift; ton=rng.uniform(1.5,2.5); tm=ton+lead/1e3
        g=rng.uniform(.7,1.3); emg=F.make_emg(rng,rise/1e3,ton,15*g,"smooth")
        ti=np.arange(600)/150.; ang=20+60*F.minjerk((ti-tm)/.5)+rng.normal(0,.3,600)
        tr.append(Trial("S","D",f"T{k}",2000.,emg,150.,ang,{"true_lead_ms":lead}))
    r=Harness.run(tr); out[(rise,shift)]=np.array([x.lead_ms-x.true_lead_ms for x in r])
  d=out[(rise,0.0)]-out[(rise,-6.0)]
  print(f"rise {rise}: max|err diff| = {np.nanmax(np.abs(d)):.3f} ms, frac exactly equal(<1e-9) {np.mean(np.abs(d)<1e-9):.3f}, mean diff {np.nanmean(d):+.4f}, nan mismatch {np.sum(np.isnan(out[(rise,0.0)])!=np.isnan(out[(rise,-6.0)]))}")
