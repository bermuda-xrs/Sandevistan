"""FC independent check, N2 ROUND 3 (written before opening n2_calc_r3.py). All synthetic.
Seeds: np.random.SeedSequence(202611283).spawn only."""
import numpy as np, sympy as sp, pint
from scipy.signal import lfilter
from scipy.stats import norm
u=pint.UnitRegistry(); Q=u.Quantity
ss=np.random.SeedSequence(202611283); R=lambda: np.random.default_rng(ss.spawn(1)[0])
fs=10.0; f=0.3; CV=0.15; SIG=np.sqrt(np.log(1+CV**2))
def noise(nrep,n,tau_c,rng,rw=0.0):
    w=rng.standard_normal((nrep,n))
    if tau_c>0:
        phi=np.exp(-1/(fs*tau_c)); x=lfilter([np.sqrt(1-phi**2)*SIG],[1,-phi],w,axis=1)
        x+= (phi**np.arange(n))[None,:]*SIG*rng.standard_normal((nrep,1))
    else: x=SIG*w
    if rw: x+= rw*np.cumsum(rng.standard_normal((nrep,n)),axis=1)/np.sqrt(fs*60)
    return x
def slopes(kappa,P,T,delta,tau_c,nrep,rng,rw=0.0,clipA=None):
    n=int(T*fs); t=np.arange(n)/fs; d=delta*np.sin(2*np.pi*f*t)
    d_act=d if clipA is None else np.minimum(clipA*(1+d),4.838)/clipA-1
    y=P*(-np.log(1+kappa*(1+d_act)))[None,:]+noise(nrep,n,tau_c,rng,rw)
    X=np.column_stack([np.sin(2*np.pi*f*t),np.cos(2*np.pi*f*t),np.ones(n),t])
    B=np.linalg.lstsq(X,y.T,rcond=None)[0]; return B[0]/delta
def ratio(kap_now,P_now,nh,tau_c,nrep,rng,nb=1,rw=0.0):
    mb=np.mean([slopes(1.0,1.0,240,.2,tau_c,nrep,rng,rw) for _ in range(nb)],0)
    mn=np.mean([slopes(kap_now,P_now,240,.2,tau_c,nrep,rng,rw) for _ in range(nh)],0)
    return mn/mb
print("="*72); print("A. Inversion and down-only (sympy)")
q,kap=sp.symbols('q kappa',positive=True)
qdef=(kap/(1+kap))/sp.Rational(1,2); inv=sp.solve(sp.Eq(q,qdef),kap)[0]
print("q(kappa) =",sp.simplify(qdef),"; inverse kappa(q) =",inv)
for a in [1.2,1.4]: print(f"  a={a}: q={float(qdef.subs(kap,a)):.4f} -> kappa_hat={float(inv.subs(q,qdef.subs(kap,a))):.4f}")
print("  q>=1.05 -> kappa_hat >=",float(inv.subs(q,1.05)),"-> new gain g/kappa_hat < g (down-only) for 1.05<=q<2; q>=2 -> kappa_hat undefined/negative (needs guard)")
print("  baseline-reference assumption: inversion assumes baseline kappa_b=1. If baseline taken at kappa_b=1.2:",
      "true kappa 1.2 reads q=1 -> no correction")
print("="*72); print("B. Decidability of 3-hold mean (q thresholds 1.05 / 0.85)")
for tc in [0,0.1,0.3]:
    for nb in [1,3]:
        qq=ratio(1.0,1.0,3,tc,4000,R(),nb=nb); s=np.std(qq)
        print(f"  tau_c {tc}: baseline holds {nb}: sd(q3)={s:.3f}  P(q>=1.05|true 1)={np.mean(qq>=1.05):.3f} P(q<=0.85|true 1)={np.mean(qq<=0.85):.3f}  [5%-one-sided at 0.05 margin needs sd<={0.05/1.645:.3f}]")
print("="*72); print("C. Gate simulation: 30 decisions, each = mean q of 3x240 s holds vs a session baseline (1 hold, and 3 holds)")
def gate(a,P,tc,nb,runs=300,dec=30,rng=None):
    g=np.ones(runs); flags=np.zeros(runs); minsh=np.ones(runs)
    mb=np.mean([slopes(1.0,1.0,240,.2,tc,runs,rng) for _ in range(nb)],0)  # fixed session baseline
    for i in range(dec):
        k=g*a
        mn=np.mean([np.array([slopes(kk,P,240,.2,tc,1,rng)[0] for kk in k]) for _ in range(3)],0)
        qq=mn/mb
        lo=(qq>=1.05)&(qq<2); kh=np.where(lo,0.5*qq/(1-0.5*np.minimum(qq,1.999)),1.0)
        g=np.where(lo,g/kh,g); flags+= (qq<=0.85)
        minsh=np.minimum(minsh,(g*a)/(1+g*a))
    sh=(g*a)/(1+g*a); return sh,flags,minsh
for tc in [0,0.3]:
  for nb in [1,3]:
    rng=R()
    for lab,a,P in [("nominal",1.0,1.0),("a=1.2",1.2,1.0),("a=1.4",1.4,1.0),("a=0.6",0.6,1.0),("beta=0.9",1.0,0.9)]:
        sh,fl,mn=gate(a,P,tc,nb,runs=120,rng=rng)
        print(f"  tau_c {tc} base_holds {nb} {lab:8s}: final share median {np.median(sh):.3f} p05 {np.percentile(sh,5):.3f} max {sh.max():.3f} min {sh.min():.3f}; flags/30 mean {fl.mean():.1f}; P(share>0.5 at end) {np.mean(sh>0.5001):.3f}")
print("="*72); print("D. Kill test: N blocks/condition, baseline N blocks; rules: a0.6 mean q<=0.85; a1.4 mean q>=1.05; drift |q_rep-1|<=0.10; half-load flags (per block q<=0.85) >20% -> kill")
def killtest(N,tc,qhalf_P=1.0,rng=None,nrep=3000,rw=0.0):
    mb=np.mean([slopes(1.0,1.0,240,.2,tc,nrep,rng,rw) for _ in range(N)],0)
    q6=np.mean([slopes(0.6,1.0,240,.2,tc,nrep,rng,rw) for _ in range(N)],0)/mb
    q14=np.mean([slopes(1.4,1.0,240,.2,tc,nrep,rng,rw) for _ in range(N)],0)/mb
    qr=np.mean([slopes(1.0,1.0,240,.2,tc,nrep,rng,rw) for _ in range(N)],0)/mb
    hb=np.array([slopes(1.0,qhalf_P,240,.2,tc,nrep,rng,rw)/mb for _ in range(N)])   # per-block half-load q (leak modelled as slope factor)
    hflag=np.mean(hb<=0.85,0)>0.20
    k=(q6>0.85)|(q14<1.05)|(np.abs(qr-1)>0.10)|hflag
    return np.mean(k),np.mean(q6>0.85),np.mean(q14<1.05),np.mean(np.abs(qr-1)>0.10),np.mean(hflag),np.mean(np.abs(np.mean(hb,0)-1)<=0.10)
for N,tc in [(2,0),(4,0.1),(8,0.3)]:
    r=killtest(N,tc,rng=R()); print(f"  valid gate N={N} tau_c {tc}: FALSE KILL {r[0]:.3f} (a0.6 {r[1]:.3f}, a1.4 {r[2]:.3f}, drift {r[3]:.3f}, half-flags {r[4]:.3f})")
print("  broken gates (half-load leak true q): survive = 1 - kill;  also old +-0.10 rule pass prob")
for qh in [0.917,0.90,0.858]:
    for N,tc in [(2,0),(8,0.3),(16,0.3)]:
        r=killtest(N,tc,qhalf_P=qh,rng=R(),nrep=2000); print(f"   q_half {qh} N={N} tc {tc}: survive {1-r[0]:.3f} (half-flag rule fires {r[4]:.3f}); old +-0.10 rule pass {r[5]:.3f}")
print("="*72); print("E. Heavier-load direction (not in kill test): q for 2x load")
b,TL,c,p=sp.symbols('b tau_L c p',positive=True); d=sp.symbols('d')
th=TL/(1+kap*(1+d))
mo=sp.diff(sp.log(th+b),d).subs(d,0); mq=sp.diff(sp.log(th+c*th**2),d).subs(d,0)
for lab,mexpr,sub in [("offset b=0.10*tau_h",mo,{b:0.5}),("offset b=0.128*tau_h",mo,{b:0.64}),("offset b=0.20*tau_h",mo,{b:1.0}),
                      ("quadratic c*tau_h=0.25",mq,{c:0.05}),("quadratic c*tau_h=0.5",mq,{c:0.1})]:
    base=float(mexpr.subs({TL:10,kap:1,**sub})); half=float(mexpr.subs({TL:5,kap:1,**sub})); dbl=float(mexpr.subs({TL:20,kap:1,**sub}))
    qd=dbl/base; qh=half/base; kh=0.5*qd/(1-0.5*qd)
    print(f"  {lab:24s}: q_half {qh:.3f}; q_2x {qd:.3f} -> {'LOWER gain by '+format(100*(1-1/kh),'.1f')+'%' if qd>=1.05 else 'no action'} (kappa_hat {kh:.3f})")
print("="*72); print("F. tau_c estimation from one 240 s block residual (AR(1) lag-1 fit) and N choice (2 if <0.05, 4 if <0.2, 8 if <0.5, else >8)")
def est_tc(tc,nrep,rng,rw=0.0):
    x=noise(nrep,2400,tc,rng,rw); x=x-x.mean(1,keepdims=True)
    r1=np.sum(x[:,1:]*x[:,:-1],1)/np.sum(x*x,1); r1=np.clip(r1,1e-6,0.9999); return -1/(fs*np.log(r1))
def pickN(t): return np.where(t<0.05,2,np.where(t<0.2,4,np.where(t<0.5,8,99)))
for tc,rw in [(0,0),(0.1,0),(0.3,0),(0.3,0.05),(0.3,0.15)]:
    te=est_tc(tc,2000,R(),rw); N=pickN(te)
    print(f"  true tau_c {tc} slow-drift {rw}: est median {np.median(te):.3f} [p05 {np.percentile(te,5):.3f}, p95 {np.percentile(te,95):.3f}]  N chosen: "+", ".join(f"{k}:{np.mean(N==k):.2f}" for k in [2,4,8,99]))
# achieved sd(q) with chosen N under drift
for rw in [0.05,0.15]:
    mb=np.mean([slopes(1.0,1.0,240,.2,0.3,2000,R(),rw) for _ in range(8)],0); qr=np.mean([slopes(1.0,1.0,240,.2,0.3,2000,R(),rw) for _ in range(8)],0)/mb
    print(f"  tau_c .3 + drift {rw}, N=8: sd(q)={np.std(qr):.3f} (target <=0.051)")
print("="*72); print("G. Minors")
for bb in [0.10,0.128,0.20]:
    v=float((sp.diff(sp.log(th+b),d).subs(d,0).subs({TL:5,kap:1,b:bb*5}))/(sp.diff(sp.log(th+b),d).subs(d,0).subs({TL:10,kap:1,b:bb*5})))
    print(f"  offset {bb*100:.1f}% of tau_h: q_half {v:.3f}")
P_=sp.symbols('P'); print("  P=1.5 kappa_read exact:", sp.nsimplify((1.5*sp.Rational(1,2))/(1-1.5*sp.Rational(1,2))))
for tc in [0,0.3]:
    mb=slopes(1.0,1.0,240,.1,tc,3000,R()); q1=slopes(1.0,1.0,240,.1,tc,3000,R())/mb
    print(f"  +-10% dither tau_c {tc}: FA {np.mean(q1<0.85):.3f}")
# clipping: command = A(1+d)(1+ripple); fraction clipped and max A for <=1%
t=np.arange(2400)/fs; dd=0.2*np.sin(2*np.pi*f*t); rng=R()
for A in [4.03,3.8,3.5,3.2,3.0]:
    rip=np.exp(noise(1,2400,0.1,rng)[0])  # envelope ripple CV .15
    print(f"  A={A}: clipped fraction no-ripple {np.mean(A*(1+dd)>4.838):.4f}; with CV.15 ripple {np.mean(A*(1+dd)*rip>4.838):.3f}")
for A in [4.03,4.05,4.07,4.10]:
    frac=np.mean(A*(1+dd)>4.838); m_c=np.median(slopes(1.0,1.0,240,.2,0,1,R(),clipA=A)) if False else None
    n=2400; dact=np.minimum(A*(1+dd),4.838)/A-1; y=-np.log(1+dact)
    X=np.column_stack([np.sin(2*np.pi*f*t),np.cos(2*np.pi*f*t),np.ones(n),t]); m=np.linalg.lstsq(X,y,rcond=None)[0][0]/0.2
    y0=-np.log(1+dd); m0=np.linalg.lstsq(X,y0,rcond=None)[0][0]/0.2
    print(f"  pure-sine clip A={A}: clipped {frac:.4f}, slope bias {100*(m/m0-1):+.3f}%")
khi=1.5862; print(f"  arm at k_hi: 4.838*{khi} = {Q(4.838,'N*m')*khi:.3f~P}")
