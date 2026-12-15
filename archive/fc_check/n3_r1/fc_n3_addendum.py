"""FC addendum (after reading Innovator's script): default-k sweep with Innovator's probe rule (depth 0.2*tau_h) vs fixed probe,
open-loop and in-loop, loads 0.5-2x; intrinsic-stiffness bias. FC code, SeedSequence spawn only."""
import numpy as np
from scipy.signal import lfilter
ss=np.random.SeedSequence(20261132); R=lambda: np.random.default_rng(ss.spawn(1)[0])
fs=10.0;f=0.3;SIG=np.sqrt(np.log(1+.15**2));n=2400;t=np.arange(n)/fs;s=np.sin(2*np.pi*f*t)
X=np.column_stack([s,np.cos(2*np.pi*f*t),np.ones(n),t]); L0=4.6; NEED,SLIP,KHI=4.838,5.148,1.5862
def ou(nr,tc,rng):
    w=rng.standard_normal((nr,n))
    if tc<=0: return SIG*w
    phi=np.exp(-1/(fs*tc)); x=lfilter([np.sqrt(1-phi**2)*SIG],[1,-phi],w,axis=1); return x+(phi**np.arange(n))[None,:]*SIG*rng.standard_normal((nr,1))
def li(y): return np.linalg.lstsq(X,y.T,rcond=None)[0][0]
def blk(L,kap,a=1,tc=0,mode="open",D=None,nr=1000,rng=None):
    nz=ou(nr,tc,rng); th0=L/(1+kap); D=0.2*th0 if D is None else D
    if mode=="open": th=np.broadcast_to(th0-D*s,(nr,n)); ta=L-th
    else:
        th=(L-D*s[None,:])/(1+kap*a*np.exp(nz)); ta=L-th
    lnE=np.log(a)+np.log(np.maximum(th,1e-6))+nz; sl=li(lnE)/li(ta); est=-1/sl
    return est/th.mean(1), np.exp(lnE).mean(1)/est, D, kap/(1+kap)*L+D
print("k sweep: kappa, share, load | open(depth .2 tau_h): ratio, sd tc0/tc.3, sep miss/FA tc.3 | in-loop sd tc.3 | fixed D=0.46 sd tc.3 | open peak (rule) joint/arm")
for kap in [0.2,0.33,0.5,0.75,1.0]:
    for lf in [0.5,1,2]:
        L=L0*lf; r0=blk(L,kap,rng=R())[0]; r3,_,D,pk=blk(L,kap,tc=.3,rng=R())
        _,ra,_,_=blk(L,kap,a=.6,tc=.3,rng=R()); _,rh,_,_=blk(L/2,kap,tc=.3,rng=R())
        ri=blk(L,kap,tc=.3,mode="loop",rng=R())[0]; rf=blk(L,kap,tc=.3,D=0.46,rng=R())[0]
        fl=" OVER-4.838" if pk>NEED else ""; fl+=" OVER-5.148" if pk>SLIP else ""; fl+=" OVER-8arm" if pk*KHI>8 else ""
        print(f" k {kap:.2f} share {kap/(1+kap):.3f} {lf}x: ratio {np.median(r0):.3f} sd {r0.std():.3f}/{r3.std():.3f} | miss {np.mean(ra>=.8):.3f} FA {np.mean(rh<.8):.3f} | loop sd {ri.std():.3f} | fixedD sd {rf.std():.3f} | probe {D:.2f}, peak {pk:.3f}/{pk*KHI:.2f}{fl}")
print("Innovator open mode hard-codes assist L/2 (share 0.5) regardless of k; peak at 2x load L_max: ",round(2*4.813/2*1.2,3),"joint,",round(2*4.813/2*1.2*KHI,2),"arm")
print("Intrinsic stiffness (Kurtzer/Pruszynski model 1.0-2.3 N*m/rad at 1-3 N*m) x 2 deg probe motion (Innovator's guess):")
for K in [1.0,1.7,2.3]:
    tk=K*np.deg2rad(2); fr=tk/0.435; print(f"  K {K}: {tk:.3f} N*m = {100*fr:.1f}% of 0.435 probe -> beta_eff {1-fr:.3f} -> estimate bias x{1/(1-fr):.3f}")
