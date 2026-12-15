"""False-reject sweeps (valid assists) at head, mirrors FC check_PR13_r2.py section F and 4000-run synthetic chain."""
import importlib.util, sys, numpy as np
from scipy import signal
root=sys.argv[1]
spec=importlib.util.spec_from_file_location("t10",root+"/scripts/t10_protocol.py"); t10=importlib.util.module_from_spec(spec); spec.loader.exec_module(t10)
t10.CONFIRM_LEVEL=1.0
tm,T0,FS=t10.tm,t10.T0,t10.FS; N=tm.size; REPS=10; t=tm
def ramp(d,r,s=1.0): return s*np.clip((tm-T0-d/1e3)/(r/1e3),0,1)
def rep(tr,sd=0.0,seed=1): return np.tile(tr,(REPS,1))+np.random.default_rng(seed).standard_normal((REPS,N))*sd
def so(fn,z): return signal.lti([(2*np.pi*fn)**2],[1,2*z*2*np.pi*fn,(2*np.pi*fn)**2])
fr=tot=0; ex=[]
for fn in (1.0,1.5,2,3,4,5,7,10,15,20,30,50):
    for z in (0.1,0.15,0.2,0.3,0.5,0.7,1.0,1.5):
        _,yr,_=signal.lsim(so(fn,z),(t>=T0+0.02)*1.0,t)
        tt5=(t[np.argmax(yr>=0.5)]-T0)*1e3; settled=np.all(np.abs(yr[t>=T0+0.35]-1)<=0.02)
        if tt5<=100 and settled:
            tot+=1; r=t10.assist_arrived(rep(yr,0.02,9))
            if r["status"]!="PASS": fr+=1; ex.append((fn,z,r["status"],r["reasons"]))
print("2nd-order settled valid assists rejected/failed",fr,"/",tot,ex[:5])
fr=tot=0; ex=[]
for dl in range(0,101,10):
    for rs in (1,20,50,100,150,200,250,300,340):
        if dl+rs<=350 and dl+rs/2<=100:
            tot+=1; r=t10.assist_arrived(rep(ramp(dl,rs),0.02,2))
            if r["status"]!="PASS": fr+=1; ex.append((dl,rs,r["status"],r["reasons"]))
print("linear ramps settled by 350 ms, t50<=100 rejected/failed",fr,"/",tot,ex[:5])
# synthetic chain runs (fresh draws): INVALID counts, and per-sensor-noise sweep
for M in (10,20):
    for sn in (0.02,0.05,0.1,0.2,0.3):
        rr=np.random.default_rng(77); ys=[]
        for _ in range(M):
            y=t10.chain(t10.noise_trials(300)); st=(y[:,int((T0+.35)*FS):].mean(1)-y[:,:int(T0*FS)].mean(1)).mean()
            ys.append(y+rr.standard_normal(y.shape)*sn*st)
        g=t10.guard(np.mean(ys,0)); inv=int((~g["valid"]).sum())
        rs=sum(any(k in x for x in r) for r in g["reasons"] for k in ["T0 sample"])
        print(f"M={M} sensor noise {sn:4.2f}: INVALID {inv}/300 (T0-sample reason {rs})")
