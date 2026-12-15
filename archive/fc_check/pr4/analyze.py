import json, numpy as np, re
from scipy import stats
def L(n,t): return json.load(open(f"raw/{n}_{t}.json"))
def st(x):
    x=np.array([v for v in x if v is not None],float); n=x.size
    if n<2: return dict(n=n)
    m=x.mean(); sd=x.std(ddof=1); h=stats.t.ppf(.975,n-1)*sd/np.sqrt(n)
    return dict(n=n,mean=m,sd=sd,lo=m-h,hi=m+h,inside=bool(m-h>-6 and m+h<6))
def cp(k,n,a=.05):
    lo=stats.beta.ppf(a/2,k,n-k+1) if k>0 else 0.; hi=stats.beta.ppf(1-a/2,k+1,n-k) if k<n else 1.
    return lo,hi
out={}
# --- PR claimed table (FC 40-trial lead error), parsed from PR body
body=open("pr_body.md").read()
sec=body.split("FC's exact settings on all 20 cells")[1].split("**One cell")[0]
claim={}
for line in sec.splitlines():
    m=re.match(r"\|\s*(\d+)\s*\|\s*(\d+)\s*\|\s*(\d+)\s*\|\s*(\d+)\s*\|\s*([+-]?[\d.]+)\s*\|\s*([\d.]+)\s*\|\s*\[([+-]?[\d.]+),\s*([+-]?[\d.]+)\]\s*\|\s*([^|]+)\|\s*([+-]?[\d.]+)\s*\|\s*\[([+-]?[\d.]+),\s*([+-]?[\d.]+)\]",line)
    if m:
        g=m.groups(); claim[(int(g[0]),int(g[1]))]=dict(n=int(g[2]),miss=int(g[3]),mean=float(g[4]),sd=float(g[5]),lo=float(g[6]),hi=float(g[7]),inside='yes' in g[8],main_mean=float(g[9]),main_lo=float(g[10]),main_hi=float(g[11]))
sec2=body.split("## Grid (synthetic)")[1].split("### FC's exact")[0]
claim2={}
for line in sec2.splitlines():
    m=re.match(r"\|\s*(\d+)\s*\|\s*(\d+)\s*\|\s*(\d+)\s*\|\s*(\d+)\s*\|\s*([+-]?[\d.]+)\s*\|\s*([\d.]+)\s*\|\s*\[([+-]?[\d.]+),\s*([+-]?[\d.]+)\]",line)
    if m: g=m.groups(); claim2[(int(g[0]),int(g[1]))]=dict(n=int(g[2]),miss=int(g[3]),mean=float(g[4]),sd=float(g[5]),lo=float(g[6]),hi=float(g[7]))
print("parsed claims",len(claim),len(claim2))
rows=[]; maxdiff=0
for t in ("head","base"):
    for c in L("fc40",t):
        sp=c["spec"]; key=(round(sp["rise"]*1e3),round(sp["snr"]))
        miss=sum(r["lead"] is None for r in c["rows"])
        s=st([r["lead"] for r in c["rows"]]); e=st([r["emg"] for r in c["rows"]])
        rows.append((t,key,miss,s,e))
print("\n## FC 40-trial seed-1 grid: lead error (ms). mine vs PR claim")
print("rise snr | HEAD mine miss mean sd [lo,hi] in | claim mean sd [lo,hi] in | BASE mine mean [lo,hi] | claim main mean [lo,hi]")
H={k:(m,s,e) for t,k,m,s,e in rows if t=="head"}; B={k:(m,s,e) for t,k,m,s,e in rows if t=="base"}
dif=[]
for k in sorted(H):
    m,s,e=H[k]; c=claim[k]; bm,bs,be=B[k]
    d=max(abs(s['mean']-c['mean']),abs(s['sd']-c['sd']),abs(s['lo']-c['lo']),abs(s['hi']-c['hi']),abs(bs['mean']-c['main_mean']),abs(bs['lo']-c['main_lo']),abs(bs['hi']-c['main_hi']))
    dif.append(d)
    print(f"{k[0]:4d} {k[1]:3d} | {m} {s['mean']:+.2f} {s['sd']:.2f} [{s['lo']:+.2f},{s['hi']:+.2f}] {s['inside']} | {c['mean']:+.2f} {c['sd']:.2f} [{c['lo']:+.2f},{c['hi']:+.2f}] {c['inside']} | {bs['mean']:+.2f} [{bs['lo']:+.2f},{bs['hi']:+.2f}] | {c['main_mean']:+.2f} [{c['main_lo']:+.2f},{c['main_hi']:+.2f}] | maxdiff {d:.3f} | EMG-only head {e['mean']:+.2f} sd {e['sd']:.2f} [{e['lo']:+.2f},{e['hi']:+.2f}] base {be['mean']:+.2f}")
print("max |mine - claim| over all fc40 numbers:",max(dif))
print("cells outside +/-6 (head):",[k for k in H if not H[k][1]['inside']],"EMG-only outside (head):",[k for k in H if not H[k][2]['inside']])
print("cells outside +/-6 (base):",[k for k in B if not B[k][1]['inside']])
# --- test-grid settings EMG-only
print("\n## PR test settings (rng [1,ri,si], 200/80) EMG-only error: mine vs claim")
dd=[]
for c in L("testgrid","head"):
    sp=c["spec"]; k=(round(sp["rise"]*1e3),round(sp["snr"])); miss=sum(r["emg"] is None for r in c["rows"]); s=st([r["emg"] for r in c["rows"]]); cl=claim2[k]
    d=max(abs(s['mean']-cl['mean']),abs(s['sd']-cl['sd']),abs(s['lo']-cl['lo']),abs(s['hi']-cl['hi'])); dd.append(d)
    print(f"{k} n={s['n']} miss={miss} {s['mean']:+.2f} sd {s['sd']:.2f} [{s['lo']:+.2f},{s['hi']:+.2f}] in={s['inside']} | claim n={cl['n']} miss={cl['miss']} {cl['mean']:+.2f} {cl['sd']:.2f} [{cl['lo']:+.2f},{cl['hi']:+.2f}] diff {d:.3f}")
print("max diff testgrid", max(dd))
for c in L("testgrid","base"):
    sp=c["spec"]; k=(round(sp["rise"]*1e3),round(sp["snr"])); s=st([r["emg"] for r in c["rows"]])
    print("BASE testgrid",k,f"{s['mean']:+.2f} [{s['lo']:+.2f},{s['hi']:+.2f}] in={s['inside']}")
# --- 150/3
print("\n## 150 ms / SNR 3")
for t in ("head","base"):
    seeds=L("c150_seeds",t); fails=0; means=[]; sds=[]; allL=[]; allE=[]; fe=0
    for c in seeds:
        s=st([r["lead"] for r in c["rows"]]); means.append(s['mean']); sds.append(s['sd']); fails+= not s['inside']
        e=st([r["emg"] for r in c["rows"]]); fe+= not e['inside']
        allL+= [r["lead"] for r in c["rows"] if r["lead"] is not None]; allE+=[r["emg"] for r in c["rows"] if r["emg"] is not None]
    big=L("c150_big",t); bigL=[r["lead"] for c in big for r in c["rows"] if r["lead"] is not None]; bigE=[r["emg"] for c in big for r in c["rows"] if r["emg"] is not None]
    nmiss=sum(r["lead"] is None for c in seeds+big for r in c["rows"])
    print(t,"40-trial runs, seeds 0-49: lead-CI outside +/-6 in",fails,"/50; Clopper-Pearson 95%",cp(fails,50),"| EMG-only CI outside",fe,"/50",cp(fe,50))
    print(t," per-seed mean range",min(means),max(means),"SD of seed means",np.std(means,ddof=1),"per-seed SD range",min(sds),max(sds))
    A=np.array(allL); Bg=np.array(bigL)
    for name,x in (("2000 (seeds0-49) lead",A),("1000 fresh lead",Bg),("2000 EMG",np.array(allE)),("1000 EMG",np.array(bigE))):
        s=st(x); print(f"  {t} {name}: n={s['n']} mean {s['mean']:+.3f} sd {s['sd']:.3f} CI [{s['lo']:+.3f},{s['hi']:+.3f}] skew {stats.skew(x):+.2f} p5/p50/p95 {np.percentile(x,[5,50,95]).round(2)} frac|err|>20 {np.mean(np.abs(x)>20):.3f}")
    # predicted fail prob for a 40-trial CI given true mean m and sd s
    m,s=Bg.mean(),Bg.std(ddof=1); se=s/np.sqrt(40); h=stats.t.ppf(.975,39)*se
    pf=stats.norm.cdf(-6+h,m,se)+stats.norm.sf(6-h,m,se)
    print(f"  {t} predicted P(40-trial CI escapes +/-6) from 1000-trial mean/sd: {pf:.3f}; half-width {h:.2f}")
    print("  missed trials total", nmiss)
json.dump({},open("/dev/null","w"))
