"""FC independent check, N4 round 1 (written from the report text BEFORE opening n4_calc.py / n4_out.txt).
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
