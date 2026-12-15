"""SYNTHETIC: tables for powersim-results.md from raw/*.json."""
import json, glob, os, numpy as np
from scipy import stats
def cp(k,n): return (0.0 if k==0 else stats.beta.ppf(.025,k,n-k+1), 1.0 if k==n else stats.beta.ppf(.975,k+1,n-k))
def fmt(k,n): lo,hi=cp(k,n); return f"{k}/{n} = {k/n:.3f} ({lo:.3f}–{hi:.3f})"
def P(rs,key): return sum(r[key]["passed"] for r in rs), len(rs)
def rerr(rs,c):
    n=sum(r[c]["rerr_n"] for r in rs); s=sum(r[c]["rerr_sum"] for r in rs); ss=sum(r[c]["rerr_sumsq"] for r in rs)
    m=s/n; sd=np.sqrt((ss-n*m*m)/(n-1)); return m,sd,n,sum(r[c]["rfail"] for r in rs)
print("## Part 1: pass rate vs study size (true lead 74.67, smoothstep)")
for f in sorted(glob.glob("raw/p1_*.json"),key=lambda f:(int(f.split('_n')[1].split('_')[0].split('.')[0]),f)):
    D=json.load(open(f))
    for rise in sorted({r["rise"] for r in D}):
        rs=[r for r in D if r["rise"]==rise]; k,n=P(rs,"raw"); r0=rs[0]
        miss=np.mean([r['raw']['miss_frac'] for r in rs])
        print(f"{os.path.basename(f)} rise {rise:g} | {r0['nsub']}x3x{r0['ntr']} = {r0['nsub']*3*r0['ntr']} trials | pass {fmt(k,n)} | mean lead err {np.mean([r['err_mean'] for r in rs]):+.2f} | miss {miss:.4f} | max miss_frac {max(r['raw']['miss_frac'] for r in rs):.3f}")
print("\n## Part 2")
for f in sorted(glob.glob("raw/p2_*.json")):
    D=json.load(open(f))
    for rise in sorted({r["rise"] for r in D}):
        rs=[r for r in D if r["rise"]==rise]; k,n=P(rs,"raw")
        line=f"{os.path.basename(f)} rise {rise:g} | uncorrected {fmt(k,n)} err {np.mean([r['err_mean'] for r in rs]):+.2f}"
        for c in ("c40","c20","c80"):
            kc,nc=P(rs,c); m,sd,nn,fail=rerr(rs,c)
            line+=f" || {c}: {fmt(kc,nc)} corr-lead err {np.mean([r[c]['cerr_mean'] for r in rs]):+.2f} rise err {m:+.1f} SD {sd:.1f} (n {nn}, fail {fail})"
        print(line)
