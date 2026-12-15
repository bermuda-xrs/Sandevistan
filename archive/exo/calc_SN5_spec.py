"""S-N5 required-spec sheet (no part picks): limits every must-have part has to meet, from Rev B1 params."""
import math, numpy as np
import calc_SN5 as S
P, P0, R0 = S.P, S.P0, S.R0; R = S.compute(P)
need, cap, Tcl = R["As_need"], R["cap"], R["T_cl_lim"]
Vmin, Vmax = R["V_min"], R0["V_max"].m_as("V")
w = P["w_bd_max"].m_as("rad/s"); wdeg = P["w_bd_max"].m_as("deg/s")
th, wv, al, _ = S.minjerk(P); J, Mr = S.arm_model(P, True)
Tc = P0["assist_frac"]*(J*al + Mr*9.80665*np.sin(th))
O = dict(need=need, cap=cap, Tcl=Tcl, Vmin=Vmin, Vmax=Vmax, w_req=wdeg,
         Ke_max=Vmin/w,                                   # joint-side V*s/rad = N*m/A, onset >= w_req at V_min
         I_at_Kemax=need/(Vmin/w),                          # current to hit need at that Ke, eta=1 (lower bound)
         T_rms=float(np.sqrt(np.mean(Tc**2))), T_pk_cycle=float(np.max(np.abs(Tc))),
         lim_center=(need+Tcl)/2, lim_tol_total=(Tcl-need)/(Tcl+need),   # all-in +/- band (cal+drift+temp+breakaway)
         k=P["k_ratio"], k100=S.k100_, arm_op=P["T_arm_op"].m_as("N*m"), arm_hard=P["T_arm_hard"].m_as("N*m"),
         i_tol=P["i_tol"], d_shaft_min=7.227, m_arm_budget=1.5, rom=(P["rom_hard_lo"].m_as("deg"), P["rom_hard_hi"].m_as("deg")),
         t_sto=P["t_sto"].m_as("ms"))
for k_, v in O.items(): print(k_, v)
# ---- Rev: output-shaft actuator spec + F10 reference check
import calc_revC as C
wv_abs = np.abs(wv); i_pk = int(np.argmax(np.abs(Tc)))
O2 = dict(w_at_Tpk=math.degrees(wv_abs[i_pk]), w_pk_cycle=math.degrees(float(wv_abs.max())),
          P_mech_pk=float(np.max(np.abs(Tc*wv))))
N_C, eb = C.R0["N"] if hasattr(C, "R0") else None, C.P["eta_back"]
O2["Tf_out_max"] = (C.R["Tf_spec_max"]*C.R["N"]/eb).m_as("N*m")
O2["m_act_alloc"] = C.R["mass_items"]["motor"] + C.R["mass_items"]["gearbox"]
for k_, v in O2.items(): print(k_, v)
REF = {  # Researchy F10, CubeMars pages: Kt motor-side, N, rated/peak N*m, mass kg, backdrive N*m
 "AK80-9 V3.0": (0.095, 9, 9, 22, 0.490, 0.51),
 "AK80-9 KV100 (older)": (0.105, 9, 9, 18, 0.485, 0.51),
 "AK70-10 KV100": (0.123, 10, 8.3, 24.8, 0.621, 0.48)}
for nm, (kt, n, tr, tp, m, bd) in REF.items():
    ktn = kt*n; w0 = math.degrees(Vmin/ktn)
    print(nm, dict(KtN=round(ktn,4), w_onset18=round(w0,1), speed_ok=w0 >= wdeg, rated_ok=tr >= O["T_rms"],
          peak_ok=tp >= need, mass_ok=m <= O2["m_act_alloc"], bd_ok=(bd <= O2["Tf_out_max"]) if O2["Tf_out_max"] else None))
