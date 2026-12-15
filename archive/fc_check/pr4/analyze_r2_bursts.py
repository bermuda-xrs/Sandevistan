import json, numpy as np
from scipy import stats
def summ(v):
    det=[x for x in v if x is not None and abs(x)<200]; n=len(v)
    if len(det)>1:
        m=np.mean(det); sd=np.std(det,ddof=1); h=stats.t.ppf(.975,len(det)-1)*sd/np.sqrt(len(det))
    else: m=sd=h=float('nan')
    return len(det),n,m,sd,h
R=json.load(open("r2/raw/bursts_r2.json")); B=json.load(open("r2/raw/bursts_base.json"))
F=("1.4","1.45","1.5","1.55","1.6","1.7")
print("Isolated bursts, 20 ms linear rise, 2 seeds x 150 trials per cell; detected/300 by short_burst_peak factor (head cd035d8) and base 608a151; mean onset err [CI] at 1.5x")
for d in (0.04,0.06,0.08,0.1):
    for s in (3.,5.,15.):
        cells=[c for c in R if c["dur"]==d and c["snr"]==s]; bc=[c for c in B if c["dur"]==d and c["snr"]==s]
        row=[]
        for f in F:
            v=sum((c["res"][f] for c in cells),[]); row.append(summ(v)[0])
        k,n,m,sd,h=summ(sum((c["res"]["1.5"] for c in cells),[]))
        bk,bn,bm,bsd,bh=summ(sum((c["res"]["na"] for c in bc),[]))
        per_seed=[summ(c["res"]["1.5"])[0] for c in cells]
        print(f"{d*1e3:4.0f} ms SNR{s:3.0f}: "+"  ".join(f"{f}x {r}/{n}" for f,r in zip(F,row))+f" | 1.5x per-seed {per_seed} err {m:+.2f} sd {sd:.2f} [{m-h:+.2f},{m+h:+.2f}] | base {bk}/{bn} err {bm:+.2f} sd {bsd:.2f}")
