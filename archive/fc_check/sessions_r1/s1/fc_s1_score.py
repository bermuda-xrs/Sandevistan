"""FC independent scorer of the author's raw npz (own pooled t-bound gate, own correction, own CP/probit/bootstrap).
Does not import row12_power_sim.py. Gate: subject means of session means of detected trials; LB = mean - t.95*sd/sqrt(n)
> 68.67 and missed fraction <= 0.10 (LeadStats semantics, planned shape = simulated)."""
import numpy as np, glob, json
from scipy import stats, optimize
from multiprocessing import Pool
GATE=68.67; CUTS=(20,40,80); RISES=(10,20,30,40,80); NG=tuple(range(16,49,4))
def gate(lead,n):
    L=lead[:n]; ok=np.isfinite(L); miss=1-ok.mean()
    with np.errstate(invalid="ignore"):
        sess=np.nansum(np.where(ok,L,0),axis=2)/ok.sum(axis=2)        # (n,3) session means
    sm=np.nanmean(sess,axis=1)
    lb=sm.mean()-stats.t.ppf(.95,n-1)*sm.std(ddof=1)/np.sqrt(n)
    return bool(lb>GATE and miss<=0.10), float(lb)
def one(Z):
    off=Z["so"][:,None,None]+Z["se"][:,:,None]+Z["eps"]; o={}
    for r in (10,20):
        for n in NG: o[f"pw_r{r}_n{n}"]=gate(Z[f"lead_r{r}_L74.67"],n)[0]
    for r in RISES:
        for L in (74.67,68.67):
            ld=Z[f"lead_r{r}_L{L}"][:16]; tr=(L+off)[:16]; o[f"raw_r{r}_L{L}"],o[f"lb_raw_r{r}_L{L}"]=gate(ld,16)
            o[f"err_r{r}_L{L}"]=float(np.nanmean(ld-tr))
            for ci,c in enumerate(CUTS):
                re=Z[f"rest_r{r}"][:16][...,ci]; re=np.where(np.isfinite(re),re,np.nanmedian(re))
                lc=ld-(-0.109*re+0.51); o[f"c{c}_r{r}_L{L}"],o[f"lb_c{c}_r{r}_L{L}"]=gate(lc,16); o[f"cerr{c}_r{r}_L{L}"]=float(np.nanmean(lc-tr))
        for ci,c in enumerate(CUTS):
            e=Z[f"rest_r{r}"][:16][...,ci]-r; o[f"rerr{c}_r{r}"]=(float(np.nansum(e)),float(np.nansum(e*e)),int(np.isfinite(e).sum()))
    return o
if __name__=="__main__":
    per=[]
    for f in sorted(glob.glob("/workspace/powersim/fix/raw/raw_*.npz")):
        Z=dict(np.load(f)); per+=[{k:v[i] for k,v in Z.items() if k!="studies"}|{"study":int(Z["studies"][i])} for i in range(len(Z["studies"]))]
    with Pool(6) as p: S=p.map(one,per,chunksize=4)
    ids=[q["study"] for q in per]; assert sorted(ids)==list(range(250))
    for s,i in zip(S,ids): s["study"]=i
    json.dump(S,open("fc_s1_scored.json","w")); print("scored",len(S))
