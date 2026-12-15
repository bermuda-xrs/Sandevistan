"""CEMHSEY drift analysis (N2): per subject x day, feature-distribution shift vs day 1.

Data: CEMHSEY GRASP (Zenodo 10.5281/zenodo.15077957, CC BY 4.0), subset in
/workspace/datasets/cemhsey/raw-data/S<k>/S<k>_Day<d>_Session<s>_Task<t>_Trial1.mat
(data_sEMG 320 x N @ 2048 Hz, data_force 1 x M, MVC).

Pipeline (mirrors the authors' MyFunction/PreProcess.m where stated):
  * 4th-order Butterworth band-pass 20-500 Hz (causal), 50 Hz comb notch Q=10 with
    period round(2048/50)=41 samples  [PreProcess.m]
  * bad channels per file: whole-trial RMS outside mean +/- 3 SD of non-zero channels [PreProcess.m];
    a comparison uses only channels good in every file of both sides.
  * plateau = longest contiguous run where 0.25 s-smoothed force >= 0.8 * its 95th percentile  [this script]
  * 250 ms non-overlapping windows (512 samples) inside the plateau; per window, per channel
    RMS and MAV.
Metrics, per subject, task and comparison (day d vs day 1, day d vs day d-1, the
Day1 Session2 vs Day1 Session1 (a different session condition, see cemhsey_session_check.py), and a noise floor = first vs second half of the
plateau windows of each Day1 Session1 trial):
  * rms_dlog  = median over channels of |ln(median RMS_d / median RMS_ref)|  (likewise mav_dlog)
  * gain_log  = median over channels of ln(RMS_d / RMS_ref)  (signed global amplitude change)
  * map_r     = Pearson r of the per-channel ln-RMS maps (spatial pattern similarity)
  * mmd2      = unbiased MMD^2, RBF kernel, median-heuristic bandwidth, on per-window ln-RMS
                vectors z-scored with the reference side's per-channel mean/SD
  * mmd2_shape, auc_shape = the same two metrics after subtracting each window's mean ln-RMS over
                channels (removes a global gain change; tests the spatial pattern only)
  * auc       = domain-classifier ROC AUC (shrinkage LDA on the same z-scored ln-RMS features),
                leave-one-task-out CV over the 3 tasks (pooled out-of-fold scores), per subject x comparison
Outputs (results/cemhsey/): features cache, per_task.csv, per_day.csv, table_vs_day1.md,
table_consecutive.md, summary.json.

Session 19 changes vs session 18 (everything else unchanged, see CHANGELOG.md):
  * --force-fs {fixed,len}: force sample rate used to locate the plateau in time. 'len' = session-18 rule len(force)/(n_emg/2048)
    (reproduces session 18 bit for bit); 'fixed' = FORCE_FS_FIXED Hz for every file (sensitivity run, results/cemhsey_force201; see force_rate_check.py). DEFAULT = len (primary, session-18 rule).
  * --data-trial2 DIR: Day 1 Session 1 Trial 2 files (Zenodo-CRC-verified) -> kind 'trial1_vs_trial2' (ref = Trial 1, cur = Trial 2),
    a same-day, same-placement, between-trial reference next to the within-trial halves floor.
  * per-file fs_force is stored in the feature cache.

usage: /workspace/venvs/py312/bin/python -I cemhsey_drift.py [--data DIR] [--data-trial2 DIR] [--out DIR] [--jobs N] [--force-fs len|fixed]
"""
import argparse, glob, json, os, re, sys
from concurrent.futures import ProcessPoolExecutor
import numpy as np
import scipy.io as sio
from scipy import signal
from scipy.stats import rankdata

FS = 2048
WIN = 512  # 250 ms
FORCE_FS_FIXED = 201.0  # Hz; set from results/cemhsey/force_rate_check.txt (best-fit rate, median over files)
PAT = re.compile(r"S(\d+)_Day(\d+)_Session(\d+)_Task(\d+)_Trial(\d+)\.mat$")


def bad_channels(raw):
    amp = np.sqrt(np.mean(raw ** 2, axis=1))
    nz = amp != 0
    mu, sd = amp[nz].mean(), amp[nz].std(ddof=1)
    return (amp > mu + 3 * sd) | (amp <= max(mu - 3 * sd, 0)) | ~nz


def plateau(force, fs_force):
    k = max(1, int(round(0.25 * fs_force)))
    fsm = np.convolve(force, np.ones(k) / k, "same")  # 0.25 s moving average
    thr = 0.8 * np.percentile(fsm, 95)
    above = fsm >= thr
    best, cur, start, bs = 0, 0, 0, 0
    for i, a in enumerate(above):
        if a:
            if cur == 0:
                start = i
            cur += 1
            if cur > best:
                best, bs = cur, start
        else:
            cur = 0
    return bs / fs_force, (bs + best) / fs_force, float(np.median(force[bs:bs + best]))


def extract(path, cache_dir, force_fs_mode="len"):
    name = os.path.basename(path)
    cp = os.path.join(cache_dir, name.replace(".mat", ".npz"))
    if os.path.exists(cp):
        return cp
    m = sio.loadmat(path)
    raw = np.asarray(m["data_sEMG"], dtype=np.float64)
    force = np.asarray(m["data_force"], dtype=np.float64).ravel()
    dur = raw.shape[1] / FS
    fs_force = len(force) / dur  # QC only, and the plateau rate in 'len' mode (session 18)
    # QC gate: a corrupt file (e.g. S4_Day1_Session1_Task1_Trial1, listed as failed in the Zenodo record) has a
    # truncated force trace (256 samples, ~8.5 Hz) and mostly-zero EMG. Normal files: ~201 Hz force, ~all nonzero EMG.
    nz = float(np.mean(raw != 0))
    if fs_force < 100 or nz < 0.5:
        np.savez(cp, qc_fail=f"fs_force={fs_force:.1f}Hz emg_nonzero={nz:.3f}")
        return cp
    sos = signal.butter(4, [20, 500], btype="bandpass", fs=FS, output="sos")
    x = signal.sosfilt(sos, raw, axis=1)
    b, a = signal.iircomb(FS / 41, 10, ftype="notch", fs=FS)
    x = signal.lfilter(b, a, x, axis=1)
    fs_plat = FORCE_FS_FIXED if force_fs_mode == "fixed" else fs_force
    t0, t1, fplat = plateau(force, fs_plat)
    i0, i1 = int(np.ceil(t0 * FS)), int(np.floor(t1 * FS))
    nw = (i1 - i0) // WIN
    seg = x[:, i0:i0 + nw * WIN].reshape(x.shape[0], nw, WIN)
    rms = np.sqrt(np.mean(seg ** 2, axis=2)).T  # (nw, 320)
    mav = np.mean(np.abs(seg), axis=2).T
    np.savez(cp, rms=rms.astype(np.float32), mav=mav.astype(np.float32), bad=bad_channels(raw),
             t0=t0, t1=t1, force_plateau=fplat, mvc=float(np.asarray(m["MVC"]).ravel()[0]),
             n_samples=raw.shape[1], n_force=len(force), fs_force_used=fs_plat)
    return cp


def mmd2_unbiased(X, Y):
    Z = np.vstack([X, Y])
    sq = np.sum(Z ** 2, 1)
    D = np.maximum(sq[:, None] + sq[None, :] - 2 * Z @ Z.T, 0)
    med = np.median(D[np.triu_indices_from(D, 1)])
    K = np.exp(-D / med)
    n, m = len(X), len(Y)
    Kxx, Kyy, Kxy = K[:n, :n], K[n:, n:], K[:n, n:]
    return ((Kxx.sum() - np.trace(Kxx)) / (n * (n - 1)) + (Kyy.sum() - np.trace(Kyy)) / (m * (m - 1))
            - 2 * Kxy.mean())


def auc(scores, labels):
    r = rankdata(scores)
    n1 = labels.sum(); n0 = len(labels) - n1
    return (r[labels == 1].sum() - n1 * (n1 + 1) / 2) / (n1 * n0)


def lda_fit(X, y):
    mu0, mu1 = X[y == 0].mean(0), X[y == 1].mean(0)
    R = np.vstack([X[y == 0] - mu0, X[y == 1] - mu1])
    S = R.T @ R / len(R)
    # Ledoit-Wolf style shrinkage toward scaled identity (fixed analytic intensity)
    p = S.shape[0]; mu = np.trace(S) / p
    d2 = np.sum((S - mu * np.eye(p)) ** 2)
    b2 = min(sum(np.sum((np.outer(r, r) - S) ** 2) for r in R) / len(R) ** 2, d2)
    lam = b2 / d2 if d2 > 0 else 1.0
    Ss = lam * mu * np.eye(p) + (1 - lam) * S
    w = np.linalg.solve(Ss, mu1 - mu0)
    return w


def compare(ref, cur):
    """ref/cur: dict task -> npz-like dict. Returns per-task rows and pooled metrics."""
    tasks = sorted(set(ref) & set(cur))
    good = np.ones(320, bool)
    for d in list(ref.values()) + list(cur.values()):
        good &= ~d["bad"]
    rows = []
    Zr, Zc, tr, tc = [], [], [], []
    for t in tasks:
        lr, lc = np.log(ref[t]["rms"][:, good]), np.log(cur[t]["rms"][:, good])
        mr, mc = np.log(np.median(ref[t]["mav"][:, good], 0)), np.log(np.median(cur[t]["mav"][:, good], 0))
        Rr, Rc = np.median(lr, 0), np.median(lc, 0)
        mu, sd = lr.mean(0), lr.std(0, ddof=1) + 1e-9
        zr, zc = (lr - mu) / sd, (lc - mu) / sd
        rows.append(dict(task=t, n_ch=int(good.sum()), n_win_ref=len(lr), n_win_cur=len(lc),
                         rms_dlog=float(np.median(np.abs(Rc - Rr))), mav_dlog=float(np.median(np.abs(mc - mr))),
                         gain_log=float(np.median(Rc - Rr)), map_r=float(np.corrcoef(Rr, Rc)[0, 1]),
                         mmd2=float(mmd2_unbiased(zr, zc)),
                         mmd2_shape=float(mmd2_unbiased(*shape_z(lr, lc))),
                         force_ref=float(ref[t]["force_plateau"]), force_cur=float(cur[t]["force_plateau"])))
        Zr.append(lr); Zc.append(lc); tr += [t] * len(lr); tc += [t] * len(lc)
    # domain classifier, leave-one-task-out
    X = np.vstack(Zr + Zc); y = np.r_[np.zeros(sum(map(len, Zr))), np.ones(sum(map(len, Zc)))].astype(int)
    g = np.array(tr + tc)
    return rows, float(loto_auc(X, y, g, tasks)), float(loto_auc(X - X.mean(1, keepdims=True), y, g, tasks))


def shape_z(lr, lc):
    lr = lr - lr.mean(1, keepdims=True); lc = lc - lc.mean(1, keepdims=True)
    mu, sd = lr.mean(0), lr.std(0, ddof=1) + 1e-9
    return (lr - mu) / sd, (lc - mu) / sd


def loto_auc(X, y, g, tasks):
    sc = np.full(len(y), np.nan)
    for t in tasks:
        te = g == t; trn = ~te
        mu, sd = X[trn & (y == 0)].mean(0), X[trn & (y == 0)].std(0, ddof=1) + 1e-9
        w = lda_fit((X[trn] - mu) / sd, y[trn])
        sc[te] = ((X[te] - mu) / sd) @ w
    return auc(sc, y)


def load(cp):
    with np.load(cp) as z:
        return {k: z[k] for k in z.files}


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--data", default="/workspace/datasets/cemhsey/raw-data")
    ap.add_argument("--out", default="/workspace/claude_sessions/18_datasets-drift-onset/results/cemhsey")
    ap.add_argument("--jobs", type=int, default=3)
    ap.add_argument("--data-trial2", default="/workspace/datasets/cemhsey/raw-data-trial2")
    ap.add_argument("--force-fs", choices=["fixed", "len"], default="len")
    a = ap.parse_args()
    cache = os.path.join(a.out, "features"); os.makedirs(cache, exist_ok=True)
    files = sorted(glob.glob(os.path.join(a.data, "S*", "*.mat")))
    files2 = sorted(glob.glob(os.path.join(a.data_trial2, "S*", "*.mat")))
    with ProcessPoolExecutor(a.jobs) as ex:
        cps = list(ex.map(extract, files + files2, [cache] * (len(files) + len(files2)), [a.force_fs] * (len(files) + len(files2))))
    cps2 = cps[len(files):]; cps = cps[:len(files)]
    F, qc_fail = {}, {}
    for p, cp in zip(files, cps):
        s, d, ses, t, tr = map(int, PAT.search(p).groups())
        z = load(cp)
        if "qc_fail" in z:
            qc_fail[os.path.basename(p)] = str(z["qc_fail"])
            print(f"QC FAIL, excluded: {os.path.basename(p)} ({z['qc_fail']})", file=sys.stderr)
            continue
        F[(s, d, ses, t)] = z
    F2 = {}
    for p, cp in zip(files2, cps2):
        s2, d2, ses2, t2, tr2 = map(int, PAT.search(p).groups())
        z = load(cp)
        if "qc_fail" in z:
            print(f"QC FAIL, excluded: {os.path.basename(p)} ({z['qc_fail']})", file=sys.stderr); continue
        F2[(s2, d2, ses2, t2)] = z
    subjects = sorted({k[0] for k in F})
    per_task, per_day = [], []

    def run(s, kind, d, ref_key, cur_key):
        ref = {k[3]: v for k, v in F.items() if k[:3] == (s, *ref_key)}
        cur = {k[3]: v for k, v in F.items() if k[:3] == (s, *cur_key)}
        if len(set(ref) & set(cur)) < 2:
            print(f"skip S{s} {kind} d{d}: tasks ref={sorted(ref)} cur={sorted(cur)}", file=sys.stderr); return
        rows, A, A_shape = compare(ref, cur)
        for r in rows:
            per_task.append(dict(subject=s, kind=kind, day=d, **r))
        agg = {k: float(np.mean([r[k] for r in rows])) for k in ["rms_dlog", "mav_dlog", "gain_log", "map_r", "mmd2", "mmd2_shape"]}
        per_day.append(dict(subject=s, kind=kind, day=d, n_tasks=len(rows), n_ch=rows[0]["n_ch"], auc=A,
                            auc_shape=A_shape, **agg))

    def half(v, i):
        n = len(v["rms"]) // 2
        sl = slice(0, n) if i == 0 else slice(n, 2 * n)
        return dict(v, rms=v["rms"][sl], mav=v["mav"][sl])

    for s in subjects:
        # noise floor: first vs second half of the plateau windows of the same Day 1 Session 1 trial
        base = {k[3]: v for k, v in F.items() if k[:3] == (s, 1, 1)}
        if len(base) >= 2:
            rows, A, A_shape = compare({t: half(v, 0) for t, v in base.items()},
                                       {t: half(v, 1) for t, v in base.items()})
            for r in rows:
                per_task.append(dict(subject=s, kind="within_trial_halves", day=1, **r))
            agg = {k: float(np.mean([r[k] for r in rows]))
                   for k in ["rms_dlog", "mav_dlog", "gain_log", "map_r", "mmd2", "mmd2_shape"]}
            per_day.append(dict(subject=s, kind="within_trial_halves", day=1, n_tasks=len(rows),
                                n_ch=rows[0]["n_ch"], auc=A, auc_shape=A_shape, **agg))
        # same-day, same-placement, between-trial reference: Day 1 Session 1 Trial 1 (ref) vs Trial 2 (cur), Tasks 1-3
        r1 = {k[3]: v for k, v in F.items() if k[:3] == (s, 1, 1)}; r2 = {k[3]: v for k, v in F2.items() if k[:3] == (s, 1, 1)}
        if len(set(r1) & set(r2)) >= 2:
            rows, A, A_shape = compare(r1, r2)
            for r in rows:
                per_task.append(dict(subject=s, kind="trial1_vs_trial2", day=1, **r))
            agg = {k: float(np.mean([r[k] for r in rows]))
                   for k in ["rms_dlog", "mav_dlog", "gain_log", "map_r", "mmd2", "mmd2_shape"]}
            per_day.append(dict(subject=s, kind="trial1_vs_trial2", day=1, n_tasks=len(rows),
                                n_ch=rows[0]["n_ch"], auc=A, auc_shape=A_shape, **agg))
        run(s, "within_day1_ses2_vs_ses1", 1, (1, 1), (1, 2))
        days = sorted({k[1] for k in F if k[0] == s and k[2] == 1})
        for d in days:
            if d == 1:
                continue
            run(s, "vs_day1", d, (1, 1), (d, 1))
            if d - 1 in days:
                run(s, "vs_prev_day", d, (d - 1, 1), (d, 1))

    def csv(rows, path):
        keys = list(rows[0].keys())
        with open(path, "w") as f:
            f.write(",".join(keys) + "\n")
            for r in rows:
                f.write(",".join(f"{r[k]:.6g}" if isinstance(r[k], float) else str(r[k]) for k in keys) + "\n")
    csv(per_task, os.path.join(a.out, "per_task.csv"))
    csv(per_day, os.path.join(a.out, "per_day.csv"))

    metrics = ["rms_dlog", "mav_dlog", "gain_log", "map_r", "mmd2", "auc", "mmd2_shape", "auc_shape"]
    def table(kind, path, title):
        rows = [r for r in per_day if r["kind"] == kind]
        days = sorted({r["day"] for r in rows})
        L = [f"# {title}", "", "Per-subject cells: rms_dlog / mmd2 / auc. Means are across subjects for all metrics.", "",
             "| day | " + " | ".join(f"S{s} rms_dlog/mmd2/auc" for s in subjects) + " | mean " + " | mean ".join(metrics) + " |",
             "|---" * (1 + len(subjects) + len(metrics)) + "|"]
        for d in days:
            cells = []
            for s in subjects:
                r = [x for x in rows if x["subject"] == s and x["day"] == d]
                cells.append(f"{r[0]['rms_dlog']:.3f} / {r[0]['mmd2']:.3f} / {r[0]['auc']:.3f}" if r else "n/a")
            means = [np.mean([x[m] for x in rows if x["day"] == d]) for m in metrics]
            L.append(f"| {d} | " + " | ".join(cells) + " | " + " | ".join(f"{v:.3f}" for v in means) + " |")
        for rk, rt in [("within_trial_halves", "Noise floor A (Day 1 Session 1: first vs second half of each trial's plateau)"),
                       ("trial1_vs_trial2", "Reference B (Day 1 Session 1: Trial 1 vs Trial 2, same day and placement)"),
                       ("within_day1_ses2_vs_ses1", "Day 1 Session 2 vs Session 1 (NOT a same-condition reference: Session 2 MVC field is ~3.5x lower, see session_check.csv)")]:
            ref = [r for r in per_day if r["kind"] == rk]
            L += ["", rt + ":", "", "| subject | " + " | ".join(metrics) + " |", "|---" * (1 + len(metrics)) + "|"]
            for r in ref:
                L.append(f"| S{r['subject']} | " + " | ".join(f"{r[m]:.3f}" for m in metrics) + " |")
        open(path, "w").write("\n".join(L) + "\n")
    table("vs_day1", os.path.join(a.out, "table_vs_day1.md"), "CEMHSEY shift vs Day 1 (Session 1, Tasks 1-3, Trial 1)")
    table("vs_prev_day", os.path.join(a.out, "table_consecutive.md"), "CEMHSEY day-to-day shift (day d vs day d-1)")

    summ = {}
    for kind in ["within_trial_halves", "trial1_vs_trial2", "within_day1_ses2_vs_ses1", "vs_day1", "vs_prev_day"]:
        rows = [r for r in per_day if r["kind"] == kind]
        if not rows:
            continue
        summ[kind] = {m: dict(n=len(rows), median=float(np.median([r[m] for r in rows])),
                              min=float(np.min([r[m] for r in rows])), max=float(np.max([r[m] for r in rows])))
                      for m in metrics}
    # per-file QC
    qc = dict(n_files=len(F), plateau_s=[float(np.median([v["t1"] - v["t0"] for v in F.values()])),
                                         float(min(v["t1"] - v["t0"] for v in F.values()))],
              n_windows_min=int(min(len(v["rms"]) for v in F.values())),
              bad_ch_per_file_median=float(np.median([v["bad"].sum() for v in F.values()])),
              bad_ch_per_file_max=int(max(v["bad"].sum() for v in F.values())))
    qc["excluded_qc_fail"] = qc_fail
    qc["force_fs_mode"] = a.force_fs; qc["force_fs_fixed_hz"] = FORCE_FS_FIXED if a.force_fs == "fixed" else None
    qc["n_trial2_files"] = len(F2)
    summ["qc"] = qc
    json.dump(summ, open(os.path.join(a.out, "summary.json"), "w"), indent=1)
    print(json.dumps(summ, indent=1))


if __name__ == "__main__":
    main()
