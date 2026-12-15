import json, numpy as np
from scipy import stats
def cp(k,n): return (0.0 if k==0 else stats.beta.ppf(.025,k,n-k+1), 1.0 if k==n else stats.beta.ppf(.975,k+1,n-k))
H=json.load(open('r3b/raw/study_head.json')); B=json.load(open('r2/raw/study_base.json'))+json.load(open('r3/raw/study_base_2030.json'))
H2=json.load(open('r2/raw/study_head.json'))
key=lambda r:(r['rise'],r['seed'])
h2={key(r):r for r in H2}
same=[h2[key(r)]==r for r in H if key(r) in h2]; print('r3b head vs r2 head (10/40/80/150):',len(same),'compared, identical:',all(same))
G=[('68.67',68.67),('k=1',68.809),('k=2',68.947),('k=3',69.086)]
for rise in (0.01,0.02,0.03,0.04,0.08,0.15):
    for name,D in (('head 014a70c',H),('base 608a151',B)):
        rs=[r for r in D if abs(r['rise']-rise)<1e-9]; n=len(rs)
        if not n: continue
        cells=[]
        for g,v in G:
            k=sum(1 for r in rs if r['lb'] is not None and r['lb']>=v); lo,hi=cp(k,n)
            cells.append(f"{g}: {k}/{n}={k/n:.2f}" + (f" (CP {lo:.2f}-{hi:.2f})" if g=='68.67' else ''))
        chk=sum(r['passed'] for r in rs)
        print(f"rise {rise*1e3:5.0f} ms {name}: "+"; ".join(cells)+f" | harness 'passed' {chk}/{n}; mean lead err {np.mean([r['err_mean'] for r in rs]):+.2f} ms")
