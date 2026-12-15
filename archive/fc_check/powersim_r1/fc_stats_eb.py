"""FC stats on Engineer Bot's raw outputs (no simulation): CP CIs, one-sided binomial vs 0.05,
paired McNemar corrected vs uncorrected, interpolation of the 0.8 crossing with seed bootstrap."""
import json, numpy as np
from scipy import stats, optimize
RAW="/workspace/fc_check/powersim_r1/eb_scratch/raw"
def cp(k,n,a=.05): return (0.0 if k==0 else stats.beta.ppf(a/2,k,n-k+1), 1.0 if k==n else stats.beta.ppf(1-a/2,k+1,n-k))
def binom_gt(k,n,p0=.05): return stats.binomtest(k,n,p0,alternative="greater").pvalue
D={L:json.load(open(f"{RAW}/p2_L{L}.json")) for L in ("74.67","68.67")}
print("== EB false pass @68.67 (n=200), one-sided binomial H1: rate>0.05; Holm over 5 rises (corrected, 40 Hz)")
ps=[]
for rise in (10,20,30,40,80):
    rs=[r for r in D["68.67"] if r["rise"]==rise]; n=len(rs)
    for key in ("raw","c20","c40","c80"):
        k=sum(r[key]["passed"] for r in rs); lo,hi=cp(k,n); p=binom_gt(k,n)
        if key=="c40": ps.append((rise,p))
        print(f"rise {rise:2d} {key:4s} {k:3d}/{n} = {k/n:.3f}  CP95 [{lo:.3f},{hi:.3f}]  p(>0.05) = {p:.2e}")
    a=np.array([r["raw"]["passed"] for r in rs]); b=np.array([r["c40"]["passed"] for r in rs])
    n01=int((~a&b).sum()); n10=int((a&~b).sum())
    print(f"          paired: corr-only passes {n01}, uncorr-only {n10}, exact McNemar p = {stats.binomtest(n01,n01+n10,.5).pvalue if n01+n10 else 1:.2e}")
ps.sort(key=lambda x:x[1]); m=len(ps)
print("Holm (c40):",[(r,round(min(1,p*(m-i)),4)) for i,(r,p) in enumerate(ps)])
# interpolation
print("\n== 0.8 crossing (EB data)")
P1={n:json.load(open(f"{RAW}/p1_n{n}.json")) for n in (16,32,48)}
def fit_probit(ns,ks,N):
    x=np.sqrt(ns)
    def nll(b):
        p=np.clip(stats.norm.cdf(b[0]+b[1]*x),1e-9,1-1e-9); return -np.sum(ks*np.log(p)+(N-ks)*np.log(1-p))
    b=optimize.minimize(nll,[-3,1],method="Nelder-Mead",options=dict(xatol=1e-8,fatol=1e-10,maxiter=5000)).x
    return b,((stats.norm.ppf(.8)-b[0])/b[1])**2
rng=np.random.default_rng(12345)
for rise in (10,20):
    tabs={n:{r["seed"]:r["raw"]["passed"] for r in P1[n] if r["rise"]==rise} for n in P1}
    seeds=sorted(tabs[16]); M=np.array([[tabs[n][s] for n in (16,32,48)] for s in seeds],float); N=len(seeds)
    ks=M.sum(0); ns=np.array([16,32,48.])
    b,x3=fit_probit(ns,ks,N); b2,x2=fit_probit(ns[:2],ks[:2],N)
    p=ks/N; lin=16+16*(.8-p[0])/(p[1]-p[0])
    # nonparametric bootstrap over seeds (keeps the nesting correlation)
    bs3=[];bslin=[]
    for _ in range(2000):
        idx=rng.integers(0,N,N); kk=M[idx].sum(0); pp=kk/N
        bs3.append(fit_probit(ns,kk,N)[1])
        bslin.append(16+16*(.8-pp[0])/(pp[1]-pp[0]) if pp[1]>pp[0] else np.nan)
    q=lambda v:np.nanpercentile(v,[2.5,97.5])
    print(f"rise {rise}: k={ks.astype(int)}  probit-sqrt 3pt fit: pred {np.round(stats.norm.cdf(b[0]+b[1]*np.sqrt(ns)),3)}, crossing {x3:.1f} subj, 95% seed-bootstrap [{q(bs3)[0]:.1f},{q(bs3)[1]:.1f}]")
    print(f"         2pt probit-sqrt {x2:.1f}; 2pt linear {lin:.1f} subj, bootstrap 95% [{q(bslin)[0]:.1f},{q(bslin)[1]:.1f}]")
    # 3pt goodness of fit
    pred=stats.norm.cdf(b[0]+b[1]*np.sqrt(ns)); chi=np.sum((ks-N*pred)**2/(N*pred*(1-pred)))
    print(f"         3pt probit chi2 (1 df) = {chi:.2f}, p = {stats.chi2.sf(chi,1):.3f}")
# FC 16-subject baseline vs EB
print("\n== FC 40-study baseline vs EB 200")
for rise,kf in ((10,26),(20,19)):
    rs=[r for r in D["74.67"] if r["rise"]==rise]; k=sum(r["raw"]["passed"] for r in rs)
    k_ext=sum(r["raw"]["passed"] for r in rs if r["seed"]>=1040)
    print(f"rise {rise}: FC {kf}/40={kf/40:.3f} CP{np.round(cp(kf,40),3)}; EB {k}/200={k/200:.3f} CP{np.round(cp(k,200),3)}; EB seeds 1040-1199 only: {k_ext}/160={k_ext/160:.3f}; Fisher p(FC 40 vs EB new 160)={stats.fisher_exact([[kf,40-kf],[k_ext,160-k_ext]])[1]:.3f}")
