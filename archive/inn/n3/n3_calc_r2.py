"""Innovator N3 round 2: new sections F-H answering FC r1 majors #12, #23, #17/#25. Round-1 sections A-E unchanged (n3_calc.py).
Deterministic (no RNG). Synthetic numbers only."""
import numpy as np
from scipy.stats import chi2
Lmin, Lmax = 2.632+1.720, 3.093+1.720   # N*m, forearm+hand+cup about the elbow (r1 section B)
KHI = 1.5862; NEED, SLIP, FELT = 4.838, 5.148, 8.0
depth = 0.2

print("F. #12 position-hold bias. Probe torque D splits: EMG-driven beta*D, intrinsic stiffness K*theta. est/true = 1/beta, beta = 1 - K*theta/D")
D = depth*Lmin/2  # 0.435 N*m, r1 probe at 1x
for K in [1.0, 1.65, 2.3]:
    for thd in [2.0, 1.0, 0.5, 0.25]:
        th = np.deg2rad(thd); b = 1 - K*th/D
        print(f"  K {K:.2f} N*m/rad, theta {thd:.2f} deg: stiffness share {K*th/D:.3f}, est/true {1/b:.3f}")
tol = 0.05
for lab, Keff in [("uncorrected, K=2.3", 2.3), ("corrected with measured theta and K_mid 1.65, residual |dK| 0.65", 0.65)]:
    thmax = np.rad2deg((1-1/(1+tol))*D/Keff)
    print(f"  gate for |bias|<=5% ({lab}): probe-locked theta amplitude <= {thmax:.2f} deg at D {D:.3f} N*m")

print("G. #23 kill-test power. Observed day-to-day sd^2 = sd_P^2 + sd_m^2; sd_m = sd_m1/sqrt(m holds per level); pass if sample sd <= c")
print("   requirement: pass >= 0.90 when true sd_P = 0.05 (stable) and pass <= 0.10 when sd_P = 0.15 (drifting)")
for sdm1 in [0.064, 0.111]:   # FC r1: 2 levels, 1 hold each, 3-5% hold jitter
    best = None
    for n in range(3, 31):
        for m in range(1, 13):
            sdm = sdm1/np.sqrt(m)
            s_lo, s_hi = np.hypot(0.05, sdm), np.hypot(0.15, sdm)
            c = s_lo*np.sqrt(chi2.ppf(0.90, n-1)/(n-1))         # smallest c giving 90% pass when stable
            p_hi = chi2.cdf((n-1)*c**2/s_hi**2, n-1)
            if p_hi <= 0.10:
                cost = n*2*m
                if best is None or cost < best[0]: best = (cost, n, m, c, p_hi)
    cost, n, m, c, p_hi = best
    print(f"  sd_m1 {sdm1}: cheapest = {n} days x 2 levels x {m} holds/level ({cost} holds of 30 s), threshold sd <= {c:.3f}, drifting-P pass {p_hi:.3f}")
for n in [3]:
    for sdm1 in [0.064, 0.111]:
        for sP in [0.05, 0.15]:
            s = np.hypot(sP, sdm1); print(f"  r1 test (3 days, 1 hold, c 0.1), sd_m1 {sdm1}, sd_P {sP}: pass {chi2.cdf(2*0.1**2/s**2, 2):.3f}")

print("H. #17/#25 limits. Open-loop peak = assist + probe = s*L + depth*(1-s)*L, s = k*a/(1+k*a). Two readings of the 1.5862 lever:")
print("   (i) r1: L is joint-side, arm = x1.5862   (ii) HE default-k Rev A: L is arm-side, joint = /1.5862")
for k in [1.0, 0.58, 0.5]:
    for a in [1.0, 1.4]:
        s = k*a/(1+k*a)
        for mult in [1, 2]:
            L = mult*Lmax; pk = s*L + depth*(1-s)*L
            j1, a1 = pk, pk*KHI; j2 = pk/KHI
            ok1 = (j1 <= NEED) and (a1 <= FELT); ok2 = (j2 <= NEED) and (pk <= FELT)
            print(f"  k {k} a {a} share {s:.3f} {mult}x: peak {pk:.3f} | (i) joint {j1:.3f} arm {a1:.2f} {'OK' if ok1 else 'FAIL'} | (ii) joint {j2:.3f} arm {pk:.2f} {'OK' if ok2 else 'FAIL'}")
# depth that keeps (i) within limits at 2x for k 0.58 a 1.4
s = 0.58*1.4/(1+0.58*1.4); L = 2*Lmax
dmax = min(NEED, FELT/KHI)/L
print(f"  (i) at 2x, k 0.58, a 1.4: max depth keeping joint<=4.838 and arm<=8: {(min(NEED, FELT/KHI)/L - s)/(1-s):.3f} (0 or below = no probe headroom)")
for mult in [1, 2]:
    L = mult*Lmax
    print(f"  (i) {mult}x, k 0.58, a 1.4: max probe depth on tau_h = {(min(NEED, FELT/KHI)/L - s)/(1-s):.3f}")
