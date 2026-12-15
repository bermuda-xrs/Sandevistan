"""FC independent analysis of CEMHSEY drift claims (session 18 REPORT.md A2). Uses features from fc_s18_features.py.
Definitions implemented from the REPORT text (literal reading = PRIMARY), with a sensitivity sweep over ambiguous choices.
Outputs JSON + text to fc_out/."""
import numpy as np, glob, os, re, json, itertools, sys
from scipy import stats
from sklearn.discriminant_analysis import LinearDiscriminantAnalysis
from sklearn.metrics import roc_auc_score
FEAT = os.environ.get("FC_FEAT", "/workspace/fc_check/s18_r2/scratch/feat"); T2 = os.environ.get("FC_T2", "/workspace/fc_check/s18_r2/scratch/feat_trial2")
OUT = os.environ.get("FC_OUTDIR", "/workspace/fc_check/s18_r2/fc_out"); os.makedirs(OUT, exist_ok=True)
rx = re.compile(r"S(\d+)_Day(\d+)_Session(\d+)_Task(\d+)_Trial(\d+)")
def load(d):
    F = {}
    for p in sorted(glob.glob(f"{d}/*.npz")):
        s, day, ses, task, tr = map(int, rx.search(p).groups()); z = np.load(p)
        F[(s, day, ses, task, tr)] = {k: z[k] for k in z.files}; F[(s, day, ses, task, tr)]["qc"] = json.loads(str(z["qc"]))
    return F
F = load(FEAT); F2 = load(T2) if os.path.isdir(T2) else {}
R = {"n_files": len(F)}
# ---------- (1) QC ----------
qc = {"%d_%d_%d_%d_%d" % k: v["qc"] for k, v in F.items()}
bad = [k for k, q in qc.items() if q["n_force"] < 3000 or q["nonzero_emg_frac"] < 0.5 or not q["finite"] or q["emg_shape"] != [320, 61500]]
R["force_len_outside_6016_6048"] = {k: q["n_force"] for k, q in qc.items() if not (6016 <= q["n_force"] <= 6048)}
R["nonzero_frac_range_kept"] = [min(q["nonzero_emg_frac"] for k, q in qc.items() if k not in bad), max(q["nonzero_emg_frac"] for k, q in qc.items() if k not in bad)]
R["qc_flagged"] = {k: qc[k] for k in bad}
R["files_per_subject"] = {s: sum(1 for k in F if k[0] == s) for s in range(1, 7)}
R["files_per_subject_session1"] = {s: sum(1 for k in F if k[0] == s and k[2] == 1) for s in range(1, 7)}
R["days_per_subject_s1"] = {s: {d: sorted(k[3] for k in F if k[0] == s and k[1] == d and k[2] == 1) for d in range(1, 12)} for s in range(1, 7)}
R["n_force_range_ok_files"] = [min(q["n_force"] for k, q in qc.items() if k not in bad), max(q["n_force"] for k, q in qc.items() if k not in bad)]
R["nonzero_frac_min_ok_files"] = min(q["nonzero_emg_frac"] for k, q in qc.items() if k not in bad)
EXCL = {tuple(map(int, k.split("_"))) for k in bad}
R["n_analysed_session1"] = sum(1 for k in F if k[2] == 1 and k not in EXCL)
R["n_analysed_all"] = sum(1 for k in F if k not in EXCL)
# ---------- metric primitives ----------
def file_rms(wr, agg):  # wr: windows x channels
    return np.sqrt(np.mean(wr ** 2, 0)) if agg == "rms" else np.median(wr, 0)
def rms_dlog(a, b): return float(np.median(np.abs(np.log(a / b))))
def gain_log(a, b): return float(np.median(np.log(a / b)))
def zs(X, Y, mode):
    if mode == "window":
        f = lambda Z: (Z - Z.mean(1, keepdims=True)) / Z.std(1, keepdims=True)
        return f(X), f(Y)
    if mode == "ref":  # per channel, reference-side (X) mean and SD, ddof 1 (revised report's stated definition)
        m, s = X.mean(0), X.std(0, ddof=1) + 1e-9
        return (X - m) / s, (Y - m) / s
    if mode == "feature":
        P = np.vstack([X, Y]); m, s = P.mean(0), P.std(0); s[s == 0] = 1
        return (X - m) / s, (Y - m) / s
    return X, Y
def mmd2(X, Y, bw=1.0, unbiased=True):
    P = np.vstack([X, Y]); D = ((P[:, None, :] - P[None, :, :]) ** 2).sum(-1)
    med = np.median(D[np.triu_indices(len(P), 1)]); g = 1.0 / (2 * (bw ** 2) * (med / 2)) if False else 1.0 / ((bw ** 2) * med)
    K = np.exp(-g * D); n, m = len(X), len(Y); Kxx, Kyy, Kxy = K[:n, :n], K[n:, n:], K[:n, n:]
    if unbiased:
        return float((Kxx.sum() - np.trace(Kxx)) / (n * (n - 1)) + (Kyy.sum() - np.trace(Kyy)) / (m * (m - 1)) - 2 * Kxy.mean())
    return float(Kxx.mean() + Kyy.mean() - 2 * Kxy.mean())
# NOTE bandwidth: k(x,y)=exp(-||x-y||^2 / (bw^2 * median(||x-y||^2)))  i.e. 2*sigma^2 = median squared distance (median heuristic)
def auc_lto(ref, cur, pooled=True):
    """ref, cur: dict task -> windows x features. Leave-one-task-out shrinkage LDA."""
    tasks = sorted(set(ref) & set(cur)); scores, labels, fold = [], [], []
    if len(tasks) < 2: return np.nan
    for t in tasks:
        tr = [u for u in tasks if u != t]
        Xtr = np.vstack([ref[u] for u in tr] + [cur[u] for u in tr]); ytr = np.r_[[0] * sum(len(ref[u]) for u in tr), [1] * sum(len(cur[u]) for u in tr)]
        clf = LinearDiscriminantAnalysis(solver="lsqr", shrinkage="auto").fit(Xtr, ytr)
        Xte = np.vstack([ref[t], cur[t]]); yte = np.r_[[0] * len(ref[t]), [1] * len(cur[t])]; s = clf.decision_function(Xte)
        scores.append(s); labels.append(yte); fold.append(roc_auc_score(yte, s))
    return float(roc_auc_score(np.concatenate(labels), np.concatenate(scores))) if pooled else float(np.mean(fold))
# ---------- comparison engine ----------
def wr_key(V): return {"c": "wr_c", "z": "wr_z", "c_lr": "wr_c_lr"}[V["filt"]]
def chans(keys, V):
    g = np.ones(320, bool)
    for k in keys: g &= F[k]["good"]
    return g
def compare(s, dA, dB, V, sesA=1, sesB=1):
    """returns dict of metrics for subject s, day dA (cur) vs dB (ref); per task then aggregated over tasks."""
    tA = {k[3]: k for k in F if k[0] == s and k[1] == dA and k[2] == sesA and k[4] == 1 and k not in EXCL}
    tB = {k[3]: k for k in F if k[0] == s and k[1] == dB and k[2] == sesB and k[4] == 1 and k not in EXCL}
    tasks = sorted(set(tA) & set(tB))
    if V["chan"] == "all_both_days": g = chans([tA[t] for t in tA] + [tB[t] for t in tB], V)
    per = {}; feats_ref, feats_cur = {}, {}
    for t in tasks:
        if V["chan"] == "pair": g = chans([tA[t], tB[t]], V)
        A, B = F[tA[t]][wr_key(V)][:, g], F[tB[t]][wr_key(V)][:, g]
        a, b = file_rms(A, V["agg"]), file_rms(B, V["agg"])
        X, Y = zs(np.log(B), np.log(A), V["z"])
        per[t] = dict(rms_dlog=rms_dlog(a, b), gain_log=gain_log(a, b), mmd2=mmd2(X, Y, V["bw"], V["unb"]), n_ch=int(g.sum()),
                      force_ratio=float(F[tA[t]]["force_pl_mean"] / F[tB[t]]["force_pl_mean"]))
        feats_ref[t], feats_cur[t] = np.log(B), np.log(A)
    agg = np.median if V["task_agg"] == "median" else np.mean
    out = {m: float(agg([per[t][m] for t in tasks])) for m in ("rms_dlog", "gain_log", "mmd2")}
    out["auc"] = auc_lto(feats_ref, feats_cur) if V.get("do_auc") else np.nan
    out["tasks"] = tasks; out["per_task"] = per
    return out
def halves(s, V, src=None):
    """noise floor: first vs second half of the plateau windows of the same Day-1 Session-1 Trial-1 file, per task."""
    ks = {k[3]: k for k in F if k[0] == s and k[1] == 1 and k[2] == 1 and k[4] == 1 and k not in EXCL}
    per = {}; fr, fc = {}, {}
    gall = chans(list(ks.values()), V)
    for t, k in sorted(ks.items()):
        g = F[k]["good"] if V["chan"] == "pair" else gall
        W = F[k][wr_key(V)][:, g]; h = len(W) // 2; A, B = W[:h], W[h:2 * h]
        a, b = file_rms(A, V["agg"]), file_rms(B, V["agg"]); X, Y = zs(np.log(A), np.log(B), V["z"])
        per[t] = dict(rms_dlog=rms_dlog(b, a), mmd2=mmd2(X, Y, V["bw"], V["unb"])); fr[t], fc[t] = np.log(A), np.log(B)
    agg = np.median if V["task_agg"] == "median" else np.mean
    out = {m: float(agg([per[t][m] for t in per])) for m in ("rms_dlog", "mmd2")}
    out["auc"] = auc_lto(fr, fc) if V.get("do_auc") else np.nan; out["per_task"] = per
    return out
def trial12(s, V):
    """same-day same-placement trial-to-trial reference: Day1 S1 Trial1 vs Trial2 (FC-fetched Trial 2)."""
    per = {}
    for t in (1, 2, 3):
        k1 = (s, 1, 1, t, 1); k2 = (s, 1, 1, t, 2)
        if k1 not in F or k1 in EXCL or k2 not in F2: continue
        g = F[k1]["good"] & F2[k2]["good"]
        A, B = F2[k2][wr_key(V)][:, g], F[k1][wr_key(V)][:, g]
        a, b = file_rms(A, V["agg"]), file_rms(B, V["agg"]); X, Y = zs(np.log(B), np.log(A), V["z"])
        per[t] = dict(rms_dlog=rms_dlog(a, b), mmd2=mmd2(X, Y, V["bw"], V["unb"]), force_ratio=float(F2[k2]["force_pl_mean"] / F[k1]["force_pl_mean"]))
    if not per: return None
    agg = np.median if V["task_agg"] == "median" else np.mean
    return {m: float(agg([per[t][m] for t in per])) for m in ("rms_dlog", "mmd2")} | {"per_task": per}
def summ(x): x = np.asarray(x, float); return dict(n=int(len(x)), median=float(np.median(x)), min=float(x.min()), max=float(x.max()))
def run(V, label):
    res = {"V": V, "vs_day1": {}, "vs_prev": {}, "floor": {}, "trial12": {}}
    for s in range(1, 7):
        res["floor"][s] = halves(s, V)
        t12 = trial12(s, V) if F2 else None
        if t12: res["trial12"][s] = t12
        for d in range(2, 12):
            res["vs_day1"][(s, d)] = compare(s, d, 1, V); res["vs_prev"][(s, d)] = compare(s, d, d - 1, V)
    S = {}
    for kind in ("vs_day1", "vs_prev"):
        for m in ("rms_dlog", "mmd2", "auc"):
            vals = [v[m] for v in res[kind].values()]
            if not np.all(np.isnan(vals)): S[f"{kind}_{m}"] = summ(vals)
        for grp, ss in (("S1-S3", (1, 2, 3)), ("S4-S6", (4, 5, 6))):
            for m in ("rms_dlog", "mmd2"):
                S[f"{kind}_{grp}_{m}"] = summ([v[m] for k, v in res[kind].items() if k[0] in ss])
    for m in ("rms_dlog", "mmd2", "auc"):
        vals = [res["floor"][s][m] for s in range(1, 7)]
        if not np.all(np.isnan(vals)): S[f"floor_{m}"] = summ(vals)
    if res["trial12"]:
        for m in ("rms_dlog", "mmd2"): S[f"trial12_{m}"] = summ([res["trial12"][s][m] for s in res["trial12"]])
    S["per_subject"] = {}
    for s in range(1, 7):
        days = list(range(2, 12)); r = [res["vs_day1"][(s, d)]["rms_dlog"] for d in days]; mm = [res["vs_day1"][(s, d)]["mmd2"] for d in days]
        S["per_subject"][s] = dict(median_rms_dlog=float(np.median(r)), median_mmd2=float(np.median(mm)), floor_rms_dlog=res["floor"][s]["rms_dlog"],
                                   n_days_le_own_floor=int(sum(x <= res["floor"][s]["rms_dlog"] for x in r)), rms_series=[round(x, 4) for x in r], mmd2_series=[round(x, 4) for x in mm])
    allv = [v["rms_dlog"] for v in res["vs_day1"].values()]
    S["n_subjectdays_le_pooled_floor_median"] = int(sum(x <= S["floor_rms_dlog"]["median"] for x in allv))
    S["n_subjectdays_le_floor_max"] = int(sum(x <= S["floor_rms_dlog"]["max"] for x in allv))
    if res["trial12"]:
        S["n_subjectdays_le_own_trial12"] = int(sum(x <= res["trial12"][s]["rms_dlog"] for s in res["trial12"] for x in S["per_subject"][s]["rms_series"]))
        S["trial12_per_subject_rms_dlog"] = {s: res["trial12"][s]["rms_dlog"] for s in res["trial12"]}
        S["floor_per_subject_rms_dlog"] = {s: res["floor"][s]["rms_dlog"] for s in range(1, 7)}
    S["subject_level_median_of_medians_rms_dlog"] = float(np.median([S["per_subject"][s]["median_rms_dlog"] for s in range(1, 7)]))
    return res, S
def trend(series_by_subject):
    """Spearman (asymptotic + permutation) and Mann-Kendall vs day 2..11 for each subject."""
    rng = np.random.default_rng(18); out = {}; days = np.arange(2, 12)
    for s, y in series_by_subject.items():
        y = np.asarray(y); rho, p = stats.spearmanr(days, y)
        perm = np.array([stats.spearmanr(days, rng.permutation(y))[0] for _ in range(20000)]); pp = float((np.sum(np.abs(perm) >= abs(rho) - 1e-12) + 1) / (len(perm) + 1))
        tau, ptau = stats.kendalltau(days, y)  # Mann-Kendall S-test == Kendall tau vs time (no ties in time)
        out[s] = dict(rho=float(rho), p_asym=float(p), p_perm=pp, mk_tau=float(tau), mk_p=float(ptau))
    return out
def holm(ps):
    idx = np.argsort(ps); m = len(ps); adj = np.empty(m); run = 0
    for r, i in enumerate(idx): run = max(run, min(1, (m - r) * ps[i])); adj[i] = run
    return adj
if __name__ == "__main__":
    PRIMARY = dict(filt="c_lr", agg="median", chan="all_both_days", z="ref", bw=1.0, unb=True, task_agg="mean", do_auc=True)  # r2: revised-report definitions
    res, S = run(PRIMARY, "primary"); R["primary"] = S
    # force ratio rows vs day 1
    fr = [(s, d, t, v["force_ratio"]) for (s, d), c in res["vs_day1"].items() for t, v in c["per_task"].items()]
    dev = np.array([abs(x[3] - 1) for x in fr])
    R["force"] = dict(n_rows=len(fr), n_gt10=int((dev > 0.10).sum()), rows_gt10=[(s, d, t, round(r, 3)) for s, d, t, r in fr if abs(r - 1) > 0.10],
                      median_absdev=float(np.median(dev)), max_absdev=float(dev.max()),
                      s6_day1_force={t: float(F[(6, 1, 1, t, 1)]["force_pl_mean"]) for t in (1, 2, 3)},
                      s6_matched_rows_median_rms_dlog=float(np.median([v["rms_dlog"] for (s, d), c in res["vs_day1"].items() if s == 6 for t, v in c["per_task"].items() if abs(v["force_ratio"] - 1) <= 0.10])),
                      s6_matched_rows=[(d, t) for (s, d), c in res["vs_day1"].items() if s == 6 for t, v in c["per_task"].items() if abs(v["force_ratio"] - 1) <= 0.10],
                      s6_day11_task2=res["vs_day1"][(6, 11)]["per_task"][2])
    # trends
    tr_r = trend({s: S["per_subject"][s]["rms_series"] for s in range(1, 7)}); tr_m = trend({s: S["per_subject"][s]["mmd2_series"] for s in range(1, 7)})
    ps = np.array([tr_r[s]["p_asym"] for s in range(1, 7)] + [tr_m[s]["p_asym"] for s in range(1, 7)])
    R["trend"] = dict(rms=tr_r, mmd2=tr_m, holm12=dict(zip([f"S{s}_rms" for s in range(1, 7)] + [f"S{s}_mmd2" for s in range(1, 7)], holm(ps).round(4).tolist())),
                      bonf12=(np.minimum(ps * 12, 1)).round(4).tolist(), holm6_rms=holm(ps[:6]).round(4).tolist(),
                      crit_rho_n10={str(a): float(next(r for r in np.arange(0.30, 1.0, 0.0005) if 2 * stats.t.sf(r * np.sqrt(8 / (1 - r * r)), 8) < a)) for a in (0.05, 0.05 / 6, 0.05 / 12)})
    # power: true linear trend with day-to-day noise matched to S1/S3/S4 detrended residual SD
    rng = np.random.default_rng(7); days = np.arange(2, 12); pw = {}
    resid = np.concatenate([np.asarray(S["per_subject"][s]["rms_series"]) - np.polyval(np.polyfit(days, S["per_subject"][s]["rms_series"], 1), days) for s in (1, 3, 4)])
    sd = float(resid.std(ddof=1))
    for slope_total in (0.05, 0.1, 0.2, 0.4):  # total rise in rms_dlog over days 2-11
        hits = 0
        for _ in range(4000):
            y = slope_total * (days - 2) / 9 + rng.normal(0, sd, 10); hits += stats.spearmanr(days, y)[1] < 0.05
        pw[slope_total] = hits / 4000
    R["power"] = dict(resid_sd=sd, power_at_alpha05_by_total_rise=pw)
    # sensitivity sweep (no AUC except where noted)
    sweep = {}
    for filt, agg, chan, z, bw, unb, ta in itertools.product(("c", "z", "c_lr"), ("rms", "median"), ("all_both_days",), ("ref", "window", "feature", "none"), (1.0,), (True,), ("median", "mean")):
        V = dict(filt=filt, agg=agg, chan=chan, z=z, bw=bw, unb=unb, task_agg=ta, do_auc=False)
        _, s2 = run(V, "sw")
        sweep["|".join(map(str, V.values()))] = {k: s2[k] for k in ("vs_day1_rms_dlog", "vs_day1_mmd2", "floor_rms_dlog", "floor_mmd2", "trial12_rms_dlog", "trial12_mmd2", "vs_prev_rms_dlog", "vs_prev_mmd2", "n_subjectdays_le_own_trial12", "n_subjectdays_le_floor_max", "subject_level_median_of_medians_rms_dlog")} | {"S6": s2["per_subject"][6]["median_rms_dlog"], "le_own_floor": sum(s2["per_subject"][s]["n_days_le_own_floor"] for s in range(1, 7)), "medians": [round(s2["per_subject"][s]["median_rms_dlog"], 4) for s in range(1, 7)]}
    for z in ("ref", "window", "feature", "none"):
        for bw in (0.5, 1.0, 2.0):
            V = dict(PRIMARY, z=z, bw=bw, do_auc=False); res2, s2 = run(V, "bw")
            days = np.arange(2, 12); y6 = [res2["vs_day1"][(6, d)]["mmd2"] for d in days]
            sweep[f"kernel|z={z}|bw={bw}"] = {k: s2[k] for k in ("vs_day1_mmd2", "floor_mmd2", "trial12_mmd2")} | {"S6_spearman_mmd2": list(map(float, stats.spearmanr(days, y6)))}
    V = dict(PRIMARY, unb=False, do_auc=False); _, s2 = run(V, "biased"); sweep["biased_bw1"] = {k: s2[k] for k in ("vs_day1_mmd2", "floor_mmd2")}
    R["sweep"] = sweep
    # AUC alternative: mean of fold AUCs; and z-scored features
    def auc_alt(pooled):
        vals = []
        for s in range(1, 7):
            for d in range(2, 12):
                tA = {k[3]: k for k in F if k[0] == s and k[1] == d and k[2] == 1 and k[4] == 1 and k not in EXCL}
                tB = {k[3]: k for k in F if k[0] == s and k[1] == 1 and k[2] == 1 and k[4] == 1 and k not in EXCL}
                g = chans(list(tA.values()) + list(tB.values()), PRIMARY)
                vals.append(auc_lto({t: np.log(F[tB[t]][wr_key(PRIMARY)][:, g]) for t in tB if t in tA}, {t: np.log(F[tA[t]][wr_key(PRIMARY)][:, g]) for t in tA if t in tB}, pooled))
        return summ(vals)
    R["auc_mean_of_folds"] = auc_alt(False)
    json.dump(R, open(f"{OUT}/fc_results.json", "w"), indent=1, default=lambda o: o.tolist() if hasattr(o, "tolist") else str(o))
    # per subject-day primary table
    with open(f"{OUT}/fc_per_subjectday.csv", "w") as fh:
        fh.write("subject,kind,day,tasks,rms_dlog,gain_log,mmd2,auc\n")
        for kind in ("vs_day1", "vs_prev"):
            for (s, d), v in sorted(res[kind].items()):
                fh.write(f"{s},{kind},{d},{''.join(map(str, v['tasks']))},{v['rms_dlog']:.6f},{v['gain_log']:.6f},{v['mmd2']:.6f},{v['auc']:.6f}\n")
        for s in range(1, 7):
            v = res["floor"][s]; fh.write(f"{s},floor_halves,1,,{v['rms_dlog']:.6f},,{v['mmd2']:.6f},{v['auc']:.6f}\n")
        for s, v in res["trial12"].items(): fh.write(f"{s},trial1_vs_trial2_day1,1,,{v['rms_dlog']:.6f},,{v['mmd2']:.6f},\n")
    print(json.dumps({k: R[k] for k in R if k != "sweep"}, indent=1, default=str)[:20000])
