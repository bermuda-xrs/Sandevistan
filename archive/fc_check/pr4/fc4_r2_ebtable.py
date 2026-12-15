"""FC r2: reproduce Engineer Bot's short-burst table (streams default_rng([9, SNR, dur ms]), 60 trials,
20 ms linear rise, |err|<200 ms counts). Own code. Usage: <tree>"""
import sys, os, numpy as np
from multiprocessing import Pool
sys.path.insert(0, os.path.join(sys.argv[1], "src"))
from emg_onset_lead.detect import EmgOnsetDetector, EmgParams
FE=2000.
def cell(a):
    snr,dur=a; rng=np.random.default_rng([9,int(snr),int(round(dur*1000))]); e=[]
    for _ in range(60):
        ton=rng.uniform(1.5,2.5); t=np.arange(int(4*FE))/FE
        amp=1+(snr-1)*np.clip((t-ton)/0.02,0,1); amp=np.where(t>=ton+dur,1.0,amp)
        r=EmgOnsetDetector.run(amp*rng.normal(0,1,t.size),FE,EmgParams(),chunk=100)
        if r.onset_s is not None and abs(r.onset_s-ton)<0.2: e.append((r.onset_s-ton)*1e3)
    e=np.array(e); return f"SNR {snr:4.0f} dur {dur*1e3:4.0f}: {e.size}/60, {e.mean():+.2f} ({e.std(ddof=1):.1f})"
if __name__=="__main__":
    with Pool(8) as p: print("\n".join(p.map(cell,[(s,d) for s in (3.,5.,15.,30.) for d in (0.04,0.06,0.08,0.1,0.15)])))
