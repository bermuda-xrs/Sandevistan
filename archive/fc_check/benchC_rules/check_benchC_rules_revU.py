# Rev U rerun (2026-11-19 KST): FC Rev T script unchanged except output paths fc_out_revT* -> fc_out_revU*.
"""FC independent check of S-N5 Bench Rev C rules (Hardware Engineer, 2026-11-15).
Written from the formulas/inputs in SN5_BenchC_rules.md + package inputs (Rev C mass budget line 171,
Rev C/B1 chain constants in SN5_Shield_RevB1.md sec 0/3.5). Does NOT import the author's script.
Item positions are not stated in the .md; FC takes them as described in the author's parameter block
(cuff area split, upper cuff centre = uc_dist + uc_l/2, link at L_link/2, cabling at x_act) and flags that.
All values synthetic/assumed unless sourced. pint units throughout."""
import json, math, itertools
import pint
u = pint.UnitRegistry(); Q = u.Quantity
g = Q(9.80665, "m/s^2")   # standard gravity (CGPM 1901)
O = {}
# ---------- inputs (package) ----------
m_ref = Q(1.5, "kg"); com = 0.43; L_fa = Q(0.27, "m"); L_ua0 = Q(0.326, "m"); x_act0 = Q(0.10, "m")
mass = dict(motor=0.150, gearbox=0.120, capstan_joint=0.150, link_upper=0.0988966915523467, link_fore=0.0988966915523467,
            cuffs=0.300, rail_carriage_pivot=0.100, clutch=0.060, encoder_ft=0.050, drive_emg_amp=0.080, cabling=0.050)  # Rev C line 171 (links from Rev C geometry)
L_link = Q(0.18314202139323463, "m")
r_cuff = Q(0.175, "m"); rail_lo = Q(0.100, "m"); rail_hi = Q(0.250, "m")
A_fc = Q(0.11, "m")*Q(0.15, "m"); A_uc = Q(0.11, "m")*Q(0.18, "m"); f_fc = (A_fc/(A_fc+A_uc)).to("").m
uc_ctr = Q(60, "mm") + Q(0.18, "m")/2
act = {"0.27": Q(0.27, "kg"), "0.485": Q(0.485, "kg"), "0.621": Q(0.621, "kg")}
lims = [("mag_up", 0.32, "act"), ("mag_up", 0.48, "act"), ("mag_joint", 1.0, "joint"), ("mag_joint", 2.5, "joint"), ("spring_pair", 2.136, "joint")]

def budget(Lua, mref=m_ref, Lfa=L_fa):
    return (mref*g*(Lua + com*Lfa)).to("N*m"), (mref*g*com*Lfa).to("N*m")

def items(xa):
    return [(mass["capstan_joint"], "ua", Q(0, "m")), (mass["encoder_ft"], "ua", Q(0, "m")), (mass["link_upper"], "ua", L_link/2),
            (mass["cuffs"]*(1-f_fc), "ua", uc_ctr), (mass["drive_emg_amp"], "ua", uc_ctr), (mass["cabling"], "ua", xa),
            (mass["link_fore"], "fa", L_link/2), (mass["cuffs"]*f_fc, "fa", r_cuff), (mass["rail_carriage_pivot"], "fa", r_cuff)]

def mom(it, Lua):
    m = Q(0, "kg"); Ms = Q(0, "N*m"); Me = Q(0, "N*m")
    for kg, side, d in it:
        k = Q(kg, "kg") if not isinstance(kg, Q) else kg
        lev = Lua - d if side == "ua" else Lua + d
        m += k; Ms += (k*g*lev).to("N*m")
        if side == "fa": Me += (k*g*d).to("N*m")
    return m, Ms, Me

def case(am, lm, pos, xa, Lua):
    return mom(items(xa) + [(am, "ua", xa), (Q(lm, "kg"), "ua", xa if pos == "act" else Q(0, "m"))], Lua)

Msh_lim, Mel_lim = budget(L_ua0)
O["M_sh_lim"] = Msh_lim.m; O["M_el_lim"] = Mel_lim.m
O["M_sh_ref_check_Lfa0.256"] = budget(L_ua0, Lfa=Q(0.256, "m"))[0].m
O["M_sh_lim_g9.807"] = (m_ref*Q(9.807, "m/s^2")*(L_ua0+com*L_fa)).to("N*m").m
O["base_check_sum_kg"] = sum(mass.values()) - 0.27 - 0.06
m0, Ms0, Me0 = mom(items(x_act0), L_ua0); O.update(base_m=m0.m, base_Msh=Ms0.m, base_Mel=Me0.m)
rows = []
for an, am in act.items():
    for ln, lm, pos in lims:
        m, Ms, Me = case(am, lm, pos, x_act0, L_ua0)
        rows.append(dict(act=an, lim=ln, kg=lm, mass=round(m.m, 4), Msh=round(Ms.m, 4), margin=round((Msh_lim-Ms).m, 4),
                         PASS=bool(Ms <= Msh_lim), Mel=round(Me.m, 4)))
O["rows"] = rows
def maxlim(am, pos, xa, Lua, mref=m_ref):
    lim, _ = budget(Lua, mref); _, Ms, _ = case(am, 0.0, pos, xa, Lua)
    lev = (Lua - xa) if pos == "act" else Lua
    return ((lim - Ms)/(g*lev)).to("kg").m
O["max_lim"] = {an: dict(up=maxlim(am, "act", x_act0, L_ua0), joint=maxlim(am, "joint", x_act0, L_ua0)) for an, am in act.items()}
# ---------- Rule A sensitivity ----------
sensA = []
for Lua, xa, mref in itertools.product([0.30, 0.3255, 0.326, 0.344, 0.36], [0.0, 0.05, 0.10, 0.15, 0.20], [1.4, 1.5, 1.6]):
    lim, _ = budget(Q(Lua, "m"), Q(mref, "kg"))
    res = {}
    for an, am in act.items():
        for ln, lm, pos in lims:
            _, Ms, _ = case(am, lm, pos, Q(xa, "m"), Q(Lua, "m")); res[f"{an}|{ln}|{lm}"] = bool(Ms <= lim)
    sensA.append(dict(L_ua=Lua, x_act=xa, m_ref=mref, res=res))
base = {k: v for s in sensA if s["L_ua"] == 0.326 and s["x_act"] == 0.10 and s["m_ref"] == 1.5 for k, v in s["res"].items()}
O["sensA_flips"] = [dict(L_ua=s["L_ua"], x_act=s["x_act"], m_ref=s["m_ref"], flipped=[k for k in base if s["res"][k] != base[k]]) for s in sensA if any(s["res"][k] != base[k] for k in base)]
# ---------- Rule B chain (Rev B1 sec 0 / 3.5b constants) ----------
F = Q(70, "N"); T_hard = Q(10, "N*m"); T_cap_m = Q(7.90, "N*m"); k_nom = 1.266; k100 = 1.5862286754583168  # k100 from Rev B1 iface (verified FC sn5b)
N_cap = 5; eta_cap = 0.95; eta_cap_bd = 0.95; cl_tol = 0.05; brk = 1.0
Kt = Q(0.10, "N*m/A"); N = 30; eta = 0.855; eta_bd = 0.80; i_tol = 0.05
need = Q(4.838036096752376, "N*m")   # As_need, Rev B1 3.2 (FC-verified earlier)
def chainB(s, F=F, k_bound=k100):
    Tarm = min((F*s).to("N*m"), T_hard)
    cap = min(T_cap_m, Tarm/k_nom); Tcl = min(cap, Tarm/k_bound)
    Ts_max = Tcl*eta_cap_bd/N_cap; Ts_nom = Ts_max/((1+cl_tol)*brk); Ts_min = Ts_nom*(1-cl_tol)
    fwd_min = Ts_min*N_cap*eta_cap
    return dict(Tarm=Tarm.m, cap=cap.m, T_cl_lim=Tcl.m, Ts_max=Ts_max.m, Ts_min=Ts_min.m, lim_fwd_min=fwd_min.m,
                lim_margin=(fwd_min/need-1).m, Tcl_ge_need=bool(Tcl >= need), lim_fwd_PASS=bool(fwd_min >= need))
for nm, s in [("s175", r_cuff), ("s100", rail_lo), ("s250", rail_hi), ("s122", Q(0.122, "m"))]:
    O["B_"+nm] = chainB(s)
# min s
spread_lim = (1+cl_tol)*brk/((1-cl_tol)*eta_cap*eta_cap_bd)
tolr = (1+i_tol)/(1-i_tol)
O["s_min_Tcl_eq_need"] = (need*k100/F).to("m").m
O["s_min_drive_tol5"] = (need*tolr*k100/F).to("m").m
O["s_min_limiter_chain"] = (need*spread_lim*k100/F).to("m").m
O["limiter_spread"] = spread_lim; O["tol_ratio"] = tolr
# 122 mm at -5 % force point position tolerance? (interpret tol as on s and on F)
for lab, s in [("122", 0.122), ("122m5pct", 0.122*0.95)]:
    O["B_s"+lab] = chainB(Q(s, "m"))
O["s_min_if_5pct_position_tol"] = O["s_min_drive_tol5"]/0.95
# limiter placed upstream of planetary (motor shaft): spread through whole drive
eta_pl = eta/eta_cap; eta_pl_bd = eta_bd/eta_cap_bd
for nm, s in [("s175", r_cuff), ("s100", rail_lo)]:
    Tcl = O["B_"+nm]["T_cl_lim"]
    O["motorside_lim_fwd_min_"+nm] = Tcl*eta*eta_bd*(1-cl_tol)/((1+cl_tol)*brk)
O["motorside_s_min"] = (need*(1+cl_tol)*brk/((1-cl_tol)*eta*eta_bd)*k100/F).to("m").m
O["motorside_s_min_capped"] = "needs T_cl_lim=%.3f > 10/k100=%.3f -> impossible" % ((need*(1+cl_tol)/((1-cl_tol)*eta*eta_bd)).m, 10/k100)
# ---------- Seized limiter ----------
K_bd = (Kt*(1+i_tol)*N/eta_bd).to("N*m/A")       # back-driven joint torque per A at +tol
K_f = (Kt*N*eta).to("N*m/A")
I_lim = Q(1.6048546854234056, "A")              # Rev A/B drive limit (sized to old 8 N*m op cap)
Tbd = (K_bd*I_lim).to("N*m"); O.update(K_bd=K_bd.m, K_fwd=K_f.m, Tj_bd_max=Tbd.m, Tarm_bd_k100=Tbd.m*k100, Tarm_bd_knom=Tbd.m*k_nom)
O["I_lim_if_resized_RuleB_nom"] = (Q(O["B_s175"]["cap"], "N*m")/K_bd).to("A").m
for nm in ("s175", "s100"):
    B = Q(O["B_"+nm]["T_cl_lim"], "N*m")
    I_sym = (B/K_bd).to("A"); fwd_sym = (K_f*I_sym*(1-i_tol)).to("N*m")
    If_lo = (need/(K_f*(1-i_tol))).to("A"); If_hi = (B/(K_f*(1+i_tol))).to("A")
    O["seize_"+nm] = dict(bound=B.m, drive_exceeds=bool(Tbd > B), excess=(Tbd-B).m, I_sym=I_sym.m, fwd_sym=fwd_sym.m, sym_PASS=bool(fwd_sym >= need),
                          If_lo=If_lo.m, If_hi=If_hi.m, split_feasible=bool(If_lo <= If_hi), ratio=(B/need).m, bd_limit_A=I_sym.m)
O["bound_ratio_needed_split"] = tolr
# ---------- Rule B sensitivity ----------
sensB = []
for Fv, s_mm, ctol in itertools.product([50, 60, 70, 80, 150], [100, 122, 135, 175], [0.03, 0.05, 0.08, 0.10]):
    Tarm = min(Fv*s_mm/1000, 10.0); Tcl = min(7.90, Tarm/k_nom, Tarm/k100)
    fwd = Tcl*eta_cap*eta_cap_bd*(1-ctol)/((1+ctol)*brk)
    split = need.m/(K_f.m*(1-ctol)) <= Tcl/(K_f.m*(1+ctol))
    sensB.append(dict(F=Fv, s_mm=s_mm, tol=ctol, T_cl_lim=round(Tcl, 4), lim_fwd=round(fwd, 4), lim_PASS=fwd >= need.m, split_PASS=bool(split)))
O["sensB"] = sensB
json.dump(O, open("/workspace/fc_check/benchC_rules/fc_out_revU_r1.json", "w"), indent=1, default=str)
for k, v in O.items():
    if k not in ("rows", "sensB", "sensA_flips"): print(k, v)
for r in rows: print(r)
# ---------- additions (round 1, same file) ----------
A = {}
# Split limits: stall / quadrant-ambiguity case. With forward limit active and arm resisting at w~0,
# joint torque the arm must overcome = K_bd * I_fwd_limit (same model as Rev B1 R1 "two-limit stall").
for nm in ("s175",):
    If_hi = O["seize_"+nm]["If_hi"]
    T_stall = (K_bd*Q(If_hi, "A")).to("N*m").m
    A["split_stall_joint_"+nm] = T_stall; A["split_stall_arm_knom"] = T_stall*k_nom; A["split_stall_arm_k100"] = T_stall*k100
    A["split_stall_vs_bound"] = T_stall - O["seize_"+nm]["bound"]
A["revB1_R1_stall_arm_check"] = (Kt*Q(2.346, "A")*(1+i_tol)*N/eta_bd).to("N*m").m*k_nom
# s_min variants
base_s = O["s_min_Tcl_eq_need"]
A["s_min_drive_tol5_plus_pos5_worst"] = base_s*tolr/0.95
A["s_min_RSS_I_I_pos"] = base_s*(1+math.sqrt(3*0.05**2))
A["s_min_limiter_chain_plus_pos5"] = O["s_min_limiter_chain"]/0.95
for Fv in (80, 100):
    A[f"s_min_limiter_F{Fv}"] = (need*spread_lim*k100/Q(Fv, "N")).to("m").m
    A[f"s_min_drive_F{Fv}"] = (need*tolr*k100/Q(Fv, "N")).to("m").m
A["F_needed_at_100mm_limiter"] = (need*spread_lim*k100/rail_lo).to("N").m
A["F_needed_at_100mm_drive"] = (need*tolr*k100/rail_lo).to("N").m
# anthropometry
A["Winter_0.186H_H1.75"] = 0.186*1.75; A["Winter_0.146H_H1.75"] = 0.146*1.75; A["H_for_Lfa0.27"] = 0.27/0.146; A["Lua_for_that_H"] = 0.186*0.27/0.146
for Lua in (0.283, 0.311, 0.335, 0.365):
    lim, _ = budget(Q(Lua, "m")); r = {}
    for an, am in act.items():
        for ln, lm, pos in lims:
            _, Ms, _ = case(am, lm, pos, x_act0, Q(Lua, "m")); r[f"{an}|{ln}|{lm}"] = round((lim-Ms).m, 3)
    A[f"RuleA_margins_Lua{Lua}"] = r
# x_act=0 high-mass case detail
lim, _ = budget(L_ua0); _, Ms, _ = case(act["0.621"], 0.48, "act", Q(0, "m"), L_ua0); A["x0_0.621_mag0.48_margin"] = (lim-Ms).m
# cross-check: same value used in two places
A["xcheck_Tcl_nom_vs_RevB1_6.304"] = O["B_s175"]["T_cl_lim"] - 6.304261267443454
A["xcheck_fwd_window_hi_equals_bound"] = (K_f*Q(O["seize_s175"]["If_hi"], "A")*(1+i_tol)).to("N*m").m
A["xcheck_I_lim_bd_nom_equals_I_sym"] = O["seize_s175"]["I_sym"]
O["add"] = A
json.dump(O, open("/workspace/fc_check/benchC_rules/fc_out_revU_r1.json", "w"), indent=1, default=str)
print("ADD", json.dumps(A, indent=1))
# Rule A wording: "forearm midpoint" (0.5 L_fa) vs author's 0.43 L_fa (Winter forearm COM)
M = {}
Msh_mid = (m_ref*g*(L_ua0 + 0.5*L_fa)).to("N*m"); Mel_mid = (m_ref*g*0.5*L_fa).to("N*m")
M["M_sh_lim_mid"] = Msh_mid.m; M["M_el_lim_mid"] = Mel_mid.m; M["delta_sh"] = (Msh_mid - Msh_lim).m
for an, am in act.items():
    for ln, lm, pos in lims:
        _, Ms, _ = case(am, lm, pos, x_act0, L_ua0); M[f"{an}|{ln}|{lm}"] = round((Msh_mid-Ms).m, 4)
    M[f"maxlim_mid_{an}_up"] = ((Msh_mid - case(am, 0.0, "act", x_act0, L_ua0)[1])/(g*(L_ua0-x_act0))).to("kg").m
    M[f"maxlim_mid_{an}_joint"] = ((Msh_mid - case(am, 0.0, "joint", x_act0, L_ua0)[1])/(g*L_ua0)).to("kg").m
O["midpoint"] = M
json.dump(O, open("/workspace/fc_check/benchC_rules/fc_out_revU_r1.json", "w"), indent=1, default=str)
print("MID", json.dumps(M, indent=1))
X = {}
X["s_where_70N_reaches_10Nm"] = (T_hard/F).to("m").m
X["seize_nom_excess_pct"] = (O["Tj_bd_max"]/O["seize_s175"]["bound"]-1)*100
X["s100_Tcl_vs_need_pct"] = (O["B_s100"]["T_cl_lim"]/need.m-1)*100
X["s100_limfwd_vs_need_pct"] = O["B_s100"]["lim_margin"]*100
X["s122_limfwd_vs_need_pct"] = O["B_s122"]["lim_margin"]*100
X["motorside_s175_vs_need_pct"] = (O["motorside_lim_fwd_min_s175"]/need.m-1)*100
X["F_ratio_TS15066_lowerarm_160_over_70"] = 160/70
O["extra"] = X
json.dump(O, open("/workspace/fc_check/benchC_rules/fc_out_revU_r1.json", "w"), indent=1, default=str)
print("EXTRA", json.dumps(X, indent=1))

# =====================================================================================
# ROUND 2 (FC, 2026-11-15). Own implementation of the P+R interface geometry from the
# calc_revC.iface docstring/formula: device axis D=(ex,ey) anywhere in disc r<=e (forearm frame,
# x along forearm from anatomical elbow, y toward pivot B); B on rail line y=hB with |B-D|=L.
# Carriage transmits only rail-normal force F (frictionless rail): T_j = F*d (d = Bx-Dx),
# T_arm = F*sB  ->  k = sB/d, F = T_j/d.
# =====================================================================================
import numpy as np
R2 = {}
r_fa = Q(40, "mm"); shell_t = Q(4, "mm"); rail_h = Q(10, "mm")
hB0 = (r_fa + shell_t + rail_h).to("mm").m
s_mid = ((rail_lo + rail_hi)/2).to("mm").m
L0 = math.hypot(s_mid, hB0)
R2.update(hB_mm=hB0, L_link_mm=L0)
def geo(e, L, hB, nr=401, nph=3601):
    r = np.linspace(0, e, nr)[:, None]; ph = np.linspace(0, 2*np.pi, nph)[None, :]
    ex = r*np.cos(ph); ey = r*np.sin(ph)
    arg = L**2 - (hB - ey)**2
    d = np.sqrt(np.where(arg > 0, arg, np.nan)); sB = ex + d
    return ex, ey, sB, d
lo_mm, hi_mm = rail_lo.to("mm").m, rail_hi.to("mm").m
def summarize(e, L, hB, nr=401, nph=3601):
    ex, ey, sB, d = geo(e, L, hB, nr, nph); k = sB/d
    inr = (sB >= lo_mm) & (sB <= hi_mm)
    i = np.nanargmax(k); j = np.nanargmin(d)
    out = dict(s_lo=float(np.nanmin(sB)), s_hi=float(np.nanmax(sB)), k_hi_all=float(np.nanmax(k)), k_hi_all_sB=float(sB.flat[i]),
               k_hi_all_d=float(d.flat[i]), d_min_all=float(np.nanmin(d)), d_min_all_sB=float(sB.flat[j]),
               k_hi_rail=float(np.nanmax(np.where(inr, k, np.nan))), d_min_rail=float(np.nanmin(np.where(inr, d, np.nan))),
               frac_outside_rail=float(np.mean(~inr)))
    out["d_min_rail_sB"] = float(sB[inr][np.argmin(d[inr])])
    return out
G = summarize(100.0, L0, hB0); R2["geo_nom"] = G
# analytic d_min (unclipped): ey=-e, ex=0
R2["d_min_analytic_unclipped"] = math.sqrt(L0**2 - (hB0 + 100.0)**2)
# k(s) table, bins +-2.5 mm, within rail
ex, ey, sB, d = geo(100.0, L0, hB0); k = sB/d
tab = []
for s0 in (100, 110, 120, 134.3, 150, 175, 200, 225, 250):
    m_ = np.abs(sB - s0) <= 2.5
    if s0 == 100: m_ = (sB >= 100) & (sB <= 102.5)
    if s0 == 250: m_ = (sB >= 247.5) & (sB <= 250)
    tab.append(dict(s=s0, k_max=round(float(np.nanmax(np.where(m_, k, np.nan))), 4), d_min=round(float(np.nanmin(np.where(m_, d, np.nan))), 2)))
R2["k_table"] = tab
# bounds
need_m = need.m
Tcl_hard_all = 10/G["k_hi_all"]; Tcl_hard_rail = 10/G["k_hi_rail"]; TjB = 70*G["d_min_rail"]/1000
capB = O["B_s175"]["cap"]
Tcl = min(capB, Tcl_hard_all, TjB)
R2.update(Tcl_hard_all=Tcl_hard_all, Tcl_hard_rail=Tcl_hard_rail, Tj_RuleB=TjB, T_cl_lim=Tcl,
          F_pinch_worst=Tcl/(G["d_min_rail"]/1000), lim_fwd_min=Tcl*spread_lim**-1, lim_fwd_margin=Tcl/spread_lim/need_m-1,
          F_pinch_worst_unclipped=Tcl/(G["d_min_all"]/1000))
# spec L_link >= 183.1: sweep L, hB
gs = []
for fL in (0.95, 0.98, 1.0, 1.05):
    for fh in (0.95, 1.0, 1.05):
        g_ = summarize(100.0, L0*fL, hB0*fh); tb = 70*g_["d_min_rail"]/1000; tc_ = min(capB, 10/g_["k_hi_all"], tb)
        gs.append(dict(fL=fL, fh=fh, d_min_rail=round(g_["d_min_rail"], 2), k_hi=round(g_["k_hi_all"], 4), TjB=round(tb, 4), T_cl=round(tc_, 4),
                       fwd=round(tc_/spread_lim, 4), PASS=bool(tc_/spread_lim >= need_m)))
R2["geo_sweep"] = gs
# minimum L_link (hB nominal) for which Rule B does not push fwd below need: solve by bisection
def fwd_at(L, hB=hB0, e=100.0):
    g_ = summarize(e, L, hB, nr=201, nph=1801); return min(capB, 10/g_["k_hi_all"], 70*g_["d_min_rail"]/1000)/spread_lim
a_, b_ = L0*0.9, L0*1.05
for _ in range(30):
    mid = (a_+b_)/2
    if fwd_at(mid) >= need_m: b_ = mid
    else: a_ = mid
R2["L_link_min_for_need_mm"] = b_
# offset e sensitivity (A14: 100 mm is a LOWER bound per Schiele 2009)
es = []
for e in (50, 80, 100, 110, 120, 129, 140, 150):
    g_ = summarize(float(e), L0, hB0, nr=201, nph=1801); tb = 70*g_["d_min_rail"]/1000; tc_ = min(capB, 10/g_["k_hi_all"], tb)
    es.append(dict(e=e, s_lo=round(g_["s_lo"], 1), s_hi=round(g_["s_hi"], 1), k_hi=round(g_["k_hi_all"], 3), k_hi_rail=round(g_["k_hi_rail"], 3),
                   d_min_rail=round(g_["d_min_rail"], 1), T_cl=round(tc_, 3), fwd=round(tc_/spread_lim, 3), PASS=bool(tc_/spread_lim >= need_m),
                   out_of_rail_pct=round(100*g_["frac_outside_rail"], 1)))
R2["e_sweep"] = es
# conservative model reproduced
R2["cons_s_min"] = O["s_min_limiter_chain"]; R2["cons_s_min_pos5"] = O["s_min_limiter_chain"]/0.95
# ---- location table ----
R2["loc_motor_fwd"] = Tcl*eta*eta_bd*(1-cl_tol)/((1+cl_tol)*brk); R2["loc_motor_need"] = need_m*(1+cl_tol)*brk/((1-cl_tol)*eta*eta_bd)
R2["loc_planet_fwd"] = Tcl/spread_lim; R2["loc_planet_need"] = need_m*spread_lim
R2["loc_joint_fwd"] = Tcl*(1-cl_tol)/((1+cl_tol)*brk); R2["loc_joint_need"] = need_m*(1+cl_tol)*brk/(1-cl_tol)
# ---- Option M: second slip element in series at planetary output ----
Tsmax = Tcl*eta_cap_bd/N_cap; Tsnom = Tsmax/((1+cl_tol)*brk); Tsmin = Tsnom*(1-cl_tol)
M2 = dict(Ts_min=Tsmin, Ts_max=Tsmax)
M2["both_ok_fwd_min_joint"] = min(Tsmin, Tsmin)*N_cap*eta_cap         # series: transmits min of the two
M2["both_ok_bd_max_joint"] = min(Tsmax, Tsmax)*N_cap/eta_cap_bd
M2["primary_seized_bd_max_joint"] = Tsmax*N_cap/eta_cap_bd
M2["primary_seized_fwd_min_joint"] = Tsmin*N_cap*eta_cap
M2["arm_at_khi"] = M2["primary_seized_bd_max_joint"]*G["k_hi_all"]
M2["pinch_worst"] = M2["primary_seized_bd_max_joint"]/(G["d_min_rail"]/1000)
M2["bd_max_if_eta_cap_bd_0.90"] = Tsmax*N_cap/0.90
R2["optM"] = M2
# ---- Option E: torque monitor + disconnect ----
t = 0.05
E2 = dict(thr_conv_lo=need_m/(1-t), thr_conv_hi=Tcl/(1+t),          # threshold +-5% (author convention)
          gain_conv_lo=need_m*(1+t), gain_conv_hi=Tcl*(1-t))         # sensor gain error convention: reads actual*(1+-t)
E2["thr_window_ok"] = E2["thr_conv_lo"] <= E2["thr_conv_hi"]; E2["gain_window_ok"] = E2["gain_conv_lo"] <= E2["gain_conv_hi"]
# response-time budget: torque headroom from worst trip point to bound, divided by an ASSUMED external torque rise rate
for rate in (50, 150, 500, 1500):
    E2[f"t_resp_max_ms_at_{rate}Nm_s_from_hi"] = (Tcl - Tcl)/rate*1000 if False else (Tcl - E2["thr_conv_hi"]*(1+t))/rate*1000
    E2[f"t_resp_max_ms_at_{rate}Nm_s_from_nominal_set"] = (Tcl - (E2["thr_conv_lo"]+E2["thr_conv_hi"])/2)/rate*1000
# drive-current-limited static torques with Rule B current limit 2.006 A
I_B = Q(O["I_lim_if_resized_RuleB_nom"], "A")
E2["fwd_drive_max_joint"] = (K_f*I_B*(1+i_tol)).to("N*m").m
E2["stall_resist_joint"] = (K_bd*I_B).to("N*m").m
# reflected inertia (Rev C A10: J_rot 5e-6, N=30)
J_ref = (Q(5e-6, "kg*m^2")*N**2).to("kg*m^2"); E2["J_ref"] = J_ref.m
R2["optE"] = E2
# ---- Rule A midpoint / flips ----
def margin(am, lm, pos, xa, Lua, c=0.43):
    lim = (m_ref*g*(Q(Lua, "m") + c*L_fa)).to("N*m"); _, Ms, _ = case(am, lm, pos, Q(xa, "m"), Q(Lua, "m")); return (lim - Ms).m
def flip_x(am, lm, pos, Lua, c):
    f = lambda x: margin(am, lm, pos, x, Lua, c)
    a_, b_ = -0.5, 1.5
    if f(a_)*f(b_) > 0: return None
    for _ in range(60):
        mid = (a_+b_)/2
        if f(a_)*f(mid) <= 0: b_ = mid
        else: a_ = mid
    return (a_+b_)/2
FL = {}
for c in (0.43, 0.5):
    for an, am in act.items():
        for ln, lm, pos in lims:
            FL[f"c{c}|{an}|{ln}|{lm}"] = {"m_base": round(margin(am, lm, pos, 0.10, 0.326, c), 4), "x_flip_Lua0.326": flip_x(am, lm, pos, 0.326, c),
                                               **{f"m_Lua{L}": round(margin(am, lm, pos, 0.10, L, c), 4) for L in (0.283, 0.30, 0.344)}}
R2["ruleA_flip"] = FL
R2["x_flip_0621_048_Lua0.344"] = flip_x(act["0.621"], 0.48, "act", 0.344, 0.43)
R2["m_0621_048_x0_Lua0.344"] = margin(act["0.621"], 0.48, "act", 0.0, 0.344, 0.43)
# backup mass remaining
BM = {}
for c in (0.43, 0.5):
    for an, am in act.items():
        lim = (m_ref*g*(L_ua0 + c*L_fa)); _, Ms, _ = case(am, 0.0, "act", x_act0, L_ua0)
        mx = ((lim - Ms)/(g*(L_ua0 - x_act0))).to("kg").m
        BM[f"c{c}|{an}"] = {"max": round(mx, 4), "rem_after_0.32": round(mx-0.32, 4), "rem_after_0.48": round(mx-0.48, 4)}
R2["backup_mass"] = BM
O["r2"] = R2
json.dump(O, open("/workspace/fc_check/benchC_rules/fc_out_revU_r2.json", "w"), indent=1, default=lambda o: float(o) if hasattr(o, "__float__") else str(o))
print("R2", json.dumps({k: v for k, v in R2.items() if k not in ("ruleA_flip",)}, indent=1, default=lambda o: float(o) if hasattr(o, "__float__") else str(o)))
# r2 extras
X2 = {}
g69 = summarize(69.4936, L0, hB0, nr=201, nph=1801)
X2["e_cap_69.5"] = dict(s_lo=g69["s_lo"], s_hi=g69["s_hi"], k_hi=g69["k_hi_all"], d_min=g69["d_min_all"], out_pct=100*g69["frac_outside_rail"],
                        T_cl=min(capB, 10/g69["k_hi_all"], 70*g69["d_min_rail"]/1000))
X2["E_actual_trip_max_at_author_hi_gainconv"] = R2["optE"]["thr_conv_hi"]/(1-t)
X2["E_excess_over_bound"] = X2["E_actual_trip_max_at_author_hi_gainconv"] - Tcl
X2["E_actual_trip_min_at_author_lo_gainconv"] = R2["optE"]["thr_conv_lo"]/(1+t)
X2["clip_conservatism_Tcl"] = Tcl_hard_rail - Tcl_hard_all
X2["Tj_RuleB_author_vs_FC"] = 6.940135784720351 - TjB
O["r2x"] = X2
json.dump(O, open("/workspace/fc_check/benchC_rules/fc_out_revU_r2.json", "w"), indent=1, default=lambda o: float(o) if hasattr(o, "__float__") else str(o))
print("R2X", json.dumps(X2, indent=1, default=float))

# =====================================================================================
# ROUND 3 (FC, 2026-11-15): Option E phase-open backup, governing spec, latent-fault tests.
# Motor data from Rev C A10 / Shield Rev B1: Kt 0.10 N*m/A (Ke = Kt numerically, convention not stated),
# R_ll 0.6 ohm, N 30, eta 0.855, eta_bd 0.80, bus 18.0 / 21.6 / 25.2 V. No winding (wye/delta), no inductance,
# no pole count in any package doc -> those items synthetic sweeps only.
# =====================================================================================
R3 = {}
bound = Tcl; t_s = 0.05
set_lo = need_m*(1+t_s); set_hi = bound*(1-t_s); set_mid = (set_lo+set_hi)/2
R3.update(set_lo=set_lo, set_hi=set_hi, set_mid=set_mid,
          trip_act_mid_min=set_mid/(1+t_s), trip_act_mid_max=set_mid/(1-t_s))
for nm, sset in (("lo", set_lo), ("mid", set_mid), ("hi", set_hi)):
    hw = bound - sset/(1-t_s); hn = bound - sset
    R3[f"headroom_worst_{nm}"] = hw; R3[f"headroom_nomread_{nm}"] = hn
    R3[f"nuisance_margin_{nm}"] = sset/(1+t_s) - need_m          # actual trip min minus need
    for rate in (150, 1500):
        R3[f"t_resp_ms_worst_{nm}_{rate}"] = hw/rate*1000; R3[f"t_resp_ms_nomread_{nm}_{rate}"] = hn/rate*1000
# back-EMF at joint speeds
Ke = Q(0.10, "V*s/rad")
for wd in (700, 1066):
    w_ = Q(wd, "deg/s").to("rad/s")
    E = (Ke*N*w_/u.rad).to("V").m
    R3[f"Vbemf_{wd}"] = E
    R3[f"Vbemf_{wd}_x2_over_sqrt3"] = E*2/math.sqrt(3)      # LL peak if Kt is per A-peak, sinusoidal (Kt = 1.5*p*lambda)
    R3[f"Vbemf_{wd}_plus_bus25.2"] = E + 25.2
    R3[f"Vbemf_{wd}_x2s3_plus_bus25.2"] = E*2/math.sqrt(3) + 25.2
    R3[f"motor_rpm_{wd}"] = (w_*N).to("rpm").m
# break currents
R3["I_bound_fwd"] = (Q(bound, "N*m")/(Kt*N*eta)).to("A").m
R3["I_bound_bd"] = (Q(bound, "N*m")*eta_bd/(Kt*N)).to("A").m
R3["I_drive_limit_max"] = O["I_lim_if_resized_RuleB_nom"]*(1+i_tol)
# inductive energy, L synthetic sweep (no inductance in docs)
R_ll = Q(0.6, "ohm")
for Lm in (0.1, 0.5, 1.0, 2.0):
    Lq = Q(Lm, "mH")
    R3[f"E_break_mJ_L{Lm}mH_I2.458"] = (0.5*Lq*Q(R3["I_bound_fwd"], "A")**2).to("mJ").m
    R3[f"tau_ms_L{Lm}mH"] = (Lq/R_ll).to("ms").m      # L/R vs IEC 60947-4-1 DC-1 <=1 ms, DC-3 <=2 ms, DC-5 <=7.5 ms (ABB catalogue)
# diode-bridge onset speed (one line left closed is not enough; 2 closed lines = rectifier path), at 18 V, no I*R
for Vb in (18.0, 21.6, 25.2):
    R3[f"w_on_degps_{Vb}V"] = (Q(Vb, "V")/(Ke*N)*u.rad).to("deg/s").m
# primary seize power-on test feasibility
fwd_slip_lo = Tsmin*N_cap*eta_cap; fwd_slip_hi = Tsmax*N_cap*eta_cap
I_B = O["I_lim_if_resized_RuleB_nom"]
drv_lo = K_f.m*I_B*(1-i_tol); drv_hi = K_f.m*I_B*(1+i_tol)
R3.update(prim_fwd_slip_lo=fwd_slip_lo, prim_fwd_slip_hi=fwd_slip_hi, drive_fwd_lo=drv_lo, drive_fwd_hi=drv_hi,
          drive_can_always_slip_primary=bool(drv_lo >= fwd_slip_hi),
          I_needed_to_always_slip=fwd_slip_hi/(K_f.m*(1-i_tol)),
          E_set_needed_no_false_seize=fwd_slip_hi*(1+t_s))
R3["E_set_needed_no_false_seize_in_window"] = bool(R3["E_set_needed_no_false_seize"] <= set_hi)
R3["headroom_at_that_set"] = bound - R3["E_set_needed_no_false_seize"]/(1-t_s)
R3["t_resp_ms_at_that_set_150"] = R3["headroom_at_that_set"]/150*1000
R3["fwd_at_test_current_seized_max"] = K_f.m*R3["I_needed_to_always_slip"]*(1+i_tol)
# welded contact logic (enumerate switch states)
def loop_exists(closed):   # closed: set of motor terminals connected to drive. A loop through bridge needs >=2.
    return len(closed) >= 2
W = {}
for cfg, switched in (("2of3", ("A", "B")), ("3of3", ("A", "B", "C"))):
    fixed = {"A", "B", "C"} - set(switched)
    res = {}
    for weld in [()] + [(x,) for x in switched] + [tuple(p) for p in itertools.combinations(switched, 2)]:
        closed = fixed | set(weld)
        res["weld:" + ("".join(weld) or "none")] = dict(closed=sorted(closed), loop=loop_exists(closed))
    # active test: drive energizes each terminal pair with switch commanded open; current flows iff both terminals connected
    det = {}
    for weld in [(x,) for x in switched]:
        closed = fixed | set(weld)
        det["single weld " + weld[0]] = any(a in closed and b in closed for a, b in itertools.combinations("ABC", 2))
    res["active_pair_test_detects"] = det
    res["passive_standstill_test_detects_any"] = False   # no back-EMF at standstill, no current regardless
    W[cfg] = res
R3["weld"] = W
O["r3"] = R3
json.dump(O, open("/workspace/fc_check/benchC_rules/fc_out_revU.json", "w"), indent=1, default=lambda o: float(o) if hasattr(o, "__float__") else str(o))
print("R3", json.dumps(R3, indent=1, default=lambda o: float(o) if hasattr(o, "__float__") else str(o)))
# end-stop exposure if the force point is held >= 141.3 mm (rail_lo raised / hard stop), e = 100 mm design offset
ex_, ey_, sB_, d_ = geo(100.0, L0, hB0, 201, 1801)
for lo_ in (100.0, 134.3, 141.3):
    R3[f"frac_offsets_off_rail_lo{lo_}"] = float(np.mean((sB_ < lo_) | (sB_ > hi_mm)))
R3["e_max_no_endstop_lo141.3"] = None
a_, b_ = 1.0, 100.0
for _ in range(40):
    m_ = (a_+b_)/2; g_ = summarize(m_, L0, hB0, 101, 721)
    if g_["s_lo"] >= 141.3 and g_["s_hi"] <= hi_mm: a_ = m_
    else: b_ = m_
R3["e_max_no_endstop_lo141.3"] = a_
json.dump(O, open("/workspace/fc_check/benchC_rules/fc_out_revU.json", "w"), indent=1, default=lambda o: float(o) if hasattr(o, "__float__") else str(o))
print("R3b", {k: R3[k] for k in R3 if k.startswith(("frac_offsets", "e_max_no"))})

# =====================================================================================
# ATTEMPT 2 ROUND 1 (FC, 2026-11-15): HE Rev D. Independent recompute; author's script diffed afterwards.
# =====================================================================================
A = {}
bd_of_fwd = lambda S: S/(eta_cap*eta_cap_bd)          # forward slip at joint -> back-drive slip at joint
A["bound"] = bound; A["need"] = need_m; A["prim_fwd_slip"] = [fwd_slip_lo, fwd_slip_hi]
A["prim_bd_slip"] = [bd_of_fwd(fwd_slip_lo), bd_of_fwd(fwd_slip_hi)]
# --- item 5: E set window vs sensor tolerance (gain convention: actual trip = set/(1 -/+ t)) ---
def Ewin(ts, lower=fwd_slip_hi):
    lo = lower*(1+ts); hi = bound*(1-ts); s = (lo+hi)/2
    amin, amax = s/(1+ts), s/(1-ts)
    return dict(t_s=ts, set_lo=lo, set_hi=hi, feasible=bool(lo <= hi), set=s, act_min=amin, act_max=amax,
                margin_slip=amin-lower, headroom=bound-amax, nuis_vs_need=amin-need_m,
                t_resp_ms_150=(bound-amax)/150*1000, t_resp_ms_1500=(bound-amax)/1500*1000)
A["E"] = {f"{ts:.2f}": Ewin(ts) for ts in (0.01, 0.02, 0.03, 0.04, 0.05)}
A["E_ts_max_feasible"] = (bound-fwd_slip_hi)/(bound+fwd_slip_hi)
E2 = A["E"]["0.02"]
A["E_set_5.991_act"] = [5.991/1.02, 5.991/0.98]
# fraction of healthy back-drive slip band above E min trip -> nuisance trips during back-drive slip
A["bd_band_above_E_min_frac"] = (A["prim_bd_slip"][1]-E2["act_min"])/(A["prim_bd_slip"][1]-A["prim_bd_slip"][0])
# relay response time sensitivity: allowed torque rise rate for a given open time (Omron G7SA response 10 ms max, release 20 ms max)
for tr_ms in (1.27, 5, 10, 20):
    A[f"rate_allowed_Nm_s_open_{tr_ms}ms"] = E2["headroom"]/(tr_ms/1000)
# --- item 2: seize test ---
def Iwin(i):
    lo = fwd_slip_hi/(K_f.m*(1-i)); hi = bound/(K_f.m*(1+i)); I = (lo+hi)/2
    return dict(i=i, I_lo=lo, I_hi=hi, I=I, feasible=bool(lo < hi), T_lo=K_f.m*I*(1-i), T_hi=K_f.m*I*(1+i),
                m_slip=K_f.m*I*(1-i)-fwd_slip_hi, m_bound=bound-K_f.m*I*(1+i))
A["seize"] = {f"{i:.3f}": Iwin(i) for i in (0.01, 0.02, 0.03, 0.04, 0.05)}
A["seize_i_max_feasible"] = (bound-fwd_slip_hi)/(bound+fwd_slip_hi)
S2 = A["seize"]["0.020"]
A["seize_at_I2.337"] = [K_f.m*2.337*0.98, K_f.m*2.337*1.02]
k_hi_now = summarize(100.0, L0, hB0, 401, 3601)["k_hi_all"]
A["k_hi"] = k_hi_now
A["seize_arm_side_if_donned_max"] = S2["T_hi"]*k_hi_now
A["seize_overlap_E"] = [max(S2["T_lo"], E2["act_min"]), min(S2["T_hi"], E2["act_max"])]
# detection gap: a drifted primary with forward slip between healthy max and applied torque passes the test
A["undetected_drift_fwd_max"] = S2["T_hi"]; A["undetected_drift_fwd_sure"] = S2["T_lo"]
A["undetected_drift_bd_max"] = bd_of_fwd(S2["T_hi"]); A["undetected_drift_bd_sure"] = bd_of_fwd(S2["T_lo"])
A["undetected_drift_bd_excess_over_bound"] = bd_of_fwd(S2["T_hi"]) - bound
# P6 rise-rate test: drive step to 2.006 A on a locked primary; can it ever reach E min trip?
A["P6_step_torque_max"] = K_f.m*I_B*(1+i_tol); A["P6_reaches_E"] = bool(A["P6_step_torque_max"] >= E2["act_min"])
# --- item 3/4: voltages, break, TVS ---
A["Vblock_req"] = R3["Vbemf_1066_x2s3_plus_bus25.2"]
A["I_break"] = R3["I_bound_fwd"]
for Lm in (0.1, 2.0):
    A[f"E_mJ_{Lm}"] = (0.5*Q(Lm, "mH")*Q(A["I_break"], "A")**2).to("mJ").m; A[f"tau_ms_{Lm}"] = (Q(Lm, "mH")/R_ll).to("ms").m
A["L_max_mH_DC5_7.5ms"] = (Q(7.5, "ms")*R_ll).to("mH").m
A["L_max_mH_DC3_2ms"] = (Q(2, "ms")*R_ll).to("mH").m
A["L_max_mH_DC1_1ms"] = (Q(1, "ms")*R_ll).to("mH").m
# Littelfuse SMBJ90A: VR 90, VBR 100-111, VC 146 @ Ipp 4.1 A (datasheet). Smallest standard standoff >= 89.7 V is 90 V.
A["TVS_SMBJ90A"] = dict(VR=90, VBR_min=100, VBR_max=111, VC=146)
A["TVS_VC_over_Vblock_req"] = 146/A["Vblock_req"]
A["TVS_VC_over_VR_ratio"] = 146/90
A["TVS_VBR_min_margin_over_Vreq_V"] = 100 - A["Vblock_req"]
# --- item 7: stop exposure, author grid 41x721 vs fine grids ---
def stop_stats(nr, nph, stop=141.3):
    ex, ey, sB, d = geo(100.0, L0, hB0, nr, nph)
    fr = float(np.mean((sB < stop) | (sB > hi_mm))); fr_lo = float(np.mean(sB < stop))
    return dict(frac=fr, frac_lo=fr_lo, span=float(np.nanmax(sB)-np.nanmin(sB)))
A["stop_grid"] = {f"{nr}x{nph}": stop_stats(nr, nph) for nr, nph in ((41, 721), (101, 721), (201, 1801), (401, 3601), (801, 7201))}
# area-weighted (uniform over the offset disc) fraction: weight by r
def stop_area(nr, nph, stop=141.3):
    ex, ey, sB, d = geo(100.0, L0, hB0, nr, nph); r = np.sqrt(ex**2+ey**2)
    m = (sB < stop) | (sB > hi_mm); return float(np.sum(r*m)/np.sum(r))
A["stop_frac_area_weighted_801x7201"] = stop_area(801, 7201)
def e_cap(nr, nph, stop=141.3):
    a, b = 1.0, 100.0
    for _ in range(40):
        m = (a+b)/2; g_ = summarize(m, L0, hB0, nr, nph)
        if g_["s_lo"] >= stop and g_["s_hi"] <= hi_mm: a = m
        else: b = m
    return a
A["e_cap_stop"] = {f"{nr}x{nph}": e_cap(nr, nph) for nr, nph in ((41, 721), (101, 721), (401, 3601))}
# analytic e_cap: s_lo(e) = min over disc of ex + sqrt(L^2-(hB-ey)^2); worst at boundary r=e
from scipy.optimize import minimize_scalar, brentq
def slo(e):
    f = lambda ph: e*math.cos(ph) + math.sqrt(L0**2-(hB0-e*math.sin(ph))**2)
    return min(minimize_scalar(f, bounds=(a0, a0+math.pi/2), method="bounded").fun for a0 in np.linspace(0, 2*math.pi, 8, endpoint=False))
def shi(e):
    f = lambda ph: -(e*math.cos(ph) + math.sqrt(L0**2-(hB0-e*math.sin(ph))**2))
    return -min(minimize_scalar(f, bounds=(a0, a0+math.pi/2), method="bounded").fun for a0 in np.linspace(0, 2*math.pi, 8, endpoint=False))
A["e_cap_analytic_lo"] = brentq(lambda e: slo(e)-141.3, 1, 100)
A["e_cap_analytic_hi"] = brentq(lambda e: shi(e)-hi_mm, 1, 100) if shi(100) > hi_mm else None
A["e_cap_analytic"] = min(x for x in (A["e_cap_analytic_lo"], A["e_cap_analytic_hi"]) if x is not None)
# --- T09 (EMG loss, off by 200 ms) per Shield Rev B1 / calc_SN5.py: t_det 50 ms, rate_dn 40, T_resid 0.5 N*m at arm ---
t_det9, rd9, Tres9, tlim9 = 0.050, 40.0, 0.5, 0.200
A["T09"] = []
for k in (A_k_lo := float(np.nanmin(geo(100.0, L0, hB0, 401, 3601)[2]/geo(100.0, L0, hB0, 401, 3601)[3])), 1.0, 1.266, k_hi_now):
    c = min(capB, 10/k); t9 = t_det9 + (c - Tres9/k)/rd9
    T5 = t_det9 + (A["P6_step_torque_max"] - Tres9/k)/rd9 if A["P6_step_torque_max"] < c else t9
    A["T09"].append(dict(k=k, cap=c, t_off_ms=t9*1000, PASS=bool(t9 <= tlim9 + 1e-12), rate_needed=(c-Tres9/k)/(tlim9-t_det9),
                         t_off_if_start_at_drive_max_ms=T5*1000))
A["revB1_check_cap6.319_k1.266_ms"] = (t_det9 + (6.319 - Tres9/1.266)/rd9)*1000
# --- B9 drop: own integrator (RK4 + fine Euler) with the package arm model inputs J, Mr, assist_frac (from calc_SN5) ---
import sys, importlib
sys.path.insert(0, "/tmp/authA2_inputs"); S5 = importlib.import_module("calc_SN5")
J9, Mr9 = S5.arm_model(S5.P, True); af = S5.P0["assist_frac"]; g9 = 9.80665
T0_9 = af*Mr9*g9
A["B9_inputs"] = dict(J=J9, Mr=Mr9, assist_frac=af, T0=T0_9, t_react=0.2, t_sto=0.15, t_emg=0.05, t_comm=3/1000)
def drop(kind, rd, k=1.266, h=1e-5):
    tdet = {"comm": 0.003, "emg": 0.05, "estop": 0.0}[kind]
    Th = Mr9*g9 - T0_9
    def Tdev(t):
        if t < tdet: return T0_9
        T = max(T0_9 - rd*(t-tdet), 0.0)
        if kind == "estop" and t >= 0.15: T = 0.0
        return T
    def f(t, y): return np.array([y[1], (Tdev(t) + Th - Mr9*g9*math.sin(y[0]))/J9])
    y = np.array([math.pi/2, 0.0]); t = 0.0
    while t < 0.2 - 1e-12:
        k1 = f(t, y); k2 = f(t+h/2, y+h/2*k1); k3 = f(t+h/2, y+h/2*k2); k4 = f(t+h, y+h*k3)
        y = y + h/6*(k1+2*k2+2*k3+k4); t += h
    return math.degrees(math.pi/2 - y[0])
A["B9"] = {f"rd{rd}": {kd: drop(kd, rd) for kd in ("comm", "emg", "estop")} for rd in (40.0, 50.03, 50.0)}
# rate_dn window that satisfies e-stop drop <= 10 deg
A["rd_max_estop_10deg"] = brentq(lambda r: drop("estop", r, h=1e-4) - 10.0, 40, 60)
A["rd_min_T09_k1.266"] = [r["rate_needed"] for r in A["T09"] if abs(r["k"]-1.266) < 1e-9][0]
A["rd_min_T09_all_k"] = max(r["rate_needed"] for r in A["T09"])
A["T09_B9_rate_window_exists"] = bool(A["rd_min_T09_all_k"] <= A["rd_max_estop_10deg"])
# --- Rule A (doc says COM 0.43 L_fa) ---
g_ = 9.80665
A["RuleA_COM"] = dict(M_sh=1.5*g_*(0.326+0.43*0.27), M_el=1.5*g_*0.43*0.27)
A["RuleA_mid"] = dict(M_sh=1.5*g_*(0.326+0.5*0.27), M_el=1.5*g_*0.5*0.27)
O["a2r1"] = A
json.dump(O, open("/workspace/fc_check/benchC_rules/fc_out_revU.json", "w"), indent=1, default=lambda o: float(o) if hasattr(o, "__float__") else str(o))
print("A2R1", json.dumps(A, indent=1, default=lambda o: float(o) if hasattr(o, "__float__") else str(o)))

# =====================================================================================
# ATTEMPT 2 ROUND 2 (FC, 2026-11-15): HE Rev E. Independent recompute; author's script diffed afterwards.
# =====================================================================================
B = {}
Tb_ = bound; khi = k_hi_now; klo = A_k_lo
# --- D-1: B9 max rate_dn reconciliation ---
def drop_euler(kind, rd, dt=1e-4, lead=True, float_t=True):
    """Replica of a semi-implicit Euler scheme: T decremented before dynamics each step (lead), t accumulated as float."""
    tdet = {"comm": 0.003, "emg": 0.05, "estop": 0.0}[kind]; Th = Mr9*g9 - T0_9
    th, w, T, t, n = math.pi/2, 0.0, T0_9, 0.0, 0
    nsteps = int(round(0.2/dt))
    while (t < 0.2) if float_t else (n < nsteps):
        tt = t if float_t else n*dt
        if tt >= tdet:
            T = max(T - rd*dt, 0.0) if lead else max(T0_9 - rd*(tt - tdet), 0.0)
            if kind == "estop" and tt >= 0.15: T = 0.0
        a = (T + Th - Mr9*g9*math.sin(th))/J9; w += a*dt; th += w*dt
        n += 1; t = t + dt if float_t else n*dt
    return math.degrees(math.pi/2 - th), n
B["euler_replica_rd40_estop"] = drop_euler("estop", 40.0)[0]
B["euler_replica_steps"] = drop_euler("estop", 40.0)[1]
B["author_fault_rd40_estop"] = S5.fault(dict(S5.P), "estop")["drop"]
def rd_max(fn):
    return brentq(lambda r: fn(r) - 10.0, 40, 60, xtol=1e-6)
B["rdmax_euler_dt1e-4_lead_floatT"] = rd_max(lambda r: drop_euler("estop", r)[0])
B["rdmax_euler_dt1e-4_lead_exactN"] = rd_max(lambda r: drop_euler("estop", r, float_t=False)[0])
B["rdmax_euler_dt1e-4_nolead_exactN"] = rd_max(lambda r: drop_euler("estop", r, lead=False, float_t=False)[0])
B["rdmax_euler_dt1e-5_nolead_exactN"] = rd_max(lambda r: drop_euler("estop", r, dt=1e-5, lead=False, float_t=False)[0])
B["rdmax_rk4_h1e-5"] = rd_max(lambda r: drop("estop", r, h=1e-5))
B["rdmax_rk4_h1e-4"] = rd_max(lambda r: drop("estop", r, h=1e-4))
# scipy reference with tight tolerances and the ramp kink/STO handled as events-free dense max_step
from scipy.integrate import solve_ivp
def drop_ivp(rd):
    Th = Mr9*g9 - T0_9
    def Tdev(t): return 0.0 if t >= 0.15 else max(T0_9 - rd*t, 0.0)
    sol = solve_ivp(lambda t, y: [y[1], (Tdev(t) + Th - Mr9*g9*math.sin(y[0]))/J9], (0, 0.2), [math.pi/2, 0.0],
                    method="DOP853", rtol=1e-12, atol=1e-12, max_step=1e-4)
    return math.degrees(math.pi/2 - sol.y[0, -1])
B["rdmax_dop853"] = rd_max(drop_ivp)
B["drop_dop853_rd40"] = drop_ivp(40.0); B["drop_dop853_rd50.03"] = drop_ivp(50.02632964718272)
# --- D-1 option 1 ---
t_det9, rd9, Tres9, tlim9 = 0.050, 40.0, 0.5, 0.200
Tu = Tres9/khi + rd9*(tlim9 - t_det9)
B["opt1_Tstart_k"] = {f"{k:.4f}": Tres9/k + rd9*(tlim9-t_det9) for k in (klo, 1.0, 1.266, khi)}
B["opt1_uniform"] = Tu
kgrid = np.linspace(klo, khi, 200001)
Tst = np.minimum(Tu, np.minimum(capB, 10/kgrid))
toff = t_det9 + (Tst - Tres9/kgrid)/rd9
B["opt1_uniform_worst_toff_ms"] = float(toff.max()*1000); B["opt1_uniform_worst_k"] = float(kgrid[np.argmax(toff)])
B["opt1_uniform_min_margin_ms"] = float((tlim9 - toff.max())*1000)
B["opt1_uniform_k_limit_if_no_10k_cap"] = Tres9/(Tu - rd9*(tlim9-t_det9))
B["opt1_uniform_minus_bound"] = Tu - Tb_
# same with clamp = bound 6.304
Tst2 = np.minimum(Tb_, np.minimum(capB, 10/kgrid)); toff2 = t_det9 + (Tst2 - Tres9/kgrid)/rd9
B["opt1_clamp_at_bound_worst_toff_ms"] = float(toff2.max()*1000)
# deliverable forward torque now (independent of command cap)
B["deliverable_fwd_max"] = min(K_f.m*I_B*(1+i_tol), fwd_slip_hi)
B["deliverable_fwd_drive"] = [K_f.m*I_B*(1-i_tol), K_f.m*I_B*(1+i_tol)]
# if the Rule-B current sizing I = cap/K_bd were re-applied with cap 6.315
I_re = Tu/K_bd.m
B["opt1_if_I_resized_A"] = I_re
B["opt1_if_I_resized_fwd"] = [K_f.m*I_re*(1-i_tol), K_f.m*I_re, K_f.m*I_re*(1+i_tol)]
B["opt1_if_I_resized_meets_need_nom"] = bool(K_f.m*I_re >= need_m)
B["opt1_if_I_resized_meets_need_lo"] = bool(K_f.m*I_re*(1-i_tol) >= need_m)
# option 2: residual at 200 ms from cap start, k 1.266 (command and arm)
for k in (1.0, 1.266):
    Tc200 = capB - rd9*(tlim9 - t_det9)
    B[f"opt2_residual_at_200ms_k{k}"] = dict(joint=Tc200, arm=Tc200*k)
B["opt2_worst_toff_ms"] = (t_det9 + (capB - Tres9/1.266)/rd9)*1000
# --- P6 ---
B["P6_2Tb"] = 2*Tb_
B["P6_reaction_drive_hold_bd"] = K_bd.m*I_B          # back-drive torque the drive can resist at its current limit (+5 %)
B["P6_source_over_reaction"] = 2*Tb_/(K_bd.m*I_B)
# --- TVS one-way loop onset (both Kt bases) ---
for Vb in (18.0, 21.6, 25.2):
    w_ll = (Vb + 4*0.7)/(0.10*30)                     # rad/s, LL-peak basis
    B[f"uniTVS_onset_degps_{Vb}_LLbasis"] = math.degrees(w_ll)
    B[f"uniTVS_onset_degps_{Vb}_phasebasis"] = math.degrees(w_ll/(2/math.sqrt(3)))
# one-way TVS line-line on motor side: loop through windings at one diode drop
B["uniTVS_LL_motor_side_onset_degps"] = [math.degrees(0.7/(0.10*30)), math.degrees(0.7/(0.10*30)/(2/math.sqrt(3)))]
# --- seize gate ---
def gate(t):
    lo, hi = need_m*(1+t), fwd_slip_hi*(1-t)
    fr = hi/(1+t)
    return dict(t=t, lo=lo, hi=hi, rej_from=fr, rej_frac_band=max(0.0, min(1.0, (fwd_slip_hi-fr)/(fwd_slip_hi-fwd_slip_lo))),
                healthy_lo_ok=bool(fwd_slip_lo*(1-t) >= lo), drift_min_reading=fwd_slip_hi*(1-t),
                drift_caught=bool(fwd_slip_hi*(1-t) >= hi - 1e-12))
B["gate"] = {f"{t:.2f}": gate(t) for t in (0.01, 0.02, 0.03, 0.04, 0.05)}
B["gate_t_lo_end_limit"] = (fwd_slip_lo - need_m)/(fwd_slip_lo + need_m)
B["gate_t_all_rejected"] = (fwd_slip_hi - fwd_slip_lo)/(fwd_slip_hi + fwd_slip_lo)
B["gate_t_exists"] = (fwd_slip_hi - need_m)/(fwd_slip_hi + need_m)
# abort at 2.410 A: actual joint torque with drive torque-per-amp tolerance ±2 % (Rev D B-A9) vs ±5 % (package i_tol)
B["abort_2.410_Tj"] = {f"{tt}": K_f.m*2.4096094742359266*(1+tt) for tt in (0.02, 0.05)}
# --- E chain table ---
B["chain"] = {f"{t}": E2["headroom"]/(t/1000) for t in (1, 2, 5, 10, 20)}
# --- P3 stack ---
B["P3_band"] = {f"{tr}": 0.02 - tr for tr in (0.002, 0.005, 0.01)}
# --- P1 voltage sense: star-point loading with motor-side pull-downs (synthetic R values) ---
P1 = {}
for Rpd in (10e3, 100e3, 1e6):
    for Ilim in (1e-4, 1e-3, 1e-2):
        Rload = Rpd/3                                    # weld on A puts the whole star (0.6 ohm LL) on the excitation: 3 pull-downs in parallel
        V = min(5.0, Ilim*Rload)
        P1[f"Rpd{int(Rpd)}_I{Ilim}"] = dict(V_weld=V, detected=bool(V >= 2.5))
B["P1_weld_reading"] = P1
B["P1_backemf_false_flag_degps"] = [math.degrees(2.5/(0.10*30)), math.degrees(2.5/(0.10*30)/(2/math.sqrt(3)))]
# --- stop numbers ---
B["ecap_exact_stop"] = brentq(lambda e: slo(e) - 141.32914737433347, 1, 100)
O["a2r2"] = B
json.dump(O, open("/workspace/fc_check/benchC_rules/fc_out_revU.json", "w"), indent=1, default=lambda o: float(o) if hasattr(o, "__float__") else str(o))
print("A2R2", json.dumps(B, indent=1, default=lambda o: float(o) if hasattr(o, "__float__") else str(o)))

# =====================================================================================
# ATTEMPT 2 ROUND 3 (FINAL, FC, 2026-11-15): HE Rev F.
# =====================================================================================
C = {}
# --- B9 drops, converged (DOP853) at 40 and 50.03, all three kinds ---
def drop_ivp_kind(kind, rd):
    tdet = {"comm": 0.003, "emg": 0.05, "estop": 0.0}[kind]; Th = Mr9*g9 - T0_9
    def Tdev(t):
        if kind == "estop" and t >= 0.15: return 0.0
        return T0_9 if t < tdet else max(T0_9 - rd*(t - tdet), 0.0)
    sol = solve_ivp(lambda t, y: [y[1], (Tdev(t) + Th - Mr9*g9*math.sin(y[0]))/J9], (0, 0.2), [math.pi/2, 0.0],
                    method="DOP853", rtol=1e-12, atol=1e-12, max_step=1e-4)
    return math.degrees(math.pi/2 - sol.y[0, -1])
C["B9_rd40"] = {kd: drop_ivp_kind(kd, 40.0) for kd in ("comm", "emg", "estop")}
C["B9_rd50.03"] = {kd: drop_ivp_kind(kd, 50.02632964718272) for kd in ("comm", "emg", "estop")}
C["B9_rdmax"] = B["rdmax_dop853"]
# held-load T09 t_off analytic (start = assist share T0_9)
C["T09_heldload_toff_ms"] = {f"{k:.4f}": (0.05 + (T0_9 - 0.5/k)/40)*1000 for k in (klo, 1.0, 1.266, khi)}
# --- Option 1 / 2 ---
C["opt1_I_from_clamp"] = B["opt1_if_I_resized_A"]; C["opt1_fwd"] = B["opt1_if_I_resized_fwd"]
C["opt2_resid"] = B["opt2_residual_at_200ms_k1.266"]
# --- P6 hold reaction: single vs double 5 % ---
C["P6_hold_single_tol"] = K_bd.m*I_B                      # Kt*(1+0.05)*N/eta_bd * I  (package convention: one combined 5 %)
C["P6_hold_double_tol"] = K_bd.m*I_B*(1+i_tol)           # HE Rev F: extra 5 % on current
C["P6_source_HE"] = 1.2*C["P6_hold_double_tol"]; C["P6_source_single"] = 1.2*C["P6_hold_single_tol"]
C["P6_min_to_reach_Emax"] = E2["act_max"]; C["P6_min_to_reach_bound"] = bound
C["RuleB_stall_if_double_tol_arm_k1.266"] = C["P6_hold_double_tol"]*1.266
# --- TVS / P1 onsets ---
C["uniTVS_phase"] = [B[f"uniTVS_onset_degps_{v}_phasebasis"] for v in (18.0, 21.6, 25.2)]
C["uniTVS_ll"] = [B[f"uniTVS_onset_degps_{v}_LLbasis"] for v in (18.0, 21.6, 25.2)]
C["uniTVS_motor_ll"] = B["uniTVS_LL_motor_side_onset_degps"]; C["P1_false_flag"] = B["P1_backemf_false_flag_degps"]
# --- seize gate: criteria ---
sl_, sh_, nd_ = fwd_slip_lo, fwd_slip_hi, need_m
def crit(t):
    lo, hi = nd_*(1+t), sh_*(1-t)
    sure_lo, sure_hi = max(lo/(1-t), sl_), min(hi/(1+t), sh_)        # healthy actuals that pass for every sensor error
    return dict(t=t, interval_nonempty=bool(lo <= hi), drift_caught=bool(sh_*(1-t) >= hi - 1e-12),
                lo_end_safe=bool(sl_*(1-t) >= lo), sure_pass_band=[sure_lo, sure_hi] if sure_lo <= sure_hi else None,
                may_reject_frac=1.0 if sure_lo > sure_hi else 1 - (sure_hi - sure_lo)/(sh_ - sl_),
                high_side_only_frac=max(0.0, min(1.0, (sh_ - hi/(1+t))/(sh_ - sl_))))
C["gate_crit"] = {f"{t:.3f}": crit(t) for t in (0.01, 0.02, 0.03, 0.031, 0.04, 0.0405, 0.045, 0.05, 0.08, 0.0809)}
C["t_interval_nonempty"] = (sh_ - nd_)/(sh_ + nd_)                   # 8.09 %
C["t_lo_end"] = (sl_ - nd_)/(sl_ + nd_)                              # 3.10 %
C["t_high_side_all"] = (sh_ - sl_)/(sh_ + sl_)                       # 5.00 % (high side only)
r_ = math.sqrt(sh_/nd_); C["t_no_sure_pass_any"] = (r_ - 1)/(r_ + 1)  # no actual value passes for every error
C["t_all_healthy_may_reject"] = min(C["t_no_sure_pass_any"], C["t_high_side_all"])
# --- P1: bridge diode at 5 V with bus discharged ---
C["P1_node_clamp_bus0_V"] = 0.7
C["P1_bus_min_for_valid_V"] = 5.0 - 0.7
for Cbus_uF in (100, 470, 1000):
    C[f"P1_t_to_charge_bus_{Cbus_uF}uF_at_0.75mA_s"] = (Cbus_uF*1e-6*4.3)/0.75e-3
C["P3_span"] = E2["set"]
O["a2r3"] = C
json.dump(O, open("/workspace/fc_check/benchC_rules/fc_out_revU.json", "w"), indent=1, default=lambda o: float(o) if hasattr(o, "__float__") else str(o))
print("A2R3", json.dumps(C, indent=1, default=lambda o: float(o) if hasattr(o, "__float__") else str(o)))

# =====================================================================================
# REV G DELTA (FC, 2026-11-15): D-1 decided per doc/Seren: clamp 6.304 N*m, drive limit 2.006 A.
# =====================================================================================
G = {}
clamp = bound
def toff(k, clamp=clamp, tdet=0.050, Tres=0.5, rd=40.0, cap=capB):
    st = min(clamp, cap, 10/k); return (tdet + (st - Tres/k)/rd)*1000
G["T09"] = {f"{k:.4f}": toff(k) for k in (klo, 1.0, 1.266, khi)}
ks = np.linspace(klo, khi, 200001); tt = np.array([toff(k) for k in ks[::100]])
G["T09_worst_ms"] = float(tt.max()); G["T09_worst_k"] = float(ks[::100][np.argmax(tt)])
G["T09_worst_exact_k"] = 10/clamp; G["T09_worst_exact_ms"] = toff(10/clamp)
# k-range extension: worst stays at k = 10/clamp because 10/k governs above it
G["T09_k_ext"] = {f"{k:.3f}": toff(k) for k in (1.5862, 1.60, 1.70, 2.0)}
G["clamp_minus_need"] = clamp - need_m
# sensitivity: ±5 % on each input, and the flip point
base = toff(khi)
sens = {}
for nm, kw, b0 in (("t_det", "tdet", 0.050), ("T_resid", "Tres", 0.5), ("rate_dn", "rd", 40.0), ("clamp", "clamp", clamp)):
    for f in (0.95, 1.05):
        v = toff(10/clamp, **{kw: b0*f}) if nm != "clamp" else max(toff(k, clamp=b0*f) for k in ks[::100])
        sens[f"{nm}x{f}"] = dict(t_off=v, PASS=bool(v <= 200.0 + 1e-9))
G["T09_sens"] = sens
G["flip_t_det_ms"] = 50 + (200 - base)                     # t_det at which it flips
G["flip_T_resid"] = 0.5 - (200 - base)/1000*40*khi          # T_resid below which it flips
G["flip_rate_dn"] = (clamp - 0.5/khi)/0.150
G["flip_rate_dn_pct"] = (G["flip_rate_dn"]/40 - 1)*100
G["flip_T_resid_pct"] = (G["flip_T_resid"]/0.5 - 1)*100
G["flip_t_det_pct"] = (G["flip_t_det_ms"]/50 - 1)*100
G["flip_clamp"] = 0.5/khi + 40*0.150 + 1e-12                # uniform clamp limit (6.315)
G["loop_period_ms"] = 1.0                                   # f_loop 1 kHz (calc_SN5 S7): ramp tick vs margin
G["margin_vs_loop_tick"] = (200 - base)/1.0
# interactions
G["B9_start"] = T0_9; G["B9_unaffected"] = bool(T0_9 <= clamp)
G["deliverable_fwd_max"] = B["deliverable_fwd_max"]; G["clamp_binding_normal_use"] = bool(B["deliverable_fwd_max"] >= clamp)
G["arm_at_clamp_khi"] = clamp*khi
G["seize_abort_Tj_2pct"] = B["abort_2.410_Tj"]["0.02"]
# seize gate both sides
G["gate_t_all"] = C["t_all_healthy_may_reject"]
G["gate_4pct"] = C["gate_crit"]["0.040"]
# P1
G["P1_charge_s"] = {f"{c}": c*1e-6*4.3/0.75e-3 for c in (100, 470, 1000)}
# P6 / stall
G["P6_hold"] = C["P6_hold_single_tol"]; G["P6_src"] = 1.2*C["P6_hold_single_tol"]; G["P6_src_cons"] = C["P6_source_HE"]
tol2 = 1 + i_tol
G["stall_arm"] = {
  "single_tol_k1.266": C["P6_hold_single_tol"]*1.266, "double_tol_k1.266": C["P6_hold_double_tol"]*1.266,
  "single_tol_khi": C["P6_hold_single_tol"]*khi, "double_tol_khi": C["P6_hold_double_tol"]*khi}
# what limits arm torque in each state (joint -> arm at k_hi)
G["arm_healthy_primary_bd_max_khi"] = bound*khi                       # primary slips at <= 6.304 back-driven
G["arm_seized_E_ok_khi"] = E2["act_max"]*khi                          # E trips at <= 6.113
G["arm_fwd_drive_double_tol_khi"] = K_f.m*I_B*(1+i_tol)*tol2*khi       # forward drive with extra 5 % current
G["fwd_drive_double_tol"] = K_f.m*I_B*(1+i_tol)*tol2
G["fwd_double_tol_below_slip"] = bool(G["fwd_drive_double_tol"] <= fwd_slip_hi)
O["revG"] = G
json.dump(O, open("/workspace/fc_check/benchC_rules/fc_out_revU.json", "w"), indent=1, default=lambda o: float(o) if hasattr(o, "__float__") else str(o))
print("REVG", json.dumps(G, indent=1, default=lambda o: float(o) if hasattr(o, "__float__") else str(o)))

# =====================================================================================
# REV I FULL CHECK (FC, 2026-11-15): B9 on one torque basis. T = device joint torque, rate acts on T, arm = k*T.
# FC model written from FC innovator_T09 k-consistent model; device start caps per Rev I definition.
# =====================================================================================
I = {}
T_del = B["deliverable_fwd_max"]                     # 5.403 N*m device (2.006 A, +5 %)
Gm = Mr9*g9; Tas = T0_9                              # arm gravity torque 10.297; arm assist share 5.149
def T0_of(start, k):
    if start == "assist": return min(Tas/k, clamp, capB, 10/k)
    if start == "deliv":  return min(T_del, 10/k)
    if start == "clamp":  return min(clamp, capB, 10/k)
TD = {"comm": 0.003, "emg": 0.050, "estop": 0.0}
def drop_k(kind, rd, k, start="assist", t_end=0.2, tdet=None, sto=None, bh=0.0, prof=None):
    td = TD[kind] if tdet is None else tdet
    if sto is None: sto = 0.15 if kind == "estop" else None
    T0 = T0_of(start, k); Th = Gm - k*T0
    def Tdev(t):
        if sto is not None and t >= sto: return 0.0
        return T0 if t < td else max(T0 - rd*(t - td), 0.0)
    sol = solve_ivp(lambda t, y: [y[1], (k*Tdev(t) + Th - Gm*math.sin(y[0]) - bh*y[1])/J9], (0, t_end), [math.pi/2, 0.0],
                    method="DOP853", rtol=1e-10, atol=1e-12, max_step=1e-4)
    return math.degrees(math.pi/2 - sol.y[0, -1])
def rmax_k(kind, k, start, hi=300.0, **kw):
    f = lambda r: drop_k(kind, r, k, start, **kw) - 10.0
    if f(hi) <= 0: return float("inf")
    if f(1.0) > 0: return 0.0
    return brentq(f, 1.0, hi, xtol=1e-4)
kset = (klo, 1.0, 1.266, khi)
I["k1_estop_assist"] = drop_k("estop", 40, 1.0, "assist")
I["drop40"] = {st: {kd: [drop_k(kd, 40, k, st) for k in kset] for kd in ("estop", "comm", "emg")} for st in ("assist", "clamp", "deliv")}
I["kflip40"] = {st: {kd: brentq(lambda k: drop_k(kd, 40, k, st) - 10, 1.0, khi, xtol=1e-6) for kd in ("estop", "comm")} for st in ("assist", "clamp", "deliv")}
I["rmax_khi"] = {st: {kd: rmax_k(kd, khi, st) for kd in ("estop", "comm", "emg")} for st in ("assist", "deliv", "clamp")}
I["rmax_k1_clamp"] = {kd: rmax_k(kd, 1.0, "clamp", hi=400) for kd in ("estop", "comm", "emg")}
# worst k check: max rate over a k scan (clamp start, e-stop & comm)
I["rmax_kscan_clamp"] = {f"{k:.3f}": {kd: rmax_k(kd, k, "clamp") for kd in ("estop", "comm")} for k in (1.1, 1.3, 1.45, 1.55, khi)}
# T09 (arm residual T*k <= 0.5) at worst k, clamp start
def t09(kind, rd, start="clamp", k=khi, tdet=None, sto=None):
    td = TD[kind] if tdet is None else tdet
    t = td + (T0_of(start, k) - 0.5/k)/rd
    s = 0.15 if kind == "estop" else sto
    return min(t, s) if s is not None else t
I["T09_40_ms"] = {kd: t09(kd, 40)*1e3 for kd in ("estop", "comm", "emg")}
I["T09_40_estop_ramp_only_ms"] = (T0_of("clamp", khi) - 0.5/khi)/40*1e3
def rmin09(kind, start="clamp", k=khi, tdet=None):
    td = TD[kind] if tdet is None else tdet; return (T0_of(start, k) - 0.5/k)/(0.2 - td)
I["T09_rmin"] = {st: {kd: rmin09(kd, st) for kd in ("comm", "emg")} for st in ("clamp", "deliv", "assist")}
# T09 rmin worst over k (clamp): scan
ks_ = np.linspace(klo, khi, 2001)
I["T09_rmin_emg_clamp_worstk"] = max(rmin09("emg", "clamp", k) for k in ks_)
I["T09_rmin_comm_clamp_worstk"] = max(rmin09("comm", "clamp", k) for k in ks_)
I["single_rate_tdet_needed_ms"] = (0.2 - (T0_of("clamp", khi) - 0.5/khi)/I["rmax_khi"]["clamp"]["estop"])*1e3
# windows per basis (T09 min from clamp start = D-1 start for T09 in every case)
W = {}
for st in ("assist", "deliv", "clamp"):
    W[st] = dict(estop=[0, I["rmax_khi"][st]["estop"]],
                 comm=[I["T09_rmin"]["clamp"]["comm"], I["rmax_khi"][st]["comm"]],
                 comm_T09_same_start=[I["T09_rmin"][st]["comm"], I["rmax_khi"][st]["comm"]],
                 emg=[I["T09_rmin"]["clamp"]["emg"], I["rmax_khi"][st]["emg"]],
                 emg_T09_same_start=[I["T09_rmin"][st]["emg"], I["rmax_khi"][st]["emg"]])
I["windows"] = W
# Option A: comm with STO backstop at 150 ms from onset, or 150 ms after detection (153 ms)
I["optA_comm_rmax_sto150"] = rmax_k("comm", khi, "clamp", sto=0.150)
I["optA_comm_rmax_sto153"] = rmax_k("comm", khi, "clamp", sto=0.153)
I["optA_comm_rmax_sto150_kscan"] = {f"{k:.3f}": rmax_k("comm", k, "clamp", sto=0.150) for k in (1.3, 1.45, 1.55, khi)}
I["optA_emg60"] = dict(t_off_ms=t09("emg", 60)*1e3, drop_clamp_khi=drop_k("emg", 60, khi, "clamp"),
                       drop_deliv_khi=drop_k("emg", 60, khi, "deliv"), drop_assist_khi=drop_k("emg", 60, khi, "assist"))
I["optA_emg_lo_hi"] = [I["T09_rmin"]["clamp"]["emg"], I["rmax_khi"]["clamp"]["emg"]]
I["optA_emg_lo_plus_tick"] = rmin09("emg", tdet=0.051)
# Option B: single fault = drive current limit lost -> start can reach the firmware clamp (clamp-start drops at B max rates)
I["optB_singlefault_drops"] = {kd: drop_k(kd, I["rmax_khi"]["deliv"][kd], khi, "clamp") for kd in ("estop", "comm")}
I["optB_singlefault_emg_at_deliv_max"] = drop_k("emg", I["rmax_khi"]["deliv"]["emg"], khi, "clamp")
# Option C: reduce k_hi. k over positions with force point in [141.3, 250] for offset envelope e; e for target k
def kmax_e(e, lo=141.3, hi=250.0):
    ex, ey, sB, d = geo(e, L0, hB0, 201, 1801); k_ = sB/d; m_ = (sB >= lo) & (sB <= hi)
    return float(np.nanmax(np.where(m_, k_, np.nan))), float(np.nanmax(k_))
I["optC_kmax_e100_window"], I["optC_kmax_e100_all"] = kmax_e(100.0)
I["optC_k_e0"] = kmax_e(0.0001)[1]
for tgt in (1.102, 1.152, 1.222, 1.306):
    I[f"optC_e_for_kall_le_{tgt}"] = brentq(lambda e: kmax_e(e)[1] - tgt, 0.01, 100.0, xtol=1e-3)
I["optC_ecap_nostop_141.3"] = 31.9   # FC Rev G e_cap (all s in 141.3-250), reference
I["optC_kmax_at_ecap31.9"] = kmax_e(31.9)[1]
for tgt in (1.102, 1.222):
    s_min = need_m*spread_lim*tgt/70; I[f"optC_RuleB_smin_mm_at_khi_{tgt}"] = [s_min*1e3, s_min/0.95*1e3]
# Missing-option check: assist basis (B9 as defined) per-path windows
I["assist_basis_comm_window"] = W["assist"]["comm"]
I["single_rate_any_basis"] = {st: [I["T09_rmin"]["clamp"]["emg"], min(I["rmax_khi"][st]["estop"], I["rmax_khi"][st]["comm"])] for st in ("assist", "deliv", "clamp")}
# Sensitivity
S = {}
S["emg_tdet+20"] = [rmin09("emg", tdet=0.060), rmax_k("emg", khi, "clamp", tdet=0.060)]
S["emg_tdet+100"] = [rmin09("emg", tdet=0.100), rmax_k("emg", khi, "clamp", tdet=0.100, hi=400)]
S["t_react_flip_ms"] = {}
for nm, kd, r, st, kw in (("estop_25.63_clamp", "estop", 25.63, "clamp", {}), ("comm_26.95_sto_clamp", "comm", 26.95, "clamp", {"sto": 0.15}),
                          ("emg_60_clamp", "emg", 60.0, "clamp", {}), ("estop_40_assist_k1", "estop", 40.0, "assist", {})):
    kk = 1.0 if nm.endswith("k1") else khi
    S["t_react_flip_ms"][nm] = brentq(lambda tr: drop_k(kd, r, kk, st, t_end=tr, **kw) - 10, 0.12, 0.35, xtol=1e-6)*1e3
S["t_react_rmax_estop_clamp"] = {f"{tr}": rmax_k("estop", khi, "clamp", t_end=tr) for tr in (0.18, 0.21, 0.25)}
S["bh_rmax_estop_clamp"] = {f"{bh}": rmax_k("estop", khi, "clamp", bh=bh) for bh in (0.1, 0.3)}
S["rate_EMG60_minus10_T09_ms"] = t09("emg", 54)*1e3
I["sens"] = S
O["revI"] = I
json.dump(O, open("/workspace/fc_check/benchC_rules/fc_out_revU.json", "w"), indent=1, default=lambda o: float(o) if hasattr(o, "__float__") else str(o))
print("REVI", json.dumps(I, indent=1, default=lambda o: float(o) if hasattr(o, "__float__") else str(o)))

# ---- Rev I extras: hybrid start (command ramps from the 6.304 clamp, actual torque limited to 5.403 by the drive) ----
X = {}
def drop_hyb(kind, rd, k, t_end=0.2, sto=None):
    td = TD[kind]; sto = 0.15 if (kind == "estop" and sto is None) else sto
    Tc0 = T0_of("clamp", k); Ta0 = min(Tc0, T_del); Th = Gm - k*Ta0
    def Tact(t):
        if sto is not None and t >= sto: return 0.0
        c = Tc0 if t < td else max(Tc0 - rd*(t - td), 0.0)
        return min(c, T_del)
    sol = solve_ivp(lambda t, y: [y[1], (k*Tact(t) + Th - Gm*math.sin(y[0]))/J9], (0, t_end), [math.pi/2, 0.0],
                    method="DOP853", rtol=1e-10, atol=1e-12, max_step=1e-4)
    return math.degrees(math.pi/2 - sol.y[0, -1])
for kd in ("estop", "comm", "emg"):
    f = lambda r: drop_hyb(kd, r, khi) - 10
    X[f"hyb_rmax_{kd}"] = brentq(f, 1.0, 300.0, xtol=1e-4) if f(300.0) > 0 else float("inf")
X["hyb_T09_rmin_comm"] = I["T09_rmin"]["clamp"]["comm"]; X["hyb_T09_rmin_emg"] = I["T09_rmin"]["clamp"]["emg"]
# B8 'simulated 90 deg hold' t_off on the Rev I basis (device start = assist share/k, capped), rate 40, t_det 50 ms
X["B8_heldload_toff_ms_revI"] = {f"{k:.4f}": (0.05 + (T0_of("assist", k) - 0.5/k)/40)*1e3 for k in kset}
X["B8_heldload_toff_ms_oldbasis"] = {f"{k:.4f}": (0.05 + (min(Tas, capB, 10/k) - 0.5/k)/40)*1e3 for k in kset}
O["revI_x"] = X
json.dump(O, open("/workspace/fc_check/benchC_rules/fc_out_revU.json", "w"), indent=1, default=lambda o: float(o) if hasattr(o, "__float__") else str(o))
print("REVIX", json.dumps(X, indent=1, default=lambda o: float(o) if hasattr(o, "__float__") else str(o)))

# ======== merged from check_revI_extra2.py (same model) ========
E2x = {}
E2x["emg_sto150_rmax_clamp_khi"] = rmax_k("emg", khi, "clamp", sto=0.15)
E2x["single_rate_all_STO150_allow"] = min(I["rmax_khi"]["clamp"]["estop"], rmax_k("comm", khi, "clamp", sto=0.15), E2x["emg_sto150_rmax_clamp_khi"])
E2x["comm_T09_rmin_tdet0"] = (clamp - 0.5/khi)/0.2
O["revI_extra2"] = E2x

# =====================================================================================
# REV J CHECK (FC, 2026-11-15): D-2 framing. Same model; new option numbers, convergence of the catch-time ceilings.
# =====================================================================================
Jx = {}
c0 = T0_of("clamp", khi)
# E: one rate <= 25.63 with STO 150 on all paths
for r in (25.63, I["rmax_khi"]["clamp"]["estop"], 25.6285):
    Jx[f"E_emg_drop_sto150_at_{r:.4f}"] = drop_k("emg", r, khi, "clamp", sto=0.15)
    Jx[f"E_comm_drop_sto150_at_{r:.4f}"] = drop_k("comm", r, khi, "clamp", sto=0.15)
Jx["E_emg_sto_kscan_max_drop_at_25.63"] = max(drop_k("emg", 25.63, k, "clamp", sto=0.15) for k in (1.0, 1.266, 1.45, khi))
Jx["E_comm_sto_kscan_max_drop_at_25.63"] = max(drop_k("comm", 25.63, k, "clamp", sto=0.15) for k in (1.0, 1.266, 1.45, khi))
def step_arm(kind, r, k=khi):
    td = TD[kind]; Tdev = max(c0 - r*(0.15 - td), 0.0); return Tdev, Tdev*k
Jx["steps_at_25.63"] = {kd: step_arm(kd, 25.63) for kd in ("estop", "comm", "emg")}
Jx["stepA_comm_at_26.95"] = step_arm("comm", 26.95); Jx["stepA_comm_at_26.954"] = step_arm("comm", 26.954)
Jx["A_comm_rmax_sto153"] = I["optA_comm_rmax_sto153"]
# drive limit lost (clamp start) drops at each option's max rates
Jx["B_lost"] = {kd: drop_k(kd, I["rmax_khi"]["deliv"][kd], khi, "clamp") for kd in ("estop", "comm", "emg")}
Jx["D_lost"] = {kd: drop_k(kd, I["rmax_khi"]["assist"][kd], khi, "clamp") for kd in ("estop", "comm")}
Jx["D_lost_emg_rate_limit_clamp"] = I["rmax_khi"]["clamp"]["emg"]
Jx["F_lost"] = {"estop": drop_k("estop", X["hyb_rmax_estop"], khi, "clamp"), "comm": drop_k("comm", X["hyb_rmax_comm"], khi, "clamp"),
                "emg": drop_k("emg", X["hyb_rmax_emg"], khi, "clamp")}
# C: T09 at rate 40 with lowered k_hi (clamp 6.304); 10/k; e-cap and k at the cap
for kh in (1.102, 1.222):
    Jx[f"C_T09_ms_khi_{kh}"] = (0.05 + (min(clamp, capB, 10/kh) - 0.5/kh)/40)*1e3
    Jx[f"C_10_over_k_{kh}"] = 10/kh
    ks2 = np.linspace(klo, kh, 4001); Jx[f"C_T09_worst_ms_khi_{kh}"] = max((0.05 + (min(clamp, capB, 10/k) - 0.5/k)/40)*1e3 for k in ks2)
Jx["C_ecap_analytic_141.3"] = brentq(lambda e: slo(e) - 141.3, 1, 100)
Jx["C_ecap_analytic_141.33"] = brentq(lambda e: slo(e) - 141.33, 1, 100)
Jx["C_shi_at_ecap"] = shi(Jx["C_ecap_analytic_141.3"])
for e in (31.8, 31.848, 31.88, 31.9):
    Jx[f"C_khi_at_e_{e}"] = kmax_e(e)[1]
# G: deliverable start = clamp 5.403; T09 min worst over k; clamp-need margin
Jx["G_T09_rmin_emg_worstk"] = max((min(T_del, 10/k) - 0.5/k)/0.15 for k in ks_)
Jx["G_T09_rmin_comm_worstk"] = max((min(T_del, 10/k) - 0.5/k)/0.197 for k in ks_)
Jx["G_clamp_minus_need"] = T_del - need_m
Jx["G_fwd_min_at_2.006A"] = T_del/1.05*0.95
# catch-time convergence: FC DOP853 (rtol, max_step) and HE-style semi-implicit Euler (dt)
def rmax_tr(tr, rtol, mstep):
    def d(r):
        T0 = c0; Th = Gm - khi*T0
        Tf = lambda t: 0.0 if t >= 0.15 else max(T0 - r*t, 0.0)
        s = solve_ivp(lambda t, y: [y[1], (khi*Tf(t) + Th - Gm*math.sin(y[0]))/J9], (0, tr), [math.pi/2, 0.0],
                      method="DOP853", rtol=rtol, atol=rtol*1e-2, max_step=mstep)
        return math.degrees(math.pi/2 - s.y[0, -1]) - 10
    return brentq(d, 0.5, 60, xtol=1e-6)
def rmax_euler(tr, dt):
    def d(r):
        T0 = c0; Th = Gm - khi*T0; th = math.pi/2; w = 0.0
        for i in range(int(round(tr/dt))):
            t = i*dt; T = 0.0 if t >= 0.15 else max(T0 - r*t, 0.0)
            a = (khi*T + Th - Gm*math.sin(th))/J9; w += a*dt; th += w*dt
        return math.degrees(math.pi/2 - th) - 10
    return brentq(d, 0.5, 60, xtol=1e-6)
CV = {}
for tr in (0.18, 0.2, 0.21, 0.25):
    CV[f"{tr}"] = dict(dop_1e8_1e4=rmax_tr(tr, 1e-8, 1e-4), dop_1e10_1e4=rmax_tr(tr, 1e-10, 1e-4), dop_1e12_1e5=rmax_tr(tr, 1e-12, 1e-5),
                       eul_1e4=rmax_euler(tr, 1e-4), eul_5e5=rmax_euler(tr, 5e-5), eul_1e5=rmax_euler(tr, 1e-5), eul_2e6=rmax_euler(tr, 2e-6))
    e1, e2 = CV[f"{tr}"]["eul_1e5"], CV[f"{tr}"]["eul_2e6"]
    CV[f"{tr}"]["eul_richardson"] = e2 + (e2 - e1)/4      # first-order: err ~ dt, dt ratio 5
Jx["catch_convergence"] = CV
O["revJ_fc"] = Jx
json.dump(O, open("/workspace/fc_check/benchC_rules/fc_out_revU.json", "w"), indent=1, default=lambda o: float(o) if hasattr(o, "__float__") else str(o))
print("REVJ", json.dumps(Jx, indent=1, default=lambda o: float(o) if hasattr(o, "__float__") else str(o)))

# =====================================================================================
# REV K CHECK (FC, 2026-11-15, final round): D no-fault exposure, C caveat, combinations, D window, torque-constant tolerance
# =====================================================================================
K = {}
def drop_T0(kind, rd, k, T0, t_end=0.2, rtol=1e-10, mstep=1e-4, sto=None):
    td = TD[kind]; sto = 0.15 if (kind == "estop" and sto is None) else sto; Th = Gm - k*T0
    def Tf(t):
        if sto is not None and t >= sto: return 0.0
        return T0 if t < td else max(T0 - rd*(t - td), 0.0)
    s = solve_ivp(lambda t, y: [y[1], (k*Tf(t) + Th - Gm*math.sin(y[0]))/J9], (0, t_end), [math.pi/2, 0.0],
                  method="DOP853", rtol=rtol, atol=rtol*1e-2, max_step=mstep)
    return math.degrees(math.pi/2 - s.y[0, -1])
def drop_T0_euler(kind, rd, k, T0, dt):
    td = TD[kind]; Th = Gm - k*T0; th = math.pi/2; w = 0.0
    for i in range(int(round(0.2/dt))):
        t = i*dt; T = T0 if t < td else max(T0 - rd*(t - td), 0.0)
        if kind == "estop" and t >= 0.15: T = 0.0
        a = (k*T + Th - Gm*math.sin(th))/J9; w += a*dt; th += w*dt
    return math.degrees(math.pi/2 - th)
Td_hi = min(T_del, 10/khi)
rA_e, rA_c = I["rmax_khi"]["assist"]["estop"], I["rmax_khi"]["assist"]["comm"]
K["D_nofault_deliv"] = {}
for nm, kd, r in (("estop_exact", "estop", rA_e), ("estop_30.83", "estop", 30.83), ("comm_exact", "comm", rA_c), ("comm_32.95", "comm", 32.95)):
    K["D_nofault_deliv"][nm] = dict(rate=r, dop_1e8=drop_T0(kd, r, khi, Td_hi, rtol=1e-8), dop_1e10=drop_T0(kd, r, khi, Td_hi),
                                    dop_1e12_1e5=drop_T0(kd, r, khi, Td_hi, rtol=1e-12, mstep=1e-5),
                                    eul_1e4=drop_T0_euler(kd, r, khi, Td_hi, 1e-4), eul_1e5=drop_T0_euler(kd, r, khi, Td_hi, 1e-5))
K["D_comm_window"] = rA_c - I["T09_rmin"]["clamp"]["comm"]
for kk in (1.222, 1.182, 1.1824419221566396):
    K[f"C_deliv_rd40_k{kk:.4f}"] = {kd: drop_T0(kd, 40.0, kk, min(T_del, 10/kk)) for kd in ("estop", "comm")}
    K[f"C_clamp_rd40_k{kk:.4f}"] = {kd: drop_T0(kd, 40.0, kk, min(clamp, capB, 10/kk)) for kd in ("estop", "comm")}
    K[f"C_assist_rd40_k{kk:.4f}"] = {kd: drop_T0(kd, 40.0, kk, min(Tas/kk, clamp, capB, 10/kk)) for kd in ("estop", "comm", "emg")}
    K[f"C_emg_clamp_rd40_k{kk:.4f}"] = drop_T0("emg", 40.0, kk, min(clamp, capB, 10/kk))
K["deliv_flips_rd40"] = I["kflip40"]["deliv"]
# C at the 2c cap combined with clamp basis (A/E-type rates): ceilings at k 1.1824 (not in doc; informs 'works only with D')
kc_ = 1.1824419221566396
def rmax_T0(kind, k, T0, sto=None):
    f = lambda r: drop_T0(kind, r, k, T0, sto=sto) - 10
    return float("inf") if f(300) <= 0 else brentq(f, 1.0, 300.0, xtol=1e-4)
K["C_cap_clamp_rmax"] = {"estop": rmax_T0("estop", kc_, min(clamp, capB, 10/kc_)), "comm": rmax_T0("comm", kc_, min(clamp, capB, 10/kc_)),
                         "comm_sto": rmax_T0("comm", kc_, min(clamp, capB, 10/kc_), sto=0.15)}
K["C_cap_T09_rmin_emg_clamp"] = (min(clamp, capB, 10/kc_) - 0.5/kc_)/0.15
# torque-constant tolerance on a firmware TORQUE clamp (actual = command x (1 +/- 0.05)) when the drive limit is lost
tolK = 0.05
K["clamp_actual_hi"] = clamp*(1 + tolK); K["clamp_arm_hi_khi"] = clamp*(1 + tolK)*khi
K["clamp_tol_rmax_khi"] = {"estop": rmax_T0("estop", khi, clamp*(1 + tolK)), "comm_sto": rmax_T0("comm", khi, clamp*(1 + tolK), sto=0.15)}
K["AE_lost_tol_drops"] = {"estop_25.63": drop_T0("estop", 25.63, khi, clamp*(1 + tolK)), "comm_sto_26.95": drop_T0("comm", 26.95, khi, clamp*(1 + tolK), sto=0.15),
                          "emg_sto_25.63": drop_T0("emg", 25.63, khi, clamp*(1 + tolK), sto=0.15)}
K["G_lost_tol_drops"] = {kd: drop_T0(kd, I["rmax_khi"]["deliv"][kd], khi, T_del*(1 + tolK)) for kd in ("estop", "comm", "emg")}
O["revK_fc"] = K
json.dump(O, open("/workspace/fc_check/benchC_rules/fc_out_revU.json", "w"), indent=1, default=lambda o: float(o) if hasattr(o, "__float__") else str(o))
print("REVK", json.dumps(K, indent=1, default=lambda o: float(o) if hasattr(o, "__float__") else str(o)))

# =====================================================================================
# REV L DELTA (FC, 2026-11-15): C at the 2c cap with A/E (EMG ceiling, comm T09 min), G arm torque, slip-cap D EMG
# =====================================================================================
L = {}
for kk in (kc_, 1.15, 1.10, 1.0):
    Tc = min(clamp, capB, 10/kk)
    L[f"cap_clamp_k{kk:.4f}"] = dict(emg=rmax_T0("emg", kk, Tc), emg_sto=rmax_T0("emg", kk, Tc, sto=0.15),
                                    estop=rmax_T0("estop", kk, Tc), comm=rmax_T0("comm", kk, Tc), comm_sto=rmax_T0("comm", kk, Tc, sto=0.15))
ksC = np.linspace(klo, kc_, 2001)
L["cap_T09_rmin_comm_worstk"] = max((min(clamp, capB, 10/k) - 0.5/k)/0.197 for k in ksC)
L["cap_T09_rmin_emg_worstk"] = max((min(clamp, capB, 10/k) - 0.5/k)/0.150 for k in ksC)
L["cap_E_single_rate"] = min(L[f"cap_clamp_k{kc_:.4f}"][x] for x in ("estop", "comm_sto", "emg_sto"))
L["G_nomKt_actual"] = T_del*1.05; L["G_nomKt_arm_khi"] = T_del*1.05*khi
L["slip_arm_khi"] = 5.690*khi
L["D_slip_emg_rmax"] = rmax_T0("emg", khi, 5.690)
L["D_slip_emg_rmax_tight"] = brentq(lambda r: drop_T0("emg", r, khi, 5.690, rtol=1e-12, mstep=1e-5) - 10, 60, 90, xtol=1e-6)
L["AE_slip_rmax"] = {"estop": rmax_T0("estop", khi, 5.690), "comm_sto": rmax_T0("comm", khi, 5.690, sto=0.15)}
O["revL_fc"] = L
json.dump(O, open("/workspace/fc_check/benchC_rules/fc_out_revU.json", "w"), indent=1, default=lambda o: float(o) if hasattr(o, "__float__") else str(o))
print("REVL", json.dumps(L, indent=1, default=lambda o: float(o) if hasattr(o, "__float__") else str(o)))

# =====================================================================================
# REV M FULL CHECK (FC, 2026-11-15): D-2 = Option A (per doc/Seren), design rates 20 / 20 / 50 N*m/s
# Model as Rev I-L (FC DOP853): T device torque, ramp on T, arm = k*T, clamp start T0 = min(6.304, 7.899, 10/k)
# =====================================================================================
M = {}
RATES = {"estop": 20.0, "comm": 20.0, "emg": 50.0}
STO = {"estop": 0.15, "comm": 0.15, "emg": None}
def dropM(kind, r, k, T0, t_end=0.2, tdet=None, sto="dflt", bh=0.0, dTh=0.0, rtol=1e-10, mstep=1e-4):
    td = TD[kind] if tdet is None else tdet; s_ = STO[kind] if sto == "dflt" else sto
    Th = (Gm - k*T0) - dTh                         # human hold torque (constant until catch); dTh>0 = weaker hold (N*m arm). At k_hi the human share is only Gm-10 = 0.297
    def Tf(t):
        if s_ is not None and t >= s_: return 0.0
        return T0 if t < td else max(T0 - r*(t - td), 0.0)
    sol = solve_ivp(lambda t, y: [y[1], (k*Tf(t) + Th - Gm*math.sin(y[0]) - bh*y[1])/J9], (0, t_end), [math.pi/2, 0.0],
                    method="DOP853", rtol=rtol, atol=rtol*1e-2, max_step=mstep)
    return math.degrees(math.pi/2 - sol.y[0, -1])
Tcl = lambda k: min(clamp, capB, 10/k); Tasf = lambda k: min(Tas/k, clamp, capB, 10/k)
def rmaxM(kind, k, T0, **kw):
    f = lambda r: dropM(kind, r, k, T0, **kw) - 10
    return float("inf") if f(400) <= 0 else brentq(f, 1.0, 400.0, xtol=1e-5)
def tcatch(kind, r, k, T0, **kw):
    f = lambda t: dropM(kind, r, k, T0, t_end=t, **kw) - 10
    return brentq(f, 0.2, 0.4, xtol=1e-7)
def t09M(kind, r, k, T0, tdet=None, sto="dflt"):
    td = TD[kind] if tdet is None else tdet; s_ = STO[kind] if sto == "dflt" else sto
    t = td + (T0 - 0.5/k)/r
    return min(t, s_) if s_ is not None else t
kscan = np.linspace(klo, khi, 241)
M["table"] = {}
for kd, r in RATES.items():
    row = {}
    row["drop200_clamp_khi"] = dropM(kd, r, khi, Tcl(khi)); row["drop200_assist_khi"] = dropM(kd, r, khi, Tasf(khi))
    row["drop200_clamp_khi_tight"] = dropM(kd, r, khi, Tcl(khi), rtol=1e-12, mstep=1e-5)
    dk = [dropM(kd, r, k, Tcl(k)) for k in kscan]; row["drop200_clamp_worstk"] = max(dk); row["k_worst"] = float(kscan[int(np.argmax(dk))])
    row["drop200_clamp_klo"] = dropM(kd, r, klo, Tcl(klo))
    row["drop210_clamp_khi"] = dropM(kd, r, khi, Tcl(khi), t_end=0.21)
    row["ceil200"] = rmaxM(kd, khi, Tcl(khi)); row["ceil210"] = rmaxM(kd, khi, Tcl(khi), t_end=0.21)
    row["tcatch10_ms"] = tcatch(kd, r, khi, Tcl(khi))*1e3
    row["tcatch10_ms_tight"] = brentq(lambda t: dropM(kd, r, khi, Tcl(khi), t_end=t, rtol=1e-12, mstep=1e-5) - 10, 0.2, 0.4, xtol=1e-8)*1e3
    t9 = [t09M(kd, r, k, Tcl(k)) for k in kscan]; row["T09_ms_worstk"] = max(t9)*1e3; row["T09_k_worst"] = float(kscan[int(np.argmax(t9))])
    row["T09_ms_ramp_only_khi"] = t09M(kd, r, khi, Tcl(khi), sto=None)*1e3
    if STO[kd] is not None:
        row["sto_step_dev"] = max(0.0, Tcl(khi) - r*(STO[kd] - TD[kd])); row["sto_step_arm"] = row["sto_step_dev"]*khi
        rc = row["ceil200"]; row["sto_step_arm_at_ceil"] = max(0.0, Tcl(khi) - rc*(STO[kd] - TD[kd]))*khi
    M["table"][kd] = row
M["emg_T09_floor_worstk"] = max((Tcl(k) - 0.5/k)/(0.2 - TD["emg"]) for k in kscan)
M["emg_T09_klo_ms"] = t09M("emg", 50, klo, Tcl(klo))*1e3
M["comm_drop_sto_from_det"] = dropM("comm", 20, khi, Tcl(khi), sto=0.153)
M["comm_ceil_sto_from_det"] = rmaxM("comm", khi, Tcl(khi), sto=0.153)
# STO timing: drop vs t_STO at rate 20 (earlier STO -> bigger step, bigger drop?) and earliest t_STO keeping drop <= 10
M["sto_time_scan"] = {kd: {f"{ts*1000:.0f}": dropM(kd, 20, khi, Tcl(khi), sto=ts) for ts in (0.0, 0.05, 0.10, 0.12, 0.13, 0.14, 0.145, 0.15, 0.153, 0.16, 0.18, 0.2)} for kd in ("estop", "comm")}
M["sto_earliest_ms"] = {kd: brentq(lambda ts: dropM(kd, 20, khi, Tcl(khi), sto=ts) - 10, 0.0, 0.15, xtol=1e-7)*1e3 for kd in ("estop", "comm")}
M["sto_step_vs_t"] = {kd: {f"{ts*1000:.0f}": max(0.0, Tcl(khi) - 20*(ts - TD[kd]))*khi for ts in (0.05, 0.10, 0.13, 0.15)} for kd in ("estop", "comm")}
# sensitivities at the chosen rates (k_hi, clamp start unless stated)
S = {}
S["tdet"] = {"estop_+10ms": dropM("estop", 20, khi, Tcl(khi), tdet=0.010), "comm_x2(6ms)": dropM("comm", 20, khi, Tcl(khi), tdet=0.006),
             "emg_+20%": dropM("emg", 50, khi, Tcl(khi), tdet=0.060), "emg_+50%": dropM("emg", 50, khi, Tcl(khi), tdet=0.075),
             "emg_T09_ms_+20%": max(t09M("emg", 50, k, Tcl(k), tdet=0.060) for k in kscan)*1e3,
             "emg_T09_ms_+50%": max(t09M("emg", 50, k, Tcl(k), tdet=0.075) for k in kscan)*1e3,
             "emg_tdet_max_T09_ms": (0.2 - max((Tcl(k) - 0.5/k)/50 for k in kscan))*1e3}
S["catch"] = {kd: {f"{tc*1000:.0f}": dropM(kd, r, khi, Tcl(khi), t_end=tc) for tc in (0.18, 0.2, 0.21, 0.22, 0.25)} for kd, r in RATES.items()}
S["bh"] = {kd: {f"{b}": dropM(kd, r, khi, Tcl(khi), bh=b) for b in (0.0, 0.5, 1.0, 2.0)} for kd, r in RATES.items()}
S["hold_human_share_khi"] = Gm - khi*Tcl(khi)
S["hold_deficit"] = {kd: {f"{h}": dropM(kd, r, khi, Tcl(khi), dTh=h) for h in (0.0, 0.1, 0.25, 0.5)} for kd, r in RATES.items()}
S["hold_deficit_at_10deg"] = {kd: brentq(lambda h: dropM(kd, r, khi, Tcl(khi), dTh=h) - 10, 0.0, 5.0, xtol=1e-6) for kd, r in RATES.items()}
S["rate_tol"] = {kd: {f"{f:+.0%}": dropM(kd, r*(1+f), khi, Tcl(khi)) for f in (-0.10, 0.10)} for kd, r in RATES.items()}
S["emg_rate_tol_T09_ms_-10%"] = max(t09M("emg", 45, k, Tcl(k)) for k in kscan)*1e3
# drive limit lost, primary working: start capped at slip max 5.6896 (below clamp at k_hi -> drops lower); Kt +5 % on a torque-command clamp (6.619) as double-fault upper bound
slip = 5.689596
S["slipcap"] = {kd: dropM(kd, r, khi, min(slip, Tcl(khi))) for kd, r in RATES.items()}
S["Kt+5_clamp_6.619"] = {kd: dropM(kd, r, khi, clamp*1.05) for kd, r in RATES.items()}
S["Kt+5_clamp_T09_ms"] = {kd: t09M(kd, r, khi, clamp*1.05)*1e3 for kd, r in RATES.items()}
S["Kt+5_sto_step_arm"] = {kd: max(0.0, clamp*1.05 - 20*(0.15 - TD[kd]))*khi for kd in ("estop", "comm")}
S["deliv_start_5.403"] = {kd: dropM(kd, r, khi, min(T_del, 10/khi)) for kd, r in RATES.items()}
M["sens"] = S
O["revM_fc"] = M
json.dump(O, open("/workspace/fc_check/benchC_rules/fc_out_revU.json", "w"), indent=1, default=lambda o: float(o) if hasattr(o, "__float__") else str(o))
print("REVM", json.dumps(M, indent=1, default=lambda o: float(o) if hasattr(o, "__float__") else str(o)))

# =====================================================================================
# REV N FULL CHECK (FC, 2026-11-16): STO window 148-160 (e-stop) / 142-160 (comm), P10 limits, ramp-lost case, m1-m4
# =====================================================================================
N = {}
def dropE(kind, r, k, T0, dt, t_end=0.2, sto="dflt", dTh=0.0):
    """explicit Euler (HE style: velocity then angle), for convergence comparison"""
    td = TD[kind]; s_ = STO[kind] if sto == "dflt" else sto; Th = Gm - k*T0 - dTh; th = math.pi/2; w = 0.0
    for i in range(int(round(t_end/dt))):
        t = i*dt; T = T0 if t < td else max(T0 - r*(t - td), 0.0)
        if s_ is not None and t >= s_: T = 0.0
        a = (k*T + Th - Gm*math.sin(th))/J9; w += a*dt; th += w*dt
    return math.degrees(math.pi/2 - th)
EDGE = {"estop": (0.148, 0.160), "comm": (0.142, 0.160)}
N["sto_earliest_ms"] = {}
for kd in ("estop", "comm"):
    for tc in (0.2, 0.21):
        N["sto_earliest_ms"][f"{kd}_{int(round(tc*1000))}"] = brentq(lambda ts: dropM(kd, 20, khi, Tcl(khi), sto=ts, t_end=tc) - 10, 0.0, 0.16, xtol=1e-8)*1e3
kscan2 = np.linspace(klo, khi, 121)
N["edges"] = {}
for kd, (lo, hi) in EDGE.items():
    for nm, ts in (("lo", lo), ("nom", 0.150), ("hi", hi)):
        d200 = [dropM(kd, 20, k, Tcl(k), sto=ts) for k in kscan2]
        d210 = [dropM(kd, 20, k, Tcl(k), sto=ts, t_end=0.21) for k in kscan2]
        e = {}
        e["sto_ms"] = ts*1e3
        e["drop200_khi"] = dropM(kd, 20, khi, Tcl(khi), sto=ts)
        e["drop200_worstk"] = max(d200); e["k_worst200"] = float(kscan2[int(np.argmax(d200))])
        e["drop210_khi"] = dropM(kd, 20, khi, Tcl(khi), sto=ts, t_end=0.21); e["drop210_worstk"] = max(d210)
        e["drop200_khi_euler1e4"] = dropE(kd, 20, khi, Tcl(khi), 1e-4, sto=ts)
        e["drop210_khi_euler1e4"] = dropE(kd, 20, khi, Tcl(khi), 1e-4, sto=ts, t_end=0.21)
        e["tcatch10_ms"] = brentq(lambda t: dropM(kd, 20, khi, Tcl(khi), sto=ts, t_end=t) - 10, 0.2, 0.4, xtol=1e-8)*1e3
        e["step_arm_khi"] = max(0.0, Tcl(khi) - 20*(ts - TD[kd]))*khi
        e["step_arm_khi_rate_m10pct"] = max(0.0, Tcl(khi) - 18*(ts - TD[kd]))*khi
        e["step_arm_khi_slipstart"] = max(0.0, min(5.689596, Tcl(khi)) - 20*(ts - TD[kd]))*khi
        e["T09_ms_worstk"] = max(t09M(kd, 20, k, Tcl(k), sto=ts) for k in kscan2)*1e3
        e["T09_ramp_only_ms_worstk"] = max(t09M(kd, 20, k, Tcl(k), sto=None) for k in kscan2)*1e3
        e["T09_ramp_only_ms_klo"] = t09M(kd, 20, klo, Tcl(klo), sto=None)*1e3
        N["edges"][f"{kd}_{nm}"] = e
N["ramp_end_ms"] = {f"{kd}_{nm}": (TD[kd] + T0/20)*1e3 for kd in ("estop", "comm") for nm, T0 in (("6.304", Tcl(khi)), ("5.6896", 5.689596))}
N["noramp"] = {kd: dropM(kd, 0.0, khi, Tcl(khi), sto=0.15) for kd in ("estop", "comm")}
N["noramp_step_arm"] = Tcl(khi)*khi
N["noramp_ratio"] = {"vs_5.336": N["noramp_step_arm"]/5.336486811468708, "vs_P10_comm_5.590": N["noramp_step_arm"]/(max(0.0, Tcl(khi) - 20*(0.142 - 0.003))*khi),
                     "vs_P10_estop_5.305": N["noramp_step_arm"]/(max(0.0, Tcl(khi) - 20*0.148)*khi)}
# m1 / m4: integrator convergence at k_hi, STO 150 (e-stop, comm), 200 / 220 ms catch
N["conv"] = {}
for kd, r in RATES.items():
    c = {}
    for tc in (0.2, 0.21, 0.22):
        c[f"{int(round(tc*1000))}"] = {"dop_1e10": dropM(kd, r, khi, Tcl(khi), t_end=tc), "dop_1e12": dropM(kd, r, khi, Tcl(khi), t_end=tc, rtol=1e-12, mstep=1e-5),
                                        "eul_1e4": dropE(kd, r, khi, Tcl(khi), 1e-4, t_end=tc), "eul_1e5": dropE(kd, r, khi, Tcl(khi), 1e-5, t_end=tc),
                                        "eul_1e6": dropE(kd, r, khi, Tcl(khi), 1e-6, t_end=tc)}
    c["hold_deficit_10deg_dop"] = brentq(lambda h: dropM(kd, r, khi, Tcl(khi), dTh=h) - 10, 0.0, 5.0, xtol=1e-7)
    c["hold_deficit_10deg_eul1e4"] = brentq(lambda h: dropE(kd, r, khi, Tcl(khi), 1e-4, dTh=h) - 10, 0.0, 5.0, xtol=1e-7)
    N["conv"][kd] = c
O["revN_fc"] = N
json.dump(O, open("/workspace/fc_check/benchC_rules/fc_out_revU.json", "w"), indent=1, default=lambda o: float(o) if hasattr(o, "__float__") else str(o))
print("REVN", json.dumps(N, indent=1, default=lambda o: float(o) if hasattr(o, "__float__") else str(o)))

# =====================================================================================
# REV O DELTA CHECK (FC, 2026-11-16): ramp tolerance +-5 % x STO band, P10 widening, STO-fail residual, m5/m8/m9
# =====================================================================================
Q = {}
SB = {"estop": (0.148, 0.150, 0.160), "comm": (0.142, 0.150, 0.160)}
stepf = lambda kd, r, s, T0=None: max(0.0, (Tcl(khi) if T0 is None else T0) - r*(s - TD[kd]))*khi
Q["box"] = {}
for kd, ss in SB.items():
    for r in (19.0, 20.0, 21.0):
        for s in ss:
            Q["box"][f"{kd}_r{r:.0f}_s{s*1000:.0f}"] = dict(step=stepf(kd, r, s), drop200=dropM(kd, r, khi, Tcl(khi), sto=s),
                                                          drop210=dropM(kd, r, khi, Tcl(khi), sto=s, t_end=0.21),
                                                          drop200_worstk=max(dropM(kd, r, k, Tcl(k), sto=s) for k in np.linspace(klo, khi, 41)),
                                                          T09_ms_worstk=max(t09M(kd, r, k, Tcl(k), sto=s) for k in np.linspace(klo, khi, 241))*1e3)
Q["step_max_corner"] = {kd: max((v["step"], key) for key, v in Q["box"].items() if key.startswith(kd)) for kd in SB}
Q["drop200_max_corner"] = {kd: max((v["drop200"], key) for key, v in Q["box"].items() if key.startswith(kd)) for kd in SB}
Q["P10_O"] = {kd: stepf(kd, 19.0, SB[kd][0]) for kd in SB}
Q["P10_pct_vs_N"] = {kd: (Q["P10_O"][kd]/stepf(kd, 20.0, SB[kd][0]) - 1)*100 for kd in SB}
Q["P10_pct_vs_M"] = {kd: (Q["P10_O"][kd]/stepf(kd, 20.0, 0.150) - 1)*100 for kd in SB}
def fast_tol(kd, s, tc):
    return brentq(lambda f: dropM(kd, 20*(1+f), khi, Tcl(khi), sto=s, t_end=tc) - 10, -0.5, 1.5, xtol=1e-7)*100
Q["fast_tol_pct"] = {f"{kd}_{nm}_{int(tc*1000)}": fast_tol(kd, s, tc) for kd in SB for nm, s in (("early", SB[kd][0]), ("nom", 0.150)) for tc in (0.2, 0.21)}
Q["ceil_tol_pct"] = {kd: (rmaxM(kd, khi, Tcl(khi)) / 20 - 1)*100 for kd in SB}
# STO fails: ramp only (no STO)
Q["sto_fail"] = {}
for kd in SB:
    Q["sto_fail"][kd] = dict(drop200_khi=dropM(kd, 20, khi, Tcl(khi), sto=None), drop200_klo=dropM(kd, 20, klo, Tcl(klo), sto=None),
                             drop200_worstk=max(dropM(kd, 20, k, Tcl(k), sto=None) for k in np.linspace(klo, khi, 41)),
                             T09_khi_ms=t09M(kd, 20, khi, Tcl(khi), sto=None)*1e3, T09_klo_ms=t09M(kd, 20, klo, Tcl(klo), sto=None)*1e3,
                             T09_worstk_ms=max(t09M(kd, 20, k, Tcl(k), sto=None) for k in np.linspace(klo, khi, 241))*1e3,
                             T09_r19_worstk_ms=max(t09M(kd, 19, k, Tcl(k), sto=None) for k in np.linspace(klo, khi, 241))*1e3)
Q["noramp_ratio_vs_P10_O"] = {kd: Tcl(khi)*khi/Q["P10_O"][kd] for kd in SB}
Q["m8_eul1e5_220"] = {kd: dropE(kd, r, khi, Tcl(khi), 1e-5, t_end=0.22) for kd, r in RATES.items()}
Q["m8_hold_eul1e5"] = {kd: brentq(lambda h: dropE(kd, r, khi, Tcl(khi), 1e-5, dTh=h) - 10, 0.0, 5.0, xtol=1e-6) for kd, r in RATES.items()}
Q["m9_comm_early_210"] = {"dop": dropM("comm", 20, khi, Tcl(khi), sto=0.142, t_end=0.21), "eul1e5": dropE("comm", 20, khi, Tcl(khi), 1e-5, sto=0.142, t_end=0.21)}
O["revO_fc"] = Q
json.dump(O, open("/workspace/fc_check/benchC_rules/fc_out_revU.json", "w"), indent=1, default=lambda o: float(o) if hasattr(o, "__float__") else str(o))
print("REVO", json.dumps(Q, indent=1, default=lambda o: float(o) if hasattr(o, "__float__") else str(o)))

# =====================================================================================
# REV P DELTA CHECK (FC, 2026-11-16): H1 rate limits for the 210 ms catch, open choice (a) e-stop +2 %, k_lo residual
# =====================================================================================
P = {}
def rmax210(kd, s, eul=None):
    if eul is None: f = lambda r: dropM(kd, r, khi, Tcl(khi), sto=s, t_end=0.21) - 10
    else: f = lambda r: dropE(kd, r, khi, Tcl(khi), eul, sto=s, t_end=0.21) - 10
    return brentq(f, 15.0, 30.0, xtol=1e-7)
P["rmax210"] = {}
for kd, ss in (("estop", (0.150, 0.148)), ("comm", (0.150, 0.142))):
    for s in ss:
        r = rmax210(kd, s); re5 = rmax210(kd, s, eul=1e-5); re4 = rmax210(kd, s, eul=1e-4)
        P["rmax210"][f"{kd}_{s*1000:.0f}"] = dict(dop=r, dop_pct=(r/20-1)*100, eul1e5=re5, eul1e5_pct=(re5/20-1)*100, eul1e4=re4, eul1e4_pct=(re4/20-1)*100)
P["r21_210"] = {f"{kd}_{s*1000:.0f}": dropM(kd, 21.0, khi, Tcl(khi), sto=s, t_end=0.21) for kd, ss in (("estop", (0.150, 0.148)), ("comm", (0.150, 0.142))) for s in ss}
rA = 20.4
P["choiceA"] = dict(drop210_150=dropM("estop", rA, khi, Tcl(khi), sto=0.150, t_end=0.21), drop210_160=dropM("estop", rA, khi, Tcl(khi), sto=0.160, t_end=0.21),
                    drop210_148=dropM("estop", rA, khi, Tcl(khi), sto=0.148, t_end=0.21), drop200_148=dropM("estop", rA, khi, Tcl(khi), sto=0.148),
                    drop200_148_worstk=max(dropM("estop", rA, k, Tcl(k), sto=0.148) for k in np.linspace(klo, khi, 41)),
                    drop210_150_eul1e4=dropE("estop", rA, khi, Tcl(khi), 1e-4, sto=0.150, t_end=0.21), drop210_148_eul1e4=dropE("estop", rA, khi, Tcl(khi), 1e-4, sto=0.148, t_end=0.21),
                    step_148=stepf("estop", rA, 0.148), step_150=stepf("estop", rA, 0.150), step_160=stepf("estop", rA, 0.160),
                    P10_slow_edge_unchanged=stepf("estop", 19.0, 0.148), T09_worstk_ms=max(t09M("estop", rA, k, Tcl(k), sto=0.160) for k in np.linspace(klo, khi, 241))*1e3)
# comm under (a) unchanged: still +-5 % -> 21 at 142 ms
P["comm_under_a_21_142_210"] = dropM("comm", 21.0, khi, Tcl(khi), sto=0.142, t_end=0.21)
# alternatives (information only): e-stop lower STO edge needed to keep 210 ms at 20.4 / 21
P["estop_sto_lo_needed_210_ms"] = {f"r{r}": brentq(lambda s: dropM("estop", r, khi, Tcl(khi), sto=s, t_end=0.21) - 10, 0.13, 0.17, xtol=1e-8)*1e3 for r in (20.4, 21.0)}
P["comm_sto_lo_needed_210_ms"] = {f"r{r}": brentq(lambda s: dropM("comm", r, khi, Tcl(khi), sto=s, t_end=0.21) - 10, 0.13, 0.17, xtol=1e-8)*1e3 for r in (20.4, 21.0)}
P["klo_sto_fail"] = dict(T09_estop_ms=t09M("estop", 20, klo, Tcl(klo), sto=None)*1e3, T09_comm_ms=t09M("comm", 20, klo, Tcl(klo), sto=None)*1e3,
                         drop_estop=dropM("estop", 20, klo, Tcl(klo), sto=None), drop_comm=dropM("comm", 20, klo, Tcl(klo), sto=None))
P["P10_growth_pct"] = {"estop": (stepf("estop", 19.0, 0.148)/stepf("estop", 20.0, 0.150) - 1)*100, "comm": (stepf("comm", 19.0, 0.142)/stepf("comm", 20.0, 0.150) - 1)*100}
O["revP_fc"] = P
json.dump(O, open("/workspace/fc_check/benchC_rules/fc_out_revU.json", "w"), indent=1, default=lambda o: float(o) if hasattr(o, "__float__") else str(o))
print("REVP", json.dumps(P, indent=1, default=lambda o: float(o) if hasattr(o, "__float__") else str(o)))

# =====================================================================================
# REV Q DELTA CHECK (FC, 2026-11-16): open-choice table (a), (b), (i)-(iv) with equal fields; comm under (a); m4b
# Computed from the doc's option definitions (fast/slow rates, early STO edges), DOP853 converged + 0.1 ms Euler
# =====================================================================================
R = {}
def opt_row(fast, slow, edge):
    o = {}
    for kd in ("estop", "comm"):
        s = edge[kd]; rf = fast[kd]; rs = slow[kd]
        o[kd] = dict(fast=rf, slow=rs, edge_ms=s*1e3,
                     drop200_fast_edge=dropM(kd, rf, khi, Tcl(khi), sto=s), drop200_fast_edge_eul=dropE(kd, rf, khi, Tcl(khi), 1e-4, sto=s),
                     drop200_worstk=max(dropM(kd, rf, k, Tcl(k), sto=s) for k in np.linspace(klo, khi, 41)),
                     drop210_fast_150=dropM(kd, rf, khi, Tcl(khi), sto=0.150, t_end=0.21), drop210_fast_150_eul=dropE(kd, rf, khi, Tcl(khi), 1e-4, sto=0.150, t_end=0.21),
                     drop210_fast_edge=dropM(kd, rf, khi, Tcl(khi), sto=s, t_end=0.21), drop210_fast_edge_eul=dropE(kd, rf, khi, Tcl(khi), 1e-4, sto=s, t_end=0.21),
                     P10=stepf(kd, rs, s), step_fast_edge=stepf(kd, rf, s),
                     T09_ms_worstk=max(t09M(kd, rs, k, Tcl(k), sto=0.160) for k in np.linspace(klo, khi, 241))*1e3)
        o[kd]["steps_inside_P10"] = bool(o[kd]["step_fast_edge"] <= o[kd]["P10"] + 1e-9)
    return o
E5 = {"estop": 0.148, "comm": 0.142}
R["opts"] = {
  "a":   opt_row({"estop": 20.4, "comm": 21.0}, {"estop": 19.0, "comm": 19.0}, E5),
  "b":   opt_row({"estop": 21.0, "comm": 21.0}, {"estop": 19.0, "comm": 19.0}, E5),
  "i":   opt_row({"estop": 20.16, "comm": 21.0}, {"estop": 19.0, "comm": 19.0}, E5),
  "ii":  opt_row({"estop": 20.4, "comm": 21.0}, {"estop": 19.0, "comm": 19.0}, {"estop": 0.150, "comm": 0.142}),
  "iii": opt_row({"estop": 20.4, "comm": 20.4}, {"estop": 19.6, "comm": 19.6}, E5),
  "iv":  opt_row({"estop": 19.95, "comm": 19.95}, {"estop": 18.05, "comm": 18.05}, E5)}
# definitions behind (i), (ii), (iv)
R["i_estop_limit_pct_dop"] = P["rmax210"]["estop_148"]["dop_pct"]; R["i_estop_limit_pct_eul1e4"] = P["rmax210"]["estop_148"]["eul1e4_pct"]
R["ii_sto_lo_needed_ms"] = P["estop_sto_lo_needed_210_ms"]
R["iv_max_nominal"] = {"dop": min(P["rmax210"]["estop_148"]["dop"], P["rmax210"]["comm_142"]["dop"])/1.05,
                       "eul1e4": min(P["rmax210"]["estop_148"]["eul1e4"], P["rmax210"]["comm_142"]["eul1e4"])/1.05}
R["iv_nominal_step_150"] = {kd: stepf(kd, 19.0, 0.150) for kd in ("estop", "comm")}
R["iv_drop200_nominal_150"] = {kd: dropM(kd, 19.0, khi, Tcl(khi), sto=0.150) for kd in ("estop", "comm")}
R["iv_drop200_nominal_150_eul"] = {kd: dropE(kd, 19.0, khi, Tcl(khi), 1e-4, sto=0.150) for kd in ("estop", "comm")}
P10O = {"estop": stepf("estop", 19.0, 0.148), "comm": stepf("comm", 19.0, 0.142)}
R["P10_vs_O_pct"] = {o: {kd: (R["opts"][o][kd]["P10"]/P10O[kd] - 1)*100 for kd in ("estop", "comm")} for o in R["opts"]}
# N2: comm keep-210 at 142 ms
R["comm_keep210_142"] = {"tol_pct_dop": P["rmax210"]["comm_142"]["dop_pct"], "tol_pct_eul1e4": P["rmax210"]["comm_142"]["eul1e4_pct"],
                         "tol_pct_eul1e5": P["rmax210"]["comm_142"]["eul1e5_pct"], "sto_lo_ms_at21": P["comm_sto_lo_needed_210_ms"]["r21.0"]}
# m4b: (a) e-stop at 0.01 ms Euler
R["a_estop_eul1e5"] = {"210_150": dropE("estop", 20.4, khi, Tcl(khi), 1e-5, sto=0.150, t_end=0.21), "210_160": dropE("estop", 20.4, khi, Tcl(khi), 1e-5, sto=0.160, t_end=0.21),
                       "210_148": dropE("estop", 20.4, khi, Tcl(khi), 1e-5, sto=0.148, t_end=0.21), "200_148": dropE("estop", 20.4, khi, Tcl(khi), 1e-5, sto=0.148)}
O["revQ_fc"] = R
json.dump(O, open("/workspace/fc_check/benchC_rules/fc_out_revU.json", "w"), indent=1, default=lambda o: float(o) if hasattr(o, "__float__") else str(o))
print("REVQ", json.dumps(R, indent=1, default=lambda o: float(o) if hasattr(o, "__float__") else str(o)))

# =====================================================================================
# REV R DELTA CHECK (FC, 2026-11-17 KST): Q1-Q5 text fixes + D-3=(b)/D-4=Idea 1 restated numbers
# Independent recomputation of every number Rev R adds or restates. pint + scipy, no hand math.
# Q4 margins on three bases: 0.1 ms Euler, 0.01 ms Euler, DOP853 converged.
# =====================================================================================
RR = {}
def margin_triple(kd, r, s):
    e4 = dropE(kd, r, khi, Tcl(khi), 1e-4, sto=s, t_end=0.21)
    e5 = dropE(kd, r, khi, Tcl(khi), 1e-5, sto=s, t_end=0.21)
    dop = dropM(kd, r, khi, Tcl(khi), sto=s, t_end=0.21)
    return dict(drop_eul1e4=e4, margin_eul1e4=10-e4, drop_eul1e5=e5, margin_eul1e5=10-e5,
                drop_dop=dop, margin_dop=10-dop)
# Q4: (i) e-stop at 148 ms (fast 20.16), (iv) comm at 142 ms (fast 19.95)
RR["q4_i_estop_148"] = margin_triple("estop", 20.16, 0.148)
RR["q4_iv_comm_142"] = margin_triple("comm", 19.95, 0.142)
# All §5c "holds" margins at 0.1 ms Euler (to check "all other holds >= 0.032")
RR["all_holds_margin_eul1e4"] = {}
hold_specs = {
    "a_estop_150": ("estop", 20.4, 0.150), "a_comm_150": ("comm", 21.0, 0.150),
    "b_comm_150": ("comm", 21.0, 0.150),
    "i_estop_150": ("estop", 20.16, 0.150), "i_estop_early": ("estop", 20.16, 0.148), "i_comm_150": ("comm", 21.0, 0.150),
    "ii_estop_150": ("estop", 20.4, 0.150), "ii_estop_early": ("estop", 20.4, 0.150), "ii_comm_150": ("comm", 21.0, 0.150),
    "iii_estop_150": ("estop", 20.4, 0.150), "iii_comm_150": ("comm", 20.4, 0.150),
    "iv_estop_150": ("estop", 19.95, 0.150), "iv_estop_early": ("estop", 19.95, 0.148),
    "iv_comm_150": ("comm", 19.95, 0.150), "iv_comm_early": ("comm", 19.95, 0.142),
}
for name, (kd, r, s) in hold_specs.items():
    d = dropE(kd, r, khi, Tcl(khi), 1e-4, sto=s, t_end=0.21)
    RR["all_holds_margin_eul1e4"][name] = dict(drop=d, margin=10-d, holds=bool(d<=10))
# option (b) restated in §4, risk #12, checklist / table
rb = 21.0
RR["b"] = dict(
    estop_210_150_eul=dropE("estop", rb, khi, Tcl(khi), 1e-4, sto=0.150, t_end=0.21),
    estop_210_150_eul1e5=dropE("estop", rb, khi, Tcl(khi), 1e-5, sto=0.150, t_end=0.21),
    estop_210_150_dop=dropM("estop", rb, khi, Tcl(khi), sto=0.150, t_end=0.21),
    estop_210_148_eul=dropE("estop", rb, khi, Tcl(khi), 1e-4, sto=0.148, t_end=0.21),
    estop_210_148_eul1e5=dropE("estop", rb, khi, Tcl(khi), 1e-5, sto=0.148, t_end=0.21),
    estop_210_148_dop=dropM("estop", rb, khi, Tcl(khi), sto=0.148, t_end=0.21),
    comm_210_150_eul=dropE("comm", rb, khi, Tcl(khi), 1e-4, sto=0.150, t_end=0.21),
    comm_210_150_dop=dropM("comm", rb, khi, Tcl(khi), sto=0.150, t_end=0.21),
    comm_210_142_eul=dropE("comm", rb, khi, Tcl(khi), 1e-4, sto=0.142, t_end=0.21),
    comm_210_142_eul1e5=dropE("comm", rb, khi, Tcl(khi), 1e-5, sto=0.142, t_end=0.21),
    comm_210_142_dop=dropM("comm", rb, khi, Tcl(khi), sto=0.142, t_end=0.21),
    estop_200_148_eul=dropE("estop", rb, khi, Tcl(khi), 1e-4, sto=0.148),
    estop_200_148_dop=dropM("estop", rb, khi, Tcl(khi), sto=0.148),
    comm_200_142_eul=dropE("comm", rb, khi, Tcl(khi), 1e-4, sto=0.142),
    comm_200_142_dop=dropM("comm", rb, khi, Tcl(khi), sto=0.142),
    estop_200_148_worstk=max(dropM("estop", rb, k, Tcl(k), sto=0.148) for k in np.linspace(klo, khi, 41)),
    comm_200_142_worstk=max(dropM("comm", rb, k, Tcl(k), sto=0.142) for k in np.linspace(klo, khi, 41)),
)
# Q5: (ii) P10 at slow rate, e-stop early edge 150 ms vs (a)/(b) 148 ms (Rev O limit)
p10_ii_e = stepf("estop", 19.0, 0.150); p10_ab_e = stepf("estop", 19.0, 0.148)
RR["ii_P10"] = dict(estop=p10_ii_e, comm=stepf("comm", 19.0, 0.142), ab_estop=p10_ab_e,
                    vs_ab_pct_estop=(p10_ii_e/p10_ab_e - 1)*100)
# comm-keep conditions at 142 ms (Q1 / risk #12)
RR["comm_keep210_142"] = {
    "tol_pct_dop": (rmax210("comm", 0.142)/20 - 1)*100,
    "tol_pct_eul1e4": (rmax210("comm", 0.142, eul=1e-4)/20 - 1)*100,
    "tol_pct_eul1e5": (rmax210("comm", 0.142, eul=1e-5)/20 - 1)*100,
    "sto_lo_ms_at21": brentq(lambda s: dropM("comm", 21.0, khi, Tcl(khi), sto=s, t_end=0.21) - 10, 0.13, 0.17, xtol=1e-8)*1e3,
}
# Q1: which options keep the 210 ms comm margin at 142 ms
RR["comm_142_210"] = {}
for on, rf in (("a", 21.0), ("b", 21.0), ("i", 21.0), ("ii", 21.0), ("iii", 20.4), ("iv", 19.95)):
    d_eul = dropE("comm", rf, khi, Tcl(khi), 1e-4, sto=0.142, t_end=0.21)
    d_dop = dropM("comm", rf, khi, Tcl(khi), sto=0.142, t_end=0.21)
    RR["comm_142_210"][on] = dict(fast=rf, drop_eul1e4=d_eul, drop_dop=d_dop,
                                  keeps_eul=bool(d_eul <= 10), keeps_dop=bool(d_dop <= 10))
# T09 at late edge 160 ms (Q3): max over k, slow rate of each option, sto=0.160
RR["T09_ms_late160"] = {}
slow = {"a": {"estop": 19.0, "comm": 19.0}, "b": {"estop": 19.0, "comm": 19.0},
        "i": {"estop": 19.0, "comm": 19.0}, "ii": {"estop": 19.0, "comm": 19.0},
        "iii": {"estop": 19.6, "comm": 19.6}, "iv": {"estop": 18.05, "comm": 18.05}}
for on, rs in slow.items():
    RR["T09_ms_late160"][on] = {kd: max(t09M(kd, rs[kd], k, Tcl(k), sto=0.160) for k in np.linspace(klo, khi, 241))*1e3 for kd in ("estop", "comm")}
O["revR_fc"] = RR
json.dump(O, open("/workspace/fc_check/benchC_rules/fc_out_revU.json", "w"), indent=1, default=lambda o: float(o) if hasattr(o, "__float__") else str(o))
print("REVR", json.dumps(RR, indent=1, default=lambda o: float(o) if hasattr(o, "__float__") else str(o)))
