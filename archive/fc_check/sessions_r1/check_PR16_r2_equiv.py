"""FC PR #16 round 2/3: is the author's surviving mutant ("c >= 2" guard dropped in gate_blocks) equivalent?
Load the head sd_stress.py and a copy with the guard removed; compare gate_blocks on (a) every 16-subject block of
every real cell (raw and bias removed, both leads) and (b) 200,000 fuzzed blocks biased toward 0, 1 and 2 usable
subjects, extreme means, and the miss cap. Also report warnings/exceptions. SYNTHETIC. Read-only."""
import importlib.util, sys, warnings
import numpy as np
R = "/workspace/fc_check/sessions_r1/src_PR16_r2"
sys.path.insert(0, f"{R}/src"); sys.path.insert(0, f"{R}/scripts")
def load(name, text):
    spec = importlib.util.spec_from_loader(name, loader=None); m = importlib.util.module_from_spec(spec)
    m.__file__ = f"{R}/scripts/sd_stress.py"; exec(compile(text, m.__file__, "exec"), m.__dict__); return m
orig = open(f"{R}/scripts/sd_stress.py").read()
assert orig.count("return (c >= 2) & ") == 1
A = load("ss_head", orig); Bm = load("ss_mut", orig.replace("return (c >= 2) & ", "return "))
print("dropped guard; mutant source differs only there:", orig.replace("return (c >= 2) & ", "return ") != orig)
# (a) real cells
sys.argv = ["x"]; sys.path.insert(0, "/workspace/fc_check/sessions_r1")
import check_PR16_r2 as C
nd = nb = 0
for ci in range(6):
    for ri in range(5):
        for li in range(2):
            x = C.lead(ci, ri, li); bias = np.nanmean(x - (C.LEADS[li] + C.OFF[:, ci]))
            for y in (x, x - bias):
                m, q = A.subject_stats(y)
                for n in A.N_GRID:
                    a, b = A.gate_blocks(m, q, n), Bm.gate_blocks(m, q, n); nd += int((a != b).sum()); nb += a.size
for ci in range(6):
    for L in C.LEADS:
        m, q = A.subject_stats(L + C.OFF[:, ci])
        for n in A.N_GRID:
            a, b = A.gate_blocks(m, q, n), Bm.gate_blocks(m, q, n); nd += int((a != b).sum()); nb += a.size
print(f"(a) real data: {nd} differences in {nb} block decisions (all cells, both tags, no-detector, every grid n)")
# (b) fuzz
rng = np.random.default_rng(16002); nd = nb = 0; cvals = {}; caught = []
for t in range(20000):
    n = int(rng.choice([2, 3, 4, 8, 16])); k = int(rng.integers(1, 6))
    m = rng.normal(rng.choice([60, 68.67, 75, 200]), rng.choice([0, 1e-9, 1, 10]), k * n)
    # force 0, 1 or 2 usable subjects in many blocks
    for b in range(k):
        u = int(rng.choice([0, 1, 1, 2, n]))
        idx = rng.permutation(n)[: n - u]; m[b * n + idx] = np.nan
    q = rng.integers(0, 4, k * n) * rng.integers(0, 2)
    with warnings.catch_warnings(record=True) as w:
        warnings.simplefilter("always")
        try:
            a = A.gate_blocks(m, q, n); b = Bm.gate_blocks(m, q, n)
        except Exception as e:
            caught.append(repr(e)); continue
    c = np.isfinite(m[: k * n].reshape(k, n)).sum(1)
    for cc in c: cvals[int(cc)] = cvals.get(int(cc), 0) + 1
    nd += int((a != b).sum()); nb += a.size
print(f"(b) fuzz: {nd} differences in {nb} blocks; blocks by usable-subject count (first 4): "
      f"{ {k: cvals[k] for k in sorted(cvals)[:4]} }; exceptions: {len(caught)}")
# why: what the mutant computes for c = 0 and c = 1
for v in ([np.nan, np.nan], [90.0, np.nan], [1e6, np.nan]):
    mm = np.array(v); print(f"   block {v}: head {A.gate_blocks(mm, np.zeros(2, int), 2).tolist()}, mutant {Bm.gate_blocks(mm, np.zeros(2, int), 2).tolist()}")
from scipy import stats
print("   t.ppf(0.95, df=0) =", stats.t.ppf(0.95, 0), "; t.ppf(0.95, df=-1) =", stats.t.ppf(0.95, -1), "; nan > 68.67 =", bool(np.nan > 68.67))
