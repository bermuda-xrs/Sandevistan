"""FC PR #16 round 2/3 (head fed38af; rerun of round-1 resim with the fed38af package): independent regeneration of the raw data. ALL SYNTHETIC. Read-only.
A. Seed tree: zero-pad bug probe and key-collision audit of every spawn key the run uses.
B. Offsets ('off') of ALL 16000 subjects x 6 configs regenerated from my own SeedSequence code (no import of
   row12_power_sim / sd_stress) and compared with raw-data.
C. Full signal re-simulation of a 48-subject sample (my own signal generators from the documented method:
   smoothstep EMG burst, SNR 15*gain, 2 kHz, 4 s; minimum-jerk 60 deg move, 150 Hz, 0.3 deg noise; package
   detectors at default params, as the doc says) compared with raw emg/imu onsets."""
import glob, itertools, os, sys
from multiprocessing import Pool
import numpy as np, pint
sys.path.insert(0, "/workspace/fc_check/sessions_r1/src_PR16_r2/src")
from emg_onset_lead.detect import EmgOnsetDetector, EmgParams, ImuOnsetDetector, ImuParams

U = pint.UnitRegistry(); Q = U.Quantity
RAW = "/workspace/claude_sessions/9_sd-stress/raw-data"
ROOT = 20261122
CFG = [(12, 4, 10), (8, 6, 10), (10, 6, 10), (12, 6, 10), (14, 6, 10), (16, 6, 10)]
RISES = [10, 20, 30, 40, 80]; LEADS = [74.67, 68.67]
FS_E, FS_I, TLEN = Q(2000, "Hz"), Q(150, "Hz"), Q(4, "s")
NE, NI = int((TLEN * FS_E).to("").m), int((TLEN * FS_I).to("").m)

def rng(*k):
    return np.random.default_rng(np.random.SeedSequence(ROOT, spawn_key=k))

# ---------------- A
print("== A. seed tree ==")
st = lambda ss: ss.generate_state(8).tolist()
pad = st(np.random.SeedSequence([5, 7])) == st(np.random.SeedSequence([5, 7, 0]))
print("entropy-list zero-pad bug reproduces on this numpy ([5,7]==[5,7,0]):", pad)
for k in [(1000, 3), (1000, 3, 0)], [(1000, 3, 1), (1000, 3, 1, 0)], [(1000, 3, 1, 1), (1000, 3, 1, 1, 0)]:
    print(f"spawn_key {k[0]} == {k[1]}:", st(np.random.SeedSequence(ROOT, spawn_key=k[0])) == st(np.random.SeedSequence(ROOT, spawn_key=k[1])))
keys = set(); n = 0
for s in (1000, 1999):
    for i in range(16):
        ks = [(s, i, 0)] + [(s, i, 1 + j, 0) for j in range(3)] + \
             [(s, i, 1 + j, 1 + k, t) for j in range(3) for k in range(10) for t in range(3)]
        n += len(ks); keys |= set(ks)
print(f"distinct spawn keys in two studies: {len(keys)} of {n}")
sts = {tuple(st(np.random.SeedSequence(ROOT, spawn_key=k))) for k in keys}
print(f"distinct generated states: {len(sts)} of {len(keys)}")
print("study ids used here 1000-1999 vs row-12 doc 0-249 overlap:", bool(set(range(1000, 2000)) & set(range(250))))

# ---------------- B
def design(s, i):
    so = rng(s, i, 0).normal(0, 8.0)
    se, gain, eps, ton = np.empty(3), np.empty(3), np.empty((3, 10)), np.empty((3, 10))
    for j in range(3):
        r = rng(s, i, 1 + j, 0); se[j] = r.normal(0, 6.0); gain[j] = r.uniform(0.7, 1.3)
        for k in range(10):
            r = rng(s, i, 1 + j, 1 + k, 0); eps[j, k] = r.normal(0, 10.0); ton[j, k] = r.uniform(1.5, 2.5)
    return so, se, gain, eps, ton

def offs(si):
    s, i = si
    so, se, gain, eps, ton = design(s, i)
    return np.stack([so * c[0] / 8 + (se * c[1] / 6)[:, None] + eps * c[2] / 10 for c in CFG])

files = sorted(glob.glob(f"{RAW}/raw_*.npz"))
Z = [np.load(f) for f in files]
ids = np.concatenate([z["studies"] for z in Z])
off_raw = np.concatenate([z["off"] for z in Z])  # (1000,16,6,3,10)
if __name__ == "__main__":
    with Pool(7) as p:
        mine = np.array(p.map(offs, [(int(s), i) for s in ids for i in range(16)], chunksize=64)).reshape(off_raw.shape)
    d = np.abs(mine - off_raw)
    print("\n== B. offsets of all 16000 subjects x 6 configs ==")
    print(f"max |mine - raw| = {d.max():.3e} ms; exact equal: {np.mean(d == 0):.6f} of {d.size} values")

    # ---------------- C
    def smooth(r): r = np.clip(r, 0, 1); return r * r * (3 - 2 * r)
    def minjerk(x): x = np.clip(x, 0, 1); return x**3 * (10 - 15 * x + 6 * x * x)
    te = np.arange(NE) / FS_E.m; ti = np.arange(NI) / FS_I.m
    def onset(res): return res.onset_s if res.baseline_rest_ok and res.onset_s is not None else np.nan
    def subj(key):
        s, i = key
        so, se, gain, eps, ton = design(s, i)
        of = offs((s, i))
        emg = np.full((5, 3, 10), np.nan); imu = np.full((6, 2, 3, 10), np.nan)
        for j, k in itertools.product(range(3), range(10)):
            noise = rng(s, i, 1 + j, 1 + k, 1).normal(0, 1, NE)
            for ri, r in enumerate(RISES):
                x = (1 + (15.0 * gain[j] - 1) * smooth((te - ton[j, k]) / (r / 1e3))) * noise
                emg[ri, j, k] = onset(EmgOnsetDetector.run(x, FS_E.m, EmgParams(), max(1, round(0.05 * FS_E.m))))
            an = rng(s, i, 1 + j, 1 + k, 2).normal(0, 0.3, NI)
            for ci in range(6):
                for li, L in enumerate(LEADS):
                    a = 20 + 60 * minjerk((ti - (ton[j, k] + (L + of[ci, j, k]) / 1e3)) / 0.5) + an
                    imu[ci, li, j, k] = onset(ImuOnsetDetector.run(a, FS_I.m, ImuParams(), max(1, round(0.05 * FS_I.m))))
        return emg, imu
    g = np.random.default_rng(160016)
    pick = [(int(Z[c]["studies"][g.integers(0, 25)]), int(g.integers(0, 16))) for c in range(40)]
    pick += [(1000, 0), (1000, 15), (1999, 15), (1500, 7), (1975, 0), (1234, 9), (1777, 3), (1042, 12)]
    with Pool(7) as p:
        res = p.map(subj, pick, chunksize=1)
    pos = {int(s): n for n, s in enumerate(ids)}
    emg_raw = np.concatenate([z["emg"] for z in Z]); imu_raw = np.concatenate([z["imu"] for z in Z])
    de, di, ne, ni = 0.0, 0.0, 0, 0
    for (s, i), (e, m) in zip(pick, res):
        re, rm = emg_raw[pos[s], i], imu_raw[pos[s], i]
        assert np.array_equal(np.isnan(e), np.isnan(re)) and np.array_equal(np.isnan(m), np.isnan(rm)), (s, i)
        de = max(de, np.nanmax(np.abs(e - re))); di = max(di, np.nanmax(np.abs(m - rm)))
        ne += np.isfinite(e).sum(); ni += np.isfinite(m).sum()
    print(f"\n== C. full re-simulation of {len(pick)} subjects ({ne} EMG + {ni} IMU onsets) ==")
    print(f"NaN pattern identical: True; max |EMG onset diff| = {de:.3e} s; max |IMU onset diff| = {di:.3e} s")
