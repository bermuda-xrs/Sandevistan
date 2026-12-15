"""Analytic nct power (one-sided t on subject means) under the design SD (8.91 ms) vs the SD the
EB/old-FC seed scheme actually generates (10.55 ms). Effect = 74.67-68.67 + mean detector bias."""
import numpy as np; from scipy import stats
def pw(eff,sd,n): df=n-1; return stats.nct.sf(stats.t.ppf(.95,df),df,eff/(sd/np.sqrt(n)))
det=2.9**2/30   # per-trial detector error SD ~2.9 ms (FC r3b err_sd), averaged over 30 trials
for lab,sd0 in (("design 8.91",np.sqrt(64+12+100/30)),("EB-scheme 10.55",np.sqrt(1.25**2*64+8+100/30))):
    sd=np.sqrt(sd0**2+det)
    for rise,b in ((10,-0.26),(20,-1.39)):
        e=6+b; ps=[pw(e,sd,n) for n in (16,24,32,48)]; need=next(n for n in range(2,200) if pw(e,sd,n)>=.8)
        print(f"{lab:16s} rise {rise}: power n16/24/32/48 = "+"/".join(f"{p:.3f}" for p in ps)+f"; n for 0.8 = {need}")
