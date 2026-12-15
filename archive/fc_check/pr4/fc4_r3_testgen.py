"""FC r3: test-generator reproduction for 40 ms / SNR 3 isolated bursts (own code following
tests/test_emg_short_burst.py's stated form: default_rng([seed, int(snr), dur_ms]), 20 ms linear rise, |err|<200 ms).
Seeds 0-9 at 150 trials; seed 9 at 300 trials. Also peak-ratio-free. Usage: <tree> <factor or 'default'>"""
import sys, os, json, numpy as np
from multiprocessing import Pool
sys.path.insert(0, os.path.join(sys.argv[1], "src"))
from emg_onset_lead.detect import EmgOnsetDetector, EmgParams
FE=2000.; FAC=sys.argv[2]
P=EmgParams() if FAC=="default" else EmgParams(short_burst_peak=float(FAC))
def cell(a):
    seed,n,snr,dur=a; rng=np.random.default_rng([seed,int(snr),int(round(dur*1000))]); e=[]
    for _ in range(n):
        ton=rng.uniform(1.5,2.5); t=np.arange(int(4*FE))/FE
        amp=1+(snr-1)*np.clip((t-ton)/0.02,0,1); amp=np.where(t>=ton+dur,1.0,amp)
        r=EmgOnsetDetector.run(amp*rng.normal(0,1,t.size),FE,P,chunk=100)
        if r.onset_s is not None and abs(r.onset_s-ton)<0.2: e.append((r.onset_s-ton)*1e3)
    return dict(seed=seed,n=n,snr=snr,dur=dur,k=len(e),mean=float(np.mean(e)),sd=float(np.std(e,ddof=1)))
if __name__=="__main__":
    jobs=[(s,150,3.,0.04) for s in range(10)]+[(9,300,s,d) for s in (3.,5.,15.,30.) for d in (0.04,0.06,0.08)]
    with Pool(8) as p: out=p.map(cell,jobs)
    print(json.dumps(out))
