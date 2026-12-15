"""FC: recompute report-level statistics from the author's own per_day.csv (no pandas)."""
import csv, json, numpy as np
from scipy import stats
rows=[{k:(float(v) if k not in('kind',) else v) for k,v in r.items()} for r in csv.DictReader(open('src/results_copy/cemhsey/per_day.csv'))]
S=json.load(open('src/results_copy/cemhsey/summary.json'))
sel=lambda kind,**kw:[r for r in rows if r['kind']==kind and all(r[k]==v for k,v in kw.items())]
fl={int(r['subject']):r for r in sel('within_trial_halves')}; v=sel('vs_day1'); pv=sel('vs_prev_day')
A=lambda L,m:np.array([r[m] for r in L])
print("kinds",{k:sum(r['kind']==k for r in rows) for k in set(r['kind'] for r in rows)})
print("floor rms per subj",{s:round(r['rms_dlog'],4) for s,r in fl.items()}); print("floor mmd2",{s:round(r['mmd2'],3) for s,r in fl.items()})
print("floor map_r",{s:round(r['map_r'],4) for s,r in fl.items()},"summary",S['within_trial_halves']['map_r'])
fr=np.array([r['rms_dlog'] for r in fl.values()]); fm=np.median(fr)
x=A(v,'rms_dlog'); i=x.argmin(); print("vs_day1 n",len(x),"median",np.median(x),"min",x[i],(v[i]['subject'],v[i]['day']),"max",x.max())
print("n <= pooled floor median",(x<=fm).sum(),"; n <= floor max",(x<=fr.max()).sum())
print("<= own-subject floor",[(int(r['subject']),int(r['day']),round(r['rms_dlog'],4)) for r in v if r['rms_dlog']<=fl[int(r['subject'])]['rms_dlog']])
print("<= 2x own floor n",sum(r['rms_dlog']<=2*fl[int(r['subject'])]['rms_dlog'] for r in v))
print("mmd2 <= floor max",[(int(r['subject']),int(r['day'])) for r in v if r['mmd2']<=max(f['mmd2'] for f in fl.values())])
ps,names=[],[]
for m in ['rms_dlog','mmd2']:
    for s in range(1,7):
        L=sorted(sel('vs_day1',subject=float(s)),key=lambda r:r['day']); d=A(L,'day'); y=A(L,m)
        r,p=stats.spearmanr(d,y); kt=stats.kendalltau(d,y); ps.append(p); names.append(f'S{s}_{m}')
        print(f"S{s} {m} n={len(y)} rho={r:.3f} p={p:.4f} kendall_tau={kt.statistic:.3f} p={kt.pvalue:.4f} median={np.median(y):.4f}")
ps=np.array(ps); o=np.argsort(ps); holm=np.empty(12); run=0
for k,j in enumerate(o): run=max(run,(12-k)*ps[j]); holm[j]=min(1,run)
print("holm12",dict(zip(names,holm.round(4)))); print("bonf12",dict(zip(names,np.minimum(1,ps*12).round(4))))
L=sorted(sel('vs_day1',subject=6.0),key=lambda r:r['day']); print("S6 rms series",[round(r['rms_dlog'],3) for r in L]); print("S6 gain series",[round(r['gain_log'],3) for r in L])
for nm,cond in [("S1-S3",lambda r:r['subject']<=3),("S4-S6",lambda r:r['subject']>3)]:
    Ls=[r for r in v if cond(r)]; print(nm,len(Ls),{m:round(float(np.median(A(Ls,m))),4) for m in ['rms_dlog','mmd2','map_r']})
fmm=np.median([r['mmd2'] for r in fl.values()]); print("ratios rms",np.median(x)/fm,"mmd2",np.median(A(v,'mmd2'))/fmm)
print("subject-level median of per-subject medians",np.median([np.median([r['rms_dlog'] for r in v if r['subject']==s]) for s in range(1,7)]))
print("vs_prev n",len(pv),"rms med/min/max",np.median(A(pv,'rms_dlog')),A(pv,'rms_dlog').min(),A(pv,'rms_dlog').max(),"mmd2",np.median(A(pv,'mmd2')),"auc min",A(pv,'auc').min())
print("auc vs_day1 min",A(v,'auc').min(),"n>=0.9995",(A(v,'auc')>=0.9995).sum(),"auc_shape min",A(v,'auc_shape').min(),"n>=0.9995",(A(v,'auc_shape')>=0.9995).sum())
print("floor auc",{s:round(r['auc'],3) for s,r in fl.items()})
for s in (1,3,4): print("S%d vs_day1 med %.4f vs_prev med %.4f"%(s,np.median([r['rms_dlog'] for r in v if r['subject']==s]),np.median([r['rms_dlog'] for r in pv if r['subject']==s])))
print("mmd2 range per subject",{s:(round(min(r['mmd2'] for r in v if r['subject']==s),3),round(max(r['mmd2'] for r in v if r['subject']==s),3)) for s in range(1,7)})
