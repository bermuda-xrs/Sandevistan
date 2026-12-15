"""FC independent check, N2 shortlist ROUND 2 (written before opening n2_calc_r2.py). All synthetic.
Seeds: np.random.SeedSequence(20261128_2).spawn only."""
import numpy as np, sympy as sp, pint
from scipy.signal import lfilter
from scipy.stats import norm
u = pint.UnitRegistry(); Q = u.Quantity; g = Q(9.80665, "m/s^2")
ss = np.random.SeedSequence(202611282)
print("="*72); print("A. S-N2 corrected numbers")
T_cup = (Q(0.5,"kg")*g*Q(0.3507,"m")).to("N*m")
BM=Q(73.0,"kg"); Lfa=Q(0.2689,"m"); Lh=Q(0.0862,"m")
dl = (0.0162*BM*g*0.4574*Lfa + 0.0061*BM*g*(Lfa+0.79*Lh)).to("N*m")
w70 = (0.022*Q(70,"kg")*g*0.682*Q(0.146*1.75,"m")).to("N*m"); w80=(0.022*Q(80,"kg")*g*0.682*Q(0.146*1.80,"m")).to("N*m")
for lab,b in [("Winter 80kg",w80),("de Leva 73kg",dl),("Winter 70kg",w70)]:
    print(f"cup {T_cup:.3f~P} / {lab} {b:.3f~P} = +{100*(T_cup/b).m:.1f}%")
def norm_loop(TL, s, k=1.0, tref=5.0, alpha=0.05, n=400, floor=0.02, gcap=None):
    r = 5.0
    for i in range(n):
        gn = tref/r
        if gcap is not None: gn = min(gn, gcap)
        th = TL/(1+k*gn*s); e = s*th + floor
        if TL - k*gn*e < 0: th=0.0; e=floor
        ta = k*gn*e; r = (1-alpha)*r + alpha*e
    return th, ta, ta/TL, gn
for lab,TL,s in [("s=0.5",10,.5),("lead-off s=0.001",10,.001),("TL 8",8,1),("TL 5",5,1)]:
    th,ta,sh,gn = norm_loop(TL,s); thc,tac,shc,gnc = norm_loop(TL,s,gcap=1.0)
    print(f"{lab:18s} uncapped share {sh:.3f} gain {gn:7.2f} | anchor-capped(g<=1) share {shc:.3f} gain {gnc:.2f}")

print("="*72); print("B. Slope scaling P=p*beta, two-level, baseline ratio (sympy)")
kap,P,TL,b,s,d,a,k = sp.symbols('kappa P tau_L b s d a k', positive=True)
m = sp.diff(P*sp.log(TL/(1+kap*(1+d))) + sp.log(s), d).subs(d,0); m = sp.simplify(m)
print("power-law slope m =", m, "| has TL?", m.has(TL), "has s?", m.has(s))
kh = sp.simplify(-m.subs(P,1)/(1+m.subs(P,1)))  # naive inversion assuming P=1
khP = sp.simplify((-m/(1+m)))
for Pv in [0.8, 1.5]:
    print(f"  P={Pv}: kappa_read at true 1 = {float(khP.subs({P:Pv,kap:1})):.4f}")
# offset b with power law: e = s*(tau_h^P' ... ) use linear+offset form general: e = s*(tau_h^p + b)
p_ = sp.symbols('p', positive=True)
th = TL/(1+kap*(1+d))
mb = sp.simplify(sp.diff(sp.log(s*(th**p_ + b)), d).subs(d,0))
q_light = sp.simplify(mb.subs(TL, TL/2)/mb)
print("offset b: q(half load) =", q_light, "-> =1 only if b=0")
for bv in [0.05, 0.1, 0.2]:
    print(f"  p=1, b={bv}*tau_h(base) (tau_L=10,kappa=1 so tau_h=5): q_half = {float(q_light.subs({p_:1, b:bv*5, TL:10, kap:1})):.3f}")
# polynomial EMG e = s*(tau + c*tau^2): local elasticity changes with load
c = sp.symbols('c', positive=True)
mp = sp.simplify(sp.diff(sp.log(s*(th + c*th**2)), d).subs(d,0))
qp = sp.simplify(mp.subs(TL, TL/2)/mp)
for x in [0.25, 0.5, 1.0]:   # x = c*tau_h at baseline
    print(f"  quadratic EMG, c*tau_h={x}: q_half = {float(qp.subs({kap:1, TL:10, c:x/5})):.3f}")
# expected q values
qa = (0.6/1.6)/(1/2); print(f"q(a=0.6)={qa:.4f}; q(beta=0.9)=0.9; q(lighter, pure power law, b=0)=1")

print("="*72); print("C. Joint-basis limits")
need=Q(4.838,"N*m"); slip_min=Q(5.148,"N*m"); khi=1.5862
for dl_ in [0.2, 0.1]:
    print(f"delta {dl_}: assist_max = {(need/(1+dl_)):.4f~P}")
print(f"need x k_hi = {(need*khi):.3f~P} (< 8 N.m felt: {(need*khi).m<8}); slip_min x k_hi = {(slip_min*khi):.3f~P}; 8/k_hi = {8/khi:.3f} N.m joint")
for A in [4.032, 4.398]:
    for dl_ in [0.2,0.1]:
        # closed loop: kappa=1 -> TL = 2A ; assist(d)=kappa(1+d)TL/(1+kappa(1+d))
        TLv=2*A; pk=(1+dl_)*TLv/(2+dl_)
        print(f"  assist {A}, delta {dl_}: open-loop peak {(1+dl_)*A:.3f}, closed-loop peak {pk:.3f} N.m joint")
Asym, dsym = sp.symbols('A delta', positive=True)
print("depth formula from (1+delta)A = 4.838:", sp.solve(sp.Eq((1+dsym)*Asym, 4.838), dsym))
print("Geometry-sensitivity forward-min (RevU l.207) 4.774 / 4.571 N.m < 4.838 -> bound not below slip there")
print(f"EMG ripple on assist, CV 0.15: 4.838*(1+0.15) = {4.838*1.15:.3f} N.m (> 5.148 slip min at ~{(5.148/4.838-1)/0.15:.2f} sigma)")

print("="*72); print("D. Monte Carlo: slope, two-level, q gate (fs 10 Hz, CV 0.15, OU tau_c)")
fs=10.0; f=0.3
def slopes(kappa, Pv, T, delta, tau_c, cv, nrep, rng):
    n=int(T*fs); t=np.arange(n)/fs; dsig=delta*np.sin(2*np.pi*f*t)
    sig = Pv*(-np.log(1+kappa*(1+dsig)))
    sigma=np.sqrt(np.log(1+cv**2)); w=rng.standard_normal((nrep,n))
    if tau_c>0:
        phi=np.exp(-1/(fs*tau_c)); noise=lfilter([np.sqrt(1-phi**2)*sigma],[1,-phi],w,axis=1)
        noise += (sigma - np.sqrt(1-phi**2)*sigma)*0  # stationary approx after burn-in
        # burn-in fix: start state
        noise = noise + (phi**np.arange(n))[None,:]*sigma*rng.standard_normal((nrep,1))
    else: noise=sigma*w
    y=sig[None,:]+noise; y=y-y.mean(1,keepdims=True)
    return (y@dsig)/(dsig@dsig)
def kread(mv): return -mv/(1+mv)
rng=lambda: np.random.default_rng(ss.spawn(1)[0])
N=4000
print("single level, P read (240 s, d .2, white):")
for Pv in [0.8,1.5]:
    mm=slopes(1.0,Pv,240,.2,0,.15,N,rng()); print(f"  P={Pv}: median kappa_read {np.median(kread(mm)):.3f}")
print("two-level estimator (assumed levels k1=1.0, k2=0.5; a from slope ratio), d .2, white, threshold a<0.8:")
def two_level(a_true, Pv, T, tau_c=0, nrep=N):
    m1=slopes(1.0*a_true,Pv,T,.2,tau_c,.15,nrep,rng()); m2=slopes(0.5*a_true,Pv,T,.2,tau_c,.15,nrep,rng())
    r=m1/m2; k1,k2=1.0,0.5
    return (k1/k2 - r)/(k1*(r-1))
for T in [240, 960, 1920]:
    for Pv in [0.8,1.0,1.5]:
        e1=two_level(1.0,Pv,T); e6=two_level(0.6,Pv,T)
        print(f"  T/level {T/60:4.0f} min P={Pv}: median a(1.0) {np.median(e1):.3f} a(0.6) {np.median(e6):.3f}  FA {np.mean(e1<0.8):.3f} miss {np.mean(e6>=0.8):.3f}")
print("q gate, threshold 0.85, 240 s holds, d .2, CV .15, baseline P=1 (and P=0.5):")
res={}
for Pb in [1.0, 0.5]:
  for tc in [0,0.1,0.3,1.0]:
    mb=slopes(1.0,Pb,240,.2,tc,.15,N,rng())
    q1=slopes(1.0,Pb,240,.2,tc,.15,N,rng())/mb          # lighter task / no change (load cancels)
    q6=slopes(0.6,Pb,240,.2,tc,.15,N,rng())/mb          # attenuation a=0.6
    qb=slopes(1.0,0.9*Pb,240,.2,tc,.15,N,rng())/mb      # beta drop to 0.9
    qr=slopes(1.0,Pb,240,.2,tc,.15,N,rng())/mb          # repeated baseline
    fa=np.mean(q1<0.85); miss=np.mean(q6>=0.85); bmis=np.mean(qb<0.85)
    k1=np.mean(np.abs(q1-1)>0.10); k2=np.mean(q6>=0.85); k3=np.mean(np.abs(qr-1)>0.10)
    kill_any=np.mean((np.abs(q1-1)>0.10)|(q6>=0.85)|(np.abs(qr-1)>0.10))
    res[(Pb,tc)]=(fa,miss,bmis,k1,k2,k3,kill_any,np.std(q1))
    print(f"  P={Pb} tau_c={tc:3.1f}: FA {fa:.3f} miss {miss:.3f} beta0.9->att {bmis:.3f} | sd(q) {np.std(q1):.3f} | kill-test false kills: half-load {k1:.3f} a0.6 {k2:.3f} drift {k3:.3f} ANY {kill_any:.3f}")
print("Kill test power against a broken idea (true q_half = 0.90, e.g. quadratic EMG): P(pass |q-1|<=0.10):")
for tc in [0,0.3,1.0]:
    mb=slopes(1.0,1.0,240,.2,tc,.15,N,rng()); qh=slopes(1.0,0.9,240,.2,tc,.15,N,rng())/mb
    print(f"  tau_c {tc}: P(pass) {np.mean(np.abs(qh-1)<=0.10):.3f}")
print("q gate at delta 0.1 (operating point 4.03-4.40 N.m), tau_c 0 / 0.3:")
for tc in [0,0.3]:
    mb=slopes(1.0,1.0,240,.1,tc,.15,N,rng()); q1=slopes(1.0,1.0,240,.1,tc,.15,N,rng())/mb; q6=slopes(0.6,1.0,240,.1,tc,.15,N,rng())/mb
    print(f"  tau_c {tc}: FA {np.mean(q1<0.85):.3f} miss {np.mean(q6>=0.85):.3f}")
print("Analytic check (white): sd(m)=sigma/(delta*sqrt(n/2)) =", np.sqrt(np.log(1.0225))/(0.2*np.sqrt(2400/2)))

print("="*72); print("E. Anchor cap vs beta=0.9 misread (my interpretation: gain set to 1/a_est from q, a_est from q*0.5=a/(1+a))")
mb=slopes(1.0,1.0,240,.2,0.3,.15,N,rng()); qb=slopes(1.0,0.9,240,.2,0.3,.15,N,rng())/mb
x=np.clip(qb*0.5,1e-3,0.999); a_est=x/(1-x); gain=1/a_est
sh_nocap=gain/(1+gain); sh_cap=np.minimum(gain,1.0)/(1+np.minimum(gain,1.0))
print(f"  noiseless: q 0.9 -> a_est {0.45/0.55:.3f} -> gain {0.55/0.45:.3f} -> share {(0.55/0.45)/(1+0.55/0.45):.3f}")
print(f"  MC tau_c .3: uncapped share median {np.median(sh_nocap):.3f} p95 {np.percentile(sh_nocap,95):.3f} max {sh_nocap.max():.3f}; capped max {sh_cap.max():.3f}")
print(f"  true attenuation a=0.6 with cap g<=1: share {0.6/1.6:.3f}")
