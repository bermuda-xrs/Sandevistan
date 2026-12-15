"""FC independent check, N4 round 2 (r1 sections A-L rerun unchanged, then r2 sections M-W written from the r2 report before reading n4_calc_r2.py sections J-R).
Lever basis: arm = k_lever x joint; loads arm-side; joint = arm/lever. RNG: SeedSequence(2026112841).spawn only. Synthetic."""
import numpy as np, pint
from scipy.stats import norm
u=pint.UnitRegistry(); Q=u.Quantity
ss=np.random.SeedSequence(2026112841); R=lambda: np.random.default_rng(ss.spawn(1)[0])
P_=print
P_("A. Scale / features")
P_(f"  Clancy 52 s: 1 min {60/52:.3f}x, 5 min {300/52:.3f}x, 20 min {1200/52:.3f}x")
P_(f"  6527/27 = {6527/27:.1f}x ; 6527/80 = {6527/80:.1f}x")
for nch in [16,2]:
    P_(f"  {nch} ch: upper-tri cross-spectral n(n+1)/2 = {nch*(nch+1)//2}; real-valued complex Hermitian n^2 = {nch**2}")
P_(f"  ratio n(n+1)/2: {3/136*100:.2f}% ; ratio n^2: {4/256*100:.2f}% ; channels only: {2/16*100:.1f}%")
P_("B. Prior on P worth (holds) = s1^2/sigma_between^2")
for s1 in [0.064,0.111]:
    for sb in [0.11,0.14]: P_(f"  s1 {s1}, sigma_b {sb}: {s1**2/sb**2:.3f} holds")
P_("C. Huang 2023 gradient")
g=(1.14-1.04)/56; P_(f"  gradient {g:.5f}/mm; 10 mm dP {g*10:.4f}")
for Pref in [1.0,1.04,1.09,1.14]:
    P_(f"  P {Pref}: 10 mm probe tau error {100*g*10/Pref:.2f}%; dP for 5% {0.05*Pref:.4f}; mm allowed {0.05*Pref/g:.1f}; decoder error at 2x ref {100*(2**(g*10/Pref)-1):.2f}%")
for mm in [5,20]: P_(f"  {mm} mm: probe err {100*g*mm/1.09:.2f}%")
P_("D. Session-time savings (holds of 15 s per report; FC N3 r2 #9 used 2 levels x 4-8 holds, 30 s holds)")
for lab,nh,th in [("report 12-24 holds @15 s",(12,24),15),("FC #9 2 levels x 4-8 = 8-16 @15 s",(8,16),15),("FC #9 8-16 @30 s",(8,16),30)]:
    for h in nh:
        P_(f"  {lab}: {h} holds -> saving vs 1 hold+60 s rest: {(h*th-(th+60))/60:.2f} min (excl. rest: {((h-1)*th)/60:.2f} min)")
P_("E. TOST hold count, margin 0.054, true dP 0.018, alpha 0.05; sd(dP_hat)= s1*sqrt(2/m)")
for s1 in [0.064,0.111]:
    for pw in [0.5,0.8,0.9]:
        zb=norm.ppf(pw); m=2*s1**2*((norm.ppf(.95)+zb)/(0.054-0.018))**2; P_(f"  s1 {s1}, power {pw}: m {m:.1f} holds/level/donning")
def tost_power(m,s1,d=0.018,mar=0.054,n=200000,rng=None):
    sd=s1*np.sqrt(2/m); x=d+sd*rng.standard_normal(n); z=norm.ppf(.95)
    return np.mean((x-z*sd>-mar)&(x+z*sd<mar))
for s1,m in [(0.064,17),(0.111,50),(0.064,39),(0.111,116)]:
    P_(f"  MC TOST power s1 {s1} m {m}: {tost_power(m,s1,rng=R()):.3f}; at true dP 0: {tost_power(m,s1,d=0,rng=R()):.3f}")
for s1,m in [(0.064,17),(0.111,50)]:
    for lv,nd in [(3,2),(3,3),(2,2)]:
        P_(f"  time {nd} donnings x {lv} levels x {m} holds x 15 s = {nd*lv*m*15/60:.1f} min")
P_("F. Wildcard detection (two-sided alpha .05, power .8): m = 2 s1^2 ((1.96+0.842)/d)^2")
for d in [0.11,0.06]:
    for s1 in [0.064,0.111]:
        m=int(np.ceil(2*s1**2*((norm.ppf(.975)+norm.ppf(.8))/d)**2)); P_(f"  d {d} s1 {s1}: m {m}; time 2 arms x 3 levels x m x 15 s = {2*3*m*15/60:.1f} min")
P_("G. Torque at lever 0.4138 with assist L/2 (+1.2x probe); joint = arm/lever")
for L in [4.352,4.813]:
    for lev in [0.4138,1.0,1.266,1.5862]:
        P_(f"  L {L} lever {lev}: L/2 joint {L/2/lev:.3f}; with probe {1.2*L/2/lev:.3f}")
    P_(f"  L {L}: lever needed for L/2 <=5.148: {L/2/5.148:.4f}, <=4.838: {L/2/4.838:.4f}; with probe <=5.148: {1.2*L/2/5.148:.4f}, <=4.838: {1.2*L/2/4.838:.4f}")
P_(f"  %MVC (60.3): {2.632/60.3*100:.2f}-{4.813/60.3*100:.2f}%; 2.2% = {0.022*60.3:.3f} N*m")
P_("  unpowered device worn: open-phase drag <= 0.5 N*m arm (RevU P5) vs loads:", ", ".join(f"{100*0.5/L:.1f}%" for L in [2.632,4.813]))
P_("H. Kill-log K1/K2 (shot-noise model, guess pool): lambda from c2^2/c4, 100 ms windows, fs 2 kHz")
rng=R(); fs=2000; lam=150.0
t=np.arange(-0.01,0.01,1/fs); h=np.diff(np.exp(-(t/0.002)**2),prepend=0); h/=np.sqrt((h**2).sum())
def emg(T,lam,amp_sigma,rng):
    n=int(T*fs); x=np.zeros(n); k=rng.poisson(lam*T); idx=rng.integers(0,n,k); A=rng.lognormal(0,amp_sigma,k); np.add.at(x,idx,A)
    return np.convolve(x,h,mode="same")
def cum(x): x=x-x.mean(); c2=np.mean(x**2); c4=np.mean(x**4)-3*c2**2; return c2,c4
win=[]; rms=[]
x=emg(60,lam,0.8,rng)
for i in range(0,len(x)-200,200):
    c2,c4=cum(x[i:i+200]); win.append(c2**2/c4 if c4>0 else np.nan); rms.append(np.sqrt(c2))
win=np.array(win); P_(f"  100 ms windows: lambda-hat CV {100*np.nanstd(win)/abs(np.nanmean(win)):.0f}% (frac c4<=0 {np.mean(np.isnan(win)):.2f}); RMS CV {100*np.std(rms)/np.mean(rms):.0f}%")
est=[]
for _ in range(40):
    c2,c4=cum(emg(240,lam,0.8,rng)); est.append(c2**2/c4)
est=np.array(est); P_(f"  240 s lambda-hat sd {100*est.std()/est.mean():.1f}% of mean")
P_("I. Idea 1 accuracy budget incl. the 1-hold gain refit (written after reading the report, before n4_calc.py)")
for s1 in [0.064,0.111]:
    sig=s1*np.log(2)/np.sqrt(2)   # per-hold lnEMG sd implied by s1 (P from 2 levels 0.5L/L, 1 hold each)
    for mm in [10,20]:
        dec=100*(2**(g*mm/1.09)-1); gain=100*sig/1.0
        P_(f"  s1 {s1}: per-hold lnEMG sd {sig:.4f} -> 1-hold gain error {gain:.1f}% ; decoder at 2x, {mm} mm: dP part {dec:.1f}% ; RSS {np.hypot(gain,dec):.1f}% (budget 5%)")
P_("J. TOST at 80% power: time for 2 donnings x 3 levels x 15 s")
for s1,m in [(0.064,40),(0.111,118)]: P_(f"  s1 {s1}: m {m} -> {2*3*m*15/60:.0f} min (3 donnings {3*3*m*15/60:.0f} min)")
P_("K. Wildcard: 9-24 min test is powered for dP 0.11; deciding the 0.06 kill needs 27-81 min; showing dP<0.06 needs an equivalence test:")
for s1 in [0.064,0.111]:
    m=2*s1**2*((norm.ppf(.95)+norm.ppf(.8))/0.06)**2; P_(f"  s1 {s1}: TOST at +-0.06, true 0, 80% power (approx one-sided z): m {np.ceil(m):.0f}, {2*3*np.ceil(m)*15/60:.0f} min")
P_("L. s1 values 0.064-0.111 came from FC N3 30 s holds; report uses 5 s holds. Rescale within-hold noise part by sqrt(30/5) (FC N3 r1 G within-day numbers):")
for lab,tot,noise in [("white, jitter .03",0.063,0.018),("tau_c .3, jitter .03",0.075,0.043),("white, jitter .05",0.103,0.018),("tau_c .3, jitter .05",0.110,0.043)]:
    jit=np.sqrt(tot**2-noise**2); s5=np.hypot(jit,noise*np.sqrt(6))
    m50=2*s5**2*(norm.ppf(.95)/(0.0545-0.0179))**2; m80=2*s5**2*((norm.ppf(.95)+norm.ppf(.8))/(0.0545-0.0179))**2
    P_(f"  {lab}: s1 30 s {tot:.3f} -> 5 s {s5:.3f}; TOST m 50% {np.ceil(m50):.0f}, 80% {np.ceil(m80):.0f}")
# ======================= ROUND 2 =======================
from scipy.stats import t as tdist
from scipy.optimize import brentq
LN2=np.log(2); MAR=0.05*1.09; D=(1.14-1.04)/56*10   # 0.0545, 0.01786
ss2=np.random.SeedSequence(2026112842); R2=lambda: np.random.default_rng(ss2.spawn(1)[0])
def sd_d(s1,m,r=2.0): return s1*np.sqrt(2/m)*LN2/np.log(r)          # sd of dP_hat, 2 donnings, m holds/level
def pw_exact(m,s1,d,r=2.0,a=0.05):
    sd=sd_d(s1,m,r); z=norm.ppf(1-a); return max(0.0, norm.cdf((MAR-d)/sd-z)+norm.cdf((MAR+d)/sd-z)-1)
def m_exact(s1,d,r=2.0,target=0.8):
    m=2
    while pw_exact(m,s1,d,r)<target: m+=1
    return m
P_("M. #39 exact TOST sample size (known sigma, both tails) vs FC r1 closed form")
for s1 in [0.064,0.111]:
    cf_r1=2*s1**2*((norm.ppf(.95)+norm.ppf(.8))/(0.054-0.018))**2
    cf_r2=2*s1**2*((norm.ppf(.95)+norm.ppf(.8))/(MAR-D))**2
    P_(f"  s1 {s1}: closed form r1 inputs (0.054/0.018) {cf_r1:.1f}; closed form r2 inputs ({MAR:.4f}/{D:.4f}) {cf_r2:.1f}; exact both-tail m {m_exact(s1,D)} (power {pw_exact(m_exact(s1,D),s1,D):.4f}); exact at r1 inputs: ", end="")
    MAR0=MAR; 
    def pw_r1(m): sd=sd_d(s1,m); z=norm.ppf(.95); return norm.cdf((0.054-0.018)/sd-z)+norm.cdf((0.054+0.018)/sd-z)-1
    m=2
    while pw_r1(m)<0.8: m+=1
    P_(m)
    P_(f"   true dP 0: exact m {m_exact(s1,0.0)}; r1 counts power: m17/50 -> {pw_exact(17 if s1<0.1 else 50,s1,D):.3f}")
def mc_t(m,s1,d,r=2.0,n=100000,rng=None):
    """simulate raw holds: per-hold lnE sd sig; 2 donnings x 2 levels x m holds; pooled-variance t TOST"""
    sig=s1*LN2/np.sqrt(2); lr=np.log(r); res=0; df=4*(m-1)
    for i in range(0,n,20000):
        k=min(20000,n-i)
        y=rng.standard_normal((k,2,2,m))*sig        # donning, level, hold
        mu=y.mean(3); s2=((y-mu[...,None])**2).sum(3).sum((1,2))/df
        P1=(mu[:,0,1]-mu[:,0,0])/lr; P2=(mu[:,1,1]-mu[:,1,0])/lr + d
        dh=P2-P1; se=np.sqrt(s2*4/m)/lr; tc=tdist.ppf(.95,df)
        res+=np.sum((dh-tc*se>-MAR)&(dh+tc*se<MAR))
    return res/n
for s1,m in [(0.064,38),(0.111,114)]:
    P_(f"  MC raw-hold t-TOST s1 {s1} m {m}: power {mc_t(m,s1,D,rng=R2()):.3f}; type-I at margin {mc_t(m,s1,MAR,rng=R2()):.3f}; m-1 power {mc_t(m-1,s1,D,rng=R2()):.3f}")
for m in [38,114]:
    h=2*2*m; P_(f"  m {m}: total holds {h}; 30 s hold-only {h*30/60:.0f} min; +15 s rest {h*45/60:.0f} min")
P_("N. #39 hold length (FC noise/jitter split), 2 levels x 2 donnings, rest 15 s")
DEC=[("white j.03",0.063,0.018),("tc.3 j.03",0.075,0.043),("white j.05",0.103,0.018),("tc.3 j.05",0.110,0.043)]
for lab,tot,nz in DEC:
    jit=np.sqrt(tot**2-nz**2); row=[]
    for T in [5,10,15,30,60]:
        s=np.hypot(jit,nz*np.sqrt(30/T)); m=m_exact(s,D); row.append(f"{T}s s1 {s:.3f} m {m} {4*m*(T+15)/60:.0f}min")
    P_(f"  {lab}: "+" | ".join(row))
P_("O. #39 level ratio")
for r in [2.0,4.352/2.632,4.813/3.093]:
    P_(f"  ratio {r:.3f}: m {m_exact(0.064,D,r)} / {m_exact(0.111,D,r)}")
P_(f"  ratio-2 high load = 2 x forearm = {2*2.632:.3f}-{2*3.093:.3f} N*m arm; extra over forearm / cup 1.720: {2.632/1.72:.2f}-{3.093/1.72:.2f}x")
P_(f"  3 evenly spaced levels vs 2 extremes, slope variance ratio: {1/(2/3):.2f}")
P_("P. #39 two-look group-sequential TOST (Pocock-type common critical z, look at m/2), known sigma")
def seq(s1,mt,c,d,n=300000,rng=None):
    m1=mt//2; m2=mt-m1; x1=d+sd_d(s1,m1)*rng.standard_normal(n); x2=d+sd_d(s1,m2)*rng.standard_normal(n)
    xt=(m1*x1+m2*x2)/mt; s1d=sd_d(s1,m1); std=sd_d(s1,mt)
    a=(x1-c*s1d>-MAR)&(x1+c*s1d<MAR); b=(xt-c*std>-MAR)&(xt+c*std<MAR)
    return np.mean(a|b), np.mean(a)
for s1 in [0.064,0.111]:
    fixed=m_exact(s1,D); mt=fixed
    while True:
        cs=np.linspace(1.6,2.4,81); ty=[seq(s1,mt,c,MAR,n=100000,rng=np.random.default_rng(3))[0] for c in cs]
        c=cs[np.argmax(np.array(ty)<=0.05)]
        pw,p1=seq(s1,mt,c,D,rng=R2())
        if pw>=0.8: break
        mt+=1
    asn=mt//2+(mt-mt//2)*(1-p1)
    P_(f"  s1 {s1}: c {c:.3f}, max m {mt} ({100*mt/fixed-100:+.0f}% vs fixed {fixed}), P(stop look1) {p1:.2f}, expected m {asn:.1f} ({100*asn/fixed-100:+.0f}%)")
P_("Q. #37 gain-refit holds for decoder <=5% (RSS gain + dP term at 2x ref)")
for s1 in [0.064,0.111]:
    sig=s1*LN2/np.sqrt(2)
    for dP in [D,0.036,MAR]:
        dec=100*(2**(dP/1.09)-1)
        ng=next(n for n in range(1,20) if np.hypot(100*sig/np.sqrt(n),dec)<=5)
        P_(f"  s1 {s1} dP {dP:.4f}: gain/hold {100*sig:.2f}%, dP term {dec:.2f}% -> n_g {ng} (RSS {np.hypot(100*sig/np.sqrt(ng),dec):.2f}%)")
    base=0.032 if s1<0.1 else 0.039
    P_(f"   with that day's baseline P_hat error sd {base} (N3 #9, 4-8 holds/level) at 2x: {100*LN2*base:.2f}% -> RSS at margin, n_g 1/2/3: "+", ".join(f"{np.sqrt((100*sig)**2/n+(100*(2**(MAR/1.09)-1))**2+(100*LN2*base)**2):.2f}%" for n in [1,2,3]))
P_("  probe tau_hat = P/slope: slope = -P*kappa/(1+kappa)/tau... electrode gain a enters ln EMG additively -> drops out of slope (N3 r1 algebra); probe error = dP/P only")
P_("R. #35/#36 savings (30 s holds; new = n_g holds + 60 s rest)")
pairs={"consistent s1 0.064: base 8, n_g 1":(8,1),"consistent s1 0.111: base 16, n_g 2":(16,2),"consistent s1 0.111: base 16, n_g 3":(16,3),"cross min: base 8, n_g 3":(8,3),"cross max: base 16, n_g 1":(16,1)}
sav={}
for k,(b,n) in pairs.items():
    s=((b-n)*30-60)/60; sr=((b-n)*45-60)/60; sav[k]=s; P_(f"  {k}: saving {s:.2f} min (15 s rest/hold: {sr:.2f})")
P_("S. break-even and payback (test cost hold-only 76 / 228 min)")
for lab,cost,s in [("s1 .064 consistent",76,sav["consistent s1 0.064: base 8, n_g 1"]),("s1 .111 consistent n_g2",228,sav["consistent s1 0.111: base 16, n_g 2"]),("s1 .111 consistent n_g3",228,sav["consistent s1 0.111: base 16, n_g 3"]),("cross: cheap test, big saving",76,6.5),("cross: dear test, small saving",228,1.5)]:
    P_(f"  {lab}: break-even {cost/s:.1f} re-donnings; payback ratio at 1: {s/cost:.3f}, at 20: {20*s/cost:.2f}; with rest cost x1.5 at 20: {20*s/(1.5*cost):.2f}")
P_("T. #50 wildcard, 2 levels, 30 s, 2 arms")
for d in [0.11,0.06]:
    ms=[int(np.ceil(2*s**2*((norm.ppf(.975)+norm.ppf(.8))/d)**2)) for s in [0.064,0.111]]
    P_(f"  detect {d}: m {ms} -> {[2*2*m*30/60 for m in ms]} min (+15 s rest {[2*2*m*45/60 for m in ms]})")
def m_eq0(s1,M=0.06):
    m=2
    while True:
        sd=s1*np.sqrt(2/m); z=norm.ppf(.95)
        if 2*norm.cdf(M/sd-z)-1>=0.8: return m
        m+=1
ms=[m_eq0(s) for s in [0.064,0.111]]; P_(f"  equivalence +-0.06 true 0 (exact): m {ms} -> {[4*m*30/60 for m in ms]} min (+rest {[4*m*45/60 for m in ms]})")
P_("U. #46 L/2 assist vs 5.148 joint slip across lever (joint = arm/lever)")
for L in [4.352,4.813]:
    P_(f"  L {L}: min lever {L/2/5.148:.4f}, with 1.2x probe {1.2*L/2/5.148:.4f}; joint at 0.4138 {L/2/0.4138:.3f}/{1.2*L/2/0.4138:.3f}; at 1.5862 {L/2/1.5862:.3f}/{1.2*L/2/1.5862:.3f}")
P_("V. forearm-torque uncertainty +-8% -> P_hat bias")
for e in [0.08,-0.08]:
    rt=(1+e+1)/(1+e); P_(f"  ratio-2 design (added mass = nominal forearm), forearm off {e:+.0%}: P_hat/P {np.log(rt)/LN2:.4f}")
    for F in [2.632,3.093]:
        Ft=F*(1+e); rtrue=(Ft+1.72)/Ft; rass=(F+1.72)/F
        P_(f"   cup design F {F}: P_hat/P {np.log(rtrue)/np.log(rass):.4f}")
P_("  dP_hat = c*dP (same c both donnings): dP 0.0179 -> 0.946x = 0.0169; margin test scaled by c, not exactly cancelled")
P_("  absolute P bias -5.4% -> probe tau_hat = P/slope biased -5.4% (> 5% budget on its own; applies to N3 baseline calibration too)")
P_("W. MVC basis (%MVC), loads arm-side: forearm 2.632-3.093, +cup 4.352-4.813, ratio-2 high 5.264-6.186")
MV={"female adult 90deg (Frey-Law) 32.4":32.4,"male adult 90deg -1SD 47.7":47.7,"boys 15y HHD CI low 52.5":52.5,"male adult 110deg 56.4":56.4,"male adult 90deg 60.3":60.3,"boys 16-17y HHD CI high 75.5":75.5}
for k,v in MV.items():
    P_(f"  {k}: forearm {100*2.632/v:.1f}-{100*3.093/v:.1f}% | +cup {100*4.352/v:.1f}-{100*4.813/v:.1f}% | ratio-2 high {100*5.264/v:.1f}-{100*6.186/v:.1f}%")
