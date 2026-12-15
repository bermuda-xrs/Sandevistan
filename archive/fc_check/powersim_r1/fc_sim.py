"""FC independent synthetic row-12 trial simulator (SYNTHETIC ONLY). Written from the stated design,
not from Engineer Bot's ps_study.py. System under test: Sandevistan main 504c035 Harness.run (detectors).
Per trial it stores true lead, measured lead (harness), and an independent 10-90% envelope rise estimate.
Usage: python3 fc_sim.py <rise_ms> <n_subj> <n_studies> <seed_tag> <snr_scale> <out.npz> [shape] [nproc] [true_lead_ms=74.67]
Seeds: default_rng([seed_tag, rise_ms, study, subj, sess, trial]) -- disjoint from EB's [1000+k,i,j,k+1]."""
import sys, os, numpy as np, pint
from multiprocessing import Pool
from scipy import signal
HERE=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(HERE,"tree","src"))
from emg_onset_lead.sources import Trial
from emg_onset_lead.harness import Harness
from emg_onset_lead.detect import EmgParams
assert EmgParams().short_burst_peak == 1.6
u=pint.UnitRegistry()
FS_EMG=(2*u.kHz).to(u.Hz).magnitude; FS_IMU=(150*u.Hz).magnitude
T_LEN=(4*u.s).magnitude; BASE_LEAD=(74.67*u.ms).to(u.s).magnitude   # composition re-centres later
SD_SUBJ,SD_SESS,SD_TRIAL=8.0,6.0,10.0   # ms
NSESS,NTR=3,10
CUTS=(20,40,80,120)
# smoothstep 10-90% span as a fraction of full rise: solve 3r^2-2r^3 = 0.1 / 0.9
from scipy.optimize import brentq
ss=lambda r,y: 3*r*r-2*r**3-y
FRAC_SMOOTH=brentq(ss,0,1,args=(0.9,))-brentq(ss,0,1,args=(0.1,))
BP=signal.butter(2,[20,450],btype="bandpass",fs=FS_EMG,output="sos")
LP={c:signal.butter(2,c,btype="lowpass",fs=FS_EMG,output="sos") for c in CUTS}
def minjerk(x): x=np.clip(x,0,1); return x**3*(10-15*x+6*x*x)
def rise1090(emg, frac):
    rect=np.abs(signal.sosfiltfilt(BP,emg)); out=[]
    i0,i1=int(0.3*FS_EMG),int(1.3*FS_EMG); itop=emg.size-int(1.0*FS_EMG)
    for c in CUTS:
        e=signal.sosfiltfilt(LP[c],rect); b=np.median(e[i0:i1]); t=np.median(e[itop:])
        lo,hi=b+0.1*(t-b),b+0.9*(t-b); a=np.nonzero(e>=hi)[0]
        if t<=b or a.size==0: out.append(np.nan); continue
        j=a[0]; bl=np.nonzero(e[:j]<=lo)[0]
        out.append(np.nan if bl.size==0 else (j-bl[-1])/FS_EMG*1e3/frac)
    return out
def make_emg(rng, rise_s, ton, amp, shape):
    te=np.arange(int(T_LEN*FS_EMG))/FS_EMG
    if shape=="smooth":
        r=np.clip((te-ton)/rise_s,0,1); r=r*r*(3-2*r)
    elif shape=="exp":   # tau = rise/2.197 so 10-90% of exp = rise*1.0 (ln9=2.197); onset = start of exp
        tau=rise_s/np.log(9); r=np.where(te>=ton,1-np.exp(-(te-ton)/tau),0.0)
    return (1+(amp-1)*r)*rng.normal(0,1,te.size)
def job(a):
    rise_ms,nsub,study,tag,snr,shape,BASE=a
    rows=[]; trials=[]
    for i in range(nsub):
        so=np.random.default_rng([tag,int(rise_ms),study,i,99]).normal(0,SD_SUBJ)
        for j in range(NSESS):
            rs=np.random.default_rng([tag,int(rise_ms),study,i,j,99]); se=rs.normal(0,SD_SESS); g=rs.uniform(0.7,1.3)
            for k in range(NTR):
                rng=np.random.default_rng([tag,int(rise_ms),study,i,j,k])
                lead=BASE+so+se+rng.normal(0,SD_TRIAL); ton=rng.uniform(1.5,2.5); tm=ton+lead/1e3
                emg=make_emg(rng,rise_ms/1e3,ton,snr*g,shape)
                ti=np.arange(int(T_LEN*FS_IMU))/FS_IMU; ang=20+60*minjerk((ti-tm)/0.5)+rng.normal(0,0.3,ti.size)
                frac=FRAC_SMOOTH if shape=="smooth" else 0.8 if shape=="lin" else 1.0
                rows.append([i,j,k,lead,g]+rise1090(emg,frac))
                trials.append(Trial(f"S{i}",f"S{i}-D{j}",f"T{k}",FS_EMG,emg,FS_IMU,ang,{"true_lead_ms":lead}))
    res=Harness.run(trials)
    meas=np.array([r.lead_ms for r in res]); tl=np.array([r.true_lead_ms for r in res])
    R=np.array(rows,float); assert np.allclose(R[:,3],tl)
    return np.column_stack([np.full(len(R),study),R[:,:5],meas,R[:,5:]])
if __name__=="__main__":
    rise,nsub,ns,tag,snr,out=float(sys.argv[1]),int(sys.argv[2]),int(sys.argv[3]),int(sys.argv[4]),float(sys.argv[5]),sys.argv[6]
    shape=sys.argv[7] if len(sys.argv)>7 else "smooth"; npr=int(sys.argv[8]) if len(sys.argv)>8 else 8; base=float(sys.argv[9]) if len(sys.argv)>9 else 74.67
    with Pool(npr) as p: parts=p.map(job,[(rise,nsub,s,tag,snr,shape,base) for s in range(ns)],chunksize=1)
    A=np.vstack(parts)
    np.savez_compressed(out,data=A,cols=np.array(["study","subj","sess","trial","true","g","meas"]+[f"rest{c}" for c in CUTS]),
                        rise=rise,nsub=nsub,tag=tag,snr=snr,shape=shape,base=base,frac=FRAC_SMOOTH)
    print("done",out,A.shape,"FRAC_SMOOTH=%.5f"%FRAC_SMOOTH)
