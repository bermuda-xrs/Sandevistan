"""FC analysis: per-study agreement with author's scored.json, recomputed tables, crossings+CI,
binomial tests, Fisher vs FC powersim_r1 outputs, LB comparison at 30 ms corrected."""
import json, numpy as np
from scipy import stats, optimize
F=json.load(open("fc_s1_scored.json")); F={s["study"]:s for s in F}
A=json.load(open("/workspace/powersim/fix/scored.json")); AS={s["study"]:s for s in A["studies"]}
keys=[k for k in AS[0] if isinstance(AS[0][k],bool)]
mism={k:sum(F[i][k]!=AS[i][k] for i in range(250)) for k in keys}
print(f"pass/fail keys compared: {len(keys)} x 250 studies; total mismatches {sum(mism.values())}", {k:v for k,v in mism.items() if v})
errd=max(abs(F[i][k]-AS[i][k]) for i in range(250) for k in AS[0] if k.startswith(("err_","cerr")))
print(f"max |diff| mean lead err / corrected err: {errd:.2e}")
def cp(k,n): return (0.0 if k==0 else stats.beta.ppf(.025,k,n-k+1), 1.0 if k==n else stats.beta.ppf(.975,k+1,n-k))
def f(k,n): lo,hi=cp(k,n); return f"{k}/{n}={k/n:.3f} ({lo:.3f}-{hi:.3f})"
S=[F[i] for i in range(250)]; N=250
NG=tuple(range(16,49,4))
def fit(ns,ks,N):
    x=np.sqrt(np.array(ns,float))
    nll=lambda b:-np.sum(ks*np.log(np.clip(stats.norm.cdf(b[0]+b[1]*x),1e-12,1-1e-12))+(N-ks)*np.log(np.clip(1-stats.norm.cdf(b[0]+b[1]*x),1e-12,1)))
    b=optimize.minimize(nll,[-3,1],method="Nelder-Mead",options=dict(xatol=1e-9,fatol=1e-11,maxiter=8000)).x
    return ((stats.norm.ppf(.8)-b[0])/b[1])**2,b
rng=np.random.default_rng(777)
print("\n== Power vs subjects (true 74.67)")
for r in (10,20):
    M=np.array([[s[f"pw_r{r}_n{n}"] for n in NG] for s in S],float); ks=M.sum(0)
    print(f"r{r}: "+"  ".join(f"{n}:{int(k)}" for n,k in zip(NG,ks)))
    x,b=fit(NG,ks,N); bs=[fit(NG,M[rng.integers(0,N,N)].sum(0),N)[0] for _ in range(2000)]
    # logit-in-n alternative form
    xs=np.array(NG,float); nll=lambda c:-np.sum(ks*np.log(np.clip(1/(1+np.exp(-(c[0]+c[1]*xs))),1e-12,1))+(N-ks)*np.log(np.clip(1-1/(1+np.exp(-(c[0]+c[1]*xs))),1e-12,1)))
    c=optimize.minimize(nll,[-1,.2],method="Nelder-Mead").x; xl=(np.log(4)-c[0])/c[1]
    print(f"   0.8 crossing probit-sqrt(n): {x:.2f} subj, 95% study-bootstrap [{np.percentile(bs,2.5):.2f},{np.percentile(bs,97.5):.2f}]; alt logit-in-n: {xl:.2f}; first grid point already >=0.8: {ks[0]/N>=.8}")
print("\n== Five-row baseline + corrected (16x3x10)")
for r in (10,20,30,40,80):
    kp=sum(s[f"raw_r{r}_L74.67"] for s in S); kf=sum(s[f"raw_r{r}_L68.67"] for s in S)
    kpc=sum(s[f"c40_r{r}_L74.67"] for s in S); kfc=sum(s[f"c40_r{r}_L68.67"] for s in S)
    t=np.array([s[f"rerr40_r{r}"] for s in S],float).sum(0); m=t[0]/t[2]; sd=np.sqrt((t[1]-t[2]*m*m)/(t[2]-1))
    pb=lambda k:stats.binomtest(k,N,.05,alternative="greater").pvalue
    print(f"r{r}: power {f(kp,N)} | FP {f(kf,N)} p={pb(kf):.2g} | err {np.mean([s[f'err_r{r}_L74.67'] for s in S]):+.2f} | corr power {f(kpc,N)} | corr FP {f(kfc,N)} p={pb(kfc):.2g} | cerr {np.mean([s[f'cerr40_r{r}_L74.67'] for s in S]):+.2f} | rise err {m:+.1f}±{sd:.1f}")
    print("      cutoffs (power/FP): "+"; ".join(f"{c} Hz {sum(s[f'c{c}_r{r}_L74.67'] for s in S)}/{sum(s[f'c{c}_r{r}_L68.67'] for s in S)}" for c in (20,40,80)))
# Holm over 5 primary FP p
ps=sorted([(r,stats.binomtest(sum(s[f'c40_r{r}_L68.67'] for s in S),N,.05,alternative='greater').pvalue) for r in (10,20,30,40,80)],key=lambda x:x[1])
print("Holm-adjusted corrected FP p:",[(r,round(min(1,p*(5-i)),4)) for i,(r,p) in enumerate(ps)])
print("\n== Fisher vs FC powersim_r1 (two-sided)")
R1="/workspace/fc_check/powersim_r1/scored/"
def ld(p): return json.load(open(R1+p))["studies"]
rows=[]
for r in (10,20,30,40,80):
    pw=ld(f"pw48_r{r}.json") if r in (10,20) else ld(f"pw16_r{r}.json"); fp=ld(f"fp_r{r}.json")
    for lab,FC,key_fc,key_a in (("power raw",pw,"16_raw",f"raw_r{r}_L74.67"),("power c40",pw,"16_c40",f"c40_r{r}_L74.67"),
                                ("FP raw",fp,"16_raw",f"raw_r{r}_L68.67"),("FP c40",fp,"16_c40",f"c40_r{r}_L68.67")):
        a=sum(s[key_a] for s in S); b=sum(s[key_fc]["passed"] for s in FC); nb=len(FC)
        p=stats.fisher_exact([[a,N-a],[b,nb-b]])[1]; rows.append((lab,r,a,b,nb,p))
for lab,r,a,b,nb,p in rows: print(f"{lab:10s} r{r}: author {a}/250  FC {b}/{nb}  p={p:.4f}")
unc=[p for lab,r,a,b,nb,p in rows if lab in("power raw","FP raw","FP c40")]
print(f"min p over uncorrected power + all FP cells (15): {min(unc):.4f}; min over all 20: {min(p for *_,p in rows):.4f}; count p<0.05: {sum(p<.05 for *_,p in rows)}; Bonferroni 0.05/20={0.05/20}")
# LB comparison at 30 ms corrected, author vs FC
lbA=np.array([s["lb_c40_r30_L74.67"] for s in S]); lbF=np.array([s["16_c40"]["lb"] for s in ld("pw16_r30.json")])
print(f"\n30 ms corrected LB: author mean {lbA.mean():.3f} sd {lbA.std(ddof=1):.3f}; FC mean {lbF.mean():.3f} sd {lbF.std(ddof=1):.3f}; Welch p={stats.ttest_ind(lbA,lbF,equal_var=False).pvalue:.3f}; KS p={stats.ks_2samp(lbA,lbF).pvalue:.3f}")
lbA=np.array([s["lb_raw_r30_L74.67"] for s in S]); lbF=np.array([s["16_raw"]["lb"] for s in ld("pw16_r30.json")])
print(f"30 ms raw LB: author mean {lbA.mean():.3f} sd {lbA.std(ddof=1):.3f}; FC mean {lbF.mean():.3f} sd {lbF.std(ddof=1):.3f}; Welch p={stats.ttest_ind(lbA,lbF,equal_var=False).pvalue:.3f}")
