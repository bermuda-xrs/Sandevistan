import json, numpy as np
from scipy import stats
def L(n,t): return json.load(open(f"raw/{n}_{t}.json"))
def st(x):
    x=np.array([v for v in x if v is not None],float); n=x.size; m=x.mean(); sd=x.std(ddof=1); h=stats.t.ppf(.975,n-1)*sd/np.sqrt(n); return n,m,sd,m-h,m+h
res={}
for t in ("head","base"):
    for c in L("smooth",t):
        sp=c["spec"]; k=(sp["shape"],round(sp["rise"]*1e3),round(sp["snr"]))
        res[(t,)+k]=st([r["emg"] for r in c["rows"]])+(sum(r["emg"] is None for r in c["rows"]),)
rises=(10,20,30,40,50,60,70,80,100,150); snrs=(3,5,15,30)
for sh in ("smooth","linear"):
  print(f"\n## EMG onset error (ms), shape={sh}, 200 trials/cell, mean (SD) [miss]")
  for t in ("head","base"):
    print(t, "rise | "+" | ".join(f"SNR{s}" for s in snrs)+" | range over SNR | mean/rise %")
    for r in rises:
        v=[res[(t,sh,r,s)] for s in snrs]
        ms=[x[1] for x in v]
        print(f"  {r:4d} | "+" | ".join(f"{x[1]:+6.2f} ({x[2]:5.2f}) [{x[5]}]" for x in v)+f" | {min(ms):+.2f}..{max(ms):+.2f} | SNR15: {100*res[(t,sh,r,15)][1]/r:+.1f}%")
# rise at which smoothstep shift (head) reaches 6 ms, per SNR (linear interpolation on rise grid)
print("\n## rise at which mean smoothstep EMG onset error reaches +6 ms")
for t in ("head","base"):
  for s in snrs:
    ms=np.array([res[(t,'smooth',r,s)][1] for r in rises]); rr=np.array(rises,float)
    idx=np.flatnonzero(ms>=6)
    if idx.size and idx[0]>0:
        i=idx[0]; x=rr[i-1]+(6-ms[i-1])*(rr[i]-rr[i-1])/(ms[i]-ms[i-1]); print(t,f"SNR{s}: {x:.1f} ms")
    else: print(t,f"SNR{s}: first>=6 idx {idx[:1]} values {ms.round(2)}")
# Engineer Bot's claimed ranges
claims={10:(-0.2,0.5),20:(0,1.2),40:(3.3,4.0),80:(6.6,9.4),150:(12.6,15.5)}
print("\n## Engineer claim check (head, smoothstep, range of cell means across SNR 3-30)")
for r,(a,b) in claims.items():
    ms=[res[('head','smooth',r,s)][1] for s in snrs]; print(r, "mine", round(min(ms),2), round(max(ms),2), "claim", a, b)
lin=[res[('head','linear',r,s)][1] for r in rises for s in snrs]
print("linear head max |mean|", max(map(abs,lin)), " claim <=2.3")
# short bursts
print("\n## finite-duration bursts (20 ms linear rise), detection and error, 60 trials/cell")
for t in ("head","base"):
    for c in L("shortburst",t):
        sp=c["spec"]; e=[r["emg"] for r in c["rows"]]; det=[v for v in e if v is not None]
        far=sum(abs(v)>20 for v in det)
        print(t,f"dur {sp['dur']*1e3:5.0f} ms SNR {sp['snr']:4.0f}: detected {len(det)}/60, |err|>20ms {far}, median err {np.median(det) if det else float('nan'):+.1f}")
json.dump({"|".join(map(str,k)):v for k,v in res.items()},open("smooth_summary.json","w"),indent=0)
