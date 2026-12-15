import importlib.util, sys, numpy as np
root=sys.argv[1]
spec=importlib.util.spec_from_file_location("t10",root+"/scripts/t10_protocol.py"); t10=importlib.util.module_from_spec(spec); spec.loader.exec_module(t10)
tm,T0,FS=t10.tm,t10.T0,t10.FS; N=tm.size; REPS=10
def ramp(d,r,s=1.0): return s*np.clip((tm-T0-d/1e3)/(r/1e3),0,1)
def step(a,s=1.0): return s*(tm>=T0+a/1e3)
def rep(tr,sd=0.0,seed=1): return np.tile(tr,(REPS,1))+np.random.default_rng(seed).standard_normal((REPS,N))*sd
def show(l,x):
    r=t10.assist_arrived(x); print(f"{l:60s} {r['status']:8s} t50 {r['t50']:7.2f} {r['reasons']}")
for late in (551,560,590,599):
    for tot in (2.0,10.0):
        show(f"late: 40% at 20 + 60% at {late} size {tot}", rep(step(20,.4*tot)+step(late,.6*tot),0.01*tot))
show("pre-rise -30/100", rep(ramp(-30,100),0.01))
show("pre-rise -10/100", rep(ramp(-10,100),0.01))
x=rep(ramp(150,150),0.01); x[0,int((T0+.01)*FS)]=8.0
show("spike 8x one trial at 10ms on slow ramp 150/150", x)
# random walks
for kind in ("indep","common"):
    nv=npass=0; ids=[]
    NS=300 if kind=="indep" else 1000
    for s in range(NS):
        if kind=="indep":
            g=np.random.default_rng(1000+s); x=np.cumsum(g.standard_normal((REPS,N)),1)*1.0
        else:
            g=np.random.default_rng(5000+s); w=np.cumsum(g.standard_normal(N))*0.05; x=np.tile(w,(REPS,1))+g.standard_normal((REPS,N))*0.001
        r=t10.assist_arrived(x)
        if r['status']!="INVALID": nv+=1; ids.append((s,r['status'],round(r['t50'],1),round(r['step'],2),round(r['plateau_drift']/r['step'],3)))
        npass+=r['passed']
    print(kind,"not-INVALID",nv,"/",NS,"PASS",npass,ids)
