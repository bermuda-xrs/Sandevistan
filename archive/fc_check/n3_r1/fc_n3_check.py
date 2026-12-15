"""FC independent check, N3 round 1 (written BEFORE opening n3_calc.py / n3_out.txt). All synthetic.
FC assumptions (the post doesn't state them): L = 4.58 N*m joint (mid of 4.35-4.81), probe +-0.6 N*m sine at 0.3 Hz,
fs 10 Hz, EMG envelope lognormal CV 0.15 with OU tau_c, P = 1, 240 s blocks, default kappa = 1 (share 0.5).
RNG: SeedSequence(20261128 + 3).spawn only."""
import numpy as np, sympy as sp, pint
from scipy.signal import lfilter
from scipy.stats import beta as Beta, chi2
u=pint.UnitRegistry(); Q=u.Quantity
ss=np.random.SeedSequence(20261131); R=lambda: np.random.default_rng(ss.spawn(1)[0])
fs=10.0; f=0.3; CV=0.15; SIG=np.sqrt(np.log(1+CV**2)); T=240; n=int(T*fs); t=np.arange(n)/fs; s=np.sin(2*np.pi*f*t)
L0=4.58; D=0.6; KHI=1.5862; NEED=4.838; SLIP=5.148; ARM=8.0
def ou(nrep,tc,rng,nn=n):
    w=rng.standard_normal((nrep,nn))
    if tc<=0: return SIG*w
    phi=np.exp(-1/(fs*tc)); x=lfilter([np.sqrt(1-phi**2)*SIG],[1,-phi],w,axis=1)
    return x+(phi**np.arange(nn))[None,:]*SIG*rng.standard_normal((nrep,1))
X=np.column_stack([s,np.cos(2*np.pi*f*t),np.ones(n),t])
def lockin(y): return np.linalg.lstsq(X,y.T,rcond=None)[0][0]          # sine coefficient
def block(L,kap,a=1.0,P=1.0,Pass=1.0,tc=0.0,nrep=2000,rng=None,mode="open",Dp=D,b=0.0,beta=1.0):
    """open: assist frozen at kap/(1+kap)*L + probe. inloop: tau_a = kap*ghat(EMG) + probe (ghat=EMG/a_cal, a_cal=1, P=1 calib).
    beta: fraction of the probe taken up by EMG-driven human torque (rest by intrinsic stiffness/motion). b: additive EMG floor in N*m-equivalent."""
    nz=ou(nrep,tc,rng)
    if mode=="open":
        A0=kap/(1+kap)*L; th=L-A0-beta*Dp*s[None,:]+0*nz; ta=A0+Dp*s[None,:]+0*nz
    else:
        # algebraic loop solved per sample: th = L - kap*a*(th+b)^P*exp(nz) - Dp*s ; P=1 closed form
        th=(L-Dp*s[None,:]-kap*a*b*np.exp(nz))/(1+kap*a*np.exp(nz)); ta=L-th
    lnE=np.log(a)+np.log((th+b)**P)+nz
    if mode=="open": slope=lockin(lnE)/Dp                       # d lnE / d tau_a, tau_a probe known
    else: slope=lockin(lnE)/lockin(ta)                          # IV: probe as instrument
    th_hat=-Pass/slope; th_true=th.mean(1)
    plain=np.exp(lnE).mean(1)                                    # plain decoder (a_cal=1) ~ a*th
    return th_hat/th_true, th_hat, plain, th_true
P_=print
P_("="*72); P_("A. Conditional decoder algebra (sympy)")
k,g,e=sp.symbols('k ghat e',positive=True); I=sp.symbols('I')
sol=sp.solve(sp.Eq(I,g+k*I),I)[0]; ta=sp.simplify(k*sol); P_("  intent =",sol,"; tau_a =",ta,"; gain on ghat =",sp.simplify(ta/g))
for kk in [0.3,0.5,0.7]: P_(f"   k={kk}: gain {kk/(1-kk):.4f}; human share 1-k={1-kk:.2f} = 1/(1+kappa) {1/(1+kk/(1-kk)):.2f}; current-error assist k/(1-k)*0.3 = {0.3*kk/(1-kk):.3f} N*m; filtered-loop slowdown 1/(1-k) = {1/(1-kk):.2f}x")
sol_e=sp.solve(sp.Eq(I,g+k*I+e),I)[0]; P_("  with current error e: tau_a =",sp.simplify(k*sol_e),"-> extra assist k*e/(1-k)")
P_("  k>=1: algebraic loop gain >=1 -> no finite fixed point (unstable). The 'coefficient = 1' is a property of the LABEL (total torque) only;")
P_("  if EMG->tau_h mapping itself depends on tau_a (co-contraction, assist-dependent synergy), ghat(EMG, tau_a) has content to learn.")
P_("="*72); P_("B. Statics on a fixed-load hold")
for kap in [0.25,0.5,1.0]:
    for drift in [1.0,0.8]:
        th=L0/(1+kap*drift); P_(f"  prop. control kappa {kap}, EMG/torque gain x{drift}: tau_h {th:.3f}, tau_a {L0-th:.3f}, share {(L0-th)/L0:.3f}, EMG ~ {drift*th:.3f}")
P_("  -> EMG down 20% at fixed load raises tau_h (less assist); 'slacking' (lower tau_h) needs MORE EMG/torque gain -> co-contraction (wildcard)")
P_("="*72); P_("C. Idea 1 probe: accuracy and sd per 240 s block (kappa=1, 1x load)")
for mode in ["open","inloop"]:
    for tc in [0,0.1,0.3]:
        r,_,_,_=block(L0,1.0,tc=tc,rng=R(),mode=mode); P_(f"  {mode:6s} tau_c {tc}: ratio median {np.median(r):.4f} mean {r.mean():.4f} sd {r.std():.4f}")
x=sp.symbols('x'); th_=sp.symbols('theta')
xr=D/(L0/2); num=np.mean(np.log(1-xr*s)*s)/np.mean(s*s); P_(f"  log-linearisation: probe/tau_h = {xr:.3f}; noiseless ratio {(-1/(num/D))/(L0/2):.4f} (approx 1/(1+x^2/4) = {1/(1+xr**2/4):.4f})")
P_("="*72); P_("D. Electrode loss (a=0.6, 1x) vs half load (a=1, 0.5x), one block; rule: electrode loss if plain/probe < 0.8")
def cp(kf,nn): lo=0 if kf==0 else Beta.ppf(.025,kf,nn-kf+1); hi=1 if kf==nn else Beta.ppf(.975,kf+1,nn-kf); return lo,hi
for mode in ["open","inloop"]:
    for tc in [0,0.1,0.3]:
        _,h1,p1,_=block(L0,1.0,a=0.6,tc=tc,rng=R(),mode=mode,nrep=4000); _,h2,p2,_=block(L0/2,1.0,a=1.0,tc=tc,rng=R(),mode=mode,nrep=4000)
        miss=np.mean(p1/h1>=0.8); fa=np.mean(p2/h2<0.8)
        P_(f"  {mode:6s} tau_c {tc}: a=0.6 probe ratio median {np.median(h1/(L0/2)):.3f} plain/true {np.median(p1/(L0/2)):.3f}; miss {miss:.4f}, FA {fa:.4f} (4000 each)")
P_(f"  0/100 95% Clopper-Pearson upper bound: {cp(0,100)[1]:.4f}  (rule of three ~0.03)")
P_("="*72); P_("E. Limits: open-loop peak = kappa/(1+kappa)*L + D (joint), arm = x1.5862")
for kap in [1.0,0.5,0.25]:
    for lf in [0.5,1,2]:
        for Lb in [4.35,4.81]:
            pk=kap/(1+kap)*Lb*lf+D; P_(f"  kappa {kap} load {lf}x L {Lb}: peak {pk:.3f} joint ({'>' if pk>NEED else '<='}4.838, {'>' if pk>SLIP else '<='}5.148), arm {pk*KHI:.3f} ({'>' if pk*KHI>ARM else '<='}8)")
P_(f"  probe alone at arm: {D*KHI:.3f}; Innovator 2.888 joint x 1.5862 = {Q(2.888,'N*m')*KHI:.3f~P}")
P_("  in-loop: peak includes EMG ripple: kappa*tau_h*exp(n)+D, p99.9 at kappa 1, 1x:",
   f"{np.percentile((1.0*(L0/2)*np.exp(ou(1,0,R(),24000)[0]))+D,99.9):.3f} joint; at 2x: {np.percentile((1.0*L0*np.exp(ou(1,0,R(),24000)[0]))+D,99.9):.3f}")
P_("="*72); P_("F. Sensitivity (open-loop, white, kappa 1, 1x)")
P_(f"  P true 1.2, assumed 1.0: ratio {np.median(block(L0,1,P=1.2,Pass=1.0,rng=R())[0]):.3f} (exact 1/1.2 = {1/1.2:.3f})")
for bf in [0.128,0.20]:
    bb=bf*L0/2; P_(f"  EMG floor b = {bf*100:.1f}% of tau_h: ratio {np.median(block(L0,1,b=bb,rng=R())[0]):.3f} (exact (th+b)/th = {1+bf:.3f})")
for be in [1.0,0.9,0.8,0.7]:
    P_(f"  beta (share of probe carried by EMG-driven torque) {be}: ratio {np.median(block(L0,1,beta=be,rng=R())[0]):.3f} (exact 1/beta {1/be:.3f})")
for Dp in [0.2,0.4,0.6,1.0,1.5]:
    r=block(L0,1,Dp=Dp,rng=R())[0]; P_(f"  probe amplitude {Dp}: ratio median {np.median(r):.3f} sd {r.std():.3f}")
P_("="*72); P_("G. Kill test: P from 2 load levels/day (0.5L, 1L), 30 s holds, 3 days, pass if sample sd(P) <= 0.1")
def Pfit(nrep,rng,tc,jit,hold=30):
    nn=int(hold*fs); m1=ou(nrep,tc,rng,nn).mean(1)+jit*rng.standard_normal(nrep); m2=ou(nrep,tc,rng,nn).mean(1)+jit*rng.standard_normal(nrep)
    return (m2-m1)/np.log(2)
for tc in [0,0.3]:
    for jit in [0,0.03,0.05]:
        P_(f"  tau_c {tc}, hold-to-hold lnEMG jitter {jit}: within-day sd(P_hat) {Pfit(20000,R(),tc,jit).std():.3f}")
for true in [0.05,0.10,0.15,0.20]:
    P_(f"  true day-to-day sd(P) {true}: P(sample sd of 3 days <= 0.1) = {chi2.cdf(2*(0.1/true)**2,2):.3f}  (measurement noise excluded)")
P_("="*72); P_("H. Default-k sweep (kappa 0.2-1.0, share 0.17-0.5) x load 0.5-2x: ratio, sd/block, separation, open-loop peak")
for kap in [0.2,0.33,0.5,0.75,1.0]:
    for lf in [0.5,1,2]:
        L=L0*lf; out=[]
        for tc in [0,0.3]:
            r,_,_,_=block(L,kap,tc=tc,rng=R(),nrep=1500)
            _,h1,p1,_=block(L,kap,a=0.6,tc=tc,rng=R(),nrep=1500); _,h2,p2,_=block(L/2,kap,tc=tc,rng=R(),nrep=1500)
            out.append(f"tc{tc}: ratio {np.median(r):.3f} sd {r.std():.3f} miss {np.mean(p1/h1>=0.8):.3f} FA {np.mean(p2/h2<0.8):.3f}")
        pk=kap/(1+kap)*L+D
        P_(f"  kappa {kap:.2f} (share {kap/(1+kap):.3f}) load {lf}x tau_h {L/(1+kap):.2f}: "+" | ".join(out)+f" | peak {pk:.3f} joint, arm {pk*KHI:.2f} {'OVER-4.838' if pk>NEED else ''}{' OVER-5.148' if pk>SLIP else ''}{' OVER-8arm' if pk*KHI>ARM else ''}")
