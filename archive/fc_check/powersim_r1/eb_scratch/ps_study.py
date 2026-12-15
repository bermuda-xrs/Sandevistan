"""SYNTHETIC power sim (no real data). Reuses FC's fc4_study.py generator (row-12 setup:
smoothstep EMG burst, SNR 15*U(0.7,1.3), subject/session/trial SD 8/6/10 ms, min-jerk 60 deg
0.5 s angle) and the project's Harness.run + LeadStats.summarize at main 67c4845
(short_burst_peak 1.6 default, gate 68.67 ms). Nothing in the tree is modified.

Per study it records the pooled lower bound uncorrected and bias-corrected
(bias = -0.109*rise_est + 0.51 ms, lead_corrected = lead - bias), where rise_est is each
trial's own 10-90% envelope rise (zero-phase band-pass 20-450 Hz, rectify, zero-phase
2nd-order low-pass at FC Hz), divided by 0.608 (smoothstep 10-90% fraction), never using
the detected onset. Cutoffs 20/40/80 Hz are all stored; 40 Hz is primary.

Usage: python3 ps_study.py <tree> <true_lead_ms> <rises_ms,comma> <n_subjects> <n_trials_per_session>
       <n_studies> <seed0> <out.json> [shape=smooth|linear] [nproc=8]"""
import sys, os, json, dataclasses, numpy as np
from multiprocessing import Pool
from scipy import signal
TREE=sys.argv[1]; TRUE=float(sys.argv[2]); RISES=[float(x)/1e3 for x in sys.argv[3].split(",")]
NSUB=int(sys.argv[4]); NTR=int(sys.argv[5]); NS=int(sys.argv[6]); SEED0=int(sys.argv[7]); OUT=sys.argv[8]
SHAPE=sys.argv[9] if len(sys.argv)>9 else "smooth"; NPROC=int(sys.argv[10]) if len(sys.argv)>10 else 8
sys.path.insert(0, os.path.join(TREE,"src"))
from emg_onset_lead.sources import Trial
from emg_onset_lead.harness import Harness
from emg_onset_lead.stats import LeadStats
from emg_onset_lead.detect import EmgParams
assert EmgParams().short_burst_peak==1.6
FE,FI=2000.,150.; GATE=68.67; NSESS=3
CUTS=(20,40,80); FRAC=0.608 if SHAPE=="smooth" else 0.8   # 10-90% span as a fraction of the full rise
BP=signal.butter(2,[20,450],btype="bandpass",fs=FE,output="sos")
LP={c:signal.butter(2,c,btype="lowpass",fs=FE,output="sos") for c in CUTS}
def mj(s): s=np.clip(s,0,1); return s**3*(10-15*s+6*s*s)
def rise_est(emg):
    rect=np.abs(signal.sosfiltfilt(BP,emg)); out={}
    for c in CUTS:
        e=signal.sosfiltfilt(LP[c],rect)
        base=np.median(e[int(.3*FE):int(1.3*FE)]); top=np.median(e[-int(1.0*FE):])  # fixed windows, no onset
        lo=base+.1*(top-base); hi=base+.9*(top-base)
        above=np.flatnonzero(e>=hi)
        if top<=base or above.size==0: out[c]=float("nan"); continue
        i90=above[0]; below=np.flatnonzero(e[:i90]<=lo)
        out[c]=float("nan") if below.size==0 else (i90-below[-1])/FE*1e3/FRAC
    return out
class Src:
    def __init__(s,rise,seed): s.rise=rise; s.seed=seed; s.rest={}
    def __iter__(s):
        for i in range(NSUB):
            so=np.random.default_rng([s.seed,i]).normal(0,8)
            for j in range(NSESS):
                r2=np.random.default_rng([s.seed,i,j]); se=r2.normal(0,6); g=r2.uniform(.7,1.3)
                for k in range(NTR):
                    rng=np.random.default_rng([s.seed,i,j,k+1])
                    lead=TRUE+so+se+rng.normal(0,10); ton=rng.uniform(1.5,2.5); tm=ton+lead/1e3
                    te=np.arange(int(4*FE))/FE; r=np.clip((te-ton)/s.rise,0,1)
                    if SHAPE=="smooth": r=r*r*(3-2*r)
                    emg=(1+(15*g-1)*r)*rng.normal(0,1,te.size)
                    ti=np.arange(int(4*FI))/FI; ang=20+60*mj((ti-tm)/.5)+rng.normal(0,.3,ti.size)
                    s.rest[(f"S{i}",f"S{i}-D{j}",f"T{k}")]=rise_est(emg)
                    yield Trial(f"S{i}",f"S{i}-D{j}",f"T{k}",FE,emg,FI,ang,{"true_lead_ms":lead})
def summ(res):
    s=LeadStats.summarize(res,n_boot=1,planned=(NSUB,NSESS))  # planned shape = simulated shape (shape gate not under test)
    p=s["pooled"]; return dict(lb=p["lower_bound_ms"],mean=p["mean_lead_ms"],req=p["required_ms"],
        miss_frac=p["miss_fraction"],passed=bool(s["pass"]))
def study(a):
    rise,seed=a; src=Src(rise,seed); res=Harness.run(src)
    out=dict(rise=rise*1e3,seed=seed,true=TRUE,nsub=NSUB,ntr=NTR,shape=SHAPE,raw=summ(res))
    err=np.array([r.lead_ms-r.true_lead_ms for r in res],float)
    out["err_mean"]=float(np.nanmean(err)); out["miss"]=int(np.isnan(err).sum())
    for c in CUTS:
        re=np.array([src.rest[(r.subject_id,r.session_id,r.trial_id)][c] for r in res])
        # trials whose rise estimate failed: use the median of that study's valid estimates
        nfail=int(np.isnan(re).sum()); fill=float(np.nanmedian(re)) if nfail<re.size else 0.0
        ref=np.where(np.isnan(re),fill,re)
        bias=-0.109*ref+0.51
        cres=[dataclasses.replace(r,lead_ms=r.lead_ms-b) for r,b in zip(res,bias)]
        out[f"c{c}"]=summ(cres); ee=re-rise*1e3
        out[f"c{c}"].update(rerr_mean=float(np.nanmean(ee)),rerr_sd=float(np.nanstd(ee,ddof=1)),
                            rerr_sumsq=float(np.nansum(ee**2)),rerr_sum=float(np.nansum(ee)),rerr_n=int(np.isfinite(ee).sum()),
                            rfail=nfail,cerr_mean=float(np.nanmean(err+0.109*ref-0.51)))
    return out
if __name__=="__main__":
    jobs=[(r,SEED0+k) for r in RISES for k in range(NS)]
    with Pool(NPROC) as p: out=p.map(study,jobs,chunksize=1)
    json.dump(out,open(OUT,"w")); print("done",OUT,len(out))
