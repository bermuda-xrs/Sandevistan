"""FC independent check of S7 (B-A15 drop model). Own ODE (scipy solve_ivp, DOP853, piecewise segments at
every torque breakpoint), inputs read from project files. SYNTHETIC."""
import sys, json, math
import numpy as np
from scipy.integrate import solve_ivp
from scipy.optimize import brentq
from scipy.stats import norm
import pint
U = pint.UnitRegistry()
sys.path.insert(0, "/workspace/exo"); import calc_SN5 as S
O = json.load(open("/workspace/exo/benchC_rules_out.json"))
k = O["revD"]["k_hi"]; T0 = min(O["chain_nom"]["T_cl_lim"], O["chain_nom"]["cap"], 10.0/k)
J, Mr = S.arm_model(S.P, True); G = (Mr*U.kg*U.m*U.standard_gravity).to("N*m").magnitude
TD = {"estop": 0.0, "comm": 3/1000, "emg": 0.050}
rates, sto = O["revM"]["rates"], O["revM"]["sto"]
print(f"k_hi {k:.4f}  T0 {T0:.4f} N*m  J {J:.4f}  G {G:.4f}  human hold G-kT0 = {G-k*T0:.4f} N*m (arm)  max deficit kT0 = {k*T0:.3f} = {k*T0/2.5:.2f} x 2.5")
corners = {f"{kd}|nom": (kd, rates[kd], sto[kd]) for kd in rates}
corners.update({"estop|+5%,STO148": ("estop", 21.0, 0.148), "comm|+5%,STO142": ("comm", 21.0, 0.142)})
def torque(t, kd, r, s):
    if s is not None and t >= s: return 0.0
    return T0 if t < TD[kd] else max(T0 - r*(t - TD[kd]), 0.0)
def solve(kd, r, s, tend=0.40):
    Th = G - k*T0
    bps = sorted({0.0, TD[kd], TD[kd] + T0/r, *( [s] if s else [] ), tend})
    bps = [b for b in bps if b <= tend]
    y = [math.pi/2, 0.0]; ts, ys = [], []
    for a, b in zip(bps[:-1], bps[1:]):
        if b <= a: continue
        f = lambda t, x: [x[1], (k*torque(t, kd, r, s) + Th - G*math.sin(x[0]))/J]
        sol = solve_ivp(f, (a, b), y, method="DOP853", rtol=1e-11, atol=1e-12, dense_output=True)
        ts.append(sol); y = sol.y[:, -1]
    def drop(t):
        for sol in ts:
            if sol.t[0] <= t <= sol.t[-1]: return math.degrees(math.pi/2 - sol.sol(t)[0])
    def speed(t):
        for sol in ts:
            if sol.t[0] <= t <= sol.t[-1]: return -math.degrees(sol.sol(t)[1])
    return drop, speed
SOL = {c: solve(*v) for c, v in corners.items()}
X10 = {}
print("\n1. validation: drop@200, drop@210, catch at 10 deg (ms)")
for c, (d, v) in SOL.items():
    X10[c] = brentq(lambda t: d(t) - 10, 0.15, 0.30)*1e3
    print(f"  {c:18s} {d(0.200):7.3f} {d(0.210):7.3f} {X10[c]:8.2f}   speed@45ms {v(0.045):6.2f}  @200ms {v(0.200):7.2f} deg/s")
print("\n2. deficit reaches 1.25 / 2.5 N*m (analytic, ms):")
for c, (kd, r, s) in corners.items():
    print(f"  {c:18s} {(TD[kd] + 1.25/(k*r))*1e3:6.2f} {(TD[kd] + 2.5/(k*r))*1e3:6.2f}")
lit = {"rev_BG1": (193, 16), "rev_BG3": (170, 22), "exc_1.25": (178, 22), "exc_2.5": (184, 15)}
print("\n3. drops at literature catch times")
rows = [("rev_BG1", "mean"), ("rev_BG1", 1), ("rev_BG1", 1.645), ("rev_BG3", 2), ("exc_1.25", 1.645), ("exc_2.5", 1.645)]
for nm, z in rows:
    m, sd = lit[nm]; t = m if z == "mean" else m + z*sd
    print(f"  {nm:9s} {str(z):6s} {t:6.1f} ms: " + " ".join(f"{SOL[c][0](t/1000):7.3f}" for c in SOL))
for lab, f in (("SD", 1.0), ("SE->SD*sqrt8", math.sqrt(8))):
    P = [1 - norm.cdf(X10[c], m, sd*f) for (m, sd) in lit.values() for c in SOL]
    print(f"P(catch after 10deg crossing) if +-={lab}: {min(P):.3f}-{max(P):.3f}")
xb, xiv = O["revU"]["catch10_ms_min_e001"]["b"], O["revU"]["catch10_ms_min_e001"]["iv"]
print(f"\n4. D-4 windows from revU JSON: b {xb:.2f}, iv {xiv:.2f}; FC worst-corner (b) crossing min = {min(X10['estop|+5%,STO148'], X10['comm|+5%,STO142']):.2f}")
Pb = [1 - norm.cdf(xb, m, sd)**10 for m, sd in lit.values()]; Piv = [1 - norm.cdf(xiv, m, sd)**10 for m, sd in lit.values()]
print(f"P(max of 10 > window): (iv) {min(Piv):.3f}-{max(Piv):.3f}; (b) {min(Pb):.3f}-{max(Pb):.3f}")
print("\n5. voluntary force onset 120+49.5 / 180+55.5 ms:", 120+49.5, 180+55.5)
for c, (d, _) in SOL.items(): print(f"  {c:18s} {d(0.1695):6.2f} {d(0.2355):6.2f}")
# 6. Omitted trend in PRU09: reversal time vs background load (1 Nm: 193, 3 Nm: 170); our user's hold ~0.30 N*m
slope = (170 - 193)/(3 - 1); hold = G - k*T0; ext = 193 + slope*(hold - 1)
print(f"\n6. PRU09 reversal-vs-background trend {slope:.1f} ms/N*m; linear extrapolation to user hold {hold:.3f} N*m: {ext:.1f} ms (extrapolation, indicative only)")
for c, (d, _) in SOL.items(): print(f"  drop at {ext:.1f} ms {c:18s} {d(ext/1000):6.3f} deg; P(catch>x10 | N({ext:.0f},16)) = {1-norm.cdf(X10[c], ext, 16):.3f}")

# 7. Part (iii): fully relaxed user (hold -> 0 instead of G - k*T0 = 0.297 N*m) — drop at 200 ms and 10-deg crossing
print("\n7. hold = 0 (fully relaxed; model hold is only %.3f N*m):" % (G - k*T0))
_Gk = G - k*T0
def solve_hold(kd, r, s, Th, tend=0.40):
    bps = sorted({0.0, TD[kd], TD[kd] + T0/r, *([s] if s else []), tend}); y = [math.pi/2, 0.0]; segs = []
    for a, b in zip(bps[:-1], bps[1:]):
        if b <= a: continue
        sol = solve_ivp(lambda t, x: [x[1], (k*torque(t, kd, r, s) + Th - G*math.sin(x[0]))/J], (a, b), y, method="DOP853", rtol=1e-11, atol=1e-12, dense_output=True)
        segs.append(sol); y = sol.y[:, -1]
    return lambda t: next(math.degrees(math.pi/2 - s_.sol(t)[0]) for s_ in segs if s_.t[0] <= t <= s_.t[-1])
for c, v in corners.items():
    d0 = solve_hold(*v, Th=0.0)
    print(f"  {c:18s} drop@200 {d0(0.200):6.3f} deg; 10-deg crossing {brentq(lambda t: d0(t)-10, 0.12, 0.30)*1e3:7.2f} ms (vs {X10[c]:.2f} with modelled hold)")
