"""Innovator N2 round 2. All numbers synthetic. Seeds: SeedSequence(20261128).spawn only."""
import numpy as np
ss = np.random.SeedSequence(20261128); kids = ss.spawn(64); ki = iter(kids)
fs, f = 10.0, 0.3
print("A. anthropometric check: cup 0.5 kg x 9.81 x 0.3507 =", round(0.5*9.81*0.3507,3),
      "N*m; vs forearm+hand 2.63-3.09 (FC, Winter/de Leva):",
      f"+{100*1.720/3.093:.0f}% to +{100*1.720/2.632:.0f}%")
print("B. torque limits (joint basis). Limiter need 4.838, forward min slip 5.148, k_hi 1.5862")
need, kh = 4.838, 1.5862
for d in [0.1, 0.2]:
    amax = need/(1+d)
    print(f"  depth {d}: max assist operating point {amax:.3f} N*m joint (open-loop peak {need} joint, {need*kh:.2f} arm at k_hi vs 8 felt)")
print("  rule: depth_max(assist) = 4.838/assist - 1; at 4.5 N*m joint ->", round(need/4.5-1,3))

def lnE_series(kappa, T, P=1.0, cv=0.15, tc=0.0, d=0.2, rng=None):
    n = int(T*fs); t = np.arange(n)/fs
    sig = P*np.log(1/(1+kappa*(1+d*np.sin(2*np.pi*f*t))))
    if tc > 0:
        phi = np.exp(-1/(fs*tc)); e = np.empty(n); e[0] = rng.normal(0, cv)
        w = rng.normal(0, cv*np.sqrt(1-phi**2), n)
        for i in range(1, n): e[i] = phi*e[i-1] + w[i]
    else:
        e = rng.normal(0, cv, n)
    return t, sig + e
def slope(t, y, d):
    X = np.column_stack([np.sin(2*np.pi*f*t), np.cos(2*np.pi*f*t), np.ones_like(t), t])
    b = np.linalg.lstsq(X, y, rcond=None)[0]; return b[0]/d   # signed, no forcing
def k_single(m): return -m/(1+m)
def k_two(m1, m2, r):  # levels k and r*k; P cancels: R=m1/m2=(1+r kap)/(r(1+kap))
    R = m1/m2; return (1-R*r)/(r*(R-1))

print("C. bias check, noiseless-ish (cv 1e-4), single-level, P=1")
rng = np.random.default_rng(next(ki))
for kap in [1.0, 0.6]:
    t,y = lnE_series(kap, 240, cv=1e-4, rng=rng); print(f"  true {kap}: kappa_hat {k_single(slope(t,y,0.2)):.4f}")
print("D. unknown P (=p*beta): single-level absolute kappa_hat vs two-level ratio (r=0.5, lower level only)")
for P in [0.8, 0.9, 1.0, 1.3, 1.5]:
    out=[]
    for kap in [1.0, 0.6]:
        t,y1 = lnE_series(kap, 240, P=P, cv=1e-4, rng=rng); t,y2 = lnE_series(0.5*kap, 240, P=P, cv=1e-4, rng=rng)
        m1, m2 = slope(t,y1,0.2), slope(t,y2,0.2)
        out.append(f"true {kap}: single {k_single(m1):.3f} two-level {k_two(m1,m2,0.5):.3f}")
    print(f"  P={P}: " + " | ".join(out))

N = 400
def mc(fun, n=N): return np.array([fun() for _ in range(n)])
print("E. two-level estimator precision (P unknown, cancels). per-level hold T, depth .2, CV .15, tc 0.1 s")
for T in [240, 480, 960, 1920]:
    rng = np.random.default_rng(next(ki)); res={}
    for kap in [1.0, 0.6]:
        def one():
            t,y1 = lnE_series(kap, T, P=1.2, tc=0.1, rng=rng); t,y2 = lnE_series(0.5*kap, T, P=1.2, tc=0.1, rng=rng)
            return k_two(slope(t,y1,.2), slope(t,y2,.2), 0.5)
        e = mc(one); res[kap]=e
    th = 0.8
    print(f"  T/level {T:5d}s: median {np.median(res[1.0]):.3f}/{np.median(res[0.6]):.3f}, IQR-rel {np.subtract(*np.percentile(res[1.0],[75,25])):.3f}; FA {np.mean(res[1.0]<th):.3f} miss {np.mean(res[0.6]>=th):.3f}")

print("F. baseline-referenced change detector: ratio q = m_now/m_base (P stable per user). attenuation 0.6 -> q=0.75; lighter task -> 1.0")
print("   exact q for kappa 1->0.6 at P const:", round((0.6/1.6)/(0.5),4), "; for P drop 1->0.9 at kappa 1:", 0.9)
for tc in [0.0, 0.1, 0.3, 1.0]:
    rng = np.random.default_rng(next(ki))
    t,_ = lnE_series(1.0, 240, rng=rng)
    def q(kap_now, P_now, load_scale=1.0):
        _,yb = lnE_series(1.0, 240, tc=tc, rng=rng); _,yn = lnE_series(kap_now, 240, P=P_now, tc=tc, rng=rng)
        return slope(t,yn,.2)/slope(t,yb,.2)   # load_scale adds a constant to lnE only -> no effect
    qn = mc(lambda: q(1.0,1.0)); qa = mc(lambda: q(0.6,1.0)); qb = mc(lambda: q(1.0,0.9))
    th = 0.85
    print(f"  tc {tc}: FA(no change) {np.mean(qn<th):.3f}  miss(atten 0.6) {np.mean(qa>=th):.3f}  'atten' when beta 0.9 {np.mean(qb<th):.3f}")

print("G. ratchet with restore-to-anchor cap: gain g in [g_min, g_anchor]; down on cheap evidence, up only on dither evidence, never above anchor")
def ratchet(true_a_seq, beta_seq, steps=200, g0=1.0, rng=None, cap=True, noise=0.08):
    g = g0; hist=[]
    for a, b in zip(true_a_seq, beta_seq):
        kap = g*a; kap_hat = b*kap/(1+kap-b*kap) * np.exp(rng.normal(0, noise))  # biased by beta, lognormal noise
        target_g = g * (1.0/kap_hat)          # aims kappa -> 1 (the anchor's design share 0.5)
        if target_g < g: g = max(0.5, g + 0.2*(target_g-g))
        else: g = g + 0.2*(target_g-g); g = min(g, g0) if cap else g
        hist.append(g*a)
    return np.array(hist)
rng = np.random.default_rng(next(ki))
cases = {"no drift, beta 1": (np.ones(200), np.ones(200)),
         "attenuation a=0.6 at step 50": (np.r_[np.ones(50), 0.6*np.ones(150)], np.ones(200)),
         "beta drops to 0.9 (false 'attenuated')": (np.ones(200), 0.9*np.ones(200))}
for name,(aseq,bseq) in cases.items():
    for cap in [True, False]:
        k = ratchet(aseq, bseq, rng=rng, cap=cap); eta = k/(1+k)
        print(f"  {name:40s} cap={cap!s:5s}: final kappa {k[-1]:.3f}, max eta {eta.max():.3f}, final eta {eta[-1]:.3f}")
print("  note: with cap, true attenuation a=0.6 is restored at most to kappa = 0.6*anchor... see 'attenuation' row (anchor g0=1 caps g)")
