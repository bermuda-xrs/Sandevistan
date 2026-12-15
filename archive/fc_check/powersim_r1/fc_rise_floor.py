"""Noise-free explanation of the rise-estimate bias: 10-90% of LP-filtered (zero-phase) amplitude profile."""
import numpy as np; from scipy import signal
FE=2000.; F=0.6084
for c in (20,40,80,120):
    lp=signal.butter(2,c,btype="lowpass",fs=FE,output="sos"); row=[]
    for R in (10,20,30,40,80):
        t=np.arange(8000)/FE; r=np.clip((t-2)/(R/1e3),0,1); a=1+14*r*r*(3-2*r)
        e=signal.sosfiltfilt(lp,a); b,tp=e[600:2600].mean(),e[-2000:].mean()
        i90=np.argmax(e>=b+.9*(tp-b)); i10=np.nonzero(e[:i90]<=b+.1*(tp-b))[0][-1]
        row.append(f"R{R}: est {(i90-i10)/FE*1e3/F:5.1f} (err {(i90-i10)/FE*1e3/F-R:+5.1f})")
    print(f"LP {c:3d} Hz |"," | ".join(row))
