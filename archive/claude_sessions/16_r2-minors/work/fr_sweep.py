"""False-reject region of the round-2 guard: valid synthetic assists (S0 chain, noise carrier) with white per-trial sensor
noise at a fraction of the step. 5 seeds x 300 runs per cell; Clopper-Pearson 95 %. SYNTHETIC.
usage: fr_sweep.py <repo root>   (head or a main copy; main has no 'T0 sample' / 'crossing does not hold' reasons)"""
import importlib.util, sys, numpy as np
from scipy import stats
root=sys.argv[1]
spec=importlib.util.spec_from_file_location("t10",root+"/scripts/t10_protocol.py"); t10=importlib.util.module_from_spec(spec); spec.loader.exec_module(t10)
T0,FS=t10.T0,t10.FS
def cp(k,n):
    lo=0.0 if k==0 else stats.beta.ppf(0.025,k,n-k+1); hi=1.0 if k==n else stats.beta.ppf(0.975,k+1,n-k); return lo,hi
print("root",root); print("| M | sensor noise | INVALID k/n | rate (95 % CI) | by reason: T0 sample / crossing / other (runs can have several) | max step/SD of an INVALID run |"); print("|---|---|---|---|---|---|")
for M in (10,20):
    for sn in (0.05,0.10,0.15,0.20,0.25,0.30):
        k=n=0; r_t0=r_hold=r_oth=0; mx=0.0
        for seed in range(5):
            rr=np.random.default_rng(1000+seed); ys=[]
            for _ in range(M):
                y=t10.chain(t10.noise_trials(300)); st=(y[:,int((T0+.35)*FS):].mean(1)-y[:,:int(T0*FS)].mean(1)).mean()
                ys.append(y+rr.standard_normal(y.shape)*sn*st)
            g=t10.guard(np.mean(ys,0)); ratio=g["step"]/g["base_sd"]
            for i,rs in enumerate(g["reasons"]):
                n+=1
                if rs:
                    k+=1; mx=max(mx,float(ratio[i]))
                    r_t0+=any("T0 sample" in x for x in rs); r_hold+=any("does not hold" in x for x in rs)
                    r_oth+=any(("T0 sample" not in x and "does not hold" not in x) for x in rs)
        lo,hi=cp(k,n); print(f"| {M} | {int(sn*100)} % | {k}/{n} | {100*k/n:.1f} % ({100*lo:.1f}, {100*hi:.1f}) | {r_t0} / {r_hold} / {r_oth} | {mx:.1f} |",flush=True)
