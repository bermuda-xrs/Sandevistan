"""FC independent check of Innovator's N2 shortlist (round 1). Written before reading n2_calc.py.
All numbers synthetic. Seeds: np.random.SeedSequence(20261128).spawn(...) only (no list seeds)."""
import numpy as np, sympy as sp, pint
u = pint.UnitRegistry(); Q = u.Quantity
g = Q(9.80665, "m/s^2")
print("="*70); print("A. Cup and forearm torques (horizontal forearm, worst case)")
# de Leva 1996 male (73.0 kg, 1.741 m): forearm 1.62% BM, CM 45.74% EJC->WJC, length 268.9 mm (recalled; mass/CM% web-confirmed)
# hand 0.61% BM, CM 79.00% WJC->MET3, WJC->MET3 86.2 mm (recalled)
BM = Q(73.0, "kg"); Lfa = Q(0.2689, "m"); Lh = Q(0.0862, "m")
mfa, mh = 0.0162*BM, 0.0061*BM
T_fa = (mfa*g*0.4574*Lfa).to("N*m"); T_h = (mh*g*(Lfa+0.79*Lh)).to("N*m")
print(f"de Leva: forearm {mfa:.3f~P} -> {T_fa:.3f~P}; hand {mh:.3f~P} -> {T_h:.3f~P}; forearm+hand {(T_fa+T_h):.3f~P}")
# Winter (Dempster): forearm 1.6% CM 0.430; forearm+hand 2.2% CM 0.682 of elbow->ulnar styloid; length 0.146 H
for BMw, H in [(70, 1.75), (80, 1.80)]:
    L = Q(0.146*H, "m"); Tf = (0.016*Q(BMw,"kg")*g*0.430*L).to("N*m"); Tfh = (0.022*Q(BMw,"kg")*g*0.682*L).to("N*m")
    print(f"Winter BM {BMw} kg H {H} m: L {L:.3f~P}; forearm {Tf:.3f~P}; forearm+hand {Tfh:.3f~P}")
Tproj = (Q(1.5,"kg")*g*0.43*Q(0.27,"m")).to("N*m")
print(f"Project RevU Rule A M_el_lim = 1.5 kg device mass at 0.43*0.27 m = {Tproj:.3f~P} (this is the DEVICE mass budget, not forearm gravity)")
for lever in [0.30, 0.33, 0.3507, 0.36]:
    print(f"0.5 kg cup at {lever} m: {(Q(0.5,'kg')*g*Q(lever,'m')).to('N*m'):.3f~P}")
Tcup = (Q(0.5,'kg')*g*Q(0.3507,'m')).to('N*m').m
for base,lab in [(1.71,'Innovator forearm-only'),((T_fa+T_h).m,'de Leva forearm+hand')]:
    print(f"cup/{lab} ({base:.2f}) = +{100*Tcup/base:.0f}% load")

print("="*70); print("B. Symbolic dither derivation")
k,a,s,TL,d,p,b,c,beta,Ta0 = sp.symbols('k a s tau_L d p b c beta tau_a0', positive=True)
kap = k*a
# B1 linear EMG, full posture hold: tau_h(1+kap(1+d)) = TL ; e = s*tau_h
tauh = TL/(1+kap*(1+d)); e = s*tauh
m1 = sp.simplify(sp.diff(sp.log(e), d).subs(d, 0)); print("B1 linear, full hold: dlogEMG/dd =", m1, "| depends on s?", m1.has(s), "TL?", m1.has(TL))
# B2 power-law EMG e = s*tau_h^p, decoder with matched exponent: assist = k*(e/s_hat)^(1/p) = k a^(1/p) tau_h -> kappa_eff
kp = sp.symbols('kappa', positive=True)
tauh2 = TL/(1+kp*(1+d)); e2 = s*tauh2**p
m2 = sp.simplify(sp.diff(sp.log(e2), d).subs(d,0)); print("B2 power law e~tau^p: dlogEMG/dd =", m2, "-> estimate scaled by p (does not cancel)")
# B3 EMG offset / noise floor e = s*(tau_h + b)
e3 = s*(tauh + b); m3 = sp.simplify(sp.diff(sp.log(e3), d).subs(d,0)); print("B3 offset b: dlogEMG/dd =", m3, "| depends on TL?", m3.has(TL))
# B4 co-contraction: antagonist torque = c*tau_flex (coupled), biceps-only decoder
tf = sp.symbols('tau_f', positive=True)
sol = sp.solve(sp.Eq(tf - c*tf + kap*(1+d)*tf, TL), tf)[0]
m4 = sp.simplify(sp.diff(sp.log(s*sol), d).subs(d,0)); print("B4 coupled co-contraction c: dlogEMG/dd =", m4)
# constant antagonist
ta = sp.symbols('tau_ant', positive=True)
sol5 = sp.solve(sp.Eq(tf - ta + kap*(1+d)*tf, TL), tf)[0]
m5 = sp.simplify(sp.diff(sp.log(s*sol5), d).subs(d,0)); print("B5 constant antagonist: dlogEMG/dd =", m5)
# B6 partial compensation (no strict posture hold / intrinsic stiffness carries part): fraction beta via neural path
print("B6 partial neural compensation beta: dlogEMG/dd = -beta*kappa/(1+kappa); kappa_hat = beta*k/(1+k-beta*k)... at kappa=1:")
for bb in [1.0, 0.9, 0.8, 0.5, 0.0]:
    m = -bb*0.5; print(f"   beta={bb}: m={m:.3f} -> kappa_hat={-m/(1+m):.3f}")
# no posture hold at all (user keeps effort, arm moves): beta=0 -> kappa_hat=0 -> 'no assist' false reading
print("B7 EMG-torque exponent p (kappa=1, true m=-0.5):")
for pp in [1.0, 1.3, 1.6, 2.0]:
    m=-0.5*pp; kh = -m/(1+m) if m>-1 else float('inf'); print(f"   p={pp}: m={m:.2f} kappa_hat={kh:.3f}")
print("B8 offset b=0.1*tau_h at kappa=1 -> m=", -0.5/1.1, "kappa_hat=", (0.5/1.1)/(1-0.5/1.1))

print("="*70); print("C. Shares")
for aa in [0.6, 1.0, 1.4]:
    print(f"k=1, a={aa}: share = {aa/(1+aa):.4f}")
print("Note: nominal a=1 gives share 0.500, i.e. AT the ~0.5 level Kwon 2014 / arXiv 2611.03418 associate with degraded stability")

print("="*70); print("D. Dither torque swing (assist), tau_L chosen so nominal assist = 5 N.m at kappa=1")
TLn = 10.0
for dd in [+0.2, -0.2]:
    ta_cl = 1*(1+dd)*TLn/(1+1*(1+dd)); ta_ol = 5*(1+dd)
    print(f"d={dd:+.1f}: closed-loop (user re-balances) assist {ta_cl:.3f} N.m ({ta_cl-5:+.3f}); open-loop (user torque frozen) {ta_ol:.2f} ({ta_ol-5:+.2f})")
khi = 1.5862
print(f"Torque basis: if 5 N.m is JOINT torque, peak 6.0 N.m joint vs 6.304 joint cap: margin {6.304-6.0:.3f} N.m ({100*(6.304-6)/6.304:.1f}%); at k_hi {khi}: arm {6.0*khi:.2f} N.m vs 8 N.m felt / 10 N.m arm limits")
print(f"If 5 N.m is ARM torque: peak 6.0 arm; joint = {6.0/khi:.2f}-{6.0:.2f}")

print("="*70); print("E. Monte Carlo lock-in detection")
ss = np.random.SeedSequence(20261128)
def ou(n, dt, tau, sig, rng):
    if tau <= dt/2:
        return sig*rng.standard_normal(n)
    phi = np.exp(-dt/tau); x = np.empty(n); x[0] = sig*rng.standard_normal()
    w = sig*np.sqrt(1-phi**2)*rng.standard_normal(n)
    for i in range(1,n): x[i] = phi*x[i-1] + w[i]
    return x
def run(kappa, T, cv, delta, tau_c, nrep, seed, f=0.3, fs=10.0, beta=1.0, drift=0.0):
    rng = np.random.default_rng(seed)
    dt = 1/fs; t = np.arange(0, T, dt); dsig = delta*np.sin(2*np.pi*f*t)
    sig = beta*(np.log(1+kappa) - np.log(1+kappa*(1+dsig)))
    sigma = np.sqrt(np.log(1+cv**2))
    out = np.empty(nrep)
    for r in range(nrep):
        y = sig + ou(len(t), dt, tau_c, sigma, rng)
        if drift: y = y + drift*rng.standard_normal()*np.cumsum(rng.standard_normal(len(t)))*np.sqrt(dt)/np.sqrt(T)
        yc = y - y.mean(); m = (yc@dsig)/(dsig@dsig)
        out[r] = -m/(1+m) if m > -1 else np.inf
    return out
def summarize(T, cv, delta, tau_c, nrep=2000, **kw):
    s1, s2 = ss.spawn(2)
    k1 = run(1.0, T, cv, delta, tau_c, nrep, s1, **kw); k6 = run(0.6, T, cv, delta, tau_c, nrep, s2, **kw)
    thr = 0.8
    fa = np.mean(k1 < thr); miss = np.mean(k6 >= thr)
    return fa, miss, np.median(k1)-1, np.std(k1[np.isfinite(k1)]), np.median(k6)/0.6-1, np.std(k6)/0.6
# noiseless bias from log nonlinearity
for dl in [0.1, 0.2]:
    kh = run(1.0, 240, 1e-9, dl, 0.0, 1, ss.spawn(1)[0])[0]; print(f"noiseless bias (log nonlinearity) delta={dl}: kappa_hat={kh:.4f}")
print("tau_c = envelope noise correlation time (white at fs=10 Hz if 0). threshold kappa_hat<0.8 = 'reduced'.")
print(f"{'T':>4} {'CV':>5} {'dlt':>4} {'tau_c':>5} | {'FA':>6} {'miss':>6} {'bias1':>7} {'sd1':>6} {'bias.6':>7} {'sd.6rel':>7}")
rows=[]
for T,cv,dl,tc in [(240,.15,.2,0),(240,.15,.2,.1),(240,.15,.2,.3),(240,.15,.2,1.0),(240,.15,.2,3.0),
                   (240,.15,.1,0),(240,.15,.1,.1),(240,.15,.1,.3),
                   (120,.25,.2,0),(120,.25,.2,.1),(120,.25,.2,.3),(240,.25,.2,.1),(120,.15,.2,.1)]:
    r = summarize(T,cv,dl,tc); rows.append((T,cv,dl,tc)+r)
    print(f"{T:4d} {cv:5.2f} {dl:4.1f} {tc:5.1f} | {r[0]:6.3f} {r[1]:6.3f} {r[2]:+7.3f} {r[3]:6.3f} {r[4]:+7.3f} {r[5]:7.3f}")
print("Effect of incomplete neural compensation (beta) at 240 s, CV .15, delta .2, tau_c .1:")
for bb in [0.9, 0.8]:
    r = summarize(240,.15,.2,.1, beta=bb); print(f"  beta={bb}: FA {r[0]:.3f} miss {r[1]:.3f} median kappa_hat(1.0) {1+r[2]:.3f} median kappa_hat(0.6) {0.6*(1+r[4]):.3f}")
print("Effect of EMG exponent p=1.5 (equivalent to beta=1.5 in log-slope):")
r = summarize(240,.15,.2,.1, beta=1.5); print(f"  p=1.5: FA {r[0]:.3f} miss {r[1]:.3f} median kappa_hat(1.0) {1+r[2]:.3f} (0.6) {0.6*(1+r[4]):.3f}")

print("="*70); print("F. Normalisation update closed loop (running-mean EMG normaliser)")
def norm_loop(TL, s, k=1.0, tref=5.0, alpha=0.05, n=400, floor=0.02, r0=5.0):
    r = r0; hist=[]
    for i in range(n):
        # solve tau_h = max(TL - k*tref*e/r, 0), e = s*tau_h + floor  (fixed point per step)
        th = TL/(1+k*tref*s/r); e = s*th + floor
        if TL - k*tref*e/r < 0: th = 0.0; e = floor
        ta = k*tref*e/r
        r = (1-alpha)*r + alpha*e; hist.append((th, ta, tref/r))
    return hist
for lab,TL,s in [("nominal TL=10, s=1",10,1.0),("electrode amplitude -50% (s=0.5)",10,0.5),("full lead-off (s=0.001)",10,0.001),
                 ("lighter task TL=8",8,1.0),("lighter task TL=5",5,1.0),("lighter task TL=3",3,1.0)]:
    h = norm_loop(TL, s); th,ta,gn = h[-1]
    print(f"{lab:36s}: final tau_h {th:6.3f} assist {ta:6.3f} share {ta/TL:5.2f} decoder gain {gn:9.2f} (start 1.00)")
