"""FC study-level gate simulation (synthetic). Own TrialSource: 16x3x10, subject/session/trial SD 8/6/10 ms
(sources.py defaults / stats.py 8.91 ms design SD), EMG smoothstep burst with rise R, SNR 15*U(0.7,1.3),
min-jerk 0.5 s 60 deg angle. Gate = project's Harness.run + LeadStats.summarize (proportional, 68.67 ms).
Usage: python3 fc4_study.py <tree> <true_lead_ms> <rises_ms,comma> <n_studies> <out.json> [shape]"""
import sys, os, json, numpy as np
from multiprocessing import Pool
TREE=sys.argv[1]; TRUE=float(sys.argv[2]); RISES=[float(x)/1e3 for x in sys.argv[3].split(",")]; NS=int(sys.argv[4]); OUT=sys.argv[5]
SHAPE=sys.argv[6] if len(sys.argv)>6 else "smooth"
sys.path.insert(0, os.path.join(TREE,"src"))
from emg_onset_lead.sources import Trial
from emg_onset_lead.harness import Harness
from emg_onset_lead.stats import LeadStats
FE,FI=2000.,150.
def mj(s): s=np.clip(s,0,1); return s**3*(10-15*s+6*s*s)
class Src:
    def __init__(s,rise,seed): s.rise=rise; s.seed=seed
    def __iter__(s):
        for i in range(16):
            so=np.random.default_rng([s.seed,i]).normal(0,8)
            for j in range(3):
                r2=np.random.default_rng([s.seed,i,j]); se=r2.normal(0,6); g=r2.uniform(.7,1.3)
                for k in range(10):
                    rng=np.random.default_rng([s.seed,i,j,k+1])
                    lead=TRUE+so+se+rng.normal(0,10); ton=rng.uniform(1.5,2.5); tm=ton+lead/1e3
                    te=np.arange(int(4*FE))/FE; r=np.clip((te-ton)/s.rise,0,1)
                    if SHAPE=="smooth": r=r*r*(3-2*r)
                    emg=(1+(15*g-1)*r)*rng.normal(0,1,te.size)
                    ti=np.arange(int(4*FI))/FI; ang=20+60*mj((ti-tm)/.5)+rng.normal(0,.3,ti.size)
                    yield Trial(f"S{i}",f"S{i}-D{j}",f"T{k}",FE,emg,FI,ang,{"true_lead_ms":lead})
def study(a):
    rise,seed=a
    res=Harness.run(Src(rise,seed)); s=LeadStats.summarize(res,n_boot=50)
    err=np.array([r.lead_ms-r.true_lead_ms for r in res],float)
    return dict(rise=rise,seed=seed,passed=bool(s["pass"]),pooled_pass=bool(s["pooled"]["pass"]),lb=s["pooled"]["lower_bound_ms"],
                mean=s["pooled"]["mean_lead_ms"],err_mean=float(np.nanmean(err)),err_sd=float(np.nanstd(err,ddof=1)),miss=int(np.isnan(err).sum()))
if __name__=="__main__":
    with Pool(8) as p: out=p.map(study,[(r,1000+k) for r in RISES for k in range(NS)])
    json.dump(out,open(OUT,"w")); print("done",OUT)
