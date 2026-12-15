"""FC independent check, N3 ROUND 2 (full rerun of r1 sections A-D,F,G + new I-N). Lever reading (ii) verified from RevU: arm = k*joint, load L arm-side. All synthetic.
FC assumptions (the post doesn't state them): L = 4.58 N*m joint (mid of 4.35-4.81), probe +-0.6 N*m sine at 0.3 Hz,
fs 10 Hz, EMG envelope lognormal CV 0.15 with OU tau_c, P = 1, 240 s blocks, default kappa = 1 (share 0.5).
RNG: SeedSequence(20261128 + 3).spawn only."""
import numpy as np, sympy as sp, pint
from scipy.signal import lfilter
from scipy.stats import beta as Beta, chi2
u=pint.UnitRegistry(); Q=u.Quantity
ss=np.random.SeedSequence(20261141); R=lambda: np.random.default_rng(ss.spawn(1)[0])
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
# ---------------------------------------------------------------- new in r2
P_("="*72); P_("C2. Probe with Innovator's r2 rule (depth 0.2*tau_h), open/in-loop, kappa 1, 1x")
for mode in ["open","inloop"]:
    for tc in [0,0.1,0.3]:
        r=block(L0,1.0,tc=tc,rng=R(),mode=mode,Dp=0.2*L0/2)[0]; P_(f"  {mode:6s} tau_c {tc}: ratio median {np.median(r):.4f} sd {r.std():.4f}")
P_("="*72); P_("I. #12 hold/stiffness bias and encoder gate (derivation: d tau_active = -D + K*theta -> slope x (1-K*theta/D))")
Ks,Kt_,Dq,Dd=sp.symbols('K theta Delta tau_h',positive=True)
P_("  est/true =",sp.simplify(1/(1-Ks*Kt_/Dq)),"(>1: overestimate when arm moves with the probe)")
Dn=0.2*4.352/2
for K in [1.0,1.65,2.3]:
    for thd in [2,1,0.5,0.25]:
        P_(f"  K {K} theta {thd} deg: est/true {1/(1-K*np.deg2rad(thd)/Dn):.3f}")
tol=1-1/1.05
P_(f"  gate uncorrected K 2.3: theta <= {np.rad2deg(tol*Dn/2.3):.3f} deg ; corrected |dK| 0.65: theta <= {np.rad2deg(tol*Dn/0.65):.3f} deg (D {Dn:.3f})")
P_(f"  corrected at gate 1.83 deg: K 1.0 -> est/true {1/(1-(1.0-1.65)*np.deg2rad(1.83)/Dn):.3f}; K 2.3 -> {1/(1-(2.3-1.65)*np.deg2rad(1.83)/Dn):.3f}")
for Kx in [3.5,5.0]:
    P_(f"  if true K = {Kx} (outside PMC2724331's 1.0-2.3, e.g. short-range stiffness at <1 deg or tau_h > 3 N*m): uncorrected 0.52 deg -> est/true {1/(1-Kx*np.deg2rad(0.52)/Dn):.3f}; corrected 1.83 deg -> {1/(1-(Kx-1.65)*np.deg2rad(1.83)/Dn):.3f}")
# encoder lock-in: 0.1 deg resolution (Package RevC requirement), quantisation + tremor-like dither
rng=R(); th_true=0.5*np.sin(2*np.pi*f*t); amps=[]
for _ in range(500):
    meas=np.round((th_true+0.05*rng.standard_normal(n))/0.1)*0.1; amps.append(np.hypot(*np.linalg.lstsq(X,meas,rcond=None)[0][:2]))
amps=np.array(amps); P_(f"  encoder 0.1 deg LSB, 0.05 deg dither: lock-in amplitude of 0.5 deg probe motion: {amps.mean():.4f} +- {amps.std():.4f} deg")
amps=[]
for _ in range(200):
    meas=np.round((0.04*np.sin(2*np.pi*f*t))/0.1)*0.1; amps.append(np.hypot(*np.linalg.lstsq(X,meas,rcond=None)[0][:2]))
P_(f"  no dither, true 0.04 deg (< LSB/2): lock-in reads {np.mean(amps):.4f} deg (quantisation hides sub-LSB motion)")
P_("="*72); P_("J. #23 kill-test power by Monte Carlo (sample sd of n daily P_hat, each P_hat = P_day + meas noise sd_m1/sqrt(m))")
from scipy.stats import chi2 as C2
def mc_pass(n,sdP,sdm,c,nrep=40000,rng=None):
    x=sdP*rng.standard_normal((nrep,n))+sdm*rng.standard_normal((nrep,n)); return np.mean(x.std(1,ddof=1)<=c)
for sdm1 in [0.064,0.111]:
    for sP in [0.05,0.15]:
        P_(f"  r1 test 3 days, c 0.1, sd_m1 {sdm1}, sd_P {sP}: pass {mc_pass(3,sP,sdm1,0.1,rng=R()):.3f}")
for sdm1,n,c in [(0.064,9,0.105),(0.111,20,0.146)]:
    P_(f"  Innovator design sd_m1 {sdm1}: {n} days, c {c}: stable pass {mc_pass(n,0.05,sdm1,c,rng=R()):.3f}, drifting pass {mc_pass(n,0.15,sdm1,c,rng=R()):.3f}")
P_("  fewest DAYS (any holds/level m <= 12) meeting stable>=0.90, drifting<=0.10:")
for sdm1 in [0.064,0.111]:
    for m in [1,2,4,8,12]:
        sdm=sdm1/np.sqrt(m)
        for nd in range(3,40):
            c=np.hypot(.05,sdm)*np.sqrt(C2.ppf(.9,nd-1)/(nd-1)); ph=C2.cdf((nd-1)*c**2/np.hypot(.15,sdm)**2,nd-1)
            if ph<=0.10: break
        P_(f"   sd_m1 {sdm1}, m {m}: {nd} days, c {c:.3f}, analytic drifting pass {ph:.3f}, MC stable {mc_pass(nd,.05,sdm,c,rng=R()):.3f} drifting {mc_pass(nd,.15,sdm,c,rng=R()):.3f}; holds {nd*2*m}")
P_("="*72); P_("K. #22 per-session recalibration: tau_h error from that session's P_hat (2 levels, m holds/level)")
for sdm1 in [0.064,0.111]:
    for m in [1,4,8]:
        P_(f"  sd_m1 {sdm1}, m {m}: sd(P_hat) {sdm1/np.sqrt(m):.3f} -> tau_h estimate sd from calibration alone {100*sdm1/np.sqrt(m):.1f}% (P=1)")
P_("="*72); P_("L. Limits under RevU reading (ii): L arm-side (forearm+hand+cup about elbow), joint = arm/k. Open-loop peak arm = s*L + 0.2*(1-s)*L")
Lmax=4.813; KN=1.266; KLO=0.4138
for kk in [1.0,0.58,0.5]:
    for a in [1.0,1.4]:
        s_=kk*a/(1+kk*a)
        for mult in [1,2]:
            Lx=mult*Lmax; pk=s_*Lx+0.2*(1-s_)*Lx; asst=s_*Lx
            js=" ".join(f"k{kv}:{pk/kv:.3f}{'!' if pk/kv>NEED else ''}{'!!' if pk/kv>SLIP else ''}" for kv in [KHI,KN,1.0,KLO])
            P_(f"  k {kk} a {a} share {s_:.3f} {mult}x: assist {asst:.3f} arm, peak {pk:.3f} arm ({'<=' if pk<=7.674 else '>'}7.67, {'<=' if pk<=8 else '>'}8) | joint at lever {js}")
for kk,a in [(0.58,1.4),(1.0,1.4),(0.58,1.0)]:
    s_=kk*a/(1+kk*a); pk=(s_+0.2*(1-s_))*2*Lmax
    P_(f"  k {kk} a {a} 2x: lever needed for joint<=4.838: k>={pk/NEED:.3f}; for <=5.148: k>={pk/SLIP:.3f}")
s_=0.58*1.4/1.812; Lx=2*Lmax
P_(f"  at lever k=1 (joint=arm), k 0.58 a 1.4 2x: probe depth for peak<=4.838: {(NEED/Lx-s_)/(1-s_):.3f}")
P_(f"  FC r1 numbers re-read: 2.888 -> arm, joint {2.888/KHI:.3f} (k_hi); 5.776 (2x) -> arm, joint {5.776/KHI:.3f} (k_hi) / {5.776/KN:.3f} (k 1.266) / 5.776 (k 1)")
P_(f"  anthropometric check: forearm+hand 2.632-3.093 N*m; 0.5 kg cup term 1.720 -> lever {1.720/(0.5*9.80665):.4f} m")
for M_,H_ in [(70,1.75),(80,1.80)]:
    m_=0.022*M_; Lf=0.146*H_; P_(f"  Winter (0.022 M, COM 0.682 of elbow-ulnar styloid 0.146 H): M {M_} H {H_}: {m_*9.80665*0.682*Lf:.3f} N*m")
P_("="*72); P_("M. #2: section-A k is the assist FRACTION (tau_a = k*intent); kappa = k/(1-k)")
for kk in [0.5,0.9,0.99,1.0,1.2]:
    P_(f"  k {kk}: kappa {'inf' if kk>=1 else round(kk/(1-kk),3)}; loop gain k {'>=1: no finite fixed point' if kk>=1 else '<1: fixed point'}")
P_("  HE's default k (=kappa, share kappa/(1+kappa)) has a fixed point at any kappa>0; k=0.58 (kappa) = fraction 0.367")
