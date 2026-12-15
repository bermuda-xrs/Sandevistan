import json, glob, numpy as np
from scipy import stats
F=(1.4,1.45,1.5,1.55,1.6,1.7)
def pci(k,T):  # exact Poisson 95% CI on rate per hour
    lo=stats.chi2.ppf(.025,2*k)/2/T if k else 0.; hi=stats.chi2.ppf(.975,2*k+2)/2/T; return lo,hi
print("noise level = post-baseline noise SD / baseline SD (threshold set on baseline)")
for f in sorted(glob.glob("r2/raw/noise_*.json")):
    d=json.load(open(f)); L=[e for l in d["logs"] for e in l]; T=d["hours_scanned"]
    above=[e for e in L if e[0]]; peaks=np.array([e[1] for e in L if not e[0]])
    print(f"\n{f}: level {d['level']} seed {d['seed']} hours {T:.1f}; hold-triggers {len(L)} ({len(L)/T:.3f}/h); above-thr at commit {len(above)}; max peak (decayed) {peaks.max() if peaks.size else float('nan'):.3f}; top5 {np.sort(peaks)[-5:].round(3)}")
    for fac in F:
        k=len(above)+int((peaks>=fac).sum()); lo,hi=pci(k,T)
        print(f"  factor {fac:4.2f}: accepted false onsets {k:4d} -> {k/T:.4f}/h  (95% CI {lo:.4f}-{hi:.4f}); per 1000 trials of 4 s (3 s scanned) {k/T*3/3600*1000:.3f}")
