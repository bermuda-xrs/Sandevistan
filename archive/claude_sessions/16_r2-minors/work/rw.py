import sys, numpy as np
sys.argv=[sys.argv[0],"/workspace/sv-r2minors"]
from stats import *
REPS=10
def feats1(x):
    m=x.mean(0,keepdims=True); f=feats(m); return {k:round(float(v[0]),3) for k,v in f.items()}
for kind,ids in (("indep",(76,106,218)),("common",(77,501,671,760,893,987))):
    for s in ids:
        if kind=="indep":
            g=np.random.default_rng(1000+s); x=np.cumsum(g.standard_normal((REPS,N)),1)
        else:
            g=np.random.default_rng(5000+s); w=np.cumsum(g.standard_normal(N))*0.05; x=np.tile(w,(REPS,1))+g.standard_normal((REPS,N))*0.001
        r=t10.assist_arrived(x)
        print(kind,s,r['status'],round(r['t50'],1),feats1(x), "base_sd/step",round(r['baseline_sd']/r['step'],3))
