"""Bench Rev C rule check (Seren 2026-11-15): Rule A shoulder-load budget, Rule B 70 N x cuff distance torque cap.
All numbers here come from this script. Imports calc_revC (geometry, mass items) and calc_SN5 (torque chain)."""
import copy, json, math
import pint
import calc_revC as C, calc_SN5 as S
u = C.u; Q = C.Q; g = C.g
CP = C.P
# ---------------- PARAMETER BLOCK ----------------
m_ref = Q(1.5, "kg")                    # Rule A reference mass
com_frac = 0.43                         # Rule A: forearm COM at 0.43 L from elbow
L_fa = CP["L_fa"]                       # package forearm length (A3) 0.27 m
L_ua = Q(0.326, "m")                    # NEW B-A1 assumption: upper-arm length, Researchy reference (not in package before)
L_ua_sweep = [Q(0.30, "m"), Q(0.326, "m"), Q(0.344, "m")]   # 0.344 = 0.326 scaled by package/ref forearm 0.27/0.256
x_act = Q(0.10, "m")                    # NEW B-A2: actuator (motor+gearbox) CG, proximal of elbow on upper-arm frame (assumed)
x_act_sweep = [Q(0.0, "m"), Q(0.05, "m"), Q(0.10, "m"), Q(0.15, "m"), Q(0.20, "m")]
F_pinch = Q(70, "N")                    # Rule B: Behrens 2022 proposed humerus blunt-pinch limit
T_hard = CP["T_cap"]                    # existing 10 N*m hard limit (upper bound)
r_cuff = CP["r_cuff"]; rail_lo = CP["rail_lo"]; rail_hi = CP["rail_hi"]
act_cases = {"RevC alloc 0.27 kg": Q(0.27, "kg"), "ref actuator 0.485 kg": Q(0.485, "kg"), "ref actuator 0.621 kg": Q(0.621, "kg")}
lim_cases = {  # name: (mass lo, mass hi, position) ; position: 'act' = with actuator upstream, 'joint' = at elbow axis
    "magnet upstream": (Q(0.32, "kg"), Q(0.48, "kg"), "act"),
    "magnet at joint": (Q(1.0, "kg"), Q(2.5, "kg"), "joint"),
    "spring-wrap pair at joint": (Q(2.136, "kg"), Q(2.136, "kg"), "joint"),
}
# ---------------- Rule A ----------------
def budget(Lua, cf=None):
    cf = com_frac if cf is None else cf
    M_sh = (m_ref*g*(Lua + cf*L_fa)).to("N*m"); M_el = (m_ref*g*cf*L_fa).to("N*m")
    return M_sh, M_el
mb = dict(C.R["mass_items"])
A_fc = CP["cuff_w"]*CP["cuff_l"]; A_uc = CP["uc_w"]*CP["uc_l"]
f_fc = (A_fc/(A_fc+A_uc)).to("").m
uc_ctr = CP["uc_dist"] + CP["uc_l"]/2
Ll = C.R["L_link"]
def base_items(xact):
    """(name, kg, side, distance from elbow). side 'ua' = proximal along upper arm, 'fa' = distal along forearm. Excludes actuator and limiter (old clutch dropped)."""
    return [("capstan_joint", mb["capstan_joint"], "ua", Q(0, "m")),
            ("encoder_ft", mb["encoder_ft"], "ua", Q(0, "m")),
            ("link_upper", mb["link_upper"], "ua", Ll/2),
            ("upper cuff", mb["cuffs"]*(1-f_fc), "ua", uc_ctr),
            ("drive_emg_amp", mb["drive_emg_amp"], "ua", uc_ctr),
            ("cabling", mb["cabling"], "ua", xact),
            ("link_fore", mb["link_fore"], "fa", Ll/2),
            ("forearm cuff", mb["cuffs"]*f_fc, "fa", r_cuff),
            ("rail_carriage_pivot", mb["rail_carriage_pivot"], "fa", r_cuff)]
def moments(items, Lua):
    Msh = Q(0, "N*m"); Mel = Q(0, "N*m"); m = Q(0, "kg")
    for n, kg, side, d in items:
        kg = Q(kg, "kg") if not hasattr(kg, "units") else kg
        lever = (Lua - d) if side == "ua" else (Lua + d)
        Msh += (kg*g*lever).to("N*m"); m += kg
        if side == "fa": Mel += (kg*g*d).to("N*m")
    return m.to("kg"), Msh, Mel
def case(act_m, lim_m, lim_pos, xact, Lua):
    it = base_items(xact) + [("actuator", act_m, "ua", xact),
                             ("limiter", lim_m, "ua", xact if lim_pos == "act" else Q(0, "m"))]
    return moments(it, Lua)
O = {}
M_sh_lim, M_el_lim = budget(L_ua)
O["M_sh_lim"] = M_sh_lim.m; O["M_el_lim"] = M_el_lim.m
O["M_sh_lim_ref_check"] = (m_ref*g*(Q(0.326, "m") + com_frac*Q(0.256, "m"))).to("N*m").m   # Researchy 6.41
O["M_el_lim_ref_check"] = (m_ref*g*com_frac*Q(0.256, "m")).to("N*m").m                    # Researchy 1.62
m0, Msh0, Mel0 = moments(base_items(x_act), L_ua)
O["base_mass"] = m0.m; O["base_Msh"] = Msh0.m; O["base_Mel"] = Mel0.m
O["base_items"] = [(n, round(Q(k,'kg').m if not hasattr(k,'units') else k.m, 4), s, round(d.m_as('mm'), 1)) for n, k, s, d in base_items(x_act)]
rows = []
for an, am in act_cases.items():
    for ln, (lo, hi, pos) in lim_cases.items():
        for lm in sorted({lo.m, hi.m}):
            m, Msh, Mel = case(am, Q(lm, "kg"), pos, x_act, L_ua)
            rows.append(dict(act=an, lim=ln, lim_kg=lm, pos=pos, mass=round(m.m, 3), Msh=round(Msh.m, 3), Mel=round(Mel.m, 3),
                             sh_pass=bool(Msh <= M_sh_lim), sh_margin=round((M_sh_lim - Msh).m, 3)))
# Rev C alloc with old clutch (0.06 kg at actuator) for reference
m, Msh, Mel = case(Q(0.27, "kg"), Q(0.06, "kg"), "act", x_act, L_ua)
rows.append(dict(act="RevC alloc 0.27 kg", lim="RevC clutch 0.06 kg (old)", lim_kg=0.06, pos="act", mass=round(m.m, 3), Msh=round(Msh.m, 3), Mel=round(Mel.m, 3), sh_pass=bool(Msh <= M_sh_lim), sh_margin=round((M_sh_lim - Msh).m, 3)))
O["rows"] = rows
# max limiter mass allowed per position and actuator
def max_lim(act_m, pos, xact, Lua, cf=None):
    Mlim, _ = budget(Lua, cf); _, Msh_nolim, _ = case(act_m, Q(0, "kg"), pos, xact, Lua)
    lever = (Lua - xact) if pos == "act" else Lua
    return ((Mlim - Msh_nolim)/(g*lever)).to("kg").m
O["max_lim"] = {an: {"upstream": round(max_lim(am, "act", x_act, L_ua), 3), "joint": round(max_lim(am, "joint", x_act, L_ua), 3)} for an, am in act_cases.items()}
# sensitivity: L_ua and x_act on pass/fail count
sens = []
for Lua in L_ua_sweep:
    for xa in x_act_sweep:
        Ml, _ = budget(Lua); res = {}
        for an, am in act_cases.items():
            for ln, (lo, hi, pos) in lim_cases.items():
                _, Msh_lo, _ = case(am, lo, pos, xa, Lua)
                res[f"{an}|{ln}"] = bool(Msh_lo <= Ml)
        sens.append(dict(L_ua=Lua.m, x_act=xa.m, M_sh_lim=round(Ml.m, 3), passes=[k for k, v in res.items() if v]))
O["sens"] = sens
# ---------------- Rule B ----------------
T_B_nom = (F_pinch*r_cuff).to("N*m"); T_B_lo = (F_pinch*rail_lo).to("N*m"); T_B_hi = (F_pinch*rail_hi).to("N*m")
O.update(T_B_nom=T_B_nom.m, T_B_rail_lo=T_B_lo.m, T_B_rail_hi=T_B_hi.m,
         T_arm_cap_nom=min(T_B_nom, T_hard).m, T_arm_cap_worst=min(T_B_lo, T_hard).m)
def chain(T_arm):
    P2 = dict(S.P); P2["T_arm_op"] = Q(T_arm, "N*m"); P2["T_arm_hard"] = Q(T_arm, "N*m")
    R2 = S.compute(P2)
    keys = ["cap", "T_cl_lim", "T_arm_cap", "Ts_max", "Ts_min", "need"]
    out = {k: (R2[k].m if hasattr(R2.get(k), "m") else R2.get(k)) for k in keys if k in R2}
    return out, R2
R0 = S.compute(S.P)
O["k_ratio"] = S.P["k_ratio"] if not hasattr(S.P["k_ratio"], "m") else S.P["k_ratio"].m
for nm in ("nom", "worst"):
    T = O[f"T_arm_cap_{nm}"]; out, R2 = chain(T)
    O[f"chain_{nm}"] = out
    k100 = (R2["cl_bd_max_arm100"]/R2["cl_bd_max_j"]) if R2.get("cl_bd_max_j") else None
    O[f"k100"] = float(k100.m if hasattr(k100, "m") else k100) if k100 is not None else None
# seized limiter: drive alone (no slip) joint ceiling, converted to arm torque at k_ratio and at k100
def fl(x): return float(x.m if hasattr(x, "m") else x)
for k in ("Tj_bd_max", "T_drive_only", "cap_drive"):
    if k in R0: O["R0_" + k] = fl(R0[k])
O["T_cap_m"] = S.P["T_cap_m"].m_as("N*m")
json.dump(O, open("benchC_rules_out.json", "w"), indent=1, default=str)
print(json.dumps({k: v for k, v in O.items() if k not in ("rows", "sens", "base_items")}, indent=1, default=str))
for r in rows: print(r)
for s in sens: print(s)
print(O["base_items"])
# ---------------- seized-limiter check ----------------
k100 = O["k100"]; I_lim = fl(R0["I_lim"]); Tbd = fl(R0["Tj_bd_max"]); Tfwd = fl(R0["Tj_fwd_min"]); need = fl(R0["As_need"]) if "As_need" in R0 else None
SZ = dict(I_lim=I_lim, Tj_bd_max=Tbd, Tj_fwd_min=Tfwd, need=need,
          Tarm_bd_k100=Tbd*k100, Tarm_bd_knom=Tbd*O["k_ratio"])
for nm in ("nom", "worst"):
    Tj_bound = O[f"chain_{nm}"]["T_cl_lim"]
    I_need = I_lim*Tj_bound/Tbd                      # drive-only current limit so back-driven joint <= bound (Tj_bd scales with I)
    SZ[f"{nm}_Tj_bound"] = Tj_bound
    SZ[f"{nm}_drive_exceeds"] = bool(Tbd > Tj_bound)
    SZ[f"{nm}_I_max"] = I_need
    SZ[f"{nm}_Tfwd_at_Imax"] = Tfwd*I_need/I_lim      # forward min torque scales with I
    SZ[f"{nm}_fwd_meets_need"] = bool(Tfwd*I_need/I_lim >= need) if need else None
O["seize"] = SZ
json.dump(O, open("benchC_rules_out.json", "w"), indent=1, default=str)
print("SEIZE", json.dumps(SZ, indent=1))
# ---------------- separate forward drive limit for a seized limiter (drive pushes arm) ----------------
tl = S.P["i_tol"]; KNe = fl(R0["cap"])/fl(R0["I_lim_fwd"])      # Kt*N*eta, N*m/A
need = fl(R0["As_need"]); FW = dict(KNe=KNe, i_tol=tl, need=need, tol_ratio=(1+tl)/(1-tl))
for nm in ("nom", "worst"):
    B = O[f"chain_{nm}"]["T_cl_lim"]
    FW[f"{nm}_If_max"] = B/(KNe*(1+tl)); FW[f"{nm}_If_min_need"] = need/(KNe*(1-tl))
    FW[f"{nm}_ratio"] = B/need; FW[f"{nm}_feasible"] = bool(FW[f"{nm}_If_min_need"] <= FW[f"{nm}_If_max"])
    FW[f"{nm}_limiter_bound_ge_need"] = bool(B >= need)
FW["s_min_for_need_k100"] = need*k100/70.0      # m: shortest force-point distance at which 70 N still covers need (k at 100 mm used)
FW["s_min_for_need_tol"] = need*FW["tol_ratio"]*k100/70.0
O["fwd"] = FW
json.dump(O, open("benchC_rules_out.json", "w"), indent=1, default=str)
print("FWD", json.dumps(FW, indent=1))
# =====================================================================================================
# REV B additions (FC round 1, 2026-11-15). Parameter block for Rev B:
import numpy as np
cf_cases = {"COM 0.43 L_fa": 0.43, "midpoint 0.5 L_fa": 0.5}      # FC #2 / Seren item 4: compute both, Charlie picks
L_ua_sweepB = [0.283, 0.30, 0.326, 0.344]                          # 0.283 = ANSUR II female P5 (FC report)
x_act_sweepB = [0.0, 0.05, 0.10, 0.15, 0.20]
tc = S.P["cl_tol"]; brk = S.P["cl_brk"]; Ncap = C.P["N_cap"]; ec = C.P["eta_cap"]; ecb = S.P["eta_cap_bd"]
eta = fl(C.R["eta"]); ebd = S.P["eta_bd"]
sens_tol = 0.05                                                    # backup torque-monitor sensor tolerance (assumed B-A5)
RB = {}
capB = O["chain_nom"]["cap"]                                     # Rule B op cap at the joint (10 N*m / k_ratio, T_cap_m) = 7.899
# ---- Rule A both readings, all mass ends, item positions ----
RB["items_mm"] = O["base_items"] + [("actuator", "0.27/0.485/0.621", "ua", x_act.m_as("mm")),
                                    ("limiter upstream (planetary output)", "per case", "ua", x_act.m_as("mm")),
                                    ("limiter at joint", "per case", "ua", 0.0)]
for cn, cf in cf_cases.items():
    Ml, Mel_l = budget(L_ua, cf); rws = []
    for an, am in act_cases.items():
        for ln, (lo, hi, pos) in lim_cases.items():
            for lm in sorted({lo.m, hi.m}):
                m, Msh, Mel = case(am, Q(lm, "kg"), pos, x_act, L_ua)
                rws.append(dict(act=an, lim=ln, kg=lm, mass=round(m.m, 3), Msh=round(Msh.m, 3), margin=round((Ml-Msh).m, 3),
                                PASS=bool(Msh <= Ml), Mel=round(Mel.m, 3), el_PASS=bool(Mel <= Mel_l)))
    RB[cn] = dict(M_sh_lim=Ml.m, M_el_lim=Mel_l.m, rows=rws,
                  max_lim={an: {"upstream": round(max_lim(am, "act", x_act, L_ua, cf), 3), "joint": round(max_lim(am, "joint", x_act, L_ua, cf), 3)} for an, am in act_cases.items()})
    # sweep over L_ua, x_act, both mass ends; list every case whose verdict differs from base (L_ua 0.326, x_act 0.10)
    base = {(r["act"], r["lim"], r["kg"]): r["PASS"] for r in rws}; flips = []
    for Lua in L_ua_sweepB:
        for xa in x_act_sweepB:
            Mlx, _ = budget(Q(Lua, "m"), cf)
            for an, am in act_cases.items():
                for ln, (lo, hi, pos) in lim_cases.items():
                    for lm in sorted({lo.m, hi.m}):
                        _, Msh, _ = case(am, Q(lm, "kg"), pos, Q(xa, "m"), Q(Lua, "m"))
                        p = bool(Msh <= Mlx)
                        if p != base[(an, ln, lm)]: flips.append(dict(L_ua=Lua, x_act=xa, act=an, lim=ln, kg=lm, PASS=p, margin=round((Mlx-Msh).m, 3)))
    RB[cn]["flips"] = flips
    # x_act at which each base case flips (moment is linear in x_act), at L_ua 0.326
    thr = {}
    for an, am in act_cases.items():
        for ln, (lo, hi, pos) in lim_cases.items():
            for lm in sorted({lo.m, hi.m}):
                M0 = case(am, Q(lm, "kg"), pos, Q(0, "m"), L_ua)[1].m; M1 = case(am, Q(lm, "kg"), pos, Q(0.1, "m"), L_ua)[1].m
                sl = (M1-M0)/0.1; thr[f"{an}|{ln}|{lm}"] = round((Ml.m-M0)/sl, 4) if sl != 0 else None
    RB[cn]["x_act_flip_m"] = thr      # case PASSes for x_act >= this (moment falls as x_act rises)
# ---- Rule B with k(s) from the interface geometry (calc_revC.iface grid), clipped to rail window ----
e_src = C.P["e_src"].m_as("mm"); Lmm = C.R["L_link"].m_as("mm"); hBmm = C.R["hB"].m_as("mm")
def grid(e_mm, L_mm, hB_mm):
    r = np.linspace(0, e_mm, 41)[:, None]; ph = np.linspace(0, 2*np.pi, 721)[None, :]
    ex, ey = r*np.cos(ph), r*np.sin(ph); d = np.sqrt(L_mm**2 - (hB_mm-ey)**2); sB = ex + d
    return sB.ravel(), d.ravel()
sB, dd = grid(e_src, Lmm, hBmm); kk = sB/dd
reach = (sB >= rail_lo.m_as("mm")) & (sB <= rail_hi.m_as("mm"))
assert np.isclose(kk.max(), k100), "grid must reproduce calc_revC k_hi"
RB["k_hi"] = float(kk.max()); RB["k_hi_sB_mm"] = float(sB[np.argmax(kk)]); RB["k_hi_d_mm"] = float(dd[np.argmax(kk)])
RB["k_hi_reach"] = float(kk[reach].max()); RB["d_min_reach_mm"] = float(dd[reach].min())
ks = []
for s0 in [100, 110, 120, 134.3, 150, 175, 200, 225, 250]:
    m_ = reach & (np.abs(sB - s0) <= 2.5)
    if m_.any(): ks.append(dict(s_mm=s0, k_max=round(float(kk[m_].max()), 4), d_min_mm=round(float(dd[m_].min()), 2),
                                Tj_bound_RuleB=round(70*float(dd[m_].min())/1000, 4)))
RB["k_of_s"] = ks
# Identity: pinch force at force point F = T_arm/s = T_j*k/s = T_j/d -> Rule B joint bound = 70 N * d
T_cl = O["chain_nom"]["T_cl_lim"]                                   # 6.304 = 10 N*m / k_hi (hard limit governs)
RB["Tj_RuleB_bound"] = 70*RB["d_min_reach_mm"]/1000
RB["T_cl_lim"] = T_cl; RB["T_cl_basis"] = "min(cap 7.899, 10 N*m / k_hi, 70 N * d_min)"
RB["T_cl_lim_k"] = min(capB, 10/k100, RB["Tj_RuleB_bound"])
RB["F_pinch_max_N"] = RB["T_cl_lim_k"]/(RB["d_min_reach_mm"]/1000)
fs = []                                                              # geometry sensitivity of F_pinch_max (+-5 % L_link, hB; e_src 50..100)
for fL in (0.95, 1.0, 1.05):
    for fh in (0.95, 1.0, 1.05):
        sb_, d_ = grid(e_src, Lmm*fL, hBmm*fh); rc = (sb_ >= rail_lo.m_as("mm")) & (sb_ <= rail_hi.m_as("mm"))
        kh = float((sb_/d_).max()); Tc = min(capB, 10/kh, 70*float(d_[rc].min())/1000)
        fs.append(dict(fL=fL, fh=fh, k_hi=round(kh, 4), d_min_mm=round(float(d_[rc].min()), 2), T_cl=round(Tc, 4), fwd_min=round(Tc*ec*ecb*(1-tc)/((1+tc)*brk), 4), fwd_PASS=bool(Tc*ec*ecb*(1-tc)/((1+tc)*brk) >= need), F_max=round(Tc/(float(d_[rc].min())/1000), 2)))
RB["geom_sens"] = fs; RB["capB"] = capB
# conservative model (FC): k_hi applied at every force point s, arm cap = 70*s
def lim_fwd_planet(Tcl): return Tcl*ec*ecb*(1-tc)/((1+tc)*brk)
spread_pl = (1+tc)*brk/((1-tc)*ec*ecb)
RB["cons_s_min_mm"] = need*spread_pl*k100/70*1000
RB["cons_s_min_postol_mm"] = RB["cons_s_min_mm"]/0.95
RB["cons_s100_fwd_min"] = lim_fwd_planet(min(capB, 7.0/k100)); RB["cons_s100_pct"] = (RB["cons_s100_fwd_min"]/need-1)*100
RB["cons_s122_fwd_min"] = lim_fwd_planet(min(capB, 70*0.122/k100))
# ---- limiter placement: torque window at T_cl_lim ----
PL = {}
PL["motor shaft (before planetary)"] = dict(fwd_min=T_cl*eta*ebd*(1-tc)/((1+tc)*brk), T_cl_needed=need*(1+tc)*brk/((1-tc)*eta*ebd))
PL["planetary output (before capstan), at actuator x_act"] = dict(fwd_min=lim_fwd_planet(T_cl), T_cl_needed=need*spread_pl)
PL["elbow joint (after capstan)"] = dict(fwd_min=T_cl*(1-tc)/((1+tc)*brk), T_cl_needed=need*(1+tc)*brk/(1-tc))
for k_, v in PL.items(): v["torque_PASS"] = bool(v["fwd_min"] >= need); v["T_cl_needed_le_bound"] = bool(v["T_cl_needed"] <= 10/k100)
RB["placement"] = PL
# ---- current limit resized to the Rule B cap; split-limit stall ----
Kt = C.P["Kt"].m_as("N*m/A"); N = C.R["N"]; il = S.P["i_tol"]
K_bd = Kt*(1+il)*N/ebd; K_f = Kt*N*eta
RB["K_bd"] = K_bd; RB["K_f"] = K_f; RB["L_link_mm"] = Lmm; RB["revA_s100_pct"] = (O["chain_worst"]["T_cl_lim"]/need-1)*100
RB["fwd_margin_pct"] = (lim_fwd_planet(T_cl)/need-1)*100
RB["I_lim_ruleB"] = capB/K_bd; RB["Tj_bd_ruleB"] = K_bd*RB["I_lim_ruleB"]
RB["split_If_hi"] = T_cl/(K_f*(1+il)); RB["split_stall_j"] = K_bd*RB["split_If_hi"]
RB["split_stall_arm_kratio"] = RB["split_stall_j"]*O["k_ratio"]; RB["split_stall_arm_khi"] = RB["split_stall_j"]*k100
# ---- seized-limiter backup required spec ----
BK = dict(Tj_max=T_cl, Tarm_max=10.0, F_max=70.0, hold_min=need)
BK["mech_Ts_window"] = (O["chain_nom"]["Ts_min"], O["chain_nom"]["Ts_max"])
BK["mon_trip_lo"] = need/(1-sens_tol); BK["mon_trip_hi"] = T_cl/(1+sens_tol); BK["mon_window_ok"] = bool(BK["mon_trip_lo"] <= BK["mon_trip_hi"])
for cn, cf in cf_cases.items():
    BK[f"mass_left_{cn}"] = {an: {f"primary {p}": round(RB[cn]["max_lim"][an]["upstream"] - p, 3) for p in (0.32, 0.48)} for an in act_cases}
RB["backup"] = BK
O["revB"] = RB
json.dump(O, open("benchC_rules_out.json", "w"), indent=1, default=str)
print("REVB", json.dumps({k: v for k, v in RB.items() if k not in ("items_mm",)}, indent=1, default=str))
# =====================================================================================================
# REV C additions (FC round 2, 2026-11-15). Parameter block:
rates = [150.0, 1500.0]                       # N*m/s joint torque-rise rates: SYNTHETIC (FC r2), real rate unknown, must be measured
w_bd = [700.0, C.P.get("w_bd_max", Q(1066, "deg/s")).m_as("deg/s") if hasattr(C.P.get("w_bd_max", None), "m") else 1066.0]
eta_cap_bd_low = 0.90                         # FC r2 sensitivity for option M
RC = {}
Tb = T_cl                                     # 6.304 bound (10 N*m / k_hi, unclipped k_hi, see note)
# --- Option E trip window, sensor gain error: reading = actual*(1 +- t) -> actual trip = set/(1 -+ t) ---
RC["E_set_lo"] = need*(1+sens_tol)            # set >= this: at reading low (actual*(1+t)... ) never trips below need
RC["E_set_hi"] = Tb*(1-sens_tol)              # set <= this: actual trip = set/(1-t) <= bound
RC["E_set_mid"] = (RC["E_set_lo"]+RC["E_set_hi"])/2
RC["E_trip_actual_max_mid"] = RC["E_set_mid"]/(1-sens_tol); RC["E_trip_actual_min_mid"] = RC["E_set_mid"]/(1+sens_tol)
RC["E_headroom_mid"] = Tb - RC["E_trip_actual_max_mid"]
RC["E_headroom_top"] = Tb - RC["E_set_hi"]/(1-sens_tol)
for r in rates: RC[f"E_t_resp_ms_mid_{int(r)}"] = RC["E_headroom_mid"]/r*1000; RC[f"E_t_resp_ms_top_{int(r)}"] = RC["E_headroom_top"]/r*1000
# --- Option E disconnect: open motor phases outside the drive. With phases open, phase current i = 0, so T_em = Kt*N*i/eta_bd = 0 ---
Ke = Kt                                        # V*s/rad == N*m/A (SI)
for w in w_bd:
    RC[f"V_bemf_{int(w)}"] = Ke*N*math.radians(w)  # line voltage the open switch must block (motor-side back-EMF at joint speed w)
RC["I_at_bound_bd"] = Tb*ebd/(Kt*N)            # phase current when back-driven joint torque = bound (switch must break this, plus rise during t_resp)
RC["I_at_bound_fwd"] = Tb/(Kt*N*eta)          # phase current when driving joint torque = bound
RC["T_em_after_open"] = Kt*N*0.0/ebd
RC["T_drag_req_arm"] = S.P["T_resid"].m_as("N*m")   # open-phase drag must be <= Rev C transparency target (must verify)
# --- Option M: series slip element back-drive max at eta_cap_bd 0.90 ---
RC["M_bd_max_090"] = O["chain_nom"]["Ts_max"]*Ncap/eta_cap_bd_low; RC["M_bd_090_FAIL"] = bool(RC["M_bd_max_090"] > Tb)
# --- Rule B governing spec (Seren assumption): conservative model ---
RC["s_gov_nom_mm"] = RB["cons_s_min_mm"]; RC["s_gov_postol_mm"] = RB["cons_s_min_postol_mm"]
RC["k_hi_unclipped"] = RB["k_hi"]; RC["k_hi_clipped"] = RB["k_hi_reach"]
RC["Tcl_clipped"] = min(capB, 10/RB["k_hi_reach"]); RC["Tcl_delta"] = RC["Tcl_clipped"] - Tb
# --- minor: L_ua 0.344 flip for 0.621 act + 0.48 upstream; exact L_link min (k(s) model, e 100, hB nominal) ---
M0 = case(act_cases["ref actuator 0.621 kg"], Q(0.48, "kg"), "act", Q(0, "m"), Q(0.344, "m"))[1].m
M1 = case(act_cases["ref actuator 0.621 kg"], Q(0.48, "kg"), "act", Q(0.1, "m"), Q(0.344, "m"))[1].m
RC["xflip_Lua0344_0621_048"] = (budget(Q(0.344, "m"))[0].m - M0)/((M1-M0)/0.1)
def fwd_at(fL):
    sb_, d_ = grid(e_src, Lmm*fL, hBmm); rc = (sb_ >= rail_lo.m_as("mm")) & (sb_ <= rail_hi.m_as("mm"))
    return lim_fwd_planet(min(capB, 10/float((sb_/d_).max()), 70*float(d_[rc].min())/1000)) - need
lo, hi = 0.90, 1.0
for _ in range(40):
    mid = (lo+hi)/2
    if fwd_at(mid) >= 0: hi = mid
    else: lo = mid
RC["L_link_min_mm"] = hi*Lmm
O["revC"] = RC
json.dump(O, open("benchC_rules_out.json", "w"), indent=1, default=str)
print("REVC", json.dumps(RC, indent=1, default=str))
RC["E_headroom_mid_nominal_reading"] = Tb - RC["E_set_mid"]
for r in rates: RC[f"E_t_resp_ms_mid_nomread_{int(r)}"] = RC["E_headroom_mid_nominal_reading"]/r*1000
O["revC"] = RC
json.dump(O, open("benchC_rules_out.json", "w"), indent=1, default=str)
print("REVC2", {k: RC[k] for k in RC if "nomread" in k or k.endswith("nominal_reading")})
RC["spread_planet"] = spread_pl; RC["s_gov_nom_m"] = RC["s_gov_nom_mm"]/1000; RC["s_gov_postol_m"] = RC["s_gov_postol_mm"]/1000
O["revC"] = RC
json.dump(O, open("benchC_rules_out.json", "w"), indent=1, default=str)
print("REVC3", RC["spread_planet"], RC["s_gov_nom_m"], RC["s_gov_postol_m"])
# =====================================================================================================
# REV D additions (FC round 3, 2026-11-15). Parameter block (all Rev D inputs here):
import itertools
RD = {}
t_s_req = 0.02                                 # E torque-sensor gain tolerance REQUIRED in Rev D (was assumed 0.05 in Rev C)
t_s_sweep = [0.01, 0.02, 0.03, 0.04, 0.05]
L_sweep_mH = [0.1, 0.5, 1.0, 2.0]              # line-line inductance range to cover (datasheet value not known)
R_ll = C.P["R_ll"].m_as("ohm")                 # 0.6 ohm line-line
V_bus_list = [18.0, 21.6, C.R["V_max"].m_as("V") if hasattr(C.R["V_max"], "m") else float(C.R["V_max"])]
V_bus_max = max(V_bus_list)
w_max = 1066.0                                 # deg/s, max back-drive joint speed (w_bd_max)
DC_cat_ms = {"DC-1": 1.0, "DC-3": 2.0, "DC-5": 7.5}   # L/R limits as cited by FC (IEC 60947-4-1, ABB catalogue) - must verify
Ts_max = O["chain_nom"]["Ts_max"]; Ts_min = O["chain_nom"]["Ts_min"]
Tb = T_cl
RD["t_s_req"] = t_s_req
# ---- item 2+5: primary slip band (driving, at joint), seize test current, E set point ----
RD["prim_fwd_slip_lo"] = Ts_min*Ncap*ec        # 5.148
RD["prim_fwd_slip_hi"] = Ts_max*Ncap*ec        # 5.690
RD["I_test_min"] = RD["prim_fwd_slip_hi"]/(K_f*(1-il))            # always slips a healthy primary
RD["I_test"] = RD["I_test_min"]                                    # test set point
RD["seize_fwd_lo"] = K_f*RD["I_test"]*(1-il); RD["seize_fwd_hi"] = K_f*RD["I_test"]*(1+il)   # joint torque if primary seized
RD["seize_hi_le_bound"] = bool(RD["seize_fwd_hi"] <= Tb); RD["seize_hi_margin"] = Tb - RD["seize_fwd_hi"]
RD["I_abort_B5"] = Tb/(K_f*(1+il))                                 # drive-side current ceiling: fwd joint torque <= bound at +tol
RD["I_test_vs_abort_margin_A"] = RD["I_abort_B5"] - RD["I_test"]
RD["I_RuleB"] = capB/K_bd
RD["fwd_at_IRuleB_lo"] = K_f*RD["I_RuleB"]*(1-il); RD["fwd_at_IRuleB_hi"] = K_f*RD["I_RuleB"]*(1+il)
def Ewin(t):
    lo = RD["prim_fwd_slip_hi"]*(1+t); hi = Tb*(1-t); mid = (lo+hi)/2
    amin, amax = mid/(1+t), mid/(1-t); hr = Tb-amax
    return dict(t_s=t, set_lo=lo, set_hi=hi, feasible=bool(lo < hi), set=mid, act_min=amin, act_max=amax,
                margin_above_slip=amin-RD["prim_fwd_slip_hi"], margin_above_need=amin-need, headroom=hr,
                t_resp_150_ms=hr/150*1000, t_resp_1500_ms=hr/1500*1000,
                bd_healthy_nuisance=bool(amin < Tb))
RD["E_sweep"] = [Ewin(t) for t in t_s_sweep]
RD["E"] = Ewin(t_s_req)
RD["E_max_t_s_feasible"] = (Tb - RD["prim_fwd_slip_hi"])/(Tb + RD["prim_fwd_slip_hi"])   # lo<hi  <=>  t < (Tb-S)/(Tb+S)
RD["E_overlap_healthy"] = bool(RD["E"]["act_min"] <= RD["prim_fwd_slip_hi"])
RD["RevC_set_in_slip_band"] = bool(RC["E_trip_actual_min_mid"] < RD["prim_fwd_slip_hi"])
# ---- item 1: 3-of-3 pole switching, weld enumeration ----
def loop(closed): return len(closed) >= 2        # a current loop through the motor needs >= 2 connected terminals
W = {}
for cfg, sw in (("2of3", ("A", "B")), ("3of3", ("A", "B", "C"))):
    fixed = {"A", "B", "C"} - set(sw); rows = []
    for nw in range(0, len(sw)+1):
        for weld in itertools.combinations(sw, nw):
            cl = fixed | set(weld)
            rows.append(dict(weld="".join(weld) or "none", connected=len(cl), loop=loop(cl),
                             detected_per_pole_feedback=bool(len(weld) > 0)))
    W[cfg] = rows
RD["weld"] = W
RD["3of3_single_weld_loop"] = any(r["loop"] for r in W["3of3"] if len(r["weld"]) == 1 and r["weld"] != "none" and r["weld"] != "")
RD["2of3_single_weld_loop"] = any(r["loop"] for r in W["2of3"] if len(r["weld"]) == 1 and r["weld"] != "none")
RD["w_rect_onset_degps"] = {str(v): math.degrees(v/(Kt*N)) for v in V_bus_list}   # double weld: bridge diodes conduct above this
# ---- item 3: blocking voltage ----
RD["V_emf_ll_peak_1066"] = Kt*N*math.radians(w_max)              # Ke (V*s/rad) = Kt (SI), Kt basis = line-line peak
RD["V_emf_1066_alt"] = RD["V_emf_ll_peak_1066"]*2/math.sqrt(3)    # if Kt is per peak phase amp (sinusoidal)
RD["V_block_ll"] = RD["V_emf_ll_peak_1066"] + V_bus_max
RD["V_block_alt"] = RD["V_emf_1066_alt"] + V_bus_max
RD["V_block_req"] = max(RD["V_block_ll"], RD["V_block_alt"])
# ---- item 4: break current, turn-off energy, L/R ----
RD["I_break"] = max(RC["I_at_bound_fwd"], RD["seize_fwd_hi"]/K_f)   # max phase current the switch may have to break
for Lm in L_sweep_mH:
    RD[f"E_off_mJ_L{Lm}"] = 0.5*(Lm/1000)*RD["I_break"]**2*1000
    RD[f"tau_ms_L{Lm}"] = (Lm/1000)/R_ll*1000
    RD[f"DC_cat_L{Lm}"] = next((k for k, v in DC_cat_ms.items() if RD[f"tau_ms_L{Lm}"] <= v), "beyond DC-5")
RD["tau_req_ms"] = max(RD[f"tau_ms_L{Lm}"] for Lm in L_sweep_mH)
RD["E_off_req_mJ"] = max(RD[f"E_off_mJ_L{Lm}"] for Lm in L_sweep_mH)
RD["TVS_standoff_min_V"] = RD["V_block_req"]
w_m_rpm = w_max*N/360*60                                          # motor speed at w_max
RD["motor_rpm_at_wmax"] = w_m_rpm
RD["f_e_Hz"] = {pp: pp*w_m_rpm/60 for pp in (2, 4, 7)}            # electrical frequency vs pole pairs (reference only)
# ---- item 7: 141.3 mm stop ----
lo_stop = RC["s_gov_postol_mm"]; hi_r = rail_hi.m_as("mm")
sbg, ddg = grid(e_src, Lmm, hBmm)
RD["stop_mm"] = lo_stop; RD["rail_hi_mm"] = hi_r
RD["frac_on_stop_pct"] = 100*float(np.mean((sbg < lo_stop) | (sbg > hi_r)))
RD["frac_on_lo_stop_pct"] = 100*float(np.mean(sbg < lo_stop))
a_, b_ = 1.0, e_src
for _ in range(40):
    m_ = (a_+b_)/2; s_, _d = grid(m_, Lmm, hBmm)
    if s_.min() >= lo_stop and s_.max() <= hi_r: a_ = m_
    else: b_ = m_
RD["e_cap_no_stop_mm"] = a_
RD["F_link_at_stop_N"] = Tb/(float(ddg.min())/1000)                # link force bound T_j/d_min (pinch identity), must verify at stop
RD["d_min_all_mm"] = float(ddg.min())
# ---- B8 / T09 at worst-case real arm k; B9 arm drop ----
kk_all = sbg/ddg
RD["k_lo"] = float(kk_all.min()); RD["k_hi"] = float(kk_all.max())
rd = S.P["rate_dn"].m_as("N*m/s"); t_det = S.P["t_emg_det"].m_as("s"); Tres = S.P["T_resid"].m_as("N*m"); t_lim = S.P["t_off_lim"].m_as("s")
T9 = []
for k in sorted({1.0, RD["k_lo"], S.P["k_ratio"], RD["k_hi"]}):
    c = min(capB, 10/k); t = t_det + (c - Tres/k)/rd
    T9.append(dict(k=k, cap=c, t_off_ms=t*1000, margin_ms=(t_lim-t)*1000, PASS=bool(t <= t_lim),
                   rate_dn_needed=(c - Tres/k)/(t_lim - t_det)))
RD["T09"] = T9
D9 = []
for k in sorted({1.0, RD["k_lo"], S.P["k_ratio"], RD["k_hi"]}):
    P_ = dict(S.P); P_["k_ratio"] = k; P_["T_arm_op"] = Q(10, "N*m"); P_["T_cap_m"] = Q(capB, "N*m")
    row = dict(k=k)
    for kd in ("comm", "emg", "estop"):
        f = S.fault(P_, kd); row[f"{kd}_drop_deg"] = f["drop"]; row[f"{kd}_T0"] = f["T0"]
    row["PASS"] = bool(max(row[f"{kd}_drop_deg"] for kd in ("comm", "emg", "estop")) <= S.P["drop_lim"].m_as("deg"))
    D9.append(row)
RD["B9_drop"] = D9
O["revD"] = RD
json.dump(O, open("benchC_rules_out.json", "w"), indent=1, default=str)
print("REVD", json.dumps(RD, indent=1, default=str))
# Rev D-2: T09 simulated t_off (fault model, start from assist share) and B9 drop sensitivity to a faster rate_dn
for row in RD["T09"]:
    P_ = dict(S.P); P_["k_ratio"] = row["k"]; P_["T_arm_op"] = Q(10, "N*m"); P_["T_cap_m"] = Q(capB, "N*m")
    f = S.fault(P_, "emg"); row["sim_t_off_ms"] = (f["t_off"] or float("nan"))*1000; row["sim_PASS"] = bool(f["t_off"] is not None and f["t_off"] <= t_lim)
rd_fix = max(r["rate_dn_needed"] for r in RD["T09"])
RD["rate_dn_fix"] = rd_fix
P_ = dict(S.P); P_["rate_dn"] = Q(rd_fix, "N*m/s"); P_["T_arm_op"] = Q(10, "N*m"); P_["T_cap_m"] = Q(capB, "N*m")
RD["B9_drop_at_rate_fix"] = {kd: S.fault(P_, kd)["drop"] for kd in ("comm", "emg", "estop")}
RD["B9_drop_at_rate_fix_PASS"] = bool(max(RD["B9_drop_at_rate_fix"].values()) <= S.P["drop_lim"].m_as("deg"))
RD["healthy_bd_slip_max"] = Tb
RD["E_nuisance_bd_band"] = [RD["E"]["act_min"], Tb]
O["revD"] = RD
json.dump(O, open("benchC_rules_out.json", "w"), indent=1, default=str)
print("REVD2", json.dumps({k: RD[k] for k in ("T09", "rate_dn_fix", "B9_drop_at_rate_fix", "B9_drop_at_rate_fix_PASS")}, indent=1, default=str))
# Rev D-3: seize-test current set at the middle of its window (always slips healthy primary, seized max <= bound)
RD["I_test"] = (RD["I_test_min"] + RD["I_abort_B5"])/2
RD["seize_fwd_lo"] = K_f*RD["I_test"]*(1-il); RD["seize_fwd_hi"] = K_f*RD["I_test"]*(1+il)
RD["test_margin_slip_Nm"] = RD["seize_fwd_lo"] - RD["prim_fwd_slip_hi"]
RD["seize_hi_margin"] = Tb - RD["seize_fwd_hi"]; RD["seize_hi_le_bound"] = bool(RD["seize_hi_margin"] >= 0)
RD["I_test_window_A"] = [RD["I_test_min"], RD["I_abort_B5"]]
RD["i_tol_max_feasible"] = (Tb - RD["prim_fwd_slip_hi"])/(Tb + RD["prim_fwd_slip_hi"])
RD["I_test_margin_each_A"] = (RD["I_abort_B5"] - RD["I_test_min"])/2
RD["seize_E_trips"] = bool(RD["seize_fwd_hi"] > RD["E"]["act_min"])
O["revD"] = RD
json.dump(O, open("benchC_rules_out.json", "w"), indent=1, default=str)
print("REVD3", {k: RD[k] for k in ("I_test", "seize_fwd_lo", "seize_fwd_hi", "test_margin_slip_Nm", "seize_hi_margin", "i_tol_max_feasible", "I_test_margin_each_A", "seize_E_trips")})
# Rev D-4: seize-test current accuracy (test mode) sweep; Rev D requires i_test_tol = 0.02
i_test_tol_req = 0.02
def Iwin(i):
    lo = RD["prim_fwd_slip_hi"]/(K_f*(1-i)); hi = Tb/(K_f*(1+i)); I = (lo+hi)/2
    return dict(i_tol=i, I_lo=lo, I_hi=hi, I_set=I, feasible=bool(lo < hi), T_lo=K_f*I*(1-i), T_hi=K_f*I*(1+i),
                margin_slip=K_f*I*(1-i)-RD["prim_fwd_slip_hi"], margin_bound=Tb-K_f*I*(1+i))
RD["I_test_sweep"] = [Iwin(i) for i in t_s_sweep]
RD["I_test_req"] = Iwin(i_test_tol_req)
O["revD"] = RD
json.dump(O, open("benchC_rules_out.json", "w"), indent=1, default=str)
print("REVD4", json.dumps(RD["I_test_sweep"], default=str))
# Rev D-5: reference numbers quoted in the .md
RD["stop_window_mm"] = RD["rail_hi_mm"] - RD["stop_mm"]
RD["sB_span_e100_mm"] = [float(sbg.min()), float(sbg.max()), float(sbg.max() - sbg.min())]
RD["w_max_rad_s"] = math.radians(w_max)
O["revD"] = RD
json.dump(O, open("benchC_rules_out.json", "w"), indent=1, default=str)
print("REVD5", RD["stop_window_mm"], RD["sB_span_e100_mm"], RD["w_max_rad_s"])
# =====================================================================================================
# REV E additions (FC attempt 2 round 1, 2026-11-15). Parameter block:
RE = {}
t_open_list_ms = [1.0, 2.0, 5.0, 10.0, 20.0]   # switch open-time candidates (10 ms = FC-cited force-guided relay example, reference only)
V_f_diode = 0.7                                # V, typical forward drop (FC-cited, must verify)
V_test_P1 = 5.0                                # V, P1 voltage-sense excitation (assumption B-A12)
t_ref_list = [0.002, 0.005, 0.01]              # P3 reference-torque accuracy candidates
TVS_VC_example = 146.0                         # V, FC-cited clamp of a 90 V-standoff part (reference example only, not a part choice)
# ---- 10: remove stale +-5 % seize keys from Rev D; keep the +-2 % values under explicit names ----
for k_ in ("I_abort_B5", "I_test", "seize_fwd_lo", "seize_fwd_hi", "test_margin_slip_Nm", "I_test_vs_abort_margin_A",
           "seize_hi_margin", "seize_hi_le_bound", "I_test_margin_each_A", "seize_E_trips", "I_test_min", "I_test_window_A"):
    RD.pop(k_, None)
IT = RD["I_test_req"]; RE["I_abort_B5_2pct"] = IT["I_hi"]
# ---- 1: T09 vs B9 open decision ----
P_ = dict(S.P); P_["T_arm_op"] = Q(10, "N*m"); P_["T_cap_m"] = Q(capB, "N*m")
lo_, hi_ = 40.0, 60.0
for _ in range(40):
    m_ = (lo_+hi_)/2; P_["rate_dn"] = Q(m_, "N*m/s")
    if S.fault(P_, "estop")["drop"] <= S.P["drop_lim"].m_as("deg"): lo_ = m_
    else: hi_ = m_
RE["rate_dn_max_B9"] = lo_; RE["rate_dn_min_T09"] = RD["rate_dn_fix"]; RE["rate_window_empty"] = bool(RE["rate_dn_min_T09"] > RE["rate_dn_max_B9"])
OPT1 = []
for row in RD["T09"]:
    k = row["k"]; Tst = Tres/k + rd*(t_lim - t_det)          # max joint torque at loss onset for t_off <= 200 ms at rate_dn 40
    OPT1.append(dict(k=k, T_start_max=Tst, arm_T_start_max=Tst*k, cap=row["cap"], cut=max(0.0, row["cap"]-Tst),
                     need_ok=bool(Tst >= need), fwd_ok=bool(Tst >= need)))
RE["opt1_limit_start_torque"] = OPT1
RE["opt1_T_start_max_worst"] = min(r["T_start_max"] for r in OPT1)
RE["opt2_accept_worst_t_off_ms"] = max(r["t_off_ms"] for r in RD["T09"]); RE["opt2_over_ms"] = RE["opt2_accept_worst_t_off_ms"] - t_lim*1000
# ---- 2: P6 by external back-drive (primary locked = seized surrogate) ----
RE["P6_source_min_Nm"] = 2*Tb                    # external torque source capacity (bench torque cell rule 2 x bound)
RE["P6_drive_fwd_max_at_IRuleB"] = RD["fwd_at_IRuleB_hi"]; RE["P6_drive_cannot_trip"] = bool(RD["fwd_at_IRuleB_hi"] < RD["E"]["act_min"])
# ---- 5: switch open time vs allowed rise rate ----
hr = RD["E"]["headroom"]
RE["open_time"] = [dict(t_open_ms=t, rate_allowed=hr/(t/1000)) for t in t_open_list_ms]
RE["t_resp_req_ms"] = {str(r): hr/r*1000 for r in rates}
# ---- 3: TVS ----
RE["V_switch_req_example"] = max(RD["V_block_req"], TVS_VC_example)
RE["TVS_VC_over_block"] = TVS_VC_example/RD["V_block_req"]
RE["w_uni_TVS_loop_onset_degps"] = {str(v): math.degrees((v + 4*V_f_diode)/(Kt*N)) for v in V_bus_list}   # 2 TVS fwd + 2 bridge diodes + bus
# ---- 4: drift gap and ramp-to-slip gate ----
eff = ec*ecb
RE["bd_over_fwd"] = 1/eff
RE["fwd_slip_max_allowed"] = Tb*eff                                # actual forward slip that keeps back-drive <= bound
RE["drift_band_fwd"] = [RD["prim_fwd_slip_hi"], IT["T_hi"]]
RE["drift_bd_max"] = IT["T_hi"]/eff; RE["drift_bd_over"] = RE["drift_bd_max"] - Tb; RE["drift_arm_max_khi"] = RE["drift_bd_max"]*RD["k_hi"]
RE["drift_bd_lo"] = RD["prim_fwd_slip_hi"]/eff
GATE = []
for t in t_s_sweep:
    up = RE["fwd_slip_max_allowed"]*(1-t); dn = need*(1+t)              # reading gates: actual <= 5.690, actual >= need
    fr_lo = up/(1+t)                                                   # healthy actual above this may read above gate
    GATE.append(dict(t=t, gate_lo=dn, gate_hi=up, false_reject_from=fr_lo,
                     false_reject_frac=max(0.0, (RD["prim_fwd_slip_hi"]-fr_lo)/(RD["prim_fwd_slip_hi"]-RD["prim_fwd_slip_lo"])),
                     healthy_lo_reads_ok=bool(RD["prim_fwd_slip_lo"]*(1-t) >= dn)))
RE["slip_gate"] = GATE; RE["slip_gate_req"] = next(g for g in GATE if g["t"] == t_s_req)
# ---- 6: feasibility limit for both +-2 % specs ----
RE["tol_feasible_max"] = RD["E_max_t_s_feasible"]
# ---- 7: P1 voltage-sense excitation ----
RE["V_test_P1"] = V_test_P1; RE["V_detect_thr"] = V_test_P1/2
# ---- P3 reference stack ----
RE["P3_band"] = [dict(t_ref=t, band=t_s_req - t) for t in t_ref_list]
# ---- 9: stop numbers, converged grid and area-weighted ----
def gridN(e_mm, nr, nph):
    r = np.linspace(0, e_mm, nr)[:, None]; ph = np.linspace(0, 2*np.pi, nph, endpoint=False)[None, :]
    ex, ey = r*np.cos(ph), r*np.sin(ph); sB = ex + np.sqrt(Lmm**2 - (hBmm-ey)**2); return sB, np.broadcast_to(r, sB.shape)
sBf, rf = gridN(e_src, 801, 7201); off = (sBf < lo_stop) | (sBf > hi_r)
RE["frac_on_stop_conv_pct"] = 100*float(off.mean()); RE["frac_on_stop_area_pct"] = 100*float((off*rf).sum()/rf.sum())
RE["frac_on_lo_stop_conv_pct"] = 100*float((sBf < lo_stop).mean())
ph = np.linspace(0, 2*np.pi, 200001)
def edge_ok(e):
    s_ = e*np.cos(ph) + np.sqrt(Lmm**2 - (hBmm - e*np.sin(ph))**2); return s_.min() >= lo_stop and s_.max() <= hi_r
a_, b_ = 1.0, e_src
for _ in range(50):
    m_ = (a_+b_)/2
    if edge_ok(m_): a_ = m_
    else: b_ = m_
RE["e_cap_no_stop_fine_mm"] = a_
O["revD"] = RD; O["revE"] = RE
json.dump(O, open("benchC_rules_out.json", "w"), indent=1, default=str)
print("REVE", json.dumps(RE, indent=1, default=str))
# Rev E-2: capacity at FC's rounded 141.3 mm stop; uniform start-torque limit for option 1
lo_keep = lo_stop; lo_stop = 141.3
a_, b_ = 1.0, e_src
for _ in range(50):
    m_ = (a_+b_)/2
    if edge_ok(m_): a_ = m_
    else: b_ = m_
RE["e_cap_no_stop_141p3_mm"] = a_; lo_stop = lo_keep
RE["opt1_uniform_T_start_max"] = Tres/RD["k_hi"] + rd*(t_lim - t_det)
RE["opt1_uniform_cut_from_capB"] = capB - RE["opt1_uniform_T_start_max"]
RE["opt1_uniform_margin_need"] = RE["opt1_uniform_T_start_max"] - need
O["revE"] = RE
json.dump(O, open("benchC_rules_out.json", "w"), indent=1, default=str)
print("REVE2", {k: RE[k] for k in ("e_cap_no_stop_141p3_mm", "opt1_uniform_T_start_max", "opt1_uniform_cut_from_capB", "opt1_uniform_margin_need")})
# ===================== Rev F (FC a2r2 fixes) =====================
RF = {}
# ---- 5: B9 fault sim without step artefacts (integer step count; torque taken at step start time) ----
def fault2(P, kind):
    J, Mr = S.arm_model(P, True); dt = 0.1/P["f_loop"].m_as("Hz")
    T0 = min(S.P0["assist_frac"]*Mr*S.g, min(P["T_cap_m"].m_as("N*m"), P["T_arm_op"].m_as("N*m")/P["k_ratio"]))
    Th = Mr*S.g - T0
    td = {"comm": P["n_miss"]/P["f_loop"].m_as("Hz"), "emg": P["t_emg_det"].m_as("s"), "estop": 0.0}[kind]
    tr = P["t_react"].m_as("s"); r_ = P["rate_dn"].m_as("N*m/s"); b = P["b_h"].m_as("N*m*s/rad"); tsto = P["t_sto"].m_as("s")
    th = math.pi/2; w = 0.0; t_off = None
    for i in range(int(round(tr/dt))):
        t = i*dt
        T = T0 if t < td else max(T0 - r_*(t - td), 0.0)
        if kind == "estop" and t >= tsto: T = 0.0
        if t_off is None and t >= td and T*P["k_ratio"] <= P["T_resid"].m_as("N*m"): t_off = t
        a = (T + Th - Mr*S.g*math.sin(th) - b*w)/J; w += a*dt; th += w*dt
    return dict(T0=T0, t_off=t_off, drop=math.degrees(math.pi/2 - th))
P_ = dict(S.P); P_["T_arm_op"] = Q(10, "N*m"); P_["T_cap_m"] = Q(capB, "N*m")
RF["B9_drop_rd40"] = {kd: fault2(P_, kd)["drop"] for kd in ("comm", "emg", "estop")}
P_["rate_dn"] = Q(RD["rate_dn_fix"], "N*m/s")
RF["B9_drop_rd_fix"] = {kd: fault2(P_, kd)["drop"] for kd in ("comm", "emg", "estop")}
lo_, hi_ = 40.0, 60.0
for _ in range(40):
    m_ = (lo_+hi_)/2; P_["rate_dn"] = Q(m_, "N*m/s")
    if fault2(P_, "estop")["drop"] <= S.P["drop_lim"].m_as("deg"): lo_ = m_
    else: hi_ = m_
RF["rate_dn_max_B9"] = lo_; RF["rate_window_empty"] = bool(RD["rate_dn_fix"] > lo_)
# ---- 1: Option 1 real cost (deliverable torque set by drive limit and primary) ----
RF["fwd_deliverable_max"] = min(RD["fwd_at_IRuleB_hi"], RD["prim_fwd_slip_hi"])
RF["opt1_clamp_cost_deliverable"] = max(0.0, RF["fwd_deliverable_max"] - RE["opt1_uniform_T_start_max"])
RF["I_from_clamp"] = RE["opt1_uniform_T_start_max"]/K_bd
RF["fwd_at_I_from_clamp"] = [K_f*RF["I_from_clamp"]*(1-il), K_f*RF["I_from_clamp"], K_f*RF["I_from_clamp"]*(1+il)]
RF["I_from_clamp_need_ok"] = bool(RF["fwd_at_I_from_clamp"][0] >= need)
# ---- 3: clamp vs bound; worst t_off over a dense k scan ----
kscan = np.linspace(RD["k_lo"], RD["k_hi"], 200001)
for nm, cl in (("6p315", RE["opt1_uniform_T_start_max"]), ("6p304", Tb)):
    c_ = np.minimum(np.minimum(cl, capB), 10/kscan); t_ = t_det + (c_ - Tres/kscan)/rd
    j = int(np.argmax(t_)); RF[f"clamp_{nm}_worst_t_off_ms"] = float(t_[j]*1000); RF[f"clamp_{nm}_worst_k"] = float(kscan[j])
    RF[f"clamp_{nm}_margin_ms"] = (t_lim - float(t_[j]))*1000
RF["clamp_over_bound"] = RE["opt1_uniform_T_start_max"] - Tb
# ---- 4: Option 2 residual at 200 ms ----
RF["opt2_resid_joint_200ms"] = capB - rd*(t_lim - t_det)
RF["opt2_resid_arm_200ms_k1266"] = RF["opt2_resid_joint_200ms"]*S.P["k_ratio"]
# ---- 6: P6 source sizing (drive holds at I_RuleB = reaction) ----
RF["P6_hold_reaction"] = K_bd*RD["I_RuleB"]
RF["P6_hold_reaction_max"] = Kt*(1+il)*(1+il)*N/ebd*RD["I_RuleB"]       # drive current tolerance on top of K_bd
P6_margin = 1.2                                                           # assumed source margin (B-A13)
RF["P6_source_min"] = P6_margin*RF["P6_hold_reaction_max"]
# ---- 7: one-way TVS onsets on both Kt bases; motor-side line-line case ----
fb = math.sqrt(3)/2
RF["uniTVS_onset_ll"] = {str(v): math.degrees((v + 4*V_f_diode)/(Kt*N)) for v in V_bus_list}
RF["uniTVS_onset_phase"] = {str(v): math.degrees((v + 4*V_f_diode)/(Kt*N))*fb for v in V_bus_list}
RF["uniTVS_motor_ll_onset"] = [math.degrees(V_f_diode/(Kt*N))*fb, math.degrees(V_f_diode/(Kt*N))]
# ---- 8: seize abort joint torque ----
RF["abort_Tj"] = {"0.02": K_f*IT["I_hi"]*1.02, "0.05": K_f*IT["I_hi"]*(1+il)}
# ---- 9: seize gate tolerance limits ----
sl, sh = RD["prim_fwd_slip_lo"], RD["prim_fwd_slip_hi"]
RF["gate_t_lo_end"] = (sl - need)/(sl + need); RF["gate_t_all_rej"] = (sh - sl)/(sh + sl); RF["gate_t_exists"] = (sh - need)/(sh + need)
RF["gate_rej_from"] = RE["slip_gate_req"]["false_reject_from"]
# ---- 11: P1 excitation ----
RF["P1_I_min_x_Rpd"] = 3*RE["V_detect_thr"]                              # I*R_pd/3 >= V_detect  ->  I >= 7.5 V / R_pd
RF["P1_I_min_mA_at_10k"] = RF["P1_I_min_x_Rpd"]/10e3*1000
RF["P1_backemf_flag_degps"] = [math.degrees(RE["V_detect_thr"]/(Kt*N))*fb, math.degrees(RE["V_detect_thr"]/(Kt*N))]
# ---- 12: P3 span point ----
RF["P3_span_point"] = RD["E"]["set"]
O["revF"] = RF
json.dump(O, open("benchC_rules_out.json", "w"), indent=1, default=str)
print("REVF", json.dumps(RF, indent=1, default=str))
# ===================== Rev G (D-1 decided: Option 1 clamp at 6.304; FC a2r3 minor fixes) =====================
RG = {}
T_clamp = Tb                                                     # Charlie 2026-11-15 20:56 KST: start-torque clamp = 6.304 N*m
RG["clamp"] = T_clamp
T9g = []
for k in sorted({1.0, RD["k_lo"], S.P["k_ratio"], RD["k_hi"]}):
    c = min(T_clamp, capB, 10/k); t = t_det + (c - Tres/k)/rd
    T9g.append(dict(k=k, cap=c, t_off_ms=t*1000, margin_ms=(t_lim - t)*1000, PASS=bool(t <= t_lim)))
RG["T09_clamped"] = T9g
RG["T09_worst_ms"] = RF["clamp_6p304_worst_t_off_ms"]; RG["T09_worst_margin_ms"] = RF["clamp_6p304_margin_ms"]
RG["clamp_cost_deliverable"] = max(0.0, RF["fwd_deliverable_max"] - T_clamp)
RG["clamp_margin_need"] = T_clamp - need
# ---- FC a2r3 #1: seize-gate rejection on both sides; all-healthy-rejected limit ----
Smax_ok = RE["fwd_slip_max_allowed"]
RG["gate_t_all_rej"] = (math.sqrt(Smax_ok/need) - 1)/(math.sqrt(Smax_ok/need) + 1)
REJ = []
for t in t_s_sweep:
    hi_from = Smax_ok*(1-t)/(1+t); lo_to = need*(1+t)/(1-t)
    hi_part = max(0.0, sh - max(hi_from, sl)); lo_part = max(0.0, min(lo_to, sh) - sl)
    REJ.append(dict(t=t, hi_from=hi_from, lo_to=lo_to, frac=min(1.0, (hi_part + lo_part)/(sh - sl))))
RG["gate_rej_both"] = REJ
# ---- FC a2r3 #2: P1 bus clamp and charge time ----
RG["P1_bus_min_V"] = V_test_P1 - V_f_diode
RG["P1_I_src_A"] = RF["P1_I_min_mA_at_10k"]/1000
Cbus_list_uF = [100.0, 470.0, 1000.0]                              # assumed bus capacitance range (B-A14)
RG["P1_bus_charge_s"] = {str(c): c*1e-6*RG["P1_bus_min_V"]/RG["P1_I_src_A"] for c in Cbus_list_uF}
# ---- FC a2r3 #3: P6 hold with 5 % applied once ----
RG["P6_hold"] = RF["P6_hold_reaction"]; RG["P6_source_min"] = P6_margin*RG["P6_hold"]
RG["P6_source_conservative"] = RF["P6_source_min"]
RG["stall_arm_k1266_if_sep_tol"] = RF["P6_hold_reaction_max"]*S.P["k_ratio"]
RG["stall_arm_over_RuleB"] = RG["stall_arm_k1266_if_sep_tol"] - 10.0
O["revG"] = RG
json.dump(O, open("benchC_rules_out.json", "w"), indent=1, default=str)
print("REVG", json.dumps(RG, indent=1, default=str))
# ===================== Rev H (FC revG delta: text fixes; no design change) =====================
RH = {}
kw = RG and RF["clamp_6p304_worst_k"]
m_s = RG["T09_worst_margin_ms"]/1000; ramp_s = (RG["clamp"] - Tres/kw)/rd
RH["loop_tick_ms"] = 1000/S.P["f_loop"].m_as("Hz")
RH["T09_margin_lt_tick"] = bool(RG["T09_worst_margin_ms"] < RH["loop_tick_ms"])
RH["flip_t_det_pct"] = m_s/t_det*100
RH["flip_rate_dn_pct"] = (1 - ramp_s/(ramp_s + m_s))*100
RH["flip_T_resid_pct"] = (m_s*rd*kw)/Tres*100
def toff_k(td_, rd_, tr_): return td_ + (RG["clamp"] - tr_/kw)/rd_
RH["flip_5pct"] = dict(t_det_up=bool(toff_k(t_det*1.05, rd, Tres) > t_lim), rate_dn_dn=bool(toff_k(t_det, rd*0.95, Tres) > t_lim), T_resid_dn=bool(toff_k(t_det, rd, Tres*0.95) > t_lim))
RH["double_fault_arm_khi"] = RF["P6_hold_reaction"]*RD["k_hi"]
RH["double_fault_arm_khi_septol"] = RF["P6_hold_reaction_max"]*RD["k_hi"]
RH["single_primary_ok_arm_khi"] = Tb*RD["k_hi"]
RH["single_seized_E_ok_arm_khi"] = RD["E"]["act_max"]*RD["k_hi"]
O["revH"] = RH
json.dump(O, open("benchC_rules_out.json", "w"), indent=1, default=str)
print("REVH", json.dumps(RH, indent=1, default=str))
# ===================== Rev I (FC innovator_T09 #1: B9 torque basis; one basis for B9 and T09) =====================
# Basis (Rev I): T = DEVICE joint torque. rate_dn acts on T. Arm torque = k*T (same as T09 'T*k <= T_resid').
# calc_SN5.fault() L235-236/L245 (and fault2 here) put device T straight into the arm equation (implicit k = 1).
RI = {}
G_arm = S.P0["assist_frac"]*0 + (lambda J_, Mr_: Mr_*S.g)(*S.arm_model(S.P, True))   # gravity moment at 90 deg, N*m
J_I, Mr_I = S.arm_model(S.P, True)
T_as_arm = S.P0["assist_frac"]*Mr_I*S.g                                  # arm-level assist share (5.149)
tsto = S.P["t_sto"].m_as("s"); tr_I = S.P["t_react"].m_as("s"); bI = S.P["b_h"].m_as("N*m*s/rad")
dlim = S.P["drop_lim"].m_as("deg"); dtI = 0.1/S.P["f_loop"].m_as("Hz")
TD = {"estop": 0.0, "comm": S.P["n_miss"]/S.P["f_loop"].m_as("Hz"), "emg": t_det}
k_lo_, k_hi_, k_n = RD["k_lo"], RD["k_hi"], S.P["k_ratio"]
kg = np.unique(np.concatenate([np.linspace(k_lo_, k_hi_, 241), [1.0, k_n]]))
def T0dev(start, k):
    if start == "assist":  return np.minimum.reduce([T_as_arm/k, np.full_like(k, Tb), np.full_like(k, capB), 10/k])
    if start == "deliv":   return np.minimum(RF["fwd_deliverable_max"], 10/k)
    return np.minimum.reduce([np.full_like(k, Tb), np.full_like(k, capB), 10/k])        # "clamp"
def drop_v(k, rdv, kind, start):
    """Vectorised Euler (0.1 ms). Device T ramps at rdv from t_det; arm torque = k*T; user holds G - k*T0 (b_h)."""
    k = np.asarray(k, float); rdv = np.broadcast_to(np.asarray(rdv, float), k.shape)
    T0 = T0dev(start, k); Th = G_arm - k*T0; th = np.full_like(k, math.pi/2); w = np.zeros_like(k); td = TD[kind]
    for i in range(int(round(tr_I/dtI))):
        t = i*dtI
        T = T0 if t < td else np.maximum(T0 - rdv*(t - td), 0.0)
        if kind == "estop" and t >= tsto: T = np.zeros_like(k)
        a = (k*T + Th - G_arm*np.sin(th) - bI*w)/J_I; w = w + a*dtI; th = th + w*dtI
    return np.degrees(math.pi/2 - th)
def rmax_v(kind, start, k=kg, lo=5.0, hi=300.0, it=34):
    lo_ = np.full_like(k, lo); hi_ = np.full_like(k, hi)
    for _ in range(it):
        m = (lo_ + hi_)/2; ok = drop_v(k, m, kind, start) <= dlim
        lo_ = np.where(ok, m, lo_); hi_ = np.where(ok, hi_, m)
    return lo_
# self-check: k = 1 reproduces the Rev H package model
RI["check_k1_estop_rd40"] = float(drop_v(np.array([1.0]), 40.0, "estop", "assist")[0])
RI["check_k1_revH_estop_rd40"] = RF["B9_drop_rd40"]["estop"]
# T09 (clamp start, same as Rev H) needs rd >= (T0dev - Tres/k)/(t_lim - t_det); e-stop is covered by STO 150 ms
def rd_min_T09(kind, k=kg):
    if kind == "estop": return np.zeros_like(k)
    c = T0dev("clamp", k); return (c - Tres/k)/(t_lim - TD[kind])
def toff_ms(kind, r, k):
    c = T0dev("clamp", np.asarray(k, float)); t = TD[kind] + (c - Tres/np.asarray(k, float))/r
    return np.minimum(t, tsto)*1000 if kind == "estop" else t*1000
kkey = [k_lo_, 1.0, k_n, k_hi_]; ik = [int(np.argmin(abs(kg - x))) for x in kkey]
B9 = {}; WIN = {}
for kind in ("estop", "comm", "emg"):
    for st in ("assist", "deliv", "clamp"):
        d40 = drop_v(kg, 40.0, kind, st); rmx = rmax_v(kind, st)
        fl = kg[d40 > dlim]
        B9[f"{kind}_{st}"] = dict(drop40_key=[float(d40[i]) for i in ik], rmax_key=[float(rmx[i]) for i in ik],
                                  rmax_min=float(rmx.min()), k_at_rmax_min=float(kg[int(np.argmin(rmx))]),
                                  pass40_all_k=bool(fl.size == 0), fail40_from_k=(float(fl.min()) if fl.size else None))
    rmin = rd_min_T09(kind); rB = rmax_v(kind, "clamp")
    WIN[kind] = dict(T09_rd_min=float(rmin.max()), T09_k_worst=float(kg[int(np.argmax(rmin))]),
                     B9_rd_max_clamp=float(rB.min()), B9_rd_max_assist=B9[f"{kind}_assist"]["rmax_min"],
                     B9_rd_max_deliv=B9[f"{kind}_deliv"]["rmax_min"])
    WIN[kind]["window_clamp"] = bool(WIN[kind]["T09_rd_min"] <= WIN[kind]["B9_rd_max_clamp"])
    WIN[kind]["window_deliv"] = bool(WIN[kind]["T09_rd_min"] <= WIN[kind]["B9_rd_max_deliv"])
RI["key_k"] = kkey; RI["B9"] = B9; RI["window"] = WIN
# T09 at rd 40 per path (Rev H rate), worst over k
RI["T09_rd40"] = {kd: dict(worst_toff_ms=float(toff_ms(kd, 40.0, kg).max()), margin_ms=float(t_lim*1000 - toff_ms(kd, 40.0, kg).max())) for kd in ("estop", "comm", "emg")}
# single shared rate: needs max(T09 min) <= min(B9 max) over paths
RI["single_rate_need"] = max(WIN[kd]["T09_rd_min"] for kd in WIN)
RI["single_rate_allow_clamp"] = min(WIN[kd]["B9_rd_max_clamp"] for kd in WIN)
RI["single_rate_allow_deliv"] = min(WIN[kd]["B9_rd_max_deliv"] for kd in WIN)
RI["single_rate_ok"] = bool(RI["single_rate_need"] <= RI["single_rate_allow_clamp"])
# Option P (per-path device rates): e-stop/comm/EMG each set inside own window; check Innovator EMG 60
r60 = 60.0
RI["optP_emg60"] = dict(T09_worst_ms=float(toff_ms("emg", r60, kg).max()), margin_ms=float(t_lim*1000 - toff_ms("emg", r60, kg).max()),
                        drop_clamp_khi=float(drop_v(np.array([k_hi_]), r60, "emg", "clamp")[0]),
                        drop_clamp_worst=float(drop_v(kg, r60, "emg", "clamp").max()),
                        pass_B9=bool(drop_v(kg, r60, "emg", "clamp").max() <= dlim))
# Option D (faster EMG detection): max t_det that lets EMG share the e-stop/comm B9 limit rate
r_sh = min(WIN["estop"]["B9_rd_max_clamp"], WIN["comm"]["B9_rd_max_clamp"])
cK = T0dev("clamp", kg); RI["optD_rate"] = r_sh
RI["optD_t_det_max_ms"] = float((t_lim - ((cK - Tres/kg)/r_sh).max())*1000)
# sensitivity: EMG window if t_det +20 %
TD_save = TD["emg"]; TD["emg"] = t_det*1.2
RI["sens_emg_tdet120"] = dict(T09_rd_min=float(rd_min_T09("emg").max()), B9_rd_max_clamp=float(rmax_v("emg", "clamp").min()))
TD["emg"] = TD_save
O["revI"] = RI
json.dump(O, open("benchC_rules_out.json", "w"), indent=1, default=str)
print("REVI", json.dumps(RI, indent=1, default=str))
# ---- Rev I extras: exact k flips at rd 40; T09 on the deliverable start; comm with STO backstop ----
def kflip(kind, st, r=40.0):
    lo, hi = k_lo_, k_hi_
    if drop_v(np.array([hi]), r, kind, st)[0] <= dlim: return None
    for _ in range(30):
        m = (lo + hi)/2
        if drop_v(np.array([m]), r, kind, st)[0] <= dlim: lo = m
        else: hi = m
    return hi
RI["kflip_rd40"] = {f"{kd}_{st}": kflip(kd, st) for kd in ("estop", "comm") for st in ("assist", "clamp")}
cD = T0dev("deliv", kg)
RI["T09_rd_min_deliv"] = {kd: float(((cD - Tres/kg)/(t_lim - TD[kd])).max()) for kd in ("comm", "emg")}
TD["comm_sto"] = TD["comm"]
_dv = drop_v
def drop_v(k, rdv, kind, start):
    if kind != "comm_sto": return _dv(k, rdv, kind, start)
    k = np.asarray(k, float); rdv = np.broadcast_to(np.asarray(rdv, float), k.shape)
    T0 = T0dev(start, k); Th = G_arm - k*T0; th = np.full_like(k, math.pi/2); w = np.zeros_like(k); td = TD["comm"]
    for i in range(int(round(tr_I/dtI))):
        t = i*dtI
        T = T0 if t < td else np.maximum(T0 - rdv*(t - td), 0.0)
        if t >= tsto: T = np.zeros_like(k)
        a = (k*T + Th - G_arm*np.sin(th) - bI*w)/J_I; w = w + a*dtI; th = th + w*dtI
    return np.degrees(math.pi/2 - th)
RI["comm_sto_B9_rd_max_clamp"] = float(rmax_v("comm_sto", "clamp").min())
RI["comm_sto_T09_worst_ms"] = float(tsto*1000)
O["revI"] = RI
json.dump(O, open("benchC_rules_out.json", "w"), indent=1, default=str)
print("REVI2", json.dumps({k: RI[k] for k in ("kflip_rd40", "T09_rd_min_deliv", "comm_sto_B9_rd_max_clamp")}, indent=1, default=str))
# ===================== Rev J (FC revI round 2: D-2 framing; start basis explicit; more options) =====================
RJ = {}
T_dl = RF["fwd_deliverable_max"]                                           # 5.403 device (2.006 A, +5 %)
def drop_g(k, r, kind, cmd0, act_cap=None, sto=None, tr=None):
    """Vectorised Euler 0.1 ms. Command ramps from cmd0 at r after t_det; actual = min(cmd, act_cap); STO zeroes at sto."""
    k = np.atleast_1d(np.asarray(k, float)); r = np.broadcast_to(np.asarray(r, float), k.shape)
    c0 = np.broadcast_to(np.asarray(cmd0, float), k.shape)
    cap_ = np.inf if act_cap is None else act_cap
    if sto is None and kind == "estop": sto = tsto
    tr = tr_I if tr is None else tr; td = TD[kind]
    Ta0 = np.minimum(c0, cap_); Th = G_arm - k*Ta0; th = np.full_like(k, math.pi/2); w = np.zeros_like(k)
    for i in range(int(round(tr/dtI))):
        t = i*dtI
        c = c0 if t < td else np.maximum(c0 - r*(t - td), 0.0)
        T = np.minimum(c, cap_)
        if sto is not None and t >= sto: T = np.zeros_like(k)
        a = (k*T + Th - G_arm*np.sin(th) - bI*w)/J_I; w = w + a*dtI; th = th + w*dtI
    return np.degrees(math.pi/2 - th)
def rmax_g(kind, cmd0_fn, k=kg, lo=1.0, hi=300.0, it=34, **kw):
    lo_ = np.full_like(k, lo); hi_ = np.full_like(k, hi)
    for _ in range(it):
        m = (lo_ + hi_)/2; ok = drop_g(k, m, kind, cmd0_fn(k), **kw) <= dlim
        lo_ = np.where(ok, m, lo_); hi_ = np.where(ok, hi_, m)
    return float(lo_.min())
c_clamp = lambda k: T0dev("clamp", k); c_deliv = lambda k: T0dev("deliv", k); c_assist = lambda k: T0dev("assist", k)
RJ["check_clamp_estop_rmax"] = rmax_g("estop", c_clamp)                    # = Rev I 25.63
# 1. STO at 150 ms (from onset) on all three triggers: one rate
RJ["allSTO_rmax"] = {kd: rmax_g(kd, c_clamp, sto=tsto) for kd in ("estop", "comm", "emg")}
RJ["allSTO_single_rate_max"] = min(RJ["allSTO_rmax"].values())
RJ["allSTO_emg_drop_at_max"] = float(drop_g(kg, RJ["allSTO_single_rate_max"], "emg", c_clamp(kg), sto=tsto).max())
RJ["allSTO_T09_ms"] = tsto*1000
# 2. Option B (deliv basis): T09 lower ends depend on where the ramp starts
RJ["B_T09_min_ramp_from_delivered"] = RI["T09_rd_min_deliv"]
RJ["B_T09_min_ramp_from_cmd"] = {kd: WIN[kd]["T09_rd_min"] for kd in ("comm", "emg")}
RJ["B_comm_toff_at_Bmax_from_cmd_ms"] = float(toff_ms("comm", WIN["comm"]["B9_rd_max_deliv"], kg).max())
RJ["B_single_fault_drops"] = {kd: float(drop_g(kg, WIN[kd]["B9_rd_max_deliv"], kd, c_clamp(kg)).max()) for kd in ("estop", "comm", "emg")}
# 3. Hybrid start: command from clamp, actual capped at deliverable 5.403
RJ["hyb_rmax"] = {kd: rmax_g(kd, c_clamp, act_cap=T_dl) for kd in ("estop", "comm", "emg")}
RJ["hyb_comm_window"] = [WIN["comm"]["T09_rd_min"], RJ["hyb_rmax"]["comm"]]
RJ["hyb_single_rate_ok"] = bool(WIN["emg"]["T09_rd_min"] <= min(RJ["hyb_rmax"]["estop"], RJ["hyb_rmax"]["comm"]))
RJ["hyb_single_fault_drops"] = {kd: float(drop_g(kg, RJ["hyb_rmax"][kd], kd, c_clamp(kg)).max()) for kd in ("estop", "comm")}
# assist basis: windows and single fault (drive limit lost -> clamp start) at its max rates
RJ["assist_windows"] = dict(estop=WIN["estop"]["B9_rd_max_assist"], comm=[WIN["comm"]["T09_rd_min"], WIN["comm"]["B9_rd_max_assist"]],
                            emg_lo=WIN["emg"]["T09_rd_min"])
RJ["assist_single_fault_drops"] = {kd: float(drop_g(kg, WIN[kd]["B9_rd_max_assist"], kd, c_clamp(kg)).max()) for kd in ("estop", "comm")}
# lower command clamp to 5.403: start = 5.403 for normal and drive-limit-lost cases; T09 from 5.403
c_low = lambda k: np.minimum(T_dl, 10/k)
RJ["lowclamp"] = T_dl
RJ["lowclamp_rmax"] = {kd: rmax_g(kd, c_low) for kd in ("estop", "comm", "emg")}
RJ["lowclamp_T09_min"] = RI["T09_rd_min_deliv"]
RJ["lowclamp_cost_vs_deliverable"] = max(0.0, T_dl - T_dl)
RJ["lowclamp_margin_need"] = T_dl - need
# 4. Option C: offset envelope e for a target k_hi; Rule B s_min; clamp interplay
def khi_e(e): s_, d_ = grid(e, Lmm, hBmm); return float((s_/d_).max())
RJ["C_khi_at_e_src"] = khi_e(e_src)
for tgt in (1.102, 1.152, 1.222, 1.306):
    a_, b_ = 0.01, e_src
    for _ in range(40):
        m_ = (a_ + b_)/2
        if khi_e(m_) <= tgt: a_ = m_
        else: b_ = m_
    RJ[f"C_e_max_for_khi_{tgt}"] = a_
RJ["C_e_cap_2c"] = RE["e_cap_no_stop_141p3_mm"]; RJ["C_khi_at_e_cap_2c"] = khi_e(RE["e_cap_no_stop_141p3_mm"])
RJ["C_khi_2c_vs_flips"] = dict(assist_estop_ok=bool(RJ["C_khi_at_e_cap_2c"] <= RI["kflip_rd40"]["estop_assist"]),
                               clamp_estop_ok=bool(RJ["C_khi_at_e_cap_2c"] <= RI["kflip_rd40"]["estop_clamp"]))
RJ["C_RuleB_smin_mm"] = {str(t): [need*spread_pl*t/70*1000, need*spread_pl*t/70*1000/0.95] for t in (1.102, 1.222)}
RJ["C_10_over_k"] = {str(t): 10/t for t in (1.102, 1.222)}
RJ["C_T09_rd40_ms"] = {str(t): (t_det + (min(Tb, capB, 10/t) - Tres/t)/rd)*1000 for t in (1.102, 1.222)}
# 5. Option A: STO step at cut-in, onset vs detection timing
RJ["A_comm_rmax_sto_onset"] = RI["comm_sto_B9_rd_max_clamp"]
RJ["A_comm_rmax_sto_det"] = rmax_g("comm", c_clamp, sto=tsto + TD["comm"])
RJ["A_step_comm_dev"] = Tb - RJ["A_comm_rmax_sto_onset"]*(tsto - TD["comm"]); RJ["A_step_comm_arm_khi"] = RJ["A_step_comm_dev"]*k_hi_
RJ["A_step_estop_dev"] = Tb - WIN["estop"]["B9_rd_max_clamp"]*tsto; RJ["A_step_estop_arm_khi"] = RJ["A_step_estop_dev"]*k_hi_
RJ["A_emg60_toff_ms"] = RI["optP_emg60"]["T09_worst_ms"]
# 6. e-stop T09 at rd 40: ramp time (STO is the backstop)
RJ["estop_rd40_ramp_ms"] = float((t_lim*0 + (T0dev("clamp", kg) - Tres/kg)/40.0).max()*1000)
# 7. B8 held-load t_off on the Rev I basis (assist start), rd 40
RJ["B8_hold_toff_ms"] = [float(t_det*1000 + (T0dev("assist", np.array([x]))[0] - Tres/x)/rd*1000) for x in kkey]
# catch-time sensitivity of the clamp-basis e-stop ceiling
RJ["sens_catch_estop_rmax"] = {str(t): rmax_g("estop", c_clamp, tr=t) for t in (0.18, 0.21, 0.25)}
O["revJ"] = RJ
json.dump(O, open("benchC_rules_out.json", "w"), indent=1, default=str)
print("REVJ", json.dumps(RJ, indent=1, default=str))
# Rev J extra: Option E (STO on all triggers at one rate) torque step at STO cut-in, per path, k_hi
rE = RJ["allSTO_single_rate_max"]
RJ["E_step_dev"] = {kd: max(0.0, Tb - rE*(tsto - TD[kd])) for kd in ("estop", "comm", "emg")}
RJ["E_step_arm_khi"] = {kd: v*k_hi_ for kd, v in RJ["E_step_dev"].items()}
O["revJ"] = RJ
json.dump(O, open("benchC_rules_out.json", "w"), indent=1, default=str)
print("REVJ2", json.dumps({k: RJ[k] for k in ("E_step_dev", "E_step_arm_khi")}, indent=1))
# ===================== Rev K (FC revJ round 3: F worst case, D/C caveats, combinations) =====================
RK = {}
RK["F_at_deliv_start_drops"] = {kd: float(drop_g(kg, RJ["hyb_rmax"][kd], kd, c_deliv(kg)).max()) for kd in ("estop", "comm", "emg")}
RK["F_lost_emg_drop"] = float(drop_g(kg, RJ["hyb_rmax"]["emg"], "emg", c_clamp(kg)).max())
RK["D_deliv_no_fault_drops"] = {kd: float(drop_g(kg, WIN[kd]["B9_rd_max_assist"], kd, c_deliv(kg)).max()) for kd in ("estop", "comm")}
RK["D_comm_window_width"] = WIN["comm"]["B9_rd_max_assist"] - WIN["comm"]["T09_rd_min"]
RK["D_lost_emg_rmax"] = WIN["emg"]["B9_rd_max_clamp"]
RK["kflip_rd40_deliv"] = {kd: kflip(kd, "deliv") for kd in ("estop", "comm")}
k122 = np.array([1.222]); RK["C_k1222_deliv_rd40_drops"] = {kd: float(drop_g(k122, 40.0, kd, c_deliv(k122))[0]) for kd in ("estop", "comm")}
k118 = np.array([RJ["C_khi_at_e_cap_2c"]]); RK["C_k2c_deliv_rd40_drops"] = {kd: float(drop_g(k118, 40.0, kd, c_deliv(k118))[0]) for kd in ("estop", "comm")}
RK["C_k2c_clamp_rd40_drops"] = {kd: float(drop_g(k118, 40.0, kd, c_clamp(k118))[0]) for kd in ("estop", "comm")}
O["revK"] = RK
json.dump(O, open("benchC_rules_out.json", "w"), indent=1, default=str)
print("REVK", json.dumps(RK, indent=1, default=str))
# ===================== Rev L (FC revK final round: text-only fixes; C at the 2c cap with A/E, G clamp condition, slip-capped drive-limit-lost) =====================
RL = {}
# 1. C at the 2c cap (k_hi 1.182), clamp basis: per-path ceilings over k in [k_lo, k_cap]
kcap = RJ["C_khi_at_e_cap_2c"]; kC = np.unique(np.concatenate([kg[kg <= kcap], [kcap]]))
RL["C_cap_khi"] = kcap
RL["C_cap_clamp_rmax"] = {"estop": rmax_g("estop", c_clamp, k=kC), "comm": rmax_g("comm", c_clamp, k=kC),
                          "comm_sto": rmax_g("comm", c_clamp, k=kC, sto=tsto), "emg": rmax_g("emg", c_clamp, k=kC),
                          "emg_sto": rmax_g("emg", c_clamp, k=kC, sto=tsto)}
RL["C_cap_T09_rd_min"] = {kd: float(rd_min_T09(kd, k=kC).max()) for kd in ("comm", "emg")}
RL["C_cap_E_single_rate_max"] = min(RL["C_cap_clamp_rmax"][kd] for kd in ("estop", "comm_sto", "emg_sto"))      # C+E: one rate, STO on all
RL["C_cap_A_ok"] = dict(emg_window=bool(RL["C_cap_T09_rd_min"]["emg"] <= RL["C_cap_clamp_rmax"]["emg"]))
RL["C_cap_comm_noSTO_window"] = bool(RL["C_cap_T09_rd_min"]["comm"] <= RL["C_cap_clamp_rmax"]["comm"])
# 2. G: torque clamp 5.403 converted with nominal Kt -> actual up to 5.403*(1+i_tol) when the drive limit is lost
RL["i_tol"] = il
RL["G_actual_hi_nomKt"] = T_dl*(1 + il); RL["G_actual_hi_arm_khi"] = T_dl*(1 + il)*k_hi_
c_Gtol = lambda k: np.minimum(T_dl*(1 + il), 10/k)
RL["G_lost_nomKt_drops"] = {kd: float(drop_g(kg, RJ["lowclamp_rmax"][kd], kd, c_Gtol(kg)).max()) for kd in ("estop", "comm", "emg")}
RL["G_current_clamp_A"] = RD["I_RuleB"]; RL["G_current_clamp_actual_max"] = K_f*RD["I_RuleB"]*(1 + il)     # = 5.403 at +5 %
# 3. drive limit lost with the primary working: start capped by primary forward slip max (5.690)
c_slip = lambda k: np.minimum.reduce([np.full_like(k, sh), np.full_like(k, Tb), np.full_like(k, capB), 10/k])
RL["slip_cap_start"] = sh; RL["slip_cap_arm_khi"] = sh*k_hi_
RL["B_lost_slipcap_drops"] = {kd: float(drop_g(kg, WIN[kd]["B9_rd_max_deliv"], kd, c_slip(kg)).max()) for kd in ("estop", "comm", "emg")}
RL["D_lost_slipcap_drops"] = {kd: float(drop_g(kg, WIN[kd]["B9_rd_max_assist"], kd, c_slip(kg)).max()) for kd in ("estop", "comm")}
RL["D_lost_slipcap_emg_rmax"] = rmax_g("emg", c_slip)
RL["AE_slipcap_rmax"] = {"estop": rmax_g("estop", c_slip), "comm_sto": rmax_g("comm", c_slip, sto=tsto)}
RL["E_trip_act_max"] = RD["E"]["act_max"]
O["revL"] = RL
json.dump(O, open("benchC_rules_out.json", "w"), indent=1, default=str)
print("REVL", json.dumps(RL, indent=1, default=str))
# ===================== Rev M (D-2 = Option A, Charlie's decision relayed by Seren 2026-11-15): design rates, margins, STO requirements =====================
RM = {}
RM["rates"] = {"estop": 20.0, "comm": 20.0, "emg": 50.0}            # chosen device-side down-ramp rates, N*m/s
RM["sto"] = {"estop": tsto, "comm": tsto, "emg": None}               # Option A: STO at 150 ms from onset on e-stop and comm; EMG ramps
RM["ceil"] = {"estop": WIN["estop"]["B9_rd_max_clamp"], "comm": RJ["A_comm_rmax_sto_onset"], "emg": WIN["emg"]["B9_rd_max_clamp"]}
RM["emg_T09_floor"] = WIN["emg"]["T09_rd_min"]
RM["ceil_210"] = {"estop": RJ["sens_catch_estop_rmax"]["0.21"], "comm": rmax_g("comm", c_clamp, sto=tsto, tr=0.21), "emg": rmax_g("emg", c_clamp, tr=0.21)}
def _tcatch10(r, kind, sto, lo=0.20, hi=0.40, it=24):
    if float(drop_g(kg, r, kind, c_clamp(kg), sto=sto, tr=hi).max()) <= dlim: return None
    for _ in range(it):
        m = (lo + hi)/2
        if float(drop_g(kg, r, kind, c_clamp(kg), sto=sto, tr=m).max()) <= dlim: lo = m
        else: hi = m
    return lo
RM["table"] = {}
for kd, r in RM["rates"].items():
    s_ = RM["sto"][kd]
    dc = drop_g(kg, r, kd, c_clamp(kg), sto=s_); da = drop_g(kg, r, kd, c_assist(kg), sto=s_)
    t09 = float(toff_ms(kd, r, kg).max()) if kd != "comm" else float(min(toff_ms("comm", r, kg).max(), tsto*1000))
    row = dict(rate=r, ceiling=RM["ceil"][kd], rate_margin=RM["ceil"][kd] - r, rate_margin_pct=(RM["ceil"][kd] - r)/RM["ceil"][kd]*100,
               T09_ms=t09, T09_limit_ms=t_lim*1000, T09_margin_ms=t_lim*1000 - t09,
               drop_clamp_200=float(dc.max()), k_at_drop_max=float(kg[int(np.argmax(dc))]), drop_assist_200=float(da.max()),
               clamp_governs=bool(dc.max() >= da.max()), drop_margin_deg=dlim - float(dc.max()),
               drop_clamp_210=float(drop_g(kg, r, kd, c_clamp(kg), sto=s_, tr=0.21).max()),
               ceiling_210=RM["ceil_210"][kd], catch_ms_at_10deg=(lambda v: None if v is None else v*1000)(_tcatch10(r, kd, s_)))
    if s_ is not None:
        row["sto_step_dev"] = max(0.0, Tb - r*(s_ - TD[kd])); row["sto_step_arm_khi"] = row["sto_step_dev"]*k_hi_
    RM["table"][kd] = row
RM["emg_floor_margin"] = RM["rates"]["emg"] - RM["emg_T09_floor"]; RM["emg_floor_margin_pct"] = RM["emg_floor_margin"]/RM["emg_T09_floor"]*100
# comm STO timed 150 ms after detection instead of onset (Rev J ceiling 27.26): chosen comm rate still inside
RM["comm_drop_sto_det"] = float(drop_g(kg, RM["rates"]["comm"], "comm", c_clamp(kg), sto=tsto + TD["comm"]).max())
RM["comm_T09_ramp_only_ms"] = float(toff_ms("comm", RM["rates"]["comm"], kg).max())         # without STO the ramp alone would take this long
RM["estop_T09_ramp_only_ms"] = float((TD["estop"] + ((T0dev("clamp", kg) - Tres/kg)/RM["rates"]["estop"])).max()*1000)
# STO step at the ceilings (Rev J, for comparison) and watchdog timing
RM["sto_step_arm_at_ceil"] = {"estop": RJ["A_step_estop_arm_khi"], "comm": RJ["A_step_comm_arm_khi"]}
RM["watchdog_sto_ms"] = tsto*1000; RM["comm_t_det_ms"] = TD["comm"]*1000
O["revM"] = RM
json.dump(O, open("benchC_rules_out.json", "w"), indent=1, default=str)
print("REVM", json.dumps(RM, indent=1, default=str))
# ===================== Rev N (FC revM round 1: STO timing window, watchdog/ramp independence, converged values, hold sensitivity) =====================
RN = {}
rE_, rC_, rG_ = RM["rates"]["estop"], RM["rates"]["comm"], RM["rates"]["emg"]
kH = np.array([k_hi_])
# F1: drop vs STO time (from onset) at the chosen rate; earliest STO that keeps B9 at a 200 / 210 ms catch (bisection on drop_g)
RN["drop_vs_sto"] = {kd: {f"{int(round(s*1000))}": float(drop_g(kg, rE_ if kd == "estop" else rC_, kd, c_clamp(kg), sto=s).max())
                          for s in (0.0, 0.05, 0.10, 0.12, 0.15, 0.16)} for kd in ("estop", "comm")}
def _sto_min(kd, r, tr, lo=0.0, hi=0.15, it=30):
    if float(drop_g(kg, r, kd, c_clamp(kg), sto=lo, tr=tr).max()) <= dlim: return lo
    for _ in range(it):
        m = (lo + hi)/2
        if float(drop_g(kg, r, kd, c_clamp(kg), sto=m, tr=tr).max()) <= dlim: hi = m
        else: lo = m
    return hi
RN["sto_min_ms"] = {f"{kd}_{int(tr*1000)}": _sto_min(kd, rE_ if kd == "estop" else rC_, tr)*1000 for kd in ("estop", "comm") for tr in (0.2, 0.21)}
# STO timing window (from onset): nominal 150 ms; lower edge = earliest STO for the 210 ms catch, rounded UP to 1 ms; upper edge 160 ms
RN["sto_nom_ms"] = tsto*1000; RN["sto_hi_ms"] = 160.0
RN["sto_lo_ms"] = {kd: float(math.ceil(RN["sto_min_ms"][f"{kd}_210"])) for kd in ("estop", "comm")}
RN["sto_window_check"] = {}
for kd in ("estop", "comm"):
    r = rE_ if kd == "estop" else rC_
    for nm, s in (("lo", RN["sto_lo_ms"][kd]/1000), ("hi", RN["sto_hi_ms"]/1000)):
        RN["sto_window_check"][f"{kd}_{nm}"] = dict(sto_ms=s*1000, drop_200=float(drop_g(kg, r, kd, c_clamp(kg), sto=s).max()),
                                                   drop_210=float(drop_g(kg, r, kd, c_clamp(kg), sto=s, tr=0.21).max()),
                                                   step_arm_khi=max(0.0, Tb - r*(s - TD[kd]))*k_hi_, T09_ms=s*1000, T09_margin_ms=t_lim*1000 - s*1000)
# F2: ramp lost (logic hung, no ramp source), STO at 150 ms: drop and arm step
RN["noramp_drop"] = {kd: float(drop_g(kg, 0.0, kd, c_clamp(kg), sto=tsto).max()) for kd in ("estop", "comm")}
RN["noramp_step_arm_khi"] = Tb*k_hi_
RN["noramp_step_vs_P10"] = RN["noramp_step_arm_khi"]/RM["table"]["comm"]["sto_step_arm_khi"]
# m4: catch at 220 ms; weaker human hold (constant deficit dTh, N*m arm) that brings the drop to 10 deg
RN["drop_220"] = {kd: float(drop_g(kg, RM["rates"][kd], kd, c_clamp(kg), sto=RM["sto"][kd], tr=0.22).max()) for kd in ("estop", "comm", "emg")}
def drop_h(k, r, kind, cmd0, dTh, sto=None):
    """drop_g with the human hold reduced by dTh (N*m arm): Th = G_arm - k*T0 - dTh. Same 0.1 ms Euler."""
    k = np.atleast_1d(np.asarray(k, float)); c0 = np.broadcast_to(np.asarray(cmd0, float), k.shape)
    if sto is None and kind == "estop": sto = tsto
    td = TD[kind]; Th = G_arm - k*c0 - dTh; th = np.full_like(k, math.pi/2); w = np.zeros_like(k)
    for i in range(int(round(tr_I/dtI))):
        t = i*dtI
        T = c0 if t < td else np.maximum(c0 - r*(t - td), 0.0)
        if sto is not None and t >= sto: T = np.zeros_like(k)
        a = (k*T + Th - G_arm*np.sin(th) - bI*w)/J_I; w = w + a*dtI; th = th + w*dtI
    return np.degrees(math.pi/2 - th)
RN["drop_h_check_dTh0"] = {kd: float(drop_h(kg, RM["rates"][kd], kd, c_clamp(kg), 0.0, sto=RM["sto"][kd]).max()) for kd in ("estop", "comm", "emg")}
def _dTh10(kd, lo=0.0, hi=3.0, it=30):
    for _ in range(it):
        m = (lo + hi)/2
        if float(drop_h(kg, RM["rates"][kd], kd, c_clamp(kg), m, sto=RM["sto"][kd]).max()) <= dlim: lo = m
        else: hi = m
    return lo
RN["hold_deficit_10deg"] = {kd: _dTh10(kd) for kd in ("estop", "comm", "emg")}
RN["hold_share_khi"] = float(G_arm - k_hi_*T0dev("clamp", kH)[0])
# m1: convergence: same functions at dt 0.01 ms (k_hi, where the drop is worst)
dt_save = dtI; dtI = dt_save/10
RN["fine_dt_ms"] = dtI*1000
RN["fine_drop_200"] = {kd: float(drop_g(kH, RM["rates"][kd], kd, c_clamp(kH), sto=RM["sto"][kd])[0]) for kd in ("estop", "comm", "emg")}
RN["fine_drop_210"] = {kd: float(drop_g(kH, RM["rates"][kd], kd, c_clamp(kH), sto=RM["sto"][kd], tr=0.21)[0]) for kd in ("estop", "comm", "emg")}
def _tc_fine(kd, lo=0.20, hi=0.40, it=30):
    for _ in range(it):
        m = (lo + hi)/2
        if float(drop_g(kH, RM["rates"][kd], kd, c_clamp(kH), sto=RM["sto"][kd], tr=m)[0]) <= dlim: lo = m
        else: hi = m
    return lo*1000
RN["fine_catch_ms"] = {kd: _tc_fine(kd) for kd in ("estop", "comm", "emg")}
RN["fine_sto_min_ms"] = {f"{kd}_{int(tr*1000)}": None for kd in ("estop", "comm") for tr in (0.2, 0.21)}
for kd in ("estop", "comm"):
    for tr in (0.2, 0.21):
        lo, hi = 0.0, 0.15
        for _ in range(30):
            m = (lo + hi)/2
            if float(drop_g(kH, rE_ if kd == "estop" else rC_, kd, c_clamp(kH), sto=m, tr=tr)[0]) <= dlim: hi = m
            else: lo = m
        RN["fine_sto_min_ms"][f"{kd}_{int(tr*1000)}"] = hi*1000
dtI = dt_save
O["revN"] = RN
json.dump(O, open("benchC_rules_out.json", "w"), indent=1, default=str)
print("REVN", json.dumps(RN, indent=1, default=str))
# ===================== Rev O (FC revN final round: STO integrity residual, ratio basis, ramp-rate tolerance, converged labels) =====================
RO = {}
# F3: if STO fails, T09 on e-stop/comm falls back to the ramp alone (worst k = k_hi)
RO["T09_ramp_only_ms"] = {"estop": RM["estop_T09_ramp_only_ms"], "comm": RM["comm_T09_ramp_only_ms"]}
RO["T09_late_if_STO_fails_ms"] = {kd: v - t_lim*1000 for kd, v in RO["T09_ramp_only_ms"].items()}
RO["ramp_end_ms"] = {kd: (TD[kd] + Tb/RM["rates"][kd])*1000 for kd in ("estop", "comm")}
RO["B9_drop_if_STO_fails"] = {kd: float(drop_g(kg, RM["rates"][kd], kd, c_clamp(kg), sto=10.0).max()) for kd in ("estop", "comm")}
# m5: no-ramp step ratio vs nominal step and vs the Rev N P10 limits (early band edge)
RO["noramp_ratio_vs_nominal_comm"] = RN["noramp_step_vs_P10"]
RO["noramp_ratio_vs_P10N"] = {kd: RN["noramp_step_arm_khi"]/RN["sto_window_check"][f"{kd}_lo"]["step_arm_khi"] for kd in ("estop", "comm")}
# m6: ramp-rate tolerance. step(r, s) = (Tb - r*(s - t_det))*k_hi; P10N limit = step(20, s_lo)
stp = lambda kd, r, s: max(0.0, Tb - r*(s - TD[kd]))*k_hi_
P10N = {kd: RN["sto_window_check"][f"{kd}_lo"]["step_arm_khi"] for kd in ("estop", "comm")}
sLo = {kd: RN["sto_lo_ms"][kd]/1000 for kd in ("estop", "comm")}; sHi = RN["sto_hi_ms"]/1000
RO["slow_tol_max_at_P10N"] = {kd: 1 - (Tb - P10N[kd]/k_hi_)/(RM["rates"][kd]*(sLo[kd] - TD[kd])) for kd in ("estop", "comm")}   # = 0 by construction
RO["slow10_step"] = {kd: {"early": stp(kd, 0.9*RM["rates"][kd], sLo[kd]), "nom150": stp(kd, 0.9*RM["rates"][kd], tsto)} for kd in ("estop", "comm")}
def _fast_tol_max(kd, s, tr=0.2, lo=0.0, hi=1.0, it=30):
    for _ in range(it):
        m = (lo + hi)/2
        if float(drop_g(kg, RM["rates"][kd]*(1 + m), kd, c_clamp(kg), sto=s, tr=tr).max()) <= dlim: lo = m
        else: hi = m
    return lo
RO["fast_tol_max_B9_200"] = {kd: _fast_tol_max(kd, sLo[kd]) for kd in ("estop", "comm")}          # worst at the early edge
RO["fast_tol_max_B9_210_early"] = {kd: _fast_tol_max(kd, sLo[kd], tr=0.21) for kd in ("estop", "comm")}
RO["fast_tol_max_B9_210_nom"] = {kd: _fast_tol_max(kd, tsto, tr=0.21) for kd in ("estop", "comm")}
RO["rate_ceiling_tol"] = {"estop": RM["ceil"]["estop"]/RM["rates"]["estop"] - 1, "comm": RM["ceil"]["comm"]/RM["rates"]["comm"] - 1}
tolR = 0.05; RO["rate_tol"] = tolR
RO["rate_band"] = {kd: [RM["rates"][kd]*(1 - tolR), RM["rates"][kd]*(1 + tolR)] for kd in ("estop", "comm")}
RO["P10_limit_O"] = {kd: stp(kd, RM["rates"][kd]*(1 - tolR), sLo[kd]) for kd in ("estop", "comm")}     # slow edge x early edge
RO["P10_limit_O_vs_N_pct"] = {kd: (RO["P10_limit_O"][kd]/P10N[kd] - 1)*100 for kd in ("estop", "comm")}
RO["fast_edge_checks"] = {}
for kd in ("estop", "comm"):
    rf = RM["rates"][kd]*(1 + tolR)
    for nm, s in (("early", sLo[kd]), ("nom150", tsto), ("late", sHi)):
        RO["fast_edge_checks"][f"{kd}_{nm}"] = dict(rate=rf, sto_ms=s*1000, drop_200=float(drop_g(kg, rf, kd, c_clamp(kg), sto=s).max()),
                                                   drop_210=float(drop_g(kg, rf, kd, c_clamp(kg), sto=s, tr=0.21).max()), step=stp(kd, rf, s))
RO["slow_edge_checks"] = {}
for kd in ("estop", "comm"):
    rs = RM["rates"][kd]*(1 - tolR)
    for nm, s in (("early", sLo[kd]), ("late", sHi)):
        RO["slow_edge_checks"][f"{kd}_{nm}"] = dict(rate=rs, sto_ms=s*1000, drop_200=float(drop_g(kg, rs, kd, c_clamp(kg), sto=s).max()), step=stp(kd, rs, s))
RO["noramp_ratio_vs_P10O"] = {kd: RN["noramp_step_arm_khi"]/RO["P10_limit_O"][kd] for kd in ("estop", "comm")}
# m8 / m9: 0.01 ms Euler values at k_hi
dt_save = dtI; dtI = dt_save/10
RO["fine_drop_220"] = {kd: float(drop_g(kH, RM["rates"][kd], kd, c_clamp(kH), sto=RM["sto"][kd], tr=0.22)[0]) for kd in ("estop", "comm", "emg")}
def _dTh10_f(kd, lo=0.0, hi=3.0, it=30):
    for _ in range(it):
        m = (lo + hi)/2
        if float(drop_h(kH, RM["rates"][kd], kd, c_clamp(kH), m, sto=RM["sto"][kd])[0]) <= dlim: lo = m
        else: hi = m
    return lo
RO["fine_hold_deficit_10deg"] = {kd: _dTh10_f(kd) for kd in ("estop", "comm", "emg")}
RO["fine_comm_early_210"] = float(drop_g(kH, rC_, "comm", c_clamp(kH), sto=sLo["comm"], tr=0.21)[0])
RO["fine_estop_early_210"] = float(drop_g(kH, rE_, "estop", c_clamp(kH), sto=sLo["estop"], tr=0.21)[0])
dtI = dt_save
RO["comm_early_210_margin"] = {"euler01": dlim - RN["sto_window_check"]["comm_lo"]["drop_210"], "euler001": dlim - RO["fine_comm_early_210"]}
RO["comm_early_spare_ms"] = RN["sto_lo_ms"]["comm"] - RN["sto_min_ms"]["comm_210"]
O["revO"] = RO
json.dump(O, open("benchC_rules_out.json", "w"), indent=1, default=str)
print("REVO", json.dumps(RO, indent=1, default=str))
# ===================== Rev P (FC revO delta: H1 210 ms margin vs rate tolerance, P10 growth, k_lo STO-fail residual) =====================
RP = {}
def _rmax210(kd, s, kk=None, lo=None, hi=None, it=30):
    kk = kg if kk is None else kk; r0 = RM["rates"][kd]; lo = r0 if lo is None else lo; hi = 1.2*r0 if hi is None else hi
    if float(drop_g(kk, lo, kd, c_clamp(kk), sto=s, tr=0.21).max()) > dlim: return None
    for _ in range(it):
        m = (lo + hi)/2
        if float(drop_g(kk, m, kd, c_clamp(kk), sto=s, tr=0.21).max()) <= dlim: lo = m
        else: hi = m
    return lo
RP["rmax_210"] = {f"{kd}_{nm}": _rmax210(kd, s) for kd in ("estop", "comm") for nm, s in (("150", tsto), ("early", sLo[kd]))}
RP["rmax_210_pct"] = {key: (v/RM["rates"][key.split("_")[0]] - 1)*100 for key, v in RP["rmax_210"].items()}
dt_save = dtI; dtI = dt_save/10
RP["fine_rmax_210"] = {f"{kd}_{nm}": _rmax210(kd, s, kk=kH) for kd in ("estop", "comm") for nm, s in (("150", tsto), ("early", sLo[kd]))}
dtI = dt_save
RP["fine_rmax_210_pct"] = {key: (v/RM["rates"][key.split("_")[0]] - 1)*100 for key, v in RP["fine_rmax_210"].items()}
# fast edge 21 at 150 ms / early edge, 210 ms catch (Rev O values, restated)
RP["fast21_210"] = {f"{kd}_{nm}": RO["fast_edge_checks"][f"{kd}_{nm}"]["drop_210"] for kd in ("estop", "comm") for nm in ("early", "nom150")}
# open choice (a): e-stop fast-side tolerance +2 % (rate 20.4); effect at 150 ms and at the early edge
tolA = 0.02; rA2 = RM["rates"]["estop"]*(1 + tolA)
RP["choiceA_tol_pct"] = tolA*100; RP["choiceA_rate"] = rA2
RP["choiceA_drop_210"] = {nm: float(drop_g(kg, rA2, "estop", c_clamp(kg), sto=s, tr=0.21).max()) for nm, s in (("150", tsto), ("early", sLo["estop"]), ("late", sHi))}
RP["choiceA_drop_200_early"] = float(drop_g(kg, rA2, "estop", c_clamp(kg), sto=sLo["estop"]).max())
RP["choiceA_P10_unchanged"] = bool(RO["P10_limit_O"]["estop"] == stp("estop", RM["rates"]["estop"]*(1 - tolR), sLo["estop"]))
RP["choiceA_step_fast_edge"] = {nm: stp("estop", rA2, s) for nm, s in (("early", sLo["estop"]), ("150", tsto))}
# m2: P10 growth since Rev M (nominal step at 150 ms, 20 N*m/s)
RP["P10_growth_since_RevM_pct"] = {kd: (RO["P10_limit_O"][kd]/RM["table"][kd]["sto_step_arm_khi"] - 1)*100 for kd in ("estop", "comm")}
# optional: STO-fail residual at k_lo (ramp alone, clamp start)
kL = np.array([k_lo_])
RP["T09_ramp_only_klo_ms"] = {kd: float((TD[kd] + (T0dev("clamp", kL)[0] - Tres/k_lo_)/RM["rates"][kd])*1000) for kd in ("estop", "comm")}
RP["T09_late_klo_ms"] = {kd: v - t_lim*1000 for kd, v in RP["T09_ramp_only_klo_ms"].items()}
RP["B9_drop_if_STO_fails_klo"] = {kd: float(drop_g(kL, RM["rates"][kd], kd, c_clamp(kL), sto=10.0)[0]) for kd in ("estop", "comm")}
O["revP"] = RP
json.dump(O, open("benchC_rules_out.json", "w"), indent=1, default=str)
print("REVP", json.dumps(RP, indent=1, default=str))
# ===================== Rev Q (FC revP delta: open choice with equal fields; comm under (a); alternatives N3; 0.01 ms values) =====================
RQ = {}
def _sto_min2(kd, r, tr=0.21, lo=0.0, hi=0.20, it=30):
    for _ in range(it):
        m = (lo + hi)/2
        if float(drop_g(kg, r, kd, c_clamp(kg), sto=m, tr=tr).max()) <= dlim: hi = m
        else: lo = m
    return hi*1000
RQ["sto_min_210_ms"] = {"estop_r20.4": _sto_min2("estop", 20.4), "estop_r21": _sto_min2("estop", 21.0), "comm_r21": _sto_min2("comm", 21.0)}
RQ["comm_tol_keep_210_142_pct"] = {"euler01": RP["rmax_210_pct"]["comm_early"], "euler001": RP["fine_rmax_210_pct"]["comm_early"]}
def _opt(fast, slow, lo_ms):
    o = {"fast": fast, "slow": slow, "sto_lo_ms": lo_ms}
    for kd in ("estop", "comm"):
        sl = lo_ms[kd]/1000
        o[f"{kd}_drop200_fast_early"] = float(drop_g(kg, fast[kd], kd, c_clamp(kg), sto=sl).max())
        o[f"{kd}_drop210_fast_150"] = float(drop_g(kg, fast[kd], kd, c_clamp(kg), sto=tsto, tr=0.21).max())
        o[f"{kd}_drop210_fast_early"] = float(drop_g(kg, fast[kd], kd, c_clamp(kg), sto=sl, tr=0.21).max())
        o[f"{kd}_P10"] = stp(kd, slow[kd], sl)
        o[f"{kd}_step_fast_early"] = stp(kd, fast[kd], sl)
        o[f"{kd}_keeps210_150"] = bool(o[f"{kd}_drop210_fast_150"] <= dlim); o[f"{kd}_keeps210_early"] = bool(o[f"{kd}_drop210_fast_early"] <= dlim)
    return o
L5 = {"estop": RN["sto_lo_ms"]["estop"], "comm": RN["sto_lo_ms"]["comm"]}
tI = math.floor(RP["rmax_210_pct"]["estop_early"]*10)/10/100                 # e-stop fast side kept under the 0.1 ms early-edge limit, rounded down to 0.1 %
RQ["tol_i_pct"] = tI*100
loII = float(math.ceil(RQ["sto_min_210_ms"]["estop_r20.4"]))                # later e-stop early edge for +2 %, rounded up to 1 ms
RQ["sto_lo_ii_ms"] = loII
rIV = math.floor(min(RP["rmax_210"]["estop_early"], RP["rmax_210"]["comm_early"])/(1 + tolR))   # largest whole-number nominal whose +5 % edge keeps both early edges
RQ["nominal_iv"] = float(rIV)
RQ["opts"] = {
  "a": _opt({"estop": 20.4, "comm": 21.0}, {"estop": 19.0, "comm": 19.0}, L5),
  "b": _opt({"estop": 21.0, "comm": 21.0}, {"estop": 19.0, "comm": 19.0}, L5),
  "i": _opt({"estop": 20*(1 + tI), "comm": 21.0}, {"estop": 19.0, "comm": 19.0}, L5),
  "ii": _opt({"estop": 20.4, "comm": 21.0}, {"estop": 19.0, "comm": 19.0}, {"estop": loII, "comm": L5["comm"]}),
  "iii": _opt({"estop": 20.4, "comm": 20.4}, {"estop": 19.6, "comm": 19.6}, L5),
  "iv": _opt({"estop": rIV*(1 + tolR), "comm": rIV*(1 + tolR)}, {"estop": rIV*(1 - tolR), "comm": rIV*(1 - tolR)}, L5)}
RQ["iv_nominal_step_150"] = {kd: stp(kd, float(rIV), tsto) for kd in ("estop", "comm")}
RQ["iv_drop200_nominal"] = {kd: float(drop_g(kg, float(rIV), kd, c_clamp(kg), sto=tsto).max()) for kd in ("estop", "comm")}
RQ["iv_P10_vs_O_pct"] = {kd: (RQ["opts"]["iv"][f"{kd}_P10"]/RO["P10_limit_O"][kd] - 1)*100 for kd in ("estop", "comm")}
RQ["iii_P10_vs_O_pct"] = {kd: (RQ["opts"]["iii"][f"{kd}_P10"]/RO["P10_limit_O"][kd] - 1)*100 for kd in ("estop", "comm")}
# 0.01 ms values for option (a) e-stop (m4b)
dt_save = dtI; dtI = dt_save/10
RQ["fine_a_estop"] = {"drop210_150": float(drop_g(kH, 20.4, "estop", c_clamp(kH), sto=tsto, tr=0.21)[0]),
                      "drop210_160": float(drop_g(kH, 20.4, "estop", c_clamp(kH), sto=sHi, tr=0.21)[0]),
                      "drop210_148": float(drop_g(kH, 20.4, "estop", c_clamp(kH), sto=sLo["estop"], tr=0.21)[0]),
                      "drop200_148": float(drop_g(kH, 20.4, "estop", c_clamp(kH), sto=sLo["estop"])[0])}
dtI = dt_save
O["revQ"] = RQ
json.dump(O, open("benchC_rules_out.json", "w"), indent=1, default=str)
print("REVQ", json.dumps(RQ, indent=1, default=str))

# ---------------- Rev R (FC revQ delta Q1-Q5; text only, no design change) ----------------
RR = {}
# Q4: margin to 10 deg for every "holds" entry in the §5c table (0.1 ms Euler)
RR["margin210"] = {}
for on, ov in RQ["opts"].items():
    for kd in ("estop", "comm"):
        for pos in ("150", "early"):
            if ov[f"{kd}_keeps210_{pos}"]:
                RR["margin210"][f"{on}_{kd}_{pos}"] = 10.0 - ov[f"{kd}_drop210_fast_{pos}"]
# Q4: the two thinnest holds at 0.01 ms Euler
dt_save = dtI; dtI = dt_save/10
_ri = 20*(1 + tI); _riv = float(rIV*(1 + tolR))
RR["fine_thin"] = {
  "i_estop_early_drop": float(drop_g(kH, _ri, "estop", c_clamp(kH), sto=sLo["estop"], tr=0.21)[0]),
  "iv_comm_early_drop": float(drop_g(kH, _riv, "comm", c_clamp(kH), sto=sLo["comm"], tr=0.21)[0])}
dtI = dt_save
RR["fine_thin"]["i_estop_early_margin"] = 10.0 - RR["fine_thin"]["i_estop_early_drop"]
RR["fine_thin"]["iv_comm_early_margin"] = 10.0 - RR["fine_thin"]["iv_comm_early_drop"]
# Q5: option (ii) e-stop P10 vs option (a)/(b) P10 (Rev O limit)
RR["ii_P10_vs_O_pct"] = {kd: (RQ["opts"]["ii"][f"{kd}_P10"]/RO["P10_limit_O"][kd] - 1)*100 for kd in ("estop", "comm")}
O["revR"] = RR
json.dump(O, open("benchC_rules_out.json", "w"), indent=1, default=str)
print("REVR", json.dumps(RR, indent=1, default=str))

# ---------------- Rev S (Charlie reconfirms D-4 = (b), (iv) named backup; text only, no design change) ----------------
RS = {}
_opts = {"b": (20.0, tolR), "iv": (float(rIV), tolR)}
_sto = {kd: {"early": sLo[kd], "150": tsto, "160": sHi} for kd in ("estop", "comm")}
RS["step_grid"] = {}
for on, (nom, tl) in _opts.items():
    for kd in ("estop", "comm"):
        for rn, r in (("slow", nom*(1 - tl)), ("nom", nom), ("fast", nom*(1 + tl))):
            for sn, s in _sto[kd].items():
                RS["step_grid"][f"{on}|{kd}|{rn}|{sn}"] = stp(kd, r, s)
RS["step_rise_pct"] = {k[3:]: (RS["step_grid"][k]/RS["step_grid"]["b" + k[2:]] - 1)*100 for k in RS["step_grid"] if k.startswith("iv|")}
RS["step_rise_pct_min"] = min(RS["step_rise_pct"].values()); RS["step_rise_pct_max"] = max(RS["step_rise_pct"].values())
RS["step_rise_pct_max_at"] = max(RS["step_rise_pct"], key=RS["step_rise_pct"].get)
# P10 limit = largest step in the band = slow edge (-5 %) at the early STO edge; check that it is the max of the grid
RS["P10_is_grid_max"] = {f"{on}|{kd}": bool(abs(RS["step_grid"][f"{on}|{kd}|slow|early"] - max(v for k, v in RS["step_grid"].items() if k.startswith(f"{on}|{kd}|"))) < 1e-12)
                         for on in _opts for kd in ("estop", "comm")}
RS["P10"] = {f"{on}|{kd}": RS["step_grid"][f"{on}|{kd}|slow|early"] for on in _opts for kd in ("estop", "comm")}
# switch-trigger numbers: catch time at which the worst corner (fast edge, early STO edge) reaches 10 deg, 0.1 ms Euler
def _c10(r, kd, s, lo=0.15, hi=0.40, it=30):
    for _ in range(it):
        m = (lo + hi)/2
        if float(drop_g(kH, r, kd, c_clamp(kH), sto=s, tr=m)[0]) <= dlim: lo = m
        else: hi = m
    return lo*1000
RS["catch10_ms"] = {f"{on}|{kd}": _c10(nom*(1 + tl), kd, sLo[kd]) for on, (nom, tl) in _opts.items() for kd in ("estop", "comm")}
RS["catch10_ms_min"] = {on: min(RS["catch10_ms"][f"{on}|{kd}"] for kd in ("estop", "comm")) for on in _opts}
O["revS"] = RS
json.dump(O, open("benchC_rules_out.json", "w"), indent=1, default=str)
print("REVS", json.dumps(RS, indent=1, default=str))

# ---------------- Rev T (FC Rev S #11, #12, #20: arrest-time margin and a measurable T2; text only, no design change) ----------------
RT = {}
_dt_ms = dtI*1000
_trc = 0.21
RT["arrest"] = {}
for on, (nom, tl) in _opts.items():
    for kd in ("estop", "comm"):
        r_ = nom*(1 + tl)
        d1 = float(drop_g(kH, r_, kd, c_clamp(kH), sto=sLo[kd], tr=_trc)[0])
        d0 = float(drop_g(kH, r_, kd, c_clamp(kH), sto=sLo[kd], tr=_trc - dtI)[0])
        w_ = (d1 - d0)/dtI                                   # deg/s at the 210 ms catch (backward difference, 0.1 ms Euler)
        m_ = dlim - d1                                       # margin to 10 deg at a 210 ms catch
        RT["arrest"][f"{on}|{kd}"] = {"drop210": d1, "omega_dps": w_, "margin_deg": m_,
                                      "arrest_ms_to_use_margin": (m_/w_*1000) if m_ > 0 else None,          # arm keeps full speed for the extra time
                                      "arrest_ms_lin_decel": (2*m_/w_*1000) if m_ > 0 else None}           # linear deceleration from omega to 0
RT["window_ms"] = {"lo": RS["catch10_ms_min"]["b"], "hi": RS["catch10_ms_min"]["iv"]}
RT["window_width_ms"] = RT["window_ms"]["hi"] - RT["window_ms"]["lo"]
RT["timing_res_frac"] = 0.1                                   # assumption: timing resolution <= 1/10 of the window width
RT["timing_res_max_ms"] = RT["window_width_ms"]*RT["timing_res_frac"]
RT["timing_res_ms"] = math.floor(RT["timing_res_max_ms"]/_dt_ms)*_dt_ms   # rounded down to the 0.1 ms sim step
RT["n_trials_min"] = 10                                       # assumption: minimum trials per subject and condition; statistic = max over trials
O["revT"] = RT
json.dump(O, open("benchC_rules_out.json", "w"), indent=1, default=str)
print("REVT", json.dumps(RT, indent=1, default=str))

# ---------------- Rev U (FC Rev T minor items: T2 recompute basis 0.01 ms Euler; text only, no design change) ----------------
RU = {}
_dts = dtI; dtI = _dts/10
RU["catch10_ms_e001"] = {f"{on}|{kd}": _c10(nom*(1 + tl), kd, sLo[kd]) for on, (nom, tl) in _opts.items() for kd in ("estop", "comm")}
dtI = _dts
RU["catch10_ms_min_e001"] = {on: min(RU["catch10_ms_e001"][f"{on}|{kd}"] for kd in ("estop", "comm")) for on in _opts}
RU["window_e001_ms"] = {"lo": RU["catch10_ms_min_e001"]["b"], "hi": RU["catch10_ms_min_e001"]["iv"]}
RU["window_e001_width_ms"] = RU["window_e001_ms"]["hi"] - RU["window_e001_ms"]["lo"]
RU["shift_vs_e01_ms"] = {k: RU["catch10_ms_e001"][k] - RS["catch10_ms"][k] for k in RS["catch10_ms"]}
O["revU"] = RU
json.dump(O, open("benchC_rules_out.json", "w"), indent=1, default=str)
print("REVU", json.dumps(RU, indent=1, default=str))
