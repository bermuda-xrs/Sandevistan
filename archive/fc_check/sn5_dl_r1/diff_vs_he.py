import json, re
R = json.load(open("src_he/SN5_DailyLiving_RevA_out.json"))["R"]
S = json.load(open("src_he/SN5_DailyLiving_RevA_out.json"))["SOLVE"]
mine = {"need": 8.0557, "Mr": 1.050008, "J": 0.333137, "T_g": 10.2971, "T_in": 5.8143, "prof_need": 7.9731, "prof_P": 19.15, "P_out": 25.31,
        "span_allow_felt": 0.8557, "span_allow_peak": 1.0696, "lim_k_min": 1.5649, "clamp_k_min": 1.2778, "lo_req": 8.458, "hi_req": 9.349,
        "cl_req": 10.359, "felt_hi_khi": 14.829, "felt_cl_khi": 16.431, "Tm_need": 0.3182, "Tm_SF": 3.143, "spd_SF": 1.0236, "w_avail": 1461.3,
        "w_m": 1427.6, "R_hot": 0.8476, "derate": 0.9220, "therm_SF": 1.608, "stall_j": 25.65, "T_sh": 10.359, "P_in": 38.18, "dk_wc": 0.0352}
ms = {"assist_felt": 0.49654, "pay_felt": 1.9800, "a_felt": 980.84, "assist_fixed_felt": 0.2697, "assist_fixed_peak": 0.3043,
      "assist_perk_felt": 0.4279, "assist_perk_peak": 0.4827, "pay_fixed_peak": 0.8679, "pay_perk_peak": 1.8998, "w_speed": 153.54, "Kt_speed": 0.0820}
out = []
for d, src in ((mine, R), (ms, S)):
    for k, v in d.items():
        he = src[k]; he = he if isinstance(he, (int, float)) else float(he)
        rel = abs(he - v)/max(abs(v), 1e-12); out.append("%-18s FC %-10g HE %-12.6g rel %.1e %s" % (k, v, he, rel, "OK" if rel < 2e-3 else "DIFF"))
open("diff_vs_he.txt", "w").write("\n".join(out) + "\n"); print("\n".join(out))
