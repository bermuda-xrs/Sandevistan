"""FC addendum for PR #9: own LP for the worst-case cluster mix, continuous-ICC sup of P(pass),
33x10 under higher true ICC, earliest 15-deg cell, logged-data rate. SYNTHETIC."""
import math, numpy as np
from scipy.optimize import linprog
from scipy.stats import betabinom
import pint; U = pint.UnitRegistry()
def subj(m, icc, n=59): return math.ceil(n*(1+(m-1)*icc)/m - 1e-12)
def p0_two(m, icc, p): q = p + icc*(1-p); f = p/q; return 1-f+f*(1-q)**m
# 1. LP: max E[(1-X)^m] s.t. E X = p, E X^2 = p^2 + icc p(1-p), X on a 2001-point grid in [0,1]
x = np.linspace(0, 1, 2001)
for icc in (0.05, 0.2, 0.5, 0.8):
    p, m = 0.05, 10
    res = linprog(-(1-x)**m, A_eq=np.vstack([np.ones_like(x), x, x**2]), b_eq=[1, p, p*p+icc*p*(1-p)], bounds=(0, None), method="highs")
    print(f"LP ICC {icc}: max P(subject 0 drops) {-res.fun:.8f}  two-point {p0_two(m, icc, p):.8f}  support {x[res.x>1e-9]}")
# 2. sup over continuous ICC and m=1..46 of P(pass) with DE sizing, best case, at p=0.20 and 0.33
for p in (0.20, 0.33):
    best = (0, None)
    for m in range(1, 47):
        for icc in np.arange(0, 1.00001, 0.0005):
            v = p0_two(m, icc, p)**subj(m, icc)
            if v > best[0]: best = (v, (m, round(icc, 4), subj(m, icc)))
    print(f"p {p}: sup P(pass) over m 1..46, ICC 0..1 (step 0.0005), DE-sized, best-case mix: {best[0]:.3e} at (m, ICC, subjects) {best[1]}")
    tab = max(p0_two(m, i, p)**subj(m, i) for m in (1, 2, 5, 10, 20) for i in (0, .05, .1, .2, .3, .5, .8, 1))
    print(f"   tabulated options only: {tab:.3e}")
# 3. planning default 33x10 if the true ICC is higher than 0.5 (worst-case mix, beta-binomial), p = 5%
for icc in (0.5, 0.6, 0.8, 1.0):
    ab = (1-icc)/icc if icc < 1 else None
    bb = betabinom.pmf(0, 10, .05*ab, .95*ab)**33 if ab else 0.95**33
    print(f"33x10, true ICC {icc}: false-pass worst {p0_two(10, icc, .05)**33:.4f}, beta-binomial {bb:.4f}")
print(f"59x1: false pass {0.95**59:.5f} for any ICC")
# 4. logged data rate (FC count of the 15 kHz rig channels named in plan sec. 7; 4-byte samples)
ch = ["angle counts", "speed", "cmd torque", "meas joint torque", "cuff torque", "stop force", "stop stroke", "fault trigger",
      "latch release", "latch load", "rig power-cut state", "guard interlock", "torque-trip state", "delivered ramp/STO flag"]
rate = (len(ch)*15e3*4*U.byte/U.s).to("MB/s"); print(f"{len(ch)} rig channels x 15 kHz x 4 B = {rate:.2f}; per 10 s trial record {(rate*10*U.s).to('MB'):.1f}; 1,170 dummy drops {(rate*10*U.s*1170).to('GB'):.2f}")
print(f"encoder rise-time bandwidth for 0.019 ms latency share (0.35/t_r): {0.35/0.019048e-3/1e3:.1f} kHz (HE JSON bw_enc_min_Hz, not in plan)")
# 5. Phase B exposure: P(catch later than the earliest 15-deg stop contact, 228.16 ms) under the S7 extrapolations (SD 16 ms)
from scipy.stats import norm
for lab, mu in (("nominal-hold mean 201.08", 201.08), ("zero-hold mean 204.50", 204.50)):
    print(f"P(catch > 228.16 ms | {lab}) = {norm.sf(228.16, mu, 16):.4f}; expected stop contacts before first stop-rule halt is 1 by rule")
