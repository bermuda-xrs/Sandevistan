"""S-N5 Rev B add-on: (1) Innovator 1.985 A option on Rev B chain, (2) sec 3.5e 30:1 vs QDD on Researchy datasheet values."""
import math, numpy as np, pint
import calc_SN5 as S
u = pint.UnitRegistry(); Q = u.Quantity
P = S.P; P0 = S.P0; R0 = S.R0
R = S.compute(P)
Kt = P0["Kt"].m_as("N*m/A"); N = R0["N"]; eta = R0["eta"]; ebd = P["eta_bd"]; tl = P["i_tol"]; k = P["k_ratio"]
need = R["As_need"]; Rw = P0["R_ll"].m_as("ohm")
O = {}
# ---- (1) Innovator 1.985 A
I = 1.985
O["I_in"] = I
O["in_fwd_min"] = Kt*I*(1-tl)*N*eta; O["in_fwd_nom"] = Kt*I*N*eta; O["in_fwd_max"] = Kt*I*(1+tl)*N*eta
O["in_fwd_margin"] = O["in_fwd_min"]/need - 1
O["in_stall_j"] = Kt*I*(1+tl)*N/ebd; O["in_stall_arm"] = O["in_stall_j"]*k; O["in_stall_arm100"] = O["in_stall_j"]*S.k100_ if hasattr(S,"k100_") else None
O["cl_fwd_min"] = R["cl_fwd_min_j"]; O["cl_fwd_max"] = R["cl_fwd_max_j"]; O["cl_bd_max"] = R["cl_bd_max_j"]
O["in_eff_fwd_min"] = min(O["in_fwd_min"], R["cl_fwd_min_j"])
lf = O["in_eff_fwd_min"]; lb = min(Kt*I*(1-tl)*N/ebd, R["cl_bd_max_j"])
O["in_clip"] = S.replay_normal(P, R["E_max"], (lf, lb))["clip_hw"]
O["in_clip_nocl"] = S.replay_normal(P, R["E_max"], (O["in_fwd_min"], Kt*I*(1-tl)*N/ebd))["clip_hw"]
# does the clutch slip in normal use? fraction of assist samples with |Tc| above clutch min
th, w, al, _ = S.minjerk(P); J, Mr = S.arm_model(P, True)
Tc = P0["assist_frac"]*(J*al + Mr*9.80665*np.sin(th))
O["slip_frac_clmin"] = float(np.mean(np.abs(Tc) > R["cl_fwd_min_j"]))
O["slip_frac_clnom"] = float(np.mean(np.abs(Tc) > R["cl_nom_j"]))
O["Tc_peak"] = float(np.max(np.abs(Tc)))
O["motor_over_clmin"] = O["in_fwd_max"] > R["cl_fwd_min_j"]
O["stall_over_cap"] = O["in_stall_j"] > R["cap"]     # current limit alone no longer bounds back-drive
O["I_for_need"] = need/(Kt*N*eta*(1-tl))            # lowest limit with fwd min >= need, Rev B chain
# ---- (2) sec 3.5e side table, Researchy inputs (Kt motor-side, R phase-phase), each check at its own worst-case Kt*N
V = {"min": R["V_min"], "nom": R0["V_bus"].m_as("V"), "max": R0["V_max"].m_as("V")}
w_sport = P["w_bd_max"].m_as("deg/s")
KtN_lo_ratio = (18/22.3)/(0.105*9)     # AK80-9 peak-torque/peak-current Kt*N over listed Kt*N; applied to all three (ASSUMED same spread)
eta_q_lo = 0.90                        # ASSUMED QDD gear efficiency, pessimistic end of 0.90-0.98 sweep
A = {
 "AK80-9 KV100": dict(Kt=0.105, N=9, R=0.170, Vr="48", Vr_v=[48], Tpk=18, Trat=9, Irat=10.3),
 "AK70-10":      dict(Kt=0.095, N=10, R=0.272, Vr="24/48", Vr_v=[24, 48], Tpk=24.8, Trat=8.3, Irat=8.8),
 "AK60-6 V1.1":  dict(Kt=0.078, N=6, R=0.202, Vr="24", Vr_v=[24], Tpk=9, Trat=3, Irat=6.5),
}
for nm, a in A.items():
    hi = a["Kt"]*a["N"]; lo = hi*KtN_lo_ratio; a["KtN_hi"] = hi; a["KtN_lo"] = lo
    for vn, v in V.items(): a[f"w_{vn}"] = math.degrees(v/hi)          # onset worst at highest Kt*N
    a["sport_margin_min"] = a["w_min"]/w_sport - 1
    a["b_ps"] = hi**2/a["R"]                                             # same convention as Rev C (Kt*N)^2/R_ll; worst at highest Kt*N
    a["I_need"] = need/(lo*eta_q_lo)                                     # worst at lowest Kt*N and eta
    a["I_need_best"] = need/(hi*0.98)
    a["T_ok"] = need <= a["Trat"]; a["I_ok"] = a["I_need"] <= a["Irat"]
    a["need_T_frac"] = need/a["Trat"]; a["need_I_frac"] = a["I_need"]/a["Irat"]
    a["bus_ok"] = all(V["max"] <= vr for vr in a["Vr_v"][:1]) or 24 in a["Vr_v"] and V["max"] <= 24
    a["Vmax_over_24"] = V["max"]/24 - 1; a["Vnom_over_rated"] = V["nom"]/max(a["Vr_v"]) 
    a["pk_over_cap"] = a["Tpk"]/R["cap"]; a["clutch_needed"] = a["Tpk"] > R["cap"]
RC = dict(KtN=Kt*N, w=[math.degrees(v/(Kt*N)) for v in V.values()], b=(Kt*N)**2/Rw, I=need/(Kt*N*eta))
RC["sport_margin_min"] = RC["w"][0]/w_sport - 1
O["A"] = A; O["RC"] = RC; O["KtN_lo_ratio"] = KtN_lo_ratio
if __name__ == "__main__":
    for kk, vv in O.items():
        if kk != "A": print(kk, vv)
    for nm, a in A.items(): print(nm, {kk: (round(float(vv),4) if isinstance(vv,(float,np.floating)) else vv) for kk, vv in a.items()})
    print("RC", RC, "lo_ratio", KtN_lo_ratio)
    print({kk: R[kk] for kk in R if kk.startswith(("arm100_mis","j_mis","ecb_arm100"))}, R["vcap_assist_na"], R["chk"].get("vcap_assist"))
    print("need", need, "cap", R["cap"], "w_sport", w_sport, "V", V, "eta", eta)
