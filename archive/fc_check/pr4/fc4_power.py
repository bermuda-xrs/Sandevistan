"""FC analytic gate pass probability (one-sided 95% t lower bound on 16 subject means > 68.67 ms),
true lead 74.67 ms, design subject-mean SD from stats.py components (8/6/10 ms, 3x10), shifted by the
measured mean EMG-onset bias (smoothstep, SNR 15, 200 trials) at each rise, head vs base. pint for units."""
import json, numpy as np, pint
from scipy import stats
u=pint.UnitRegistry(); ms=u.ms
gate=(18.67*ms+50*ms); powering=gate+6*ms
sd_subj=np.sqrt((8*ms)**2+(6*ms)**2/3+(10*ms)**2/30)
print("gate",gate,"powering lead",powering,"design subject-mean SD",sd_subj.to(ms))
S=json.load(open("smooth_summary.json"))
n=16; tcrit=stats.t.ppf(.95,n-1)
def ppass(true, bias, det_sd):
    sd=np.sqrt(sd_subj.m**2+det_sd**2/30); se=sd/np.sqrt(n)
    ncp=(true-bias-gate.m)/se
    return float(stats.nct.sf(tcrit,n-1,ncp))
print("no detector bias:", round(ppass(powering.m,0,0),3))
rows=[]
for snr in (3,5,15,30):
  for r in (10,20,30,40,50,60,70,80,100,150):
    line=[r,snr]
    for t in ("head","base"):
        nn,m,sd,lo,hi,miss=S[f"{t}|smooth|{r}|{snr}"]
        line+= [m,sd,ppass(powering.m,m,sd)]
    rows.append(line)
    print(f"SNR{snr:2d} rise {r:3d} ms | head bias {line[2]:+6.2f} sd {line[3]:5.2f} P(pass) {line[4]:.3f} | base bias {line[5]:+6.2f} sd {line[6]:5.2f} P(pass) {line[7]:.3f}")
json.dump(rows,open("power_rows.json","w"))
