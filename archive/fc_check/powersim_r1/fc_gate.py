"""Score FC trial pools with the project's LeadStats.summarize gate (main 504c035), plus an independent
re-implementation of the pooled t-bound gate that must agree. Correction: lead_c = lead - (-0.109*rise_est + 0.51).
Usage: python3 fc_gate.py <in.npz> <nsub_list,comma> <out.json>"""
import sys, os, json, numpy as np
from multiprocessing import Pool
from scipy import stats
HERE=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(HERE,"tree","src"))
from emg_onset_lead.harness import TrialResult
from emg_onset_lead.stats import LeadStats
GATE=68.67; CUTS=(20,40,80,120)
def own_gate(subj,sess,lead,nsub):
    ok=np.isfinite(lead); miss=1-ok.mean()
    sm=[]
    for i in range(nsub):
        ses=[lead[(subj==i)&(sess==j)&ok] for j in range(3)]
        ses=[v.mean() for v in ses if v.size]; sm.append(np.mean(ses))
    sm=np.array(sm); lb=sm.mean()-stats.t.ppf(.95,nsub-1)*sm.std(ddof=1)/np.sqrt(nsub)
    return bool(lb>GATE and miss<=0.10), float(lb)
def score(args):
    A,nsubs=args; out={}
    for n in nsubs:
        B=A[A[:,1]<n]; subj,sess,tr,true,meas=B[:,1],B[:,2],B[:,3],B[:,4],B[:,6]
        var={"raw":meas}
        for ci,c in enumerate(CUTS):
            re=B[:,7+ci]; fill=np.nanmedian(re) if np.isfinite(re).any() else 0.0
            re=np.where(np.isfinite(re),re,fill); var[f"c{c}"]=meas-(-0.109*re+0.51)
        for k,lead in var.items():
            res=[TrialResult(f"S{int(a)}",f"S{int(a)}-D{int(b)}",f"T{int(t)}",0.,0.,float(l),float(l)-GATE,float(tl))
                 for a,b,t,l,tl in zip(subj,sess,tr,lead,true)]
            s=LeadStats.summarize(res,n_boot=1,planned=(n,3)); p=bool(s["pass"]); lb=s["pooled"]["lower_bound_ms"]
            po,lbo=own_gate(subj,sess,lead,n); assert p==po and abs(lb-lbo)<1e-9,(n,k,p,po,lb,lbo)
            out[f"{n}_{k}"]=dict(passed=p,lb=lb,err=float(np.nanmean(lead-true)),miss=float(np.isnan(lead).mean()))
        for ci,c in enumerate(CUTS):
            e=B[:,7+ci]-RISE; out[f"{n}_rerr{c}"]=dict(sum=float(np.nansum(e)),sumsq=float(np.nansum(e**2)),n=int(np.isfinite(e).sum()),nfail=int(np.isnan(e).sum()))
    return out
if __name__=="__main__":
    Z=np.load(sys.argv[1]); A=Z["data"]; RISE=float(Z["rise"]); nsubs=[int(x) for x in sys.argv[2].split(",")]
    if os.environ.get("EBVAR")=="1":
        # Emulate the EB / old-FC seed-scheme defect (SeedSequence drops trailing zeros, so session-0
        # offset = 0.75 x subject offset). Regenerate this pool's own so/se, then shift session-0 trials
        # by (0.75*so - se0); measured lead shifted by the same amount (detector error assumed shift-invariant
        # in distribution; see shift_check.txt). Approximate emulation, not a re-simulation.
        tag=int(Z["tag"]); r=int(RISE)
        for row in range(A.shape[0]):
            if A[row,2]!=0: continue
            st,i=int(A[row,0]),int(A[row,1])
            so=np.random.default_rng([tag,r,st,i,99]).normal(0,8); se0=np.random.default_rng([tag,r,st,i,0,99]).normal(0,6)
            d=0.75*so-se0; A[row,4]+=d; A[row,6]+=d
    studies=[A[A[:,0]==s] for s in np.unique(A[:,0])]
    with Pool(int(os.environ.get("NPROC","8"))) as p: res=p.map(score,[(S,nsubs) for S in studies],chunksize=4)
    json.dump(dict(file=sys.argv[1],rise=RISE,base=float(Z["base"]),snr=float(Z["snr"]),tag=int(Z["tag"]),studies=res),open(sys.argv[3],"w"))
    print("done",sys.argv[3],len(res))
