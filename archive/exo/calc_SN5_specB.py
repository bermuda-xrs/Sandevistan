"""Spec sheet Rev B fixes: P4 shaft at seized-limiter torque, P5 mass allocation table, P7 single thermal term, upstream eta stack."""
import math
import calc_SN5 as S, calc_revC as C
P, R = S.P, S.compute(S.P)
Tseize = P["T_cap_m"].m_as("N*m"); tau_key = 0.75*min(0.30*530e6, 0.18*625e6)
d = lambda T: (16*T/(math.pi*tau_key))**(1/3)*1000
print("d_at_limiter", d(R["T_cl_lim"]), "d_at_seized", d(Tseize), "Tseize", Tseize)
mb = dict(C.R["mass_items"]); base = sum(mb.values()) - mb["clutch"] - mb["motor"] - mb["gearbox"]
print("structure_etc_ex_act_lim", base, "alloc_act", mb["motor"]+mb["gearbox"])
act_ref = (0.485, 0.621)
cases = {"RevC alloc": (0.27, 0.06, 0.06), "act ref + upstream magnet": (act_ref[0], 0.32, 0.48),
         "act ref + joint pair": (act_ref[0], 1.986+0.15, 1.986+0.15), "act ref + joint magnet (sourced 1.0-2.5)": (act_ref[0], 1.0, 2.5)}
for k, (a, lo, hi) in cases.items():
    print(k, round(base+a+lo, 3), round(base+a+hi, 3), "fits1.5", base+a+lo <= 1.5, base+a+hi <= 1.5)
print("max limiter mass in 1.5 kg with act 0.485:", 1.5-base-0.485)
for a in (0.0022, 0.0024):
    th = a*20; tot = (1+th)*(1.03)-1
    up = (1+tot)*(0.95/0.90)-1; up_add = None  # FC r2 P7b: multiplied form only
    print("alpha", a, "thermal", th, "joint_total", tot, "upstream_mult", up, "upstream_add", up_add, "band", 0.13159)
