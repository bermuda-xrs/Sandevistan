"""Bench Rev C rule check (Seren 2026-11-15): Rule A shoulder-load budget, Rule B 70 N x cuff distance torque cap.
All numbers here come from this script. Imports calc_revC (geometry, mass items) and calc_SN5 (torque chain)."""
import copy, json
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
def budget(Lua):
    M_sh = (m_ref*g*(Lua + com_frac*L_fa)).to("N*m"); M_el = (m_ref*g*com_frac*L_fa).to("N*m")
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
def max_lim(act_m, pos, xact, Lua):
    Mlim, _ = budget(Lua); _, Msh_nolim, _ = case(act_m, Q(0, "kg"), pos, xact, Lua)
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
