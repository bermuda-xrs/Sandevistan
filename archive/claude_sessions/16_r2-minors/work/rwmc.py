import sys, numpy as np
sys.argv=[sys.argv[0],"/workspace/sv-r2minors"]
from stats import *
REPS=10
def gen(kind,s):
    if kind=="indep":
        g=np.random.default_rng(1000+s); return np.cumsum(g.standard_normal((REPS,N)),1)
    g=np.random.default_rng(5000+s); w=np.cumsum(g.standard_normal(N))*0.05; return np.tile(w,(REPS,1))+g.standard_normal((REPS,N))*0.001
for kind,NS in (("indep",3000),("common",5000)):
    rows=[]
    for s in range(NS):
        x=gen(kind,s); r=t10.assist_arrived(x)
        if r['status']=="INVALID": continue
        f={k:float(v[0]) for k,v in feats(x.mean(0,keepdims=True)).items()}
        rows.append((s,r['status'],f))
    npass=sum(r[1]=="PASS" for r in rows)
    print(kind,"NS",NS,"not-INVALID",len(rows),"PASS",npass)
    for tolT0,tolTail,tolB in ((0.10,0.15,None),(0.10,0.15,0.15),(0.10,0.15,0.10),(0.15,0.15,0.15)):
        def caught(f): return abs(f['at_T0'])>tolT0 or abs(f['tail'])>tolTail or (tolB is not None and abs(f['base_drift'])>tolB)
        left=[r for r in rows if not caught(r[2])]
        print("  T0",tolT0,"tail",tolTail,"base",tolB,"-> remaining not-INVALID",len(left),"PASS",sum(r[1]=="PASS" for r in left))
