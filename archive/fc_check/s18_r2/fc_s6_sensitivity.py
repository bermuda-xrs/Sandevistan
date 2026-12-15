"""FC: per-subject Spearman/Kendall + Holm(12) across pipeline variants, trial1-vs-trial2 reference per variant."""
import itertools, json, numpy as np
from scipy import stats
import fc_s18_analysis as A
out = {}
days = np.arange(2, 12)
for filt, agg, ta, z in itertools.product(("c", "z", "c_lr"), ("rms", "median"), ("median", "mean"), ("ref", "window", "none")):
    V = dict(filt=filt, agg=agg, chan="all_both_days", z=z, bw=1.0, unb=True, task_agg=ta, do_auc=False)
    res, S = A.run(V, "s6")
    ps, rows = [], {}
    for m in ("rms_dlog", "mmd2"):
        for s in range(1, 7):
            y = [res["vs_day1"][(s, d)][m] for d in days]; r, p = stats.spearmanr(days, y); kt = stats.kendalltau(days, y)
            rows[f"S{s}_{m}"] = dict(rho=round(float(r), 3), p=round(float(p), 4), tau=round(float(kt.statistic), 3), p_mk=round(float(kt.pvalue), 4), median=round(float(np.median(y)), 4)); ps.append(p)
    hol = A.holm(np.array(ps)); 
    for k, h in zip(rows, hol): rows[k]["holm12"] = round(float(h), 4)
    out["|".join(map(str, V.values()))] = dict(trend=rows, floor=S["floor_rms_dlog"], trial12=S.get("trial12_rms_dlog"), trial12_mmd2=S.get("trial12_mmd2"),
        vs_day1=S["vs_day1_rms_dlog"], vs_day1_mmd2=S["vs_day1_mmd2"], floor_mmd2=S["floor_mmd2"], le_floor_med=S["n_subjectdays_le_pooled_floor_median"], le_floor_max=S["n_subjectdays_le_floor_max"],
        le_own=sum(S["per_subject"][s]["n_days_le_own_floor"] for s in range(1, 7)),
        le_trial12_own=sum(sum(x <= res["trial12"][s]["rms_dlog"] for x in S["per_subject"][s]["rms_series"]) for s in res["trial12"]),
        trial12_per_subj={s: round(res["trial12"][s]["rms_dlog"], 4) for s in res["trial12"]})
import os
json.dump(out, open(os.environ.get("FC_OUTDIR", "fc_out") + "/fc_s6_sensitivity.json", "w"), indent=1, default=float)
for k, v in out.items():
    t = v["trend"]
    print(k, "S6 rms rho/p/holm", t["S6_rms_dlog"]["rho"], t["S6_rms_dlog"]["p"], t["S6_rms_dlog"]["holm12"], "| S6 mmd2", t["S6_mmd2"]["rho"], t["S6_mmd2"]["holm12"],
          "| medians", [t[f"S{s}_rms_dlog"]["median"] for s in range(1, 7)], "| floor", round(v["floor"]["median"], 4), "t12", round(v["trial12"]["median"], 4), "vsd1", round(v["vs_day1"]["median"], 4),
          "le_med", v["le_floor_med"], "le_max", v["le_floor_max"], "le_own", v["le_own"], "le_t12own", v["le_trial12_own"], "mmd2 vs/fl/t12", round(v["vs_day1_mmd2"]["median"],3), round(v["floor_mmd2"]["median"],3), round(v["trial12_mmd2"]["median"],3))
