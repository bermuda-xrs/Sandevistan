"""Own drop solver (ba15_numcheck.crossing) vs HE's shipped 117 cells. SYNTHETIC. Report-only check."""
import sys, json
sys.path.insert(0, "/workspace/sv-ba15/scripts"); import ba15_numcheck as b
H = json.load(open("/workspace/exo/BA15_testplan_out.json")); d = {"t10": 0.0, "w10": 0.0, "t_stop": 0.0}
for c in H["cells"].values():
    a = (c["path"], c["rate"], c["sto"], c["hold"])
    t, w = b.crossing(*a); ts, _ = b.crossing(*a, ang=15.0)
    for k, v in (("t10", t), ("w10", w), ("t_stop", ts)): d[k] = max(d[k], abs(v - c[k]))
fc = H["stat"]; R = b.compute()
out = dict(SYNTHETIC=True, n_cells=len(H["cells"]), max_abs_diff=d, HE_subjects=fc["subjects"], own_subjects=R["stat"]["range_he"],
           HE_n_allow=fc["n_allow"]["0.05"], own_n=[R["stat"][k] for k in ("n0", "n1", "n2")], HE_P_fc_h1=fc["P_fc_h1_range"],
           own=[R["syn"]["fc_p_lo"], R["syn"]["fc_p_hi"]], HE_P_pass=fc["P_pass_zero_plan_fc"], own_P_pass=(1 - R["syn"]["fc_p_lo"])**59)
json.dump(out, open("compare_HE_out.json", "w"), indent=1); print(json.dumps(out, indent=1))
