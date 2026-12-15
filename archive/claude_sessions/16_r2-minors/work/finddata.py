import importlib.util, sys, numpy as np
root=sys.argv[1]
spec=importlib.util.spec_from_file_location("t10",root+"/scripts/t10_protocol.py"); t10=importlib.util.module_from_spec(spec); spec.loader.exec_module(t10)
tm,T0=t10.tm,t10.T0; N=tm.size; REPS=10
def ramp(d,r,s=1.0): return s*np.clip((tm-T0-d/1e3)/(r/1e3),0,1)
def step(a,s=1.0): return s*(tm>=T0+a/1e3)
def run(tr,sd=0.0,seed=1): return np.tile(tr,(REPS,1))+np.random.default_rng(seed).standard_normal((REPS,N))*sd
def show(l,x):
    r=t10.assist_arrived(x); print(f"{l:50s} {r['status']:8s} t50 {r['t50']:7.2f} start {r['start_offset']/r['step']:+.3f} tail {r['tail_drift']/r['step']:+.3f} {r['reasons']}")
for d in (-5,-10,-15,-20,-30): show(f"pre-rise {d}/100 clean",run(ramp(d,100)))
for sz in (0.05,0.1,0.2,0.3): show(f"late {sz} of total at 560, clean",run(step(20,1-sz)+step(560,sz)))
for sd in (0.05,0.1,0.15):
    for seed in range(1,6): show(f"normal ramp 20/100 noise {sd} seed {seed}",run(ramp(20,100),sd,seed))
