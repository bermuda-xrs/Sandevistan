"""Innovator N2 round 3: q-gate closed-loop sim, q>1 rule, replicated-block kill test. Synthetic. SeedSequence.spawn only."""
import numpy as np
kids = iter(np.random.SeedSequence(20261128).spawn(256)); fs, f, d = 10.0, 0.3, 0.2
def lnE(kap, T, P=1.0, cv=0.15, tc=0.0, rng=None, b=0.0, TL=1.0):
    n=int(T*fs); t=np.arange(n)/fs
    tau_h = TL/(1+kap*(1+d*np.sin(2*np.pi*f*t)))
    sig = P*np.log(tau_h + b)          # b: residual EMG offset (in units of baseline tau_h)
    if tc>0:
        phi=np.exp(-1/(fs*tc)); w=rng.normal(0,cv*np.sqrt(1-phi**2),n); e=np.empty(n); e[0]=rng.normal(0,cv)
        for i in range(1,n): e[i]=phi*e[i-1]+w[i]
    else: e=rng.normal(0,cv,n)
    return t, sig+e
def slope(t,y):
    X=np.column_stack([np.sin(2*np.pi*f*t),np.cos(2*np.pi*f*t),np.ones_like(t),t]); return np.linalg.lstsq(X,y,rcond=None)[0][0]/d
def q_meas(kap_now, P_now=1.0, tc=0.0, rng=None, T=240, b=0.0, TL=1.0, kap0=1.0):
    t,yb=lnE(kap0,T,tc=tc,rng=rng,b=b); t,yn=lnE(kap_now,T,P=P_now,tc=tc,rng=rng,b=b,TL=TL)
    return slope(t,yn)/slope(t,yb)
eta0=0.5
def kap_from_q(q): x=min(q*eta0,0.95); return x/(1-x)

print("A. q>1 rule: invert q -> kappa_now (P stable), lower gain only. exact q at a=1.2/1.4:",
      [round((k/(1+k))/eta0,3) for k in (1.2,1.4)], "-> kappa_from_q:", [round(kap_from_q((k/(1+k))/eta0),3) for k in (1.2,1.4)])

print("B. closed-loop q gate, 30 decisions, each on the MEAN of n=3 holds of 240 s; anchor g0=1")
print("   rule: qbar>=1.05 -> g <- g*1/kappa_from_q(qbar) (only if lower, never > anchor);  qbar<=0.85 -> flag recal, no gain change; else nothing")
def run(a, P_now=1.0, tc=0.1, TL=1.0, b=0.0, n_dec=30, nh=3, rng=None):
    g=1.0; shares=[]; flags=0; lowers=0
    for _ in range(n_dec):
        kap=g*a
        qs=[q_meas(kap,P_now,tc,rng,b=b,TL=TL, kap0=1.0) for _ in range(nh)]
        # baseline reference is the anchor state (kappa0=1 at g=1, a=1, full load) recorded once
        qb=np.mean(qs)
        if qb>=1.05:
            gn=g/kap_from_q(qb)*1.0  # target kappa 1
            if gn<g: g=gn; lowers+=1
        elif qb<=0.85: flags+=1
        shares.append(g*a/(1+g*a))
    return np.array(shares), flags, lowers
cases=[("nominal a=1",1.0,1.0,1.0,0.0),("a=1.2 (amplitude up)",1.2,1.0,1.0,0.0),("a=1.4",1.4,1.0,1.0,0.0),
       ("a=0.6 (attenuation)",0.6,1.0,1.0,0.0),("beta 0.9",1.0,0.9,1.0,0.0),("half load, offset b=0.1",1.0,1.0,0.5,0.1)]
for tc in [0.0,0.3]:
    for name,a,P,TL,b in cases:
        rng=np.random.default_rng(next(kids)); R=[run(a,P,tc,TL,b,rng=rng) for _ in range(40)]
        sh=np.array([r[0] for r in R]); fl=np.mean([r[1] for r in R]); lo=np.mean([r[2] for r in R])
        print(f"  tc {tc} {name:26s}: share final median {np.median(sh[:,-1]):.3f}, max over runs {sh.max():.3f}, min {sh.min():.3f}; flags/30 {fl:.1f}; lowerings {lo:.1f}")

print("C. kill test with replicated 240 s blocks, decide on block mean. sd(q) single block, then N needed for sd<=0.051")
for tc in [0.0,0.1,0.3]:
    rng=np.random.default_rng(next(kids)); qs=np.array([q_meas(1.0,1.0,tc,rng) for _ in range(600)]); s1=qs.std()
    N=int(np.ceil((s1/0.051)**2))
    # false-kill of a valid gate and pass rate of a broken gate (true half-load q 0.90 via offset/curvature) with N blocks
    def mean_q(kap,P,TL,b,N): return np.mean([q_meas(kap,P,tc,rng,TL=TL,b=b) for _ in range(N)])
    reps=200
    vk=[]; bp=[]
    for _ in range(reps):
        qh=mean_q(1.0,1.0,0.5,0.0,N); qa=mean_q(0.6,1.0,1.0,0.0,N); qr=mean_q(1.0,1.0,1.0,0.0,N)
        vk.append(abs(qh-1)>0.10 or qa>=0.85 or abs(qr-1)>0.10)
        bp.append(abs(mean_q(1.0,1.0,0.5,0.064,N)-1)<=0.10)   # offset b=0.064 (12.8% of tau_h) -> true half-load q ~0.90
    print(f"  tc {tc}: sd1 {s1:.3f}, N blocks {N} ({N*4} min per condition); valid-gate false kill {np.mean(vk):.3f}; broken gate (true half-load q~0.90) passes {np.mean(bp):.3f}")
rng=np.random.default_rng(next(kids))
for bb in (0.05,0.064,0.1,0.2):
    t,yb=lnE(1.0,240,cv=1e-5,rng=rng,b=bb); t,yn=lnE(1.0,240,cv=1e-5,rng=rng,b=bb,TL=0.5)
    print(f"   offset b={bb} ({100*bb/0.5:.1f}% of baseline tau_h): half-load q {slope(t,yn)/slope(t,yb):.3f}")
