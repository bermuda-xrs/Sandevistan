import importlib.util, sys, numpy as np
root=sys.argv[1]
spec=importlib.util.spec_from_file_location("t10",root+"/scripts/t10_protocol.py"); t10=importlib.util.module_from_spec(spec); spec.loader.exec_module(t10)
tm,T0=t10.tm,t10.T0; N=tm.size; REPS=10
def ramp(d,r,s=1.0): return s*np.clip((tm-T0-d/1e3)/(r/1e3),0,1)
def run(tr,sd=0.0,seed=1): return np.tile(tr,(REPS,1))+np.random.default_rng(seed).standard_normal((REPS,N))*sd
for seed in range(1,60):
    x=run(ramp(20,100),0.1,seed)
    t10.CONFIRM_LEVEL=0.75; a=t10.assist_arrived(x)["status"]
    t10.CONFIRM_LEVEL=1.0; b=t10.assist_arrived(x)["status"]
    if a!=b: print(seed,a,b)
