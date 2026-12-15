"""Differential test of the 2 surviving mutants against the head guard on random traces (status must differ somewhere
for the mutant to be non-equivalent). SYNTHETIC."""
import importlib.util, numpy as np
def load(p,n):
    s=importlib.util.spec_from_file_location(n,p); m=importlib.util.module_from_spec(s); s.loader.exec_module(m); return m
H=load("/workspace/fc_check/sessions_r1/src_PR15_r2/wt_head/scripts/t10_protocol.py","h")
B="/workspace/fc_check/sessions_r1/src_PR15_r2/author/mut15/"
MUT={"R2 abs(step) removed in settle":load(B+"R2_abs_step__removed_in_settle/scripts/t10_protocol.py","m1"),
     "N never-crossing -> True":load(B+"N_never_crossing____True/scripts/t10_protocol.py","m2")}
tm,T0,FS=H.tm,H.T0,H.FS; N=tm.size; g=np.random.default_rng(2026)
def trace():
    k=g.integers(0,6); base=g.normal()*0.2
    sgn=g.choice([-1,1]); size=10**g.uniform(-1.5,1.5)
    onset=g.uniform(-50,600); rise=10**g.uniform(0,2.8)
    y=sgn*size*np.clip((tm-T0-onset/1e3)/(rise/1e3),0,1)
    if k==1: y=y+g.uniform(-1,1)*size*np.clip((tm-T0-g.uniform(300,590)/1e3)/0.01,0,1)
    if k==2: y=y+np.cumsum(g.standard_normal(N))*size*g.uniform(0,0.05)
    if k==3: y=np.zeros(N)+g.normal()*size
    return np.tile(y+base,(10,1))+g.standard_normal((10,N))*size*g.uniform(0,0.3)
n=0; diff={k:0 for k in MUT}; stat={}
for _ in range(4000):
    x=trace(); r=H.assist_arrived(x); n+=1; stat[r["status"]]=stat.get(r["status"],0)+1
    for k,m in MUT.items():
        if m.assist_arrived(x)["status"]!=r["status"]: diff[k]+=1
print("random traces:",n,"head statuses:",stat); print("status differences vs head:",diff)
