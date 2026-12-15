"""FC PR #16 round 2/3 (head fed38af; full rerun of the round-1 check_PR16.py): independent recomputation of every number from the 40 raw chunks.
ALL SYNTHETIC. Read-only. Own code: gate, CP intervals, Fisher, realised spread, probit fit, subject bootstrap,
noncentral t. Nothing imported from scripts/sd_stress.py or row12_power_sim.py. Writes check_PR16_r2_out.json."""
import glob, hashlib, json, os, sys
from multiprocessing import Pool
import numpy as np, pint
from scipy import optimize, stats

U = pint.UnitRegistry(); Q = U.Quantity
RAW = "/workspace/claude_sessions/9_sd-stress/raw-data"
REPO = "/workspace/fc_check/sessions_r1/src_PR16_r2"
OUT = "/workspace/fc_check/sessions_r1/check_PR16_r2_out.json"
CFG = [(12, 4, 10), (8, 6, 10), (10, 6, 10), (12, 6, 10), (14, 6, 10), (16, 6, 10)]
RISES = [10, 20, 30, 40, 80]; LEADS = [74.67, 68.67]
GATE = Q(68.67, "ms"); NS, NT = 3, 10; ALPHA = 0.05; MISSCAP = 0.10
GRID = [8, 12, 16, 20, 24, 28, 32, 40, 48, 56, 64, 80, 96, 128, 160, 192, 256, 320, 400, 512]
NBOOT = int(os.environ.get("NBOOT", 1000)); MYSEED = 7160016
G = GATE.to("ms").m

# ---------------------------------------------------------------- load + integrity
files = sorted(glob.glob(f"{RAW}/raw_*.npz"))
man = dict(reversed(l.split()) for l in open(f"{REPO}/results/sd_stress/raw_manifest.sha256") if l.strip())
Z = [np.load(f) for f in files]
ids = np.concatenate([z["studies"] for z in Z])
EMG = np.concatenate([z["emg"] for z in Z]).reshape(16000, 5, NS, NT)
IMU = np.concatenate([z["imu"] for z in Z]).reshape(16000, 6, 2, NS, NT)
OFF = np.concatenate([z["off"] for z in Z]).reshape(16000, 6, NS, NT)

def integrity():
    r = {}
    r["n_files"] = len(files); r["bytes_MB"] = sum(os.path.getsize(f) for f in files) / 1e6
    r["MiB"] = sum(os.path.getsize(f) for f in files) / 2**20
    r["sha_match"] = sum(hashlib.sha256(open(f, "rb").read()).hexdigest() == man.get(os.path.basename(f)) for f in files)
    r["manifest_entries"] = len(man)
    r["ids_ok"] = ids.tolist() == list(range(1000, 2000))
    r["chunk_sizes"] = sorted({len(z["studies"]) for z in Z})
    r["heads"] = sorted({str(z["head"]) for z in Z}); r["numpy"] = sorted({str(z["numpy"]) for z in Z})
    h = [hashlib.sha1(EMG[i].tobytes() + IMU[i].tobytes()).hexdigest() for i in range(16000)]
    r["distinct_subject_records"] = len(set(h))
    hs = [hashlib.sha1(OFF[i, 1].tobytes()).hexdigest() for i in range(16000)]
    r["distinct_subject_offsets"] = len(set(hs))
    # chunk-overlap probe: lag-1 correlation of subject offsets across consecutive studies (should be ~0)
    so = OFF[:, 1].mean((1, 2)).reshape(1000, 16)
    r["corr_consecutive_study_means"] = float(np.corrcoef(so[:-1].mean(1), so[1:].mean(1))[0, 1])
    return r

# ---------------------------------------------------------------- own statistics
def cp(k, n):
    ci = stats.binomtest(int(k), int(n)).proportion_ci(0.95, method="exact")
    return float(ci.low), float(ci.high)

def subj(x):  # x (S,3,10) -> subject mean (mean of session means over detected trials), missed count
    out = np.full(x.shape[0], np.nan); miss = np.isnan(x).sum((1, 2))
    for s in range(x.shape[0]):
        sm = [np.mean(v[np.isfinite(v)]) for v in x[s] if np.isfinite(v).any()]
        if sm: out[s] = np.mean(sm)
    return out, miss

def gate(m, miss, n):
    k = m.size // n; res = np.zeros(k, bool)
    for b in range(k):
        v = m[b * n:(b + 1) * n]; v = v[np.isfinite(v)]
        if v.size < 2: continue
        lb = v.mean() - stats.t.ppf(1 - ALPHA, v.size - 1) * v.std(ddof=1) / np.sqrt(v.size)
        res[b] = (lb > G) and (miss[b * n:(b + 1) * n].sum() / (n * NS * NT) <= MISSCAP)
    return res

def gate_fast(m, miss, n):  # vectorised version of my gate (checked equal to gate() below)
    k = m.size // n; M = m[:k * n].reshape(k, n); C = np.isfinite(M).sum(1)
    mu = np.nanmean(M, 1); sd = np.nanstd(M, 1, ddof=1)
    lb = mu - stats.t.ppf(1 - ALPHA, np.maximum(C - 1, 1)) * sd / np.sqrt(C)
    return (C >= 2) & (lb > G) & (miss[:k * n].reshape(k, n).sum(1) / (n * NS * NT) <= MISSCAP)

def nll(b, x, k, m):
    p = np.clip(stats.norm.cdf(b[0] + b[1] * x), 1e-15, 1 - 1e-15)
    return -np.sum(k * np.log(p) + (m - k) * np.log1p(-p))

def probit(ks, ms):
    ks, ms = np.asarray(ks, float), np.asarray(ms, float)
    if ks.sum() in (0, ms.sum()): return None
    x = np.sqrt(np.array(GRID, float))
    best = None
    for b0 in ([-3.0, 1.0], [-1.0, 0.3], [-6.0, 2.0]):
        r = optimize.minimize(nll, b0, args=(x, ks, ms), method="Nelder-Mead",
                              options=dict(xatol=1e-10, fatol=1e-12, maxiter=20000))
        if best is None or r.fun < best.fun: best = r
    return best.x

def n80(b):
    if b is None or b[1] <= 0: return np.inf
    r = (stats.norm.ppf(0.8) - b[0]) / b[1]
    return r * r if r > 0 else 0.0

def nct_n(eff, sd):
    if eff <= 0: return None
    for n in range(2, 5001):
        tc = stats.t.ppf(1 - ALPHA, n - 1)
        if stats.nct.sf(tc, n - 1, eff * np.sqrt(n) / sd) >= 0.8: return n
    return None

def sweep(m, q):
    p = [gate_fast(m, q, n) for n in GRID]
    return [int(v.sum()) for v in p], [int(v.size) for v in p]

def need(m, q, boot=True, seed=MYSEED, theirs=False):
    eff = float(np.nanmean(m) - G); sd = float(np.nanstd(m, ddof=1))
    ks, ms = sweep(m, q); b = probit(ks, ms); x = n80(b)
    out = dict(eff=eff, sd=sd, ks=ks, ms=ms, b=None if b is None else b.tolist(), n80=x, nct=nct_n(eff, sd))
    if not np.isfinite(x) or eff <= 0: return out
    n = max(2, int(np.ceil(x))); p = gate_fast(m, q, n); out["check"] = [n, int(p.sum()), int(p.size)]
    if boot:
        rng = np.random.default_rng(seed); bs = np.empty(NBOOT)
        for i in range(NBOOT):
            pk = rng.integers(0, m.size, m.size)
            bs[i] = n80(probit(*sweep(m[pk], q[pk])))
        out["lo"], out["hi"] = (float(v) for v in np.percentile(bs, [2.5, 97.5], method="nearest" if theirs else "linear"))
        out["boot_inf"] = int(np.isinf(bs).sum())
    return out

def lead(ci, ri, li):
    return (IMU[:, ci, li] - EMG[:, ri]) * 1000.0

def cell(key):
    ci, ri, li = key; L = LEADS[li]
    x = lead(ci, ri, li); tru = L + OFF[:, ci]; e = x - tru; ok = np.isfinite(e)
    bias = float(e[ok].mean())
    r = dict(cfg=ci, rise=RISES[ri], lead=L, n_miss=int((~ok).sum()), bias=bias, med=float(np.median(e[ok])),
             sd=float(e[ok].std(ddof=1)), early=int((e[ok] < -100).sum()), late=int((e[ok] > 100).sum()))
    for tag, y in (("raw", x), ("unb", x - bias)):
        m, q = subj(y); p = gate(m, q, 16)
        assert np.array_equal(p, gate_fast(m, q, 16))
        r[tag] = dict(k=int(p.sum()), m=int(p.size), mean=float(np.nanmean(m)), sd=float(np.nanstd(m, ddof=1)),
                      nsubj_missing=int(np.isnan(m).sum()))
        if L == LEADS[0]:
            r[tag]["need"] = need(m, q)
    return r

def true_cell(key):
    ci, li = key; L = LEADS[li]
    m, q = subj(L + OFF[:, ci]); p = gate(m, q, 16)
    r = dict(cfg=ci, lead=L, k=int(p.sum()), m=int(p.size), mean=float(m.mean()), sd=float(m.std(ddof=1)))
    if L == LEADS[0]: r["need"] = need(m, q)
    return r

def realised(ci):
    o = OFF[:, ci]; vt = o.var(-1, ddof=1).mean(); s = o.mean(-1)
    vs = s.var(-1, ddof=1).mean() - vt / NT; m = o.mean((1, 2))
    vsu = m.var(ddof=1) - vs / NS - vt / (NS * NT); sd = m.std(ddof=1); n = m.size
    lo = sd * np.sqrt((n - 1) / stats.chi2.ppf(0.975, n - 1)); hi = sd * np.sqrt((n - 1) / stats.chi2.ppf(0.025, n - 1))
    c = CFG[ci]; des = np.sqrt(c[0] ** 2 + c[1] ** 2 / NS + c[2] ** 2 / (NS * NT))
    return dict(subject=float(np.sqrt(vsu)), session=float(np.sqrt(vs)), trial=float(np.sqrt(vt)), sd_mean=float(sd),
                lo=float(lo), hi=float(hi), design=float(des), mean=float(m.mean()))

if __name__ == "__main__":
    R = dict(integrity=integrity())
    print(json.dumps(R["integrity"], indent=1))
    # my loop gate vs my vectorised gate on random leads incl. misses (equality asserted in cell() too)
    keys = [(c, r, l) for c in range(6) for r in range(5) for l in range(2)]
    with Pool(7) as p:
        R["cells"] = p.map(cell, keys, chunksize=1)
        R["true"] = p.map(true_cell, [(c, l) for c in range(6) for l in range(2)], chunksize=1)
    R["realised"] = [realised(c) for c in range(6)]
    R["cp"] = {f"{c['cfg']}_{c['rise']}_{c['lead']}_{t}": cp(c[t]["k"], c[t]["m"]) for c in R["cells"] for t in ("raw", "unb")}
    json.dump(R, open(OUT, "w"), indent=1, default=float)
    print("done", OUT)
