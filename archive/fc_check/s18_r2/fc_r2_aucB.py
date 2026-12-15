"""FC r2: AUC for reference B (Trial1 vs Trial2) and floor A, independent shrinkage-LDA leave-one-task-out; plus S1-S3/S4-S6 mmd2 splits from author per_day.csv"""
import numpy as np, glob, re, csv, sys
from sklearn.discriminant_analysis import LinearDiscriminantAnalysis
from sklearn.metrics import roc_auc_score
rx = re.compile(r"S(\d+)_Day(\d+)_Session(\d+)_Task(\d+)_Trial(\d+)")
def load(d):
    F = {}
    for p in glob.glob(d + "/*.npz"):
        k = tuple(map(int, rx.search(p).groups())); z = np.load(p); F[k] = (z["wr_c_lr"], z["good"])
    return F
def auc_lto(ref, cur):
    tasks = sorted(set(ref) & set(cur)); S, L = [], []
    for t in tasks:
        tr = [u for u in tasks if u != t]
        X = np.vstack([ref[u] for u in tr] + [cur[u] for u in tr]); y = np.r_[[0] * sum(len(ref[u]) for u in tr), [1] * sum(len(cur[u]) for u in tr)]
        clf = LinearDiscriminantAnalysis(solver="lsqr", shrinkage="auto").fit(X, y)
        S.append(clf.decision_function(np.vstack([ref[t], cur[t]]))); L.append(np.r_[[0] * len(ref[t]), [1] * len(cur[t])])
    return roc_auc_score(np.concatenate(L), np.concatenate(S))
for D, D2 in (("scratch/feat_len", "scratch/feat_trial2_len"), ("scratch/feat", "scratch/feat_trial2")):
    F, F2 = load(D), load(D2); B, A = [], []
    for s in range(1, 7):
        ts = [t for t in (1, 2, 3) if (s, 1, 1, t, 1) in F and (s, 1, 1, t, 2) in F2 and F[(s, 1, 1, t, 1)][0].shape[0] > 10]
        g = np.ones(320, bool)
        for t in ts: g &= F[(s, 1, 1, t, 1)][1] & F2[(s, 1, 1, t, 2)][1]
        B.append(auc_lto({t: np.log(F[(s, 1, 1, t, 1)][0][:, g]) for t in ts}, {t: np.log(F2[(s, 1, 1, t, 2)][0][:, g]) for t in ts}))
        g = np.ones(320, bool)
        for t in ts: g &= F[(s, 1, 1, t, 1)][1]
        hl = {t: F[(s, 1, 1, t, 1)][0] for t in ts}
        A.append(auc_lto({t: np.log(w[:len(w) // 2][:, g]) for t, w in hl.items()}, {t: np.log(w[len(w) // 2:2 * (len(w) // 2)][:, g]) for t, w in hl.items()}))
    print(D, "AUC refB median %.3f [%.3f-%.3f]" % (np.median(B), min(B), max(B)), "| floorA median %.3f [%.3f-%.3f]" % (np.median(A), min(A), max(A)), "(report: B 0.591 [0.425-0.757], A 0.599 [0.445-0.719])")
rows = [r for r in csv.DictReader(open("scratch/author_tree/results/cemhsey/per_day.csv")) if r["kind"] == "vs_day1"]
for g in ((1, 2, 3), (4, 5, 6)):
    sel = [r for r in rows if int(r["subject"]) in g]; print("group", g, "rms %.3f mmd2 %.3f map_r %.3f" % tuple(np.median([float(r[m]) for r in sel]) for m in ("rms_dlog", "mmd2", "map_r")))
