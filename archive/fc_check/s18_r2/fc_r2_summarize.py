"""FC r2: compact summary of FC independent results (200 Hz primary and len-rule variant)."""
import json, sys, numpy as np
for d in ("fc_out", "fc_out_len"):
    R = json.load(open(f"{d}/fc_results.json")); P = R["primary"]
    print("=====", d, "PRIMARY = c_lr|window-median|all_both_days|ref-z|bw1|unbiased|task-mean")
    for k in ("vs_day1_rms_dlog", "vs_day1_mmd2", "vs_day1_auc", "vs_prev_rms_dlog", "vs_prev_mmd2", "vs_prev_auc", "floor_rms_dlog", "floor_mmd2", "floor_auc", "trial12_rms_dlog", "trial12_mmd2"):
        v = P[k]; print(f"  {k}: {v['median']:.4f} [{v['min']:.4f}-{v['max']:.4f}] n={v['n']}")
    print("  ratios rms vs A %.3f vs B %.3f ; mmd vs A %.2f vs B %.2f" % (P["vs_day1_rms_dlog"]["median"] / P["floor_rms_dlog"]["median"], P["vs_day1_rms_dlog"]["median"] / P["trial12_rms_dlog"]["median"],
          P["vs_day1_mmd2"]["median"] / P["floor_mmd2"]["median"], P["vs_day1_mmd2"]["median"] / P["trial12_mmd2"]["median"]))
    for k in ("n_subjectdays_le_pooled_floor_median", "n_subjectdays_le_floor_max", "n_subjectdays_le_own_trial12", "subject_level_median_of_medians_rms_dlog", "trial12_per_subject_rms_dlog", "floor_per_subject_rms_dlog"):
        print("  ", k, P.get(k))
    print("   le_own_floor", sum(P["per_subject"][s]["n_days_le_own_floor"] for s in P["per_subject"]))
    print("   per-subject medians", {s: round(v["median_rms_dlog"], 4) for s, v in P["per_subject"].items()})
    print("   S6 series", P["per_subject"]["6"]["rms_series"])
    t = R["trend"]; print("   trend rms", {s: (round(v["rho"], 3), round(v["p_asym"], 4), round(v["mk_p"], 4)) for s, v in t["rms"].items()})
    print("   trend mmd2", {s: (round(v["rho"], 3), round(v["p_asym"], 4)) for s, v in t["mmd2"].items()}); print("   holm12", t["holm12"])
    print("   power", R["power"]); print("   auc_mean_of_folds", R["auc_mean_of_folds"])
    f = R["force"]; print("   force n_gt10", f["n_gt10"], "n_rows", f["n_rows"], "s6 matched", f["s6_matched_rows"], round(f["s6_matched_rows_median_rms_dlog"], 4), "s6_d11_t2", f["s6_day11_task2"])
    ks = [k for k in R["sweep"] if k.startswith("kernel")]
    rA, rB = [], []
    for k in ks:
        v = R["sweep"][k]; a = v["vs_day1_mmd2"]["median"]; fa = v["floor_mmd2"]["median"]; fb = v["trial12_mmd2"]["median"]; rA.append(a / fa); rB.append(a / fb)
        print(f"   {k}: vsD1 {a:.3f} A {fa:.3f} B {fb:.3f} ratioA {a/fa:.2f} ratioB {a/fb:.2f} S6 rho {v['S6_spearman_mmd2'][0]:.2f} p {v['S6_spearman_mmd2'][1]:.3f}")
    print("   kernel grid ratio vs A %.1f-%.1f, vs B %.1f-%.1f" % (min(rA), max(rA), min(rB), max(rB)))
    sw = {k: v for k, v in R["sweep"].items() if "vs_day1_rms_dlog" in v and "trial12_rms_dlog" in v}
    rat = [v["vs_day1_rms_dlog"]["median"] / v["trial12_rms_dlog"]["median"] for v in sw.values()]
    print("   sweep(48) vsD1 %.4f-%.4f floorA %.4f-%.4f B %.4f-%.4f ratio vsD1/B %.2f-%.2f le_own_B %d-%d le_own_floor %d-%d subjlevel %.4f-%.4f" % (
        min(v["vs_day1_rms_dlog"]["median"] for v in sw.values()), max(v["vs_day1_rms_dlog"]["median"] for v in sw.values()),
        min(v["floor_rms_dlog"]["median"] for v in sw.values()), max(v["floor_rms_dlog"]["median"] for v in sw.values()),
        min(v["trial12_rms_dlog"]["median"] for v in sw.values()), max(v["trial12_rms_dlog"]["median"] for v in sw.values()), min(rat), max(rat),
        min(v["n_subjectdays_le_own_trial12"] for v in sw.values()), max(v["n_subjectdays_le_own_trial12"] for v in sw.values()),
        min(v["le_own_floor"] for v in sw.values()), max(v["le_own_floor"] for v in sw.values()),
        min(v["subject_level_median_of_medians_rms_dlog"] for v in sw.values()), max(v["subject_level_median_of_medians_rms_dlog"] for v in sw.values())))
