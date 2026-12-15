# FC independent check of Sandevistan PR #2 (head 9a4e010)
import math, sys, numpy as np
from scipy import stats as st
# 1) own power calc: one-sided one-sample t on subject means, noncentral t
def power(bv,wv,m,a,n,k):
    s=math.sqrt(bv+wv/k); df=n-1; ncp=m/(s/math.sqrt(n)); return st.nct.sf(st.t.ppf(1-a,df),df,ncp)
wv=6**2+10**2/10
print('within_var',wv)
for n in (8,15,16): print('power',n,'x3',round(power(64,wv,6,0.05,n,3),4))
print('N for 80%',next(n for n in range(2,200) if power(64,wv,6,0.05,n,3)>=0.8))
print('design SD',math.sqrt(64+36/3+100/30))
# Monte Carlo cross-check of power at 16x3
rng=np.random.default_rng(1); R=20000; hits=0
for _ in range(R):
    subj=rng.normal(6,8,16)[:,None]+rng.normal(0,math.sqrt(wv),(16,3))
    x=subj.mean(1); t=x.mean()/(x.std(ddof=1)/4)
    hits+= t>st.t.ppf(0.95,15)
print('MC power 16x3',hits/R)
print('miss frac 268/480',268/480,' 134/240',134/240)
# 2) shape gate edge cases against the PR code
sys.path.insert(0,'/workspace/sv_pr2/src')
from emg_onset_lead.stats import LeadStats, PLANNED_SHAPE
from emg_onset_lead.latency import LatencyConfig
from types import SimpleNamespace as NS
def mk(nsub,nses,ntr=10,lead=90.0,missed_subj=(),missed_sess=()):
    out=[];r=np.random.default_rng(0)
    for s in range(nsub):
        for k in range(nses):
            for t in range(ntr):
                miss = s in missed_subj or (s,k) in missed_sess
                out.append(NS(subject_id=f's{s}',session_id=f's{s}k{k}',lead_ms=np.nan if miss else lead+r.normal(0,5),
                              true_lead_ms=np.nan,emg_confirmation_delay_ms=51.5))
    return out
lat=LatencyConfig()
cases={'16x3':mk(16,3),'8x3':mk(8,3),'16x2':mk(16,2),'16x4':mk(16,4),'15x3':mk(15,3),'17x3':mk(17,3),'8x6':mk(8,6),'3x1':mk(3,1),
       '17x3, one subject all missed':mk(17,3,missed_subj=(16,)),
       '16x4, one session/subject all missed':mk(16,4,missed_sess=tuple((s,3) for s in range(16))),
       '16x3 + 1 subject x1 session all missed':mk(16,3)+mk(1,1)[0:0]}
extra=[NS(subject_id='s99',session_id='s99k0',lead_ms=np.nan,true_lead_ms=np.nan,emg_confirmation_delay_ms=51.5) for _ in range(10)]
cases['16x3 + extra subject, 1 session all missed']=mk(16,3)+extra
for k,v in cases.items():
    S=LeadStats.summarize(v,lat,n_boot=50); g=S['gates']
    print(f'{k:42s} pass={S["pass"]} shape={g["planned_shape"]} miss={g["miss_fraction"]:.3f} req={S["pooled"]["required_ms"]}')
