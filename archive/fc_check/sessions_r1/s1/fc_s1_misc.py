"""FC: outlier counts and analytic nct power from the author's raw (independent)."""
import numpy as np, glob
from scipy import stats
raw=[dict(np.load(f)) for f in sorted(glob.glob("/workspace/powersim/fix/raw/raw_*.npz"))]
cat=lambda k: np.concatenate([z[k] for z in raw])
off=cat("so")[:,:,None,None]+cat("se")[:,:,:,None]+cat("eps")
for r in (10,20):
    e=cat(f"lead_r{r}_L74.67")-74.67-off; fin=np.isfinite(e)
    big=np.argwhere(fin & (np.abs(np.nan_to_num(e))>20))
    ef=e[fin]; q=np.percentile(ef,[25,75])
    print(f"r{r}: trials {e.size}, NaN {int((~fin).sum())}, detected {int(fin.sum())}, |err|>20ms {len(big)} (min err {ef.min():.1f}), mean err {ef.mean():+.3f}, SD {ef.std(ddof=1):.2f}, IQR/1.349 {(q[1]-q[0])/1.349:.2f}")
    sd0=np.sqrt(64+36/3+100/30); 
    for lab,sde in (("SD incl outliers",ef.std(ddof=1)),("robust SD",(q[1]-q[0])/1.349)):
        sd=np.sqrt(sd0**2+sde**2/30); eff=6+ef.mean()
        pw=lambda n: stats.nct.sf(stats.t.ppf(.95,n-1),n-1,eff/(sd/np.sqrt(n)))
        need=next(n for n in range(2,300) if pw(n)>=.8)
        print(f"   analytic ({lab} {sde:.2f}): subj-mean SD {sd:.3f}; power 16/24/32/48 = {[round(pw(n),3) for n in (16,24,32,48)]}; n(0.8)={need}")
# study-mean offset at n=16 (chance shift claim +0.20 ms)
m16=off[:,:16].mean(axis=(1,2,3)); print(f"mean of 16-subject study-mean offset {m16.mean():+.3f} ms, SE {m16.std(ddof=1)/np.sqrt(len(m16)):.3f}, z {m16.mean()/(m16.std(ddof=1)/np.sqrt(len(m16))):+.2f}")
