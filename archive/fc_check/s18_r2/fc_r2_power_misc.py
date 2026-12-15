"""FC r2: (1) power sim with df-corrected residual SD from per_day.csv, (2) B/A ratio per subject group, (3) Holm 24, (4) S6 stats from per_day.csv"""
import csv, numpy as np
from scipy import stats
rows = list(csv.DictReader(open("scratch/author_tree/results/cemhsey/per_day.csv")))
v = [r for r in rows if r["kind"] == "vs_day1"]
days = np.arange(2, 12); resid = []; 
for s in (1, 3, 4):
    y = np.array([float(next(r["rms_dlog"] for r in v if int(r["subject"]) == s and int(r["day"]) == d)) for d in days])
    resid.append(y - np.polyval(np.polyfit(days, y, 1), days))
resid = np.concatenate(resid); sd_df = np.sqrt((resid ** 2).sum() / (30 - 6)); print("resid SD df-corrected (30-6): %.4f ; ddof1 pooled: %.4f" % (sd_df, resid.std(ddof=1)))
rng = np.random.default_rng(2026)
for sd in (sd_df,):
    for rise in (0.05, 0.10, 0.20):
        N = 20000; y = rise * (days - 2) / 9 + rng.normal(0, sd, (N, 10))
        # spearman p via scipy (rank-based, asymptotic t)
        from scipy.stats import rankdata
        rk = np.apply_along_axis(rankdata, 1, y); dr = rankdata(days)
        rho = np.array([np.corrcoef(dr, r)[0, 1] for r in rk]); t = rho * np.sqrt(8 / (1 - rho ** 2)); p = 2 * stats.t.sf(np.abs(t), 8)
        print("sd %.4f rise %.2f power p<.05 %.3f  p<.05/12 %.3f" % (sd, rise, (p < 0.05).mean(), (p < 0.05 / 12).mean()))
# group ratios vs B
fl = {int(r["subject"]): float(r["rms_dlog"]) for r in rows if r["kind"] == "within_trial_halves"}
tb = {int(r["subject"]): float(r["rms_dlog"]) for r in rows if r["kind"] == "trial1_vs_trial2"}
med = {s: np.median([float(r["rms_dlog"]) for r in v if int(r["subject"]) == s]) for s in range(1, 7)}
g1, g2 = [1, 2, 3], [4, 5, 6]
x = np.array([float(r["rms_dlog"]) for r in v])
for g in (g1, g2):
    xs = np.array([float(r["rms_dlog"]) for r in v if int(r["subject"]) in g]); print("group", g, "vsD1 median %.3f B median %.3f ratio %.2f ; floorA median %.3f" % (np.median(xs), np.median([tb[s] for s in g]), np.median(xs) / np.median([tb[s] for s in g]), np.median([fl[s] for s in g])))
print("B sorted", sorted(tb.values()), "B median", np.median(list(tb.values())), "ratio using B[3rd]=%.2f B[4th]=%.2f" % (np.median(x) / sorted(tb.values())[2], np.median(x) / sorted(tb.values())[3]))
# bootstrap over subjects for ratio of pooled median vs B median (cluster)
rg = np.random.default_rng(5); rs = []
sub_x = {s: np.array([float(r["rms_dlog"]) for r in v if int(r["subject"]) == s]) for s in range(1, 7)}
for _ in range(5000):
    pick = rg.integers(1, 7, 6); rs.append(np.median(np.concatenate([sub_x[s] for s in pick])) / np.median([tb[s] for s in pick]))
print("cluster bootstrap ratio vsD1/B: median %.2f 95%% %.2f-%.2f" % (np.median(rs), *np.percentile(rs, [2.5, 97.5])))
rs = []
for _ in range(5000):
    pick = rg.integers(1, 7, 6); rs.append(np.median(np.concatenate([sub_x[s] for s in pick])) / np.median([fl[s] for s in pick]))
print("cluster bootstrap ratio vsD1/A: median %.2f 95%% %.2f-%.2f" % (np.median(rs), *np.percentile(rs, [2.5, 97.5])))
# S6 per_day checks
s6 = [float(next(r["rms_dlog"] for r in v if int(r["subject"]) == 6 and int(r["day"]) == d)) for d in days]
print("S6", np.round(s6, 3), "decreases at day", [int(days[i + 1]) for i in range(9) if s6[i + 1] < s6[i]], "first3 med %.3f last3 med %.3f" % (np.median(s6[:3]), np.median(s6[-3:])))
print("spearman", stats.spearmanr(days, s6), "kendall", stats.kendalltau(days, s6))
