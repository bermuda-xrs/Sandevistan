"""Bench procedure pass/abort numbers, pulled from calc_SN5 + spec scripts so they can't drift."""
import calc_SN5 as S, calc_SN5_spec as SP
R = S.compute(S.P)
out = dict(Ts_min=R["Ts_min"], Ts_max=R["Ts_max"], ecb_min=R["ecb_min"], ecs_floor=R["ecs_floor"],
           T_cl_lim=R["T_cl_lim"], need=R["n_Tc_max"], cap=R["cap"], I_slip_max=R["I_slip_max"],
           P_slip_700=R["P_slip_700"], emg_off=R["f_emg_t_off_cap"])
for k, v in out.items(): print(k, v)
