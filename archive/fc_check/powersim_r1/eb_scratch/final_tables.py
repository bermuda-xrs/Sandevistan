"""SYNTHETIC: final markdown tables from raw/*.json (no simulation). Output: final_tables.md"""
import json, numpy as np
from scipy import stats
def cp(k,n): return (0.0 if k==0 else stats.beta.ppf(.025,k,n-k+1), 1.0 if k==n else stats.beta.ppf(.975,k+1,n-k))
def f(k,n): lo,hi=cp(k,n); return f"{k}/{n} = {k/n:.3f} ({lo:.3f}–{hi:.3f})"
def P(rs,key): return sum(r[key]["passed"] for r in rs), len(rs)
def rerr(rs,c):
    n=sum(r[c]["rerr_n"] for r in rs); s=sum(r[c]["rerr_sum"] for r in rs); ss=sum(r[c]["rerr_sumsq"] for r in rs)
    m=s/n; return m, np.sqrt((ss-n*m*m)/(n-1))
L=[]; p=L.append
p("### Table 1 (SYNTHETIC). Pass rate vs trials per study, true lead 74.67 ms, gate 68.67 ms, 1.6x, smoothstep")
p("| Rise | Subjects x sessions x trials | Trials/study | Multiple | Pass rate (95% CP) | Mean lead error (ms) |"); p("|---|---|---|---|---|---|")
pts={}
for rise in (10,20):
    for n in (16,32,48):
        rs=[r for r in json.load(open(f"raw/p1_n{n}.json")) if r["rise"]==rise]; k,N=P(rs,"raw")
        pts.setdefault(rise,[]).append((n,k/N))
        p(f"| {rise} ms | {n} x 3 x 10 | {n*30} | {n//16}x | {f(k,N)} | {np.mean([r['err_mean'] for r in rs]):+.2f} |")
p(""); p("**Interpolated** subjects for 0.8 pass rate (between the 16- and 32-subject points; not simulated):"); p("")
p("| Rise | Linear in subjects | Probit in sqrt(subjects) | Trials/study (x 3 x 10) |"); p("|---|---|---|---|")
for rise,v in pts.items():
    (n1,p1),(n2,p2)=v[0],v[1]
    lin=n1+(n2-n1)*(0.8-p1)/(p2-p1)
    z1,z2,z=stats.norm.ppf(p1),stats.norm.ppf(p2),stats.norm.ppf(.8)
    s=np.sqrt(n1)+(np.sqrt(n2)-np.sqrt(n1))*(z-z1)/(z2-z1); pr=s*s
    p(f"| {rise} ms | {lin:.1f} → {int(np.ceil(lin))} subjects | {pr:.1f} → {int(np.ceil(pr))} subjects | ~{int(np.ceil(min(lin,pr)))*30}–{int(np.ceil(max(lin,pr)))*30} (interpolated) |")
D={L_:json.load(open(f"raw/p2_L{L_}.json")) for L_ in ("74.67","68.67")}
for title,Lk,lab in (("Table 2 (SYNTHETIC). Power, true lead 74.67 ms (row 12), 16x3x10, 200 studies/cell","74.67","Power"),
                     ("Table 3 (SYNTHETIC). False-pass rate, true lead exactly 68.67 ms, 16x3x10, 200 studies/cell (nominal 0.05)","68.67","False pass")):
    p(""); p("### "+title)
    p(f"| Rise | {lab} uncorrected (CP) | Mean lead err uncorr. (ms) | {lab} corrected, 40 Hz env. — primary (CP) | Mean lead err corr. (ms) | Rise-est error mean ± SD (ms) |")
    p("|---|---|---|---|---|---|")
    for rise in (10,20,30,40,80):
        rs=[r for r in D[Lk] if r["rise"]==rise]; k,N=P(rs,"raw"); kc,_=P(rs,"c40"); m,sd=rerr(rs,"c40")
        p(f"| {rise} ms | {f(k,N)} | {np.mean([r['err_mean'] for r in rs]):+.2f} | {f(kc,N)} | {np.mean([r['c40']['cerr_mean'] for r in rs]):+.2f} | {m:+.1f} ± {sd:.1f} |")
p(""); p("### Table 4 (SYNTHETIC). Sensitivity: envelope low-pass cutoff for the 10-90% rise estimate (same studies)")
p("| Rise | Cutoff | Power @74.67 corrected | False pass @68.67 corrected | Rise-est error mean ± SD (ms) | Mean corrected lead err (ms) |"); p("|---|---|---|---|---|---|")
for rise in (10,20,30,40,80):
    for c in ("c20","c40","c80"):
        a=[r for r in D["74.67"] if r["rise"]==rise]; b=[r for r in D["68.67"] if r["rise"]==rise]
        ka,N=P(a,c); kb,_=P(b,c); m,sd=rerr(a,c)
        p(f"| {rise} ms | {c[1:]} Hz | {f(ka,N)} | {f(kb,N)} | {m:+.1f} ± {sd:.1f} | {np.mean([r[c]['cerr_mean'] for r in a]):+.2f} |")
fails=sum(r[c]["rfail"] for d in D.values() for r in d for c in ("c20","c40","c80"))
miss=max(r["raw"]["miss_frac"] for d in D.values() for r in d)
p(""); p(f"Rise-estimate failures (NaN, filled with the study median): {fails}. Max per-study missed-trial fraction in Part 2: {miss:.4f}.")
open("final_tables.md","w").write("\n".join(L)+"\n"); print("\n".join(L))
