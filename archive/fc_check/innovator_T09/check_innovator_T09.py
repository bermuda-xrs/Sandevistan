"""FC independent check of Innovator T09-margin options (2026-11-15). Own model; inputs from Rev H package.
Arm model inputs J, Mr from calc_SN5.arm_model (package values). Integrator: scipy DOP853 rtol 1e-11 with max_step 1e-4,
piecewise torque profile. Two drop models:
  'pkg'  : package/HE/Innovator convention: device torque T enters arm dynamics directly (implicitly k = 1).
  'cons' : consistent convention: arm torque = k * device torque (k = felt/device ratio, as in T09 and Rule B).
"""
import sys, math, json, importlib
import numpy as np, pint
from scipy.integrate import solve_ivp
from scipy.optimize import brentq
u = pint.UnitRegistry(); Q = u.Quantity
sys.path.insert(0, "/tmp/authA2_inputs"); S5 = importlib.import_module("calc_SN5")
J, Mr = S5.arm_model(S5.P, True)
g = Q(9.80665, "m/s^2")
G = (Q(Mr, "kg*m")*g).to("N*m").m
T_assist = S5.P0["assist_frac"]*G                       # 5.1485 N*m (package: device share at the 90 deg hold)
clamp = 6.304260074207942; k_hi = 1.5862289756909156; k_lo = 0.41377102430908425; k_ratio = 1.266
Tres = Q(0.5, "N*m").m; t_det = Q(50, "ms").to("s").m; t_lim = Q(200, "ms").to("s").m; t_sto = Q(150, "ms").to("s").m
t_react = Q(200, "ms").to("s").m; t_comm = 3/1000; tick = 1e-3
T_deliv = 2.565*2.0060683567792570*1.05                 # max deliverable forward device torque at 2.006 A, +5 %
R = {"inputs": dict(J=J, Mr=Mr, G=G, T_assist=T_assist, clamp=clamp, k_hi=k_hi, T_deliv=T_deliv)}

def lin(r): return lambda T0, s: T0 - r*s
def two(ra, rb, s_sw): return lambda T0, s: T0 - ra*s if s < s_sw else T0 - ra*s_sw - rb*(s - s_sw)
def concave(rmax, c):
    s1 = rmax/(2*c)
    return lambda T0, s: T0 - c*s*s if s < s1 else T0 - c*s1*s1 - rmax*(s - s1)

def drop(T0, prof, td, sto=False, t_end=t_react, model="pkg", k=1.0, deliv=None):
    """Arm drop (deg) at t_end from a 90 deg hold; user holds G - T_arm(0) constant (b_h = 0)."""
    kk = 1.0 if model == "pkg" else k
    def Tdev(t):
        c = T0 if t < td else max(prof(T0, t - td), 0.0)
        if sto and t >= t_sto: c = 0.0
        return min(c, deliv) if deliv is not None else c
    Th = G - kk*Tdev(0.0)
    sol = solve_ivp(lambda t, y: [y[1], (kk*Tdev(t) + Th - G*math.sin(y[0]))/J], (0, t_end), [math.pi/2, 0.0],
                    method="DOP853", rtol=1e-11, atol=1e-12, max_step=1e-4)
    return math.degrees(math.pi/2 - sol.y[0, -1]), math.degrees(-sol.y[1, -1])

def toff_prof(T0, prof, td, k=k_hi, t_max=0.5):
    """First time device torque*k <= T_resid (bisection on the profile)."""
    f = lambda t: max(prof(T0, t - td), 0.0)*k - Tres if t >= td else T0*k - Tres
    return brentq(f, td, t_max)
def toff_lin(td, r, T0=clamp, k=k_hi, Tr=Tres): return td + (min(T0, 10/k) - Tr/k)/r

def rmax_b9(T0, td, sto, model="pkg", k=1.0, lim=10.0, hi=400.0):
    f = lambda r: drop(T0, lin(r), td, sto, model=model, k=k)[0] - lim
    return brentq(f, 5.0, hi, xtol=1e-5) if f(hi) > 0 else float("inf")

# ---- claim 1: per-path drops at 40 (package model), and the 50 ms offset ----
c1 = {}
for nm, T0 in (("assist", T_assist), ("clamp", clamp)):
    c1[nm] = {kd: drop(T0, lin(40), td, sto)[0] for kd, td, sto in (("estop", 0.0, True), ("emg", t_det, False), ("comm", t_comm, False))}
c1["estop_rmax_assist"] = rmax_b9(T_assist, 0.0, True)
R["claim1"] = c1
# ---- claim 2: option 1 ----
o1 = {}
o1["emg_rmax_assist"] = rmax_b9(T_assist, t_det, False)
o1["emg_rmax_clamp"] = rmax_b9(clamp, t_det, False)
o1["comm_rmax_assist"] = rmax_b9(T_assist, t_comm, False)
for r in (60, 80):
    t = toff_lin(t_det, r)
    o1[f"r{r}"] = dict(t_off_ms=t*1e3, margin_ms=(t_lim - t)*1e3,
                       drop_assist=drop(T_assist, lin(r), t_det)[0], drop_clamp=drop(clamp, lin(r), t_det)[0],
                       drop250_clamp=drop(clamp, lin(r), t_det, t_end=0.25)[0])
o1["sens_r60"] = {"t_det+20%": (t_lim - toff_lin(t_det*1.2, 60))*1e3, "rate-10%": (t_lim - toff_lin(t_det, 54))*1e3,
                  "Tres-50%": (t_lim - toff_lin(t_det, 60, Tr=0.25))*1e3, "+1 tick": (t_lim - toff_lin(t_det + tick, 60))*1e3,
                  "t_det+100%": (t_lim - toff_lin(t_det*2, 60))*1e3, "rate-30%": (t_lim - toff_lin(t_det, 42))*1e3}
o1["estop_r40_drop250_assist"] = drop(T_assist, lin(40), 0.0, True, t_end=0.25)[0]
R["opt1"] = o1
# ---- claim 3: option 2 (provisional ramp from first suspect sample at 1 ms) ----
o2 = {}
s_sw = t_det - tick
for ra, rb in ((10, 40), (20, 40), (10, 60)):
    p = two(ra, rb, s_sw); t = toff_prof(clamp, p, tick)
    o2[f"{ra}_{rb}"] = dict(t_off_ms=t*1e3, margin_ms=(t_lim - t)*1e3,
                           drop=max(drop(T_assist, p, tick)[0], drop(clamp, p, tick)[0]),
                           dip_dev=ra*s_sw, dip_arm_khi=ra*s_sw*k_hi, dip_arm_k1266=ra*s_sw*k_ratio)
o2["dip_vs_Tres_arm_khi_over"] = o2["10_40"]["dip_arm_khi"] - Tres
o2["max_ra_dip_arm_le_0.5_khi"] = Tres/(s_sw*k_hi)
R["opt2"] = o2
# ---- claim 4: option 3 concave ----
o3 = {}
for rmax, c in ((100, 400), (150, 600)):
    p = concave(rmax, c); t = toff_prof(clamp, p, t_det)
    d200, w200 = drop(clamp, p, t_det); dA = drop(T_assist, p, t_det)[0]
    o3[f"c{c}_r{rmax}"] = dict(t_off_ms=t*1e3, margin_ms=(t_lim - t)*1e3, drop200=max(d200, dA), w200=w200,
                              drop250=drop(clamp, p, t_det, t_end=0.25)[0],
                              peak_slope_at_toff=min(2*c*(t - t_det), rmax))
R["opt3"] = o3
# ---- FC finding: B9 k-consistency (arm torque = k * device torque) ----
kc = {}
for k in (k_lo, 1.0, k_ratio, k_hi):
    T0d = T_assist/k                                   # arm-level assist share 5.149 -> device start
    kc[f"{k:.4f}"] = dict(estop_r40=drop(T0d, lin(40), 0.0, True, model="cons", k=k)[0],
                          comm_r40=drop(T0d, lin(40), t_comm, False, model="cons", k=k)[0],
                          emg_r40=drop(T0d, lin(40), t_det, False, model="cons", k=k)[0],
                          emg_r60=drop(T0d, lin(60), t_det, False, model="cons", k=k)[0],
                          estop_rmax=rmax_b9(T0d, 0.0, True, model="cons", k=k),
                          emg_rmax=rmax_b9(T0d, t_det, False, model="cons", k=k))
kc["emg_r60_clamp_cmd_deliv_khi"] = drop(clamp, lin(60), t_det, False, model="cons", k=k_hi, deliv=T_deliv)[0]
kc["estop_rmax_khi_equiv"] = 48.896183439/k_hi
R["k_consistency"] = kc
# ---- sensitivity of human model (package model, option 1 r=60 EMG, and e-stop r=40) ----
sv = {}
for tr in (0.15, 0.2, 0.25, 0.3):
    sv[f"t_react{tr}"] = dict(estop_r40=drop(T_assist, lin(40), 0.0, True, t_end=tr)[0],
                              emg_r60_clamp=drop(clamp, lin(60), t_det, t_end=tr)[0],
                              emg_r40_clamp=drop(clamp, lin(40), t_det, t_end=tr)[0])
R["sens_human"] = sv
json.dump(R, open("fc_out_innovator.json", "w"), indent=1)
print(json.dumps(R, indent=1))
