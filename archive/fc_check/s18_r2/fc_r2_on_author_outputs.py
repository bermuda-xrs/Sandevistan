"""FC r2: recompute every new number in REPORT_revised.md from the author's own revised outputs (per_day.csv, per_task.csv),
with FC code (no author code). Also checks s19 primary outputs == s18 outputs (minus the new trial1_vs_trial2 rows)."""
import csv, json, sys, numpy as np
from scipy import stats
D = sys.argv[1] if len(sys.argv) > 1 else "src/s19/results/cemhsey"
rd = lambda p: [{k: (v if k == "kind" else float(v)) for k, v in r.items()} for r in csv.DictReader(open(p))]
PD, PT = rd(f"{D}/per_day.csv"), rd(f"{D}/per_task.csv")
out = {}
# s18 equality
s18d = open("/workspace/fc_check/s18_r1/src/results_copy/cemhsey/per_day.csv").read().splitlines()
s19d = [l for l in open(f"{D}/per_day.csv").read().splitlines() if ",trial1_vs_trial2," not in l]
s18t = open("/workspace/fc_check/s18_r1/src/results_copy/cemhsey/per_task.csv").read().splitlines()
s19t = [l for l in open(f"{D}/per_task.csv").read().splitlines() if ",trial1_vs_trial2," not in l]
out["per_day_equal_s18_minus_trial2"] = s18d == s19d; out["per_task_equal_s18_minus_trial2"] = s18t == s19t
sel = lambda L, kind, **kw: [r for r in L if r["kind"] == kind and all(r[k] == v for k, v in kw.items())]
A = lambda L, m: np.array([r[m] for r in L])
def summ(x): x = np.asarray(x); return [round(float(np.median(x)), 4), round(float(x.min()), 4), round(float(x.max()), 4)]
fl = {int(r["subject"]): r for r in sel(PD, "within_trial_halves")}; tb = {int(r["subject"]): r for r in sel(PD, "trial1_vs_trial2")}
v = sel(PD, "vs_day1")
for nm, L in (("floorA", list(fl.values())), ("refB", list(tb.values())), ("vs_day1", v), ("vs_prev", sel(PD, "vs_prev_day"))):
    out[nm] = {m: summ(A(L, m)) for m in ("rms_dlog", "mmd2", "map_r", "auc")} | {"n": len(L)}
out["refB_per_subject"] = {s: round(r["rms_dlog"], 4) for s, r in tb.items()}; out["floorA_per_subject"] = {s: round(r["rms_dlog"], 4) for s, r in fl.items()}
out["refB_n_tasks"] = {s: int(r["n_tasks"]) for s, r in tb.items()}
x = A(v, "rms_dlog"); fA = np.median(A(list(fl.values()), "rms_dlog")); fB = np.median(A(list(tb.values()), "rms_dlog"))
out["ratios"] = dict(rms_vs_A=float(np.median(x) / fA), rms_vs_B=float(np.median(x) / fB), mmd_vs_A=float(np.median(A(v, "mmd2")) / np.median(A(list(fl.values()), "mmd2"))),
                     mmd_vs_B=float(np.median(A(v, "mmd2")) / np.median(A(list(tb.values()), "mmd2"))))
out["counts"] = dict(le_pooled_floorA_median=int((x <= fA).sum()), le_max_floorA=int((x <= max(r["rms_dlog"] for r in fl.values())).sum()),
    le_own_floorA=[(int(r["subject"]), int(r["day"])) for r in v if r["rms_dlog"] <= fl[int(r["subject"])]["rms_dlog"]],
    le_own_refB=[(int(r["subject"]), int(r["day"])) for r in v if r["rms_dlog"] <= tb[int(r["subject"])]["rms_dlog"]],
    mmd_le_max_floorA=int((A(v, "mmd2") <= max(r["mmd2"] for r in fl.values())).sum()), mmd_le_max_refB=int((A(v, "mmd2") <= max(r["mmd2"] for r in tb.values())).sum()))
med = {s: float(np.median([r["rms_dlog"] for r in v if r["subject"] == s])) for s in range(1, 7)}
out["per_subject_median"] = {s: round(m, 4) for s, m in med.items()}
out["per_subject_median_over_refB"] = {s: round(med[s] / tb[s]["rms_dlog"], 3) for s in range(1, 7)}
sl = float(np.median(list(med.values()))); out["subject_level"] = dict(median=sl, vs_A=sl / fA, vs_B=sl / fB)
# per-subject-day series, task-mean (= per_day) and task-median (from per_task)
days = np.arange(2, 12)
def series(s, m, agg):
    if agg == "mean": return [next(r[m] for r in v if r["subject"] == s and r["day"] == d) for d in days]
    return [float(np.median([r[m] for r in PT if r["kind"] == "vs_day1" and r["subject"] == s and r["day"] == d])) for d in days]
def holm(p):
    p = np.asarray(p); o = np.argsort(p); a = np.empty(len(p)); run = 0
    for k, j in enumerate(o): run = max(run, min(1, (len(p) - k) * p[j])); a[j] = run
    return a
for agg in ("mean", "median"):
    rows = {}; ps = []
    for m in ("rms_dlog", "mmd2"):
        for s in range(1, 7):
            y = series(s, m, agg); r, p = stats.spearmanr(days, y); kt = stats.kendalltau(days, y)
            rows[f"S{s}_{m}"] = dict(rho=round(float(r), 3), p=round(float(p), 4), tau=round(float(kt.statistic), 3), p_tau=round(float(kt.pvalue), 4)); ps.append(p)
    for k, h, b in zip(rows, holm(ps), np.minimum(1, np.array(ps) * 12)): rows[k] |= dict(holm12=round(float(h), 4), bonf12=round(float(b), 4))
    out[f"trend_task_{agg}"] = rows
    out[f"S6_rms_series_task_{agg}"] = [round(y, 3) for y in series(6, "rms_dlog", agg)]
    out[f"S6_mmd2_series_task_{agg}"] = [round(y, 3) for y in series(6, "mmd2", agg)]
y = out["S6_rms_series_task_mean"]; out["S6_decreasing_steps_at_day"] = [int(days[i + 1]) for i in range(9) if y[i + 1] < y[i]]
out["S6_first3_last3_median"] = [float(np.median(y[:3])), float(np.median(y[-3:]))]
g = [r for r in PT if r["kind"] == "vs_day1" and r["subject"] == 6 and r["day"] == 11]
out["S6_D11_gain_per_task"] = {int(r["task"]): round(r["gain_log"], 4) for r in g}; gm = float(np.mean([r["gain_log"] for r in g]))
out["S6_D11_gain_mean"] = gm; out["S6_D11_amp"] = float(np.exp(gm)); out["S6_D11_max_task_amp"] = float(np.exp(max(r["gain_log"] for r in g)))
out["S6_gain_series"] = [round(next(r["gain_log"] for r in v if r["subject"] == 6 and r["day"] == d), 3) for d in days]
# force-matched S6 rows
fm = [(int(r["day"]), int(r["task"]), r["rms_dlog"]) for r in PT if r["kind"] == "vs_day1" and r["subject"] == 6 and abs(r["force_cur"] / r["force_ref"] - 1) <= 0.10]
out["S6_force_matched"] = dict(n=len(fm), rows=[(d, t) for d, t, _ in fm], median=float(np.median([x for _, _, x in fm])),
    all_rows_median=float(np.median([r["rms_dlog"] for r in PT if r["kind"] == "vs_day1" and r["subject"] == 6])))
# power (FC code): detrended residual SD of S1, S3, S4 task-mean series; Spearman at alpha 0.05 and 0.05/12
res = np.concatenate([np.array(series(s, "rms_dlog", "mean")) - np.polyval(np.polyfit(days, series(s, "rms_dlog", "mean"), 1), days) for s in (1, 3, 4)])
for ddof in (0, 1): out[f"resid_sd_ddof{ddof}"] = float(res.std(ddof=ddof))
sd = float(res.std(ddof=1)); rng = np.random.default_rng(20261203); pw = {}
for rise in (0.05, 0.10, 0.20):
    pv = np.array([stats.spearmanr(days, rise * (days - 2) / 9 + rng.normal(0, sd, 10))[1] for _ in range(4000)])
    pw[rise] = [float((pv < 0.05).mean()), float((pv < 0.05 / 12).mean())]
out["power_sd_used"] = sd; out["power_[a05,a05/12]"] = pw
json.dump(out, open(sys.argv[2] if len(sys.argv) > 2 else "fc_out/fc_r2_on_author_outputs.json", "w"), indent=1, default=str)
for k, val in out.items(): print(k, json.dumps(val, default=str)[:900])
