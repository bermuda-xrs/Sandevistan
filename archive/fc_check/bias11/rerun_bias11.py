"""FC: re-run of the source of the '±11 ms' EMG-side bias (check_pr1.py section 4, seed 1, n=40/cell)
on any checkout. Synthetic data only. Usage: PYTHONPATH=<repo>/src python3 rerun_bias11.py <label>"""
import sys, json, numpy as np
from scipy import stats
from emg_onset_lead.detect import EmgOnsetDetector, ImuOnsetDetector, EmgParams, ImuParams
def mj(d,T): s=np.clip(d/T,0,1); return 10*s**3-15*s**4+6*s**5
def trial(rng, lead_ms, rise_s, snr, move_T, span, fs_e=2000., fs_i=150., noise=0.3):
    te_on=rng.uniform(1.5,2.5); tm=te_on+lead_ms/1e3
    te=np.arange(int(4*fs_e))/fs_e; r=np.clip((te-te_on)/rise_s,0,1)
    emg=(1+(snr-1)*r)*rng.normal(0,1,te.size)
    ti=np.arange(int(4*fs_i))/fs_i; ang=20+span*mj(ti-tm,move_T)+rng.normal(0,noise,ti.size)
    return te_on,tm,emg,ang,fs_e,fs_i
def cell(nrep=40, flip=False, **kw):
    rng=np.random.default_rng(1); L=[];E=[];I=[];miss=0
    for _ in range(nrep):
        te_on,tm,emg,ang,fe,fi=trial(rng,75.,**kw)
        if flip: emg=-emg
        a=EmgOnsetDetector.run(emg,fe,EmgParams(),chunk=100); b=ImuOnsetDetector.run(ang,fi,ImuParams(),chunk=8)
        if a.onset_s is None or b.onset_s is None or not np.isfinite(b.onset_s): miss+=1; continue
        E.append((a.onset_s-te_on)*1e3); I.append((b.onset_s-tm)*1e3); L.append((b.onset_s-a.onset_s)*1e3-75.)
    def s(x):
        x=np.array(x); n=x.size; m=x.mean(); sd=x.std(ddof=1); h=stats.t.ppf(.975,n-1)*sd/np.sqrt(n)
        return dict(n=n,mean=round(m,2),sd=round(sd,2),ci95=[round(m-h,2),round(m+h,2)],
                    exceeds_6ms=bool(abs(m)>6), ci_excludes_pm6=bool(m-h>6 or m+h<-6))
    return dict(missed=miss, lead_err=s(L), emg_onset_err=s(E), imu_onset_err=s(I), _raw_lead=[round(v,3) for v in L])
base=dict(rise_s=0.04,snr=15.,move_T=0.5,span=60.)
cells={"base":base}
for rs in (0.01,0.02,0.08,0.15): cells[f"emg_rise={rs*1e3:.0f}ms"]={**base,"rise_s":rs}
for sn in (3.,5.,30.): cells[f"snr={sn}"]={**base,"snr":sn}
out={k:cell(**v) for k,v in cells.items()}
out["base_flipped_polarity"]=cell(flip=True,**base)
out["snr=3_flipped_polarity"]=cell(flip=True,**cells["snr=3.0"])
json.dump(out,open(f"out_{sys.argv[1]}.json","w"),indent=1)
for k,v in out.items():
    print(f"{k:24s} miss={v['missed']:2d} LEAD {v['lead_err']}  EMG mean={v['emg_onset_err']['mean']} sd={v['emg_onset_err']['sd']}  IMU mean={v['imu_onset_err']['mean']}")
