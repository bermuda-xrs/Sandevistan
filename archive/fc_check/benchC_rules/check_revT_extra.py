"""FC Rev T extras (2026-11-19 KST): #12 arrest recompute on HE's basis and FC's basis; #11 T2 window, resolution.
Reads FC's own fc_out_5c_compare_revT.json (rerun of check_5c_compare_revS.py). HE's json is read only for comparison."""
import json
F = json.load(open("/workspace/fc_check/benchC_rules/fc_out_5c_compare_revT.json"))
HE = json.load(open("/tmp/authA19/benchC_rules_out.json"))["revT"]
M, W, C, RS = F["margin210"], F["w_at_catch_degps"], F["catch10"], F["revS_fc"]
E = {}
# arrest model: constant (linear) deceleration from catch speed w to 0 over t_a -> extra angle = |w| t_a / 2 -> t_a = 2 m / |w|
for kd, s in (("comm", "142"), ("estop", "148")):
    w = abs(W[f"iv|{kd}|0.21"])
    E[kd] = dict(w_dop_degps=w, m_eul=M[f"iv|{kd}|{s}"]["eul_0p1ms"], m_dop=M[f"iv|{kd}|{s}"]["DOP853"],
                 ta_ms_eul_margin=2*M[f"iv|{kd}|{s}"]["eul_0p1ms"]/w*1e3, ta_ms_dop=2*M[f"iv|{kd}|{s}"]["DOP853"]/w*1e3,
                 ta_ms_fullspeed_dop=M[f"iv|{kd}|{s}"]["DOP853"]/w*1e3,
                 HE_w=HE["arrest"][f"iv|{kd}"]["omega_dps"], HE_m=HE["arrest"][f"iv|{kd}"]["margin_deg"], HE_ta=HE["arrest"][f"iv|{kd}"]["arrest_ms_lin_decel"])
E["window_eul"] = RS["T2_window_eul"]; E["window_dop"] = RS["T2_window_DOP853"]
E["eul_minus_dop_ms"] = [RS["T2_window_eul"][0] - RS["T2_window_DOP853"][0], RS["T2_window_eul"][1] - RS["T2_window_DOP853"][1]]
E["res_0p1_over_width"] = {"eul": 0.1/(RS["T2_window_eul"][1] - RS["T2_window_eul"][0]), "dop": 0.1/RS["T2_width_ms_DOP853"]}
E["dtc_per_10pct"] = RS["dtc_per_10pct_Th_ms"]
E["he_window"] = HE["window_ms"]
print(json.dumps(E, indent=1)); json.dump(E, open("/workspace/fc_check/benchC_rules/fc_out_revT_extra.json", "w"), indent=1)
