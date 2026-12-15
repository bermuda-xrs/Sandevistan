"""Own solver and numcheck vs HE's shipped JSON: all 117 cells and every new number. SYNTHETIC. Report-only."""
import sys, json
sys.path.insert(0, "/workspace/sv-ba15/scripts"); import ba15_numcheck as b
H = json.load(open("/workspace/exo/BA15_testplan_out.json")); R = b.compute(); hw = R["syn"]["hw"]
grid = b.build_grid(); A = b.arm(); d = dict(t10=0.0, w10=0.0, t_stop=0.0, w_stop=0.0, drop200=0.0, w200=0.0)
for key, v in grid.items():
    o, p, r, s, hf = key
    c = H["cells"][f"{o}|{p}|{'-5%' if r < (b.RATE[o][p]) else ('+5%' if r > b.RATE[o][p] else 'nom')}|{None if s is None else int(s)}|{hf}"]
    assert abs(c["rate"] - r) < 1e-9
    for k in d: d[k] = max(d[k], abs(v[k] - c[k]))
pairs = {  # name: (mine, HE)
 "margin_ms": (hw["budget"]["margin_ms"], H["meas"]["margin_min_ms"]), "budget_ms": (hw["budget"]["budget_ms"], H["meas"]["budget_ms"]),
 "fs_min_khz": (hw["budget"]["fs_min_khz"], H["meas"]["f_s_min_kHz"]), "fs_khz": (hw["budget"]["fs_khz"], H["meas"]["f_s_kHz"]),
 "trigger": (hw["budget"]["trigger_ms"], H["meas"]["trigger_jitter_max_ms"]), "release": (hw["budget"]["release_ms"], H["meas"]["release_skew_max_ms"]),
 "enc_lat": (hw["budget"]["enc_lat_ms"], H["meas"]["enc_latency_max_ms"]), "ang_max": (hw["budget"]["ang_max_deg"], H["meas"]["angle_res_max_deg"]),
 "bits": (hw["budget"]["bits"], H["meas"]["enc_bits"]), "u_t": (hw["budget"]["u_t_ms"], H["pf"]["U_t_ms"]),
 "t10_min_pass": (hw["budget"]["t10_min_pass_ms"], H["pf"]["t10_min_pass_ms"]), "d200_max": (hw["budget"]["drop200_max_pass_deg"], H["pf"]["drop200_max_pass_deg"]),
 "ang_unc": (hw["budget"]["ang_unc_deg"], H["pf"]["ang_unc_deg"]), "dummy_drops": (hw["matrix"]["drops"], H["stat"]["dummy_drops"]),
 "dummy_hours": (hw["matrix"]["hours"], H["stat"]["dummy_hours"]), "E_ff_total": (hw["rig"]["E_ff_total"], H["energy"]["freefall_total_J"]),
 "E_cap_total": (hw["rig"]["E_cap_total"], H["energy"]["drive_ext_total_J"]), "T_abs_ideal": (hw["rig"]["T_abs_ideal"], H["energy"]["T_abs_ideal_Nm"]),
 "T_abs_peak": (hw["rig"]["T_abs_peak"], H["energy"]["T_abs_peak_Nm"]), "F_abs_peak": (hw["rig"]["F_abs_peak"], H["energy"]["F_abs_peak_N"]),
 "E_up": (hw["rig"]["E_up"], H["energy"]["runaway_up_J"]), "w_up": (hw["rig"]["w_up"], H["energy"]["w_runaway_up"]),
 "ff_stop_ms": (hw["rig"]["ff_stop_ms"], H["freefall"]["t_stop"]), "ff_w": (hw["rig"]["ff_stop_w"], H["freefall"]["w_stop"]),
 "trip": (hw["rig"]["trip_Nm"], H["energy"]["trip_Nm"]), "r_guard": (hw["rig"]["r_guard"], H["geo"]["r_guard"]), "sweep_mm": (hw["rig"]["sweep_mm"], H["geo"]["tip_arc_sweep_mm"]),
 "flip_J": (hw["flip"]["J"], H["flip_points"]["estop_b|h0.0"]["J_mult"]), "flip_mass": (hw["flip"]["mass"], H["flip_points"]["estop_b|h0.0"]["dummy_mass_mult_fixedhold"]),
 "flip_T0": (hw["flip"]["T0"], H["flip_points"]["estop_b|h0.0"]["T0_mult_fixedhold"]), "flip_k": (hw["flip"]["k"], H["flip_points"]["estop_b|h0.0"]["k_mult"]),
 "flip_offset": (hw["flip"]["offset"], H["flip_points"]["estop_b|h0.0"]["hold_deficit_Nm"]),
 "cal_Nm": (hw["cal"]["net_torque_Nm"], H["meas"]["net_torque_acc_Nm"]), "cal_G": (hw["cal"]["G_pct"], H["meas"]["G_tol_pct"]),
 "cal_J": (hw["cal"]["J_pct"], H["meas"]["J_tol_pct"]), "cal_k": (hw["cal"]["k_pct"], H["meas"]["k_tol_pct"])}
rel = {k: abs(a - c) / max(abs(c), 1e-30) for k, (a, c) in pairs.items()}
out = dict(SYNTHETIC=True, n_cells=len(grid), max_abs_diff_cells=d, max_rel_diff_new_numbers=max(rel.values()),
           worst_key=max(rel, key=rel.get), pairs={k: dict(mine=a, he=c) for k, (a, c) in pairs.items()})
json.dump(out, open("compare_HE_fix1_out.json", "w"), indent=1); print(json.dumps({k: out[k] for k in out if k != "pairs"}, indent=1))
