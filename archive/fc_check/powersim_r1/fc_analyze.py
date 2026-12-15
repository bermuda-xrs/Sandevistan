"""Build FC tables from scored/*.json (SYNTHETIC). CP CIs, one-sided binomial vs 0.05, Holm,
probit-in-sqrt(n) crossing with study-bootstrap CI, rise-estimate error, sensitivity."""
import json, os, glob, numpy as np
from scipy import stats, optimize
os.chdir(os.path.dirname(os.path.abspath(__file__)))
def cp(k,n): return (0.0 if k==0 else stats.beta.ppf(.025,k,n-k+1), 1.0 if k==n else stats.beta.ppf(.975,k+1,n-k))
def f(k,n): lo,hi=cp(k,n); return f"{k}/{n} = {k/n:.3f} ({lo:.3f}–{hi:.3f})"
def ld(p): return json.load(open(p))["studies"] if os.path.exists(p) else None
def K(S,key): return sum(s[key]["passed"] for s in S), len(S)
def rerr(S,n,c):
    N=sum(s[f"{n}_rerr{c}"]["n"] for s in S); sm=sum(s[f"{n}_rerr{c}"]["sum"] for s in S); ss=sum(s[f"{n}_rerr{c}"]["sumsq"] for s in S)
    m=sm/N; return m,np.sqrt((ss-N*m*m)/(N-1)),sum(s[f"{n}_rerr{c}"]["nfail"] for s in S)
def merr(S,key): return np.mean([s[key]["err"] for s in S])
L=[]; p=L.append; CUTS=(20,40,80,120)
p("# FC tables (SYNTHETIC, design-correct generator, Sandevistan main 504c035 harness + LeadStats gate)\n")
# ---- Part 1
NS=(16,20,24,28,32,36,40,44,48)
def fitx(ns,ks,N):
    x=np.sqrt(np.array(ns,float))
    def nll(b):
        q=np.clip(stats.norm.cdf(b[0]+b[1]*x),1e-12,1-1e-12); return -np.sum(ks*np.log(q)+(N-ks)*np.log(1-q))
    b=optimize.minimize(nll,[-3,1],method="Nelder-Mead",options=dict(xatol=1e-9,fatol=1e-11,maxiter=8000)).x
    return ((stats.norm.ppf(.8)-b[0])/b[1])**2, b
rng=np.random.default_rng(2026)
for tagname,prefix in (("design-correct",""),("EB seed-scheme variance emulated","ebvar_")):
    p(f"## Part 1 — pass rate vs subjects, true 74.67, gate 68.67 ({tagname})\n")
    p("| Rise | "+" | ".join(f"{n} subj" for n in NS)+" |"); p("|---|"+"---|"*len(NS))
    for rise in (10,20):
        S=ld(f"scored/{prefix}pw48_r{rise}.json")
        if S is None: p(f"| {rise} ms | (missing) |"); continue
        M=np.array([[s[f"{n}_raw"]["passed"] for n in NS] for s in S],float); N=len(S)
        p(f"| {rise} ms | "+" | ".join(f(int(k),N) for k in M.sum(0))+" |")
        x,b=fitx(NS,M.sum(0),N); x3,_=fitx((16,32,48),M[:,[0,4,8]].sum(0),N)
        bs=[fitx(NS,M[rng.integers(0,N,N)].sum(0),N)[0] for _ in range(1000)]
        bs3=[fitx((16,32,48),M[rng.integers(0,N,N)][:,[0,4,8]].sum(0),N)[0] for _ in range(1000)]
        pk=M.sum(0)/N; i=np.argmax(pk>=.8); lin=NS[i-1]+(NS[i]-NS[i-1])*(.8-pk[i-1])/(pk[i]-pk[i-1]) if i>0 else float('nan')
        L.insert(len(L),f"\n  - {rise} ms crossing of 0.8: probit-sqrt(n) on all 9 points = {x:.1f} subj (study-bootstrap 95% {np.percentile(bs,2.5):.1f}–{np.percentile(bs,97.5):.1f}); 3-point (16/32/48) fit = {x3:.1f} ({np.percentile(bs3,2.5):.1f}–{np.percentile(bs3,97.5):.1f}); linear between bracketing grid points = {lin:.1f}\n")
    p("")
# ---- Part 2
for title,pre,lab in (("Power at true 74.67 (row 12), 16x3x10","pw","Power"),("False pass at true 68.67, 16x3x10 (nominal 0.05)","fp","False pass")):
    for tagname,prefix in (("design-correct",""),("EB-variance emulated","ebvar_")):
        p(f"## {title} — {tagname}\n")
        p(f"| Rise | Uncorrected | err (ms) | "+" | ".join(f"Corrected {c} Hz" for c in CUTS)+" | corr. err 40 Hz (ms) | rise-est err 40 Hz mean±SD (ms) | one-sided binom p(>0.05), uncorr / 40 Hz |")
        p("|---|---|---|"+"---|"*len(CUTS)+"---|---|---|")
        for rise in (10,20,30,40,80):
            fn=f"scored/{prefix}pw48_r{rise}.json" if (pre=="pw" and rise in (10,20)) else f"scored/{prefix}{pre}{'16' if pre=='pw' else ''}_r{rise}.json"
            S=ld(fn)
            if S is None: p(f"| {rise} ms | (missing {fn}) |"); continue
            k,N=K(S,"16_raw"); cells=[f(*K(S,f"16_c{c}")) for c in CUTS]; m,sd,nf=rerr(S,16,40)
            k40,_=K(S,"16_c40")
            pv=f"{stats.binomtest(k,N,.05,alternative='greater').pvalue:.2g} / {stats.binomtest(k40,N,.05,alternative='greater').pvalue:.2g}" if pre=="fp" else "—"
            p(f"| {rise} ms | {f(k,N)} | {merr(S,'16_raw'):+.2f} | "+" | ".join(cells)+f" | {merr(S,'16_c40'):+.2f} | {m:+.1f} ± {sd:.1f} (fail {nf}) | {pv} |")
        p("")
# rise-estimate error all cutoffs
p("## Rise-estimate error (est − true), pooled over all trials of the FP pool, mean ± SD (ms)\n")
p("| Rise | "+" | ".join(f"{c} Hz" for c in CUTS)+" |"); p("|---|"+"---|"*len(CUTS))
for rise in (10,20,30,40,80):
    S=ld(f"scored/fp_r{rise}.json")
    if S: p(f"| {rise} ms | "+" | ".join("%+.1f ± %.1f"%rerr(S,16,c)[:2] for c in CUTS)+" |")
p("")
# sensitivity
p("## Sensitivity (false pass at 68.67, 16x3x10, design-correct)\n")
p("| Run | Rise | Uncorrected | "+" | ".join(f"Corr {c} Hz" for c in CUTS)+" | rise-est err 40 Hz |"); p("|---|---|---|"+"---|"*len(CUTS)+"---|")
for lab,pre in (("SNR 5·U(0.7,1.3)","fp_snr5"),("seed set B (tag 780)","fp_seedB")):
    for rise in (10,20):
        S=ld(f"scored/{pre}_r{rise}.json")
        if S: p(f"| {lab} | {rise} ms | {f(*K(S,'16_raw'))} | "+" | ".join(f(*K(S,f'16_c{c}')) for c in CUTS)+" | %+.1f ± %.1f |"%rerr(S,16,40)[:2])
# pooled FP over seeds A+B at 10/20
p("")
for rise in (10,20):
    A=ld(f"scored/fp_r{rise}.json"); B=ld(f"scored/fp_seedB_r{rise}.json")
    if A and B:
        S=A+B; p(f"- Pooled seed sets A+B, {rise} ms: uncorrected {f(*K(S,'16_raw'))}; corrected 40 Hz {f(*K(S,'16_c40'))}; 80 Hz {f(*K(S,'16_c80'))}; 120 Hz {f(*K(S,'16_c120'))}")
open("fc_tables.md","w").write("\n".join(L)+"\n"); print("\n".join(L))
