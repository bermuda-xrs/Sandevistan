import sys, time, json
sys.path.insert(0, '/workspace/sv-angle/scripts')
import numpy as np
import angle_detector_risk as a
t=time.time()
for nm,kk,kw in (('k_hi_100mm',a.K_HI,{}),('k_lo',a.K_LO_CAP,{}),('0.7345',0.7345,{}),('1ch',1.0,dict(pivot=False))):
    print(nm, a.exact_worst(kk, nph=2001, nm=128, **kw), round(time.time()-t,1))
print('lattice', a.lattice_bound(), a.lattice_bound(pivot=False))
