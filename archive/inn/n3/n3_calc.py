"""Innovator N3 round 1. Synthetic numbers only. Seeds: SeedSequence(20261128_3)."""
import numpy as np
rng_root = np.random.SeedSequence(202611283)
def _kids():
    while True: yield rng_root.spawn(1)[0]
kids = _kids()
fs, f = 10.0, 0.3

print("A. S-N3 algebra: intent = g_hat(E) + tau_a_hat ; tau_a = k*intent")
for k in [0.3, 0.5, 0.7]:
    geq = k/(1-k); stretch = 1/(1-k)
    print(f"  k={k}: equivalent proportional gain on g_hat = {geq:.3f}; torque-estimate error eps enters with gain {geq:.3f}; "
          f"filtered-feedback time constant x{stretch:.2f}")
eps = 0.3  # N*m, GUESS: motor-current torque error (friction / Kt)
print(f"  with eps={eps} N*m (guess): added assist error at k=0.5: {0.5/(1-0.5)*eps:.2f} N*m, k=0.7: {0.7/0.3*eps:.2f} N*m; zero if tau_a_hat = commanded torque")
print("  proportional equilibrium share 1/(1+kappa) is a fixed point (no runaway): kappa=1 ->", 1/(1+1.0))

Lmin, Lmax = 2.632+1.720, 3.093+1.720
print(f"B. statics, known-load hold: L = forearm+hand+cup = {Lmin:.3f}-{Lmax:.3f} N*m; tau_h = L - tau_a, so at fixed assist tau_h is pinned; EMG drift there = mapping drift, not effort")

def run(L, a=1.0, P=1.0, P_as=1.0, b=0.0, tc=0.0, mode="open", T=240, depth=0.2, k=1.0, rng=None):
    n = int(T*fs); t = np.arange(n)/fs
    if tc > 0:
        phi = np.exp(-1/(fs*tc)); e = np.empty(n); e[0] = rng.normal(0, .15)
        w = rng.normal(0, .15*np.sqrt(1-phi**2), n)
        for i in range(1, n): e[i] = phi*e[i-1] + w[i]
    else:
        e = rng.normal(0, .15, n)
    s = np.sin(2*np.pi*f*t)
    if mode == "open":      # fixed assist L/2 plus additive probe in N*m
        tau0 = L/2; d = depth*(L-tau0)
        tau_a = tau0 + d*s; tau_h = L - tau_a
        lnE = np.log(a) + P*np.log(tau_h + b) + e
    else:                   # in-loop: proportional decoder calibrated at a=1, P=1, plus additive probe
        d = depth*L/2
        # tau_h = L - k*E - d*s, E = a*(tau_h+b)^P*exp(e); solve per sample by fixed-point iteration
        tau_h = np.full(n, L/2)
        for _ in range(60):
            E = a*np.maximum(tau_h + b, 1e-3)**P*np.exp(e)
            tau_h = 0.5*tau_h + 0.5*(L - k*E - d*s)
        tau_a = L - tau_h; lnE = np.log(a) + P*np.log(np.maximum(tau_h+b,1e-3)) + e
    X = np.column_stack([s, np.cos(2*np.pi*f*t), np.ones(n), t])
    bE = np.linalg.lstsq(X, lnE, rcond=None)[0]; bA = np.linalg.lstsq(X, tau_a, rcond=None)[0]
    slope = -(bE[0]*bA[0] + bE[1]*bA[1])/(bA[0]**2 + bA[1]**2)   # d lnE / d tau_h (lock-in, IV on probe)
    th_est = P_as/slope
    th_true = np.mean(tau_h); dec = np.mean(np.exp(lnE))  # plain decoder reading (calibrated a=1,P=1)
    return th_est/th_true, dec/th_true

def stats(**kw):
    r = [run(rng=np.random.default_rng(next(kids)), **kw) for _ in range(200)]
    r = np.array(r); return np.median(r[:,0]), np.std(r[:,0]), np.median(r[:,1])

print("C. additive N*m probe: tau_h_est = P/(dlnE/dtau_h); ratio to true tau_h (median, sd per 240 s block) | plain decoder ratio")
L = 4.6
cases = [("nominal", {}), ("electrode a=0.6", {"a":0.6}), ("half load", {"L":2.3}),
         ("P true 1.2, assumed 1.0", {"P":1.2}), ("offset b=0.128*tau_h0", {"b":0.128*2.3}), ("offset b=0.20*tau_h0", {"b":0.2*2.3})]
res = {}
for mode in ["open", "loop"]:
    for tc in [0.0, 0.1, 0.3]:
        for name, kw in cases:
            kw2 = {"L": L, **kw}
            m, sd, dec = stats(mode=mode, tc=tc, **kw2); res[(mode,tc,name)] = (m, sd)
            print(f"  {mode:4s} tc {tc}: {name:26s} est/true {m:.3f} sd {sd:.3f} | decoder/true {dec:.3f}")

print("D. separating electrode loss (a=0.6) from half load: r = decoder/tau_h_est, threshold 0.8, 1 vs 3 blocks")
for mode in ["open", "loop"]:
    for tc in [0.0, 0.1, 0.3]:
        out = []
        for nb in [1, 3]:
            fa = mi = 0; N = 100
            for _ in range(N):
                rh = np.mean([run(L=2.3, mode=mode, tc=tc, rng=np.random.default_rng(next(kids)))[1]/run(L=2.3, mode=mode, tc=tc, rng=np.random.default_rng(next(kids)))[0] for _ in range(nb)])
                ra = np.mean([run(L=L, a=0.6, mode=mode, tc=tc, rng=np.random.default_rng(next(kids)))[1]/run(L=L, a=0.6, mode=mode, tc=tc, rng=np.random.default_rng(next(kids)))[0] for _ in range(nb)])
                fa += rh < 0.8; mi += ra >= 0.8
            out.append(f"{nb} block(s): FA {fa/N:.3f} miss {mi/N:.3f}")
        print(f"  {mode} tc {tc}: " + " | ".join(out))

print("E. torque limits (joint): open probe peak = L/2 + 0.2*L/2 at L_max")
pk = Lmax/2*1.2; print(f"  peak {pk:.3f} N*m vs need 4.838 (margin {4.838-pk:.3f}); at arm x1.5862 = {pk*1.5862:.2f} vs 8 felt; smooth command, no EMG ripple")
I, th = 0.13, np.deg2rad(2)   # GUESS: forearm+hand+cup inertia, 2 deg probe motion
print(f"  inertial term at 0.3 Hz, 2 deg (guess): {I*(2*np.pi*f)**2*th:.4f} N*m vs probe {0.2*Lmin/2:.3f} N*m ({100*I*(2*np.pi*f)**2*th/(0.2*Lmin/2):.1f}%), encoder-correctable")
