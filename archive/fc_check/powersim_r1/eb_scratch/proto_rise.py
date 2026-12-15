# synthetic: prototype 10-90% rise estimator on row-12 bursts (smoothstep)
import numpy as np
from scipy import signal
FE=2000.
def env(emg,fc):
    bp=signal.butter(2,[20,450],btype="bandpass",fs=FE,output="sos")
    lp=signal.butter(2,fc,btype="lowpass",fs=FE,output="sos")
    return signal.sosfiltfilt(lp,np.abs(signal.sosfiltfilt(bp,emg)))
def r1090(e):
    base=np.median(e[int(.3*FE):int(1.3*FE)]); top=np.median(e[-int(1.0*FE):])
    lo=base+.1*(top-base); hi=base+.9*(top-base)
    i90=np.argmax(e>=hi); j=i90
    while j>0 and e[j]>lo: j-=1
    return (i90-j)/FE*1e3
for fc in (20,40,80):
  for R in (10,20,30,40,80):
    out=[]
    for k in range(200):
        rng=np.random.default_rng([7,R,k]); g=rng.uniform(.7,1.3); ton=rng.uniform(1.5,2.5)
        te=np.arange(int(4*FE))/FE; r=np.clip((te-ton)/(R/1e3),0,1); r=r*r*(3-2*r)
        emg=(1+(15*g-1)*r)*rng.normal(0,1,te.size)
        out.append(r1090(env(emg,fc)))
    out=np.array(out); est=out/0.608
    print(f"fc {fc} R {R}: raw10-90 mean {out.mean():6.1f} sd {out.std():5.1f} | /0.608 mean {est.mean():6.1f} sd {est.std():5.1f}")
