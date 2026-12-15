"""FC r3: all 12 short-burst test cells over seeds 0-9 with the test's stated n (150 at SNR 3/5, 60 at 15/30);
own code; reports detected and the 95% t-interval edge of the onset error. Usage: <tree>"""
import sys, os, json, numpy as np
from scipy import stats
from multiprocessing import Pool
sys.path.insert(0, os.path.join(sys.argv[1], "src"))
from emg_onset_lead.detect import EmgOnsetDetector, EmgParams
FE=2000.
def cell(a):
    seed,snr,dur=a; n=150 if snr<10 else 60
    rng=np.random.default_rng([seed,int(snr),int(round(dur*1000))]); e=[]
    for _ in range(n):
        ton=rng.uniform(1.5,2.5); t=np.arange(int(4*FE))/FE
        amp=1+(snr-1)*np.clip((t-ton)/0.02,0,1); amp=np.where(t>=ton+dur,1.0,amp)
        r=EmgOnsetDetector.run(amp*rng.normal(0,1,t.size),FE,EmgParams(),chunk=100)
        if r.onset_s is not None and abs(r.onset_s-ton)<0.2: e.append((r.onset_s-ton)*1e3)
    e=np.array(e); m=e.mean(); h=stats.t.ppf(.975,len(e)-1)*e.std(ddof=1)/np.sqrt(len(e))
    return dict(seed=seed,snr=snr,dur=dur,n=n,k=len(e),mean=float(m),edge=float(max(abs(m-h),abs(m+h))))
if __name__=="__main__":
    jobs=[(s,snr,d) for s in range(10) for snr in (3.,5.,15.,30.) for d in (0.04,0.06,0.08)]
    with Pool(8) as p: out=p.map(cell,jobs)
    json.dump(out,open("r3b/raw/testgen_all.json","w"))
    nz=[o for o in out if not(o['snr']==3 and o['dur']==0.04)]
    print("other cells min frac", min(o['k']/o['n'] for o in nz), "worst:", sorted(nz,key=lambda o:o['k']/o['n'])[:3])
    print("worst CI edge", max(out,key=lambda o:o['edge']))
