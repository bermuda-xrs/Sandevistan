"""FC r2: independent map_r (Pearson r of per-channel ln-RMS maps), vs Day1, day-to-day, floor A, ref B; also the S1-S3/S4-S6 split for rms_dlog/mmd2 from FC per-subject-day CSV."""
import json
import numpy as np, glob, re, sys
mode = sys.argv[1] if len(sys.argv) > 1 else "len"
D = f"scratch/feat_{mode}" if mode == "len" else "scratch/feat"; D2 = D.replace("feat", "feat_trial2", 1) if mode != "len" else "scratch/feat_trial2_len"
rx = re.compile(r"S(\d+)_Day(\d+)_Session(\d+)_Task(\d+)_Trial(\d+)")
def load(d):
    F = {}
    for p in glob.glob(d + "/*.npz"):
        k = tuple(map(int, rx.search(p).groups())); z = np.load(p); F[k] = (z["wr_c_lr"], z["good"], json.loads(str(z["qc"])) if False else None)
    return F
F = load(D); F2 = load(D2)
bad = {k for k in F if F[k][0].shape[0] < 10}
def lm(k, FF=F, half=None):
    W = FF[k][0]
    if half is not None: h = len(W) // 2; W = W[:h] if half == 0 else W[h:2 * h]
    return np.log(np.median(W, 0))  # window-median RMS (author-style), ln
def r(a, b, g): return float(np.corrcoef(a[g], b[g])[0, 1])
vs1, prev, fl, tb = [], [], [], []
for s in range(1, 7):
    for d in range(2, 12):
        for ref, lst in ((1, vs1), (d - 1, prev)):
            ts = [t for t in (1, 2, 3) if (s, d, 1, t, 1) in F and (s, ref, 1, t, 1) in F and (s, d, 1, t, 1) not in bad and (s, ref, 1, t, 1) not in bad]
            g = np.ones(320, bool)
            for t in ts: g &= F[(s, d, 1, t, 1)][1] & F[(s, ref, 1, t, 1)][1]
            lst.append(np.mean([r(lm((s, d, 1, t, 1)), lm((s, ref, 1, t, 1)), g) for t in ts]))
    ts = [t for t in (1, 2, 3) if (s, 1, 1, t, 1) in F and (s, 1, 1, t, 1) not in bad]
    g = np.ones(320, bool)
    for t in ts: g &= F[(s, 1, 1, t, 1)][1]
    fl.append(np.mean([r(lm((s, 1, 1, t, 1), half=0), lm((s, 1, 1, t, 1), half=1), g) for t in ts]))
    ts = [t for t in (1, 2, 3) if (s, 1, 1, t, 2) in F2 and (s, 1, 1, t, 1) in F and (s, 1, 1, t, 1) not in bad]
    tb.append(np.mean([r(lm((s, 1, 1, t, 2), F2), lm((s, 1, 1, t, 1)), F2[(s, 1, 1, t, 2)][1] & F[(s, 1, 1, t, 1)][1]) for t in ts]))
f = lambda x: "%.3f [%.3f-%.3f] n=%d" % (np.median(x), min(x), max(x), len(x))
print(mode, "map_r vsD1", f(vs1), "| prev", f(prev), "| floorA", f(fl), "| refB", f(tb))
print("  report: vsD1 0.807 [0.517-0.985]; prev 0.910 [0.537-0.994]; floorA 0.998 [0.978-0.998]; refB 0.983 [0.963-0.996]")
