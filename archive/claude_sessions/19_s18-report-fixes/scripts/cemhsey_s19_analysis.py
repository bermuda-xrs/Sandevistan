"""Session-19 statistics from per_day.csv / per_task.csv of one cemhsey_drift.py run (no raw data needed).
Covers FC findings #25 (floor), #26, #32/#33 (S6 trend, Holm/Bonferroni over 12 tests, task-mean vs task-median),
#35 (S6 2.0x), #38, #54 (subject level), #55 (trial-to-trial reference).
usage: python -I cemhsey_s19_analysis.py RESDIR  -> RESDIR/s19_analysis.txt + s19_analysis.json"""
import csv, json, sys
import numpy as np
from scipy import stats
R = sys.argv[1].rstrip("/") + "/"
D = [{k: (v if k == "kind" else float(v)) for k, v in r.items()} for r in csv.DictReader(open(R + "per_day.csv"))]
T = [{k: (v if k == "kind" else float(v)) for k, v in r.items()} for r in csv.DictReader(open(R + "per_task.csv"))]
out, L = {}, []
def P(*a):
    s = " ".join(str(x) for x in a); L.append(s); print(s)
def holm(ps):
    ps = np.asarray(ps); o = np.argsort(ps); m = len(ps); adj = np.empty(m); run = 0.0
    for k, j in enumerate(o): run = max(run, (m - k) * ps[j]); adj[j] = min(1.0, run)
    return adj
sel = lambda rows, kind, **kw: [r for r in rows if r["kind"] == kind and all(r[k] == v for k, v in kw.items())]
def summ(x): x = np.asarray(x, float); return dict(n=len(x), median=float(np.median(x)), min=float(x.min()), max=float(x.max()))
vs = sel(D, "vs_day1"); fa = {int(r["subject"]): r for r in sel(D, "within_trial_halves")}; fb = {int(r["subject"]): r for r in sel(D, "trial1_vs_trial2")}
x = np.array([r["rms_dlog"] for r in vs]); xm = np.array([r["mmd2"] for r in vs])
# ---- 1. floors and references ----
P("== 1. pooled rms_dlog / mmd2 (median [min-max])")
for lab, rows in (("vs Day 1 (n=60)", vs), ("floor A within-trial halves (n=6)", list(fa.values())), ("reference B Trial1 vs Trial2 (n=6)", list(fb.values()))):
    a, b = summ([r["rms_dlog"] for r in rows]), summ([r["mmd2"] for r in rows])
    P(f"  {lab}: rms_dlog {a['median']:.3f} [{a['min']:.3f}-{a['max']:.3f}]  mmd2 {b['median']:.3f} [{b['min']:.3f}-{b['max']:.3f}]")
    out[lab] = dict(rms_dlog=a, mmd2=b)
medA, medB = np.median([r["rms_dlog"] for r in fa.values()]), np.median([r["rms_dlog"] for r in fb.values()])
mmA, mmB = np.median([r["mmd2"] for r in fa.values()]), np.median([r["mmd2"] for r in fb.values()])
P(f"  ratio vs-Day1 / floor A: rms_dlog {np.median(x)/medA:.2f}  mmd2 {np.median(xm)/mmA:.2f}")
P(f"  ratio vs-Day1 / reference B: rms_dlog {np.median(x)/medB:.2f}  mmd2 {np.median(xm)/mmB:.2f}")
P("  per-subject floor A rms_dlog", {s: round(r["rms_dlog"], 4) for s, r in fa.items()})
P("  per-subject reference B rms_dlog", {s: round(r["rms_dlog"], 4) for s, r in fb.items()})
P("  per-subject floor A mmd2", {s: round(r["mmd2"], 3) for s, r in fa.items()}); P("  per-subject reference B mmd2", {s: round(r["mmd2"], 3) for s, r in fb.items()})
fmax = max(r["rms_dlog"] for r in fa.values())
le = lambda ref: [(int(r["subject"]), int(r["day"]), round(r["rms_dlog"], 4)) for r in vs if r["rms_dlog"] <= ref[int(r["subject"])]["rms_dlog"]]
leA, leB = le(fa), le(fb)
P(f"  subject-days (of {len(vs)}) with rms_dlog <= pooled floor-A median {medA:.4f}: {int((x <= medA).sum())}; <= floor-A max {fmax:.4f}: {int((x <= fmax).sum())}")
P(f"  subject-days <= OWN subject's floor A: {len(leA)} {leA}")
P(f"  subject-days <= OWN subject's reference B: {len(leB)} {leB}")
P(f"  subject-days <= pooled reference-B median {medB:.4f}: {int((x <= medB).sum())}; <= max of B {max(r['rms_dlog'] for r in fb.values()):.4f}: {int((x <= max(r['rms_dlog'] for r in fb.values())).sum())}")
P(f"  subject-days with mmd2 <= max floor-A mmd2: {sum(1 for r in vs if r['mmd2'] <= max(f['mmd2'] for f in fa.values()))}; <= max reference-B mmd2: {sum(1 for r in vs if r['mmd2'] <= max(f['mmd2'] for f in fb.values()))}")
out["floors"] = dict(floorA_median=float(medA), refB_median=float(medB), n_le_ownA=len(leA), le_ownA=leA, n_le_ownB=len(leB), le_ownB=leB,
                     n_le_poolA_median=int((x <= medA).sum()), n_le_Amax=int((x <= fmax).sum()))
# ---- 2. subject level ----
P("== 2. subject level (pooled n=60 is 6 subjects x 10 days)")
sm = {s: float(np.median([r["rms_dlog"] for r in vs if r["subject"] == s])) for s in range(1, 7)}
smm = {s: float(np.median([r["mmd2"] for r in vs if r["subject"] == s])) for s in range(1, 7)}
P("  per-subject median rms_dlog", {s: round(v, 3) for s, v in sm.items()}); P("  per-subject median mmd2", {s: round(v, 3) for s, v in smm.items()})
P(f"  subject-level median of the 6 per-subject medians: {np.median(list(sm.values())):.3f}  (ratio to pooled floor-A median {np.median(list(sm.values()))/medA:.2f}, to reference-B median {np.median(list(sm.values()))/medB:.2f})")
for s in range(1, 7): P(f"  S{s}: median vs Day 1 {sm[s]:.3f}; own floor A {fa[s]['rms_dlog']:.3f} (x{sm[s]/fa[s]['rms_dlog']:.2f}); own ref B {fb[s]['rms_dlog']:.3f} (x{sm[s]/fb[s]['rms_dlog']:.2f})")
out["subject_median_of_medians"] = float(np.median(list(sm.values()))); out["subject_medians"] = sm
# ---- 3. 12-test trend, task-mean (as run) vs task-median ----
def series(agg, s, m):
    rows = []
    for d in range(2, 12):
        v = [t[m] for t in T if t["kind"] == "vs_day1" and t["subject"] == s and t["day"] == d]
        rows.append((np.mean(v) if agg == "mean" else np.median(v)))
    return np.array(rows)
days = np.arange(2, 12)
P("== 3. trend tests, 12 per aggregation (6 subjects x {rms_dlog, mmd2}), Spearman(day, metric), n=10 days, scipy asymptotic p")
out["trend"] = {}
for agg in ("mean", "median"):
    names, ps, rows = [], [], []
    for m in ("rms_dlog", "mmd2"):
        for s in range(1, 7):
            y = series(agg, s, m); r, p = stats.spearmanr(days, y); kt = stats.kendalltau(days, y)
            names.append(f"S{s}_{m}"); ps.append(p); rows.append((r, p, kt.statistic, kt.pvalue, np.median(y)))
    h, b = holm(ps), np.minimum(1, np.array(ps) * 12)
    P(f"  -- task-{agg} aggregation per subject-day")
    for n, (r, p, tau, pk, med), hh, bb in zip(names, rows, h, b):
        P(f"    {n:12s} rho {r:+.3f} p {p:.4f}  Holm12 {hh:.4f}  Bonf12 {bb:.4f}  | Kendall tau {tau:+.3f} p {pk:.4f} | median {med:.3f}")
    out["trend"][agg] = {n: dict(rho=float(r[0]), p=float(r[1]), holm12=float(hh), bonf12=float(bb), tau=float(r[2]), p_tau=float(r[3]), median=float(r[4])) for n, r, hh, bb in zip(names, rows, h, b)}
    P(f"    smallest Holm12 = {h.min():.4f} ({names[int(h.argmin())]}); n Holm12<0.05: {int((h < 0.05).sum())}")
# ---- 4. S6 ----
P("== 4. S6 exact series (vs Day 1, days 2..11)")
for agg in ("mean", "median"):
    P(f"  rms_dlog task-{agg}:", [round(float(v), 3) for v in series(agg, 6, "rms_dlog")])
    P(f"  mmd2     task-{agg}:", [round(float(v), 3) for v in series(agg, 6, "mmd2")])
ys = series("mean", 6, "rms_dlog"); dd = np.diff(ys)
P("  day-to-day steps (task-mean rms_dlog):", [round(float(v), 3) for v in dd], "; n decreases:", int((dd < 0).sum()), "of", len(dd))
P("  S6 first 3 days median %.3f, last 3 days median %.3f" % (np.median(ys[:3]), np.median(ys[-3:])))
s6g = {int(r["day"]): r["gain_log"] for r in vs if r["subject"] == 6}
g11 = s6g[11]; t11 = [t for t in T if t["kind"] == "vs_day1" and t["subject"] == 6 and t["day"] == 11]
P(f"  S6 gain_log by day (subject-day = mean over tasks of per-task median_ch ln(RMS_d/RMS_ref)):", {d: round(v, 3) for d, v in s6g.items()})
P(f"  S6 Day 11 per-task gain_log:", {int(t['task']): round(t['gain_log'], 4) for t in t11}, "force ratio", {int(t['task']): round(t['force_cur'] / t['force_ref'], 3) for t in t11})
mx = max((t for t in T if t["kind"] == "vs_day1"), key=lambda t: t["gain_log"])
P(f"  max single task row gain_log: S{int(mx['subject'])} day {int(mx['day'])} task {int(mx['task'])} = {mx['gain_log']:.4f} -> exp = {np.exp(mx['gain_log']):.3f}x (force ratio {mx['force_cur']/mx['force_ref']:.3f})")
P(f"  subject-day S6 Day 11 gain_log = mean of {[round(t['gain_log'],4) for t in t11]} = {g11:.4f} -> exp = {np.exp(g11):.3f}x")
out["s6"] = dict(rms_mean=[float(v) for v in series("mean", 6, "rms_dlog")], rms_median=[float(v) for v in series("median", 6, "rms_dlog")],
                 mmd2_mean=[float(v) for v in series("mean", 6, "mmd2")], gain_day11=float(g11), amp_day11=float(np.exp(g11)),
                 max_task_gain=float(mx["gain_log"]), max_task_amp=float(np.exp(mx["gain_log"])), n_decreases=int((dd < 0).sum()))
json.dump(out, open(R + "s19_analysis.json", "w"), indent=1, default=float)
open(R + "s19_analysis.txt", "w").write("\n".join(L) + "\n")
