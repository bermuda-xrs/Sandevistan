"""FC independent check of PR #6 (f26fd42) wording and PR #7 (524059c) SyntheticSource seed fix.
SYNTHETIC DATA ONLY. Own code; repo code is only run in subprocesses to compare outputs bit-exactly
(sections C, F). Run with the 3.12 venv in src_PR67/venv312 (numpy 2.5.5, scipy 1.18.1, pint 0.26.2)."""
import json, subprocess, sys, os, numpy as np, pint
from scipy import stats
from numpy.random import SeedSequence, default_rng
from numpy.random.bit_generator import _coerce_to_uint32_array
ROOT = os.path.dirname(os.path.abspath(__file__)) + "/src_PR67"
PY = ROOT + "/venv312/bin/python"
print(f"numpy {np.__version__}, scipy {__import__('scipy').__version__}, pint {pint.__version__}")
same = lambda a, b, **k: np.array_equal(SeedSequence(a, **k).generate_state(8), SeedSequence(b, **k).generate_state(8))

print("\n== A. SeedSequence padding (PR #6 wording)")
print("default_rng([7,3]) draws == default_rng([7,3,0]):", np.array_equal(default_rng([7, 3]).normal(size=5), default_rng([7, 3, 0]).normal(size=5)))
for a, b in [([5, 3], [5, 3, 0]), ([5, 3], [5, 3, 0, 0]), ([1, 2, 3], [1, 2, 3, 0]), ([1, 2, 3, 4], [1, 2, 3, 4, 0]),
             ([5, 3], [5, 3, 0, 0, 0]), ([0], [0, 0, 0, 0]), (0, [0])]:
    print(f"  state{a} == state{b}: {same(a, b)}")
print("  pool_size=8: [1,2,3,4] == [1,2,3,4,0]:", same([1, 2, 3, 4], [1, 2, 3, 4, 0], pool_size=8), "-> padding is to the pool size, not to 4 per se")
print("  words not elements: [2**40,1] (3 words) == [2**40,1,0]:", same([2**40, 1], [2**40, 1, 0]),
      "| [2**40,1,2] (4 words) == [2**40,1,2,0]:", same([2**40, 1, 2], [2**40, 1, 2, 0]))
print("  conversion does not pad: _coerce_to_uint32_array([5,3]) =", _coerce_to_uint32_array([5, 3]).tolist(),
      "; SeedSequence([5,3]).entropy =", SeedSequence([5, 3]).entropy)
print("  spawn keys not padded: key (5,3) == (5,3,0):", np.array_equal(SeedSequence(9, spawn_key=(5, 3)).generate_state(8), SeedSequence(9, spawn_key=(5, 3, 0)).generate_state(8)))
print("  explicit fill with spawn key (get_assembled_entropy): SeedSequence(9,spawn_key=(1,)) == SeedSequence([9,0,0,0],spawn_key=(1,)):",
      np.array_equal(SeedSequence(9, spawn_key=(1,)).generate_state(8), SeedSequence([9, 0, 0, 0], spawn_key=(1,)).generate_state(8)))

print("\n== B. Design subject-mean SD (pint)")
u = pint.UnitRegistry(); ms = u.ms
sd_subj, sd_sess, sd_tr, S, T = 8 * ms, 6 * ms, 10 * ms, 3, 10
design = ((sd_subj**2 + sd_sess**2 / S + sd_tr**2 / (S * T)) ** 0.5).to(ms)
# legacy: coefficients of independent unit normals (z_subj, z_sess1, z_sess2, 30 trial z) in the subject mean
c_leg = np.r_[8 * (1 + 0.75 / S), [6 / S] * (S - 1), [10 / (S * T)] * (S * T)]
c_new = np.r_[8, [6 / S] * S, [10 / (S * T)] * (S * T)]
print(f"design {design:.4f}; via coefficient vector {np.linalg.norm(c_new):.4f} ms; legacy theory {np.linalg.norm(c_leg):.4f} ms")
DESIGN, LEGACY = np.linalg.norm(c_new), np.linalg.norm(c_leg)

def draw(scheme, seed, nS=16, nSe=3, nT=10, sd=(8., 6., 10.)):
    """FC re-implementation of only the offset draws. Returns true-lead offsets (nS,nSe,nT)."""
    out = np.empty((nS, nSe, nT))
    if scheme == "old":
        for s in range(nS):
            so = default_rng([seed, s]).normal(0, sd[0])
            for j in range(nSe):
                se = default_rng([seed, s, j]).normal(0, sd[1])
                for t in range(nT): out[s, j, t] = so + se + default_rng([seed, s, j, t + 1]).normal(0, sd[2])
    else:  # spawn-key tree: (s,0)=subject, (s,1+j,0)=session, (s,1+j,1+t)=trial
        for s in range(nS):
            so = default_rng(SeedSequence(seed, spawn_key=(s, 0))).normal(0, sd[0])
            for j in range(nSe):
                se = default_rng(SeedSequence(seed, spawn_key=(s, 1 + j, 0))).normal(0, sd[1])
                for t in range(nT): out[s, j, t] = so + se + default_rng(SeedSequence(seed, spawn_key=(s, 1 + j, 1 + t))).normal(0, sd[2])
    return out

print("\n== C. Old vs new subject-mean SD, 16x3x10 per seed (own generator) + bit-exact check vs repo")
REPO = r'''
import sys,numpy as np; from emg_onset_lead import SyntheticSource
n=int(sys.argv[1]); out=[]
for k in range(n):
    src=SyntheticSource(n_subjects=16,n_sessions=3,n_trials=10,seed=k,duration_s=0.01,fs_emg=200.0,fs_imu=150.0)
    out.append(np.array([t.meta["true_lead_ms"] for t in src]).reshape(16,3,10)-80.0)
np.save(sys.argv[2],np.array(out))'''
D = {}
for scheme, wt in (("old", "wt_origin_main"), ("new", "wt_pr7")):
    D[scheme] = np.array([draw(scheme, k) for k in range(400)])
    f = f"/tmp/fc_pr67_{scheme}.npy"
    subprocess.run([PY, "-c", REPO, "400", f], env=dict(os.environ, PYTHONPATH=f"{ROOT}/{wt}/src"), check=True)
    R = np.load(f)
    print(f"  {scheme} ({wt}): FC generator vs repo SyntheticSource, 400 seeds x 480 trials: max|diff| = {np.abs(R - D[scheme]).max():.3e} (exact equal: {np.array_equal(R, D[scheme])})")

def ci_chi2(sd, n): return [sd * np.sqrt((n - 1) / stats.chi2.ppf(q, n - 1)) for q in (.975, .025)]
rng = np.random.default_rng(20261122)
CLAIM = {("old", 40): 10.553, ("new", 40): 9.138, ("old", 400): 10.586, ("new", 400): 8.961}
for nseed in (40, 400):
    for scheme in ("old", "new"):
        X = D[scheme][:nseed].reshape(-1, 3, 10)           # subjects pooled over seeds
        m = X.mean(axis=(1, 2)); m2 = X.mean(axis=2).mean(axis=1)
        assert np.allclose(m, m2)                          # mean of session means == mean of 30 trials (balanced)
        n, sd = m.size, m.std(ddof=1); lo, hi = ci_chi2(sd, n)
        target = LEGACY if scheme == "old" else DESIGN
        chi = (n - 1) * sd**2 / target**2; p = 2 * min(stats.chi2.cdf(chi, n - 1), stats.chi2.sf(chi, n - 1))
        pd = 2 * min(stats.chi2.cdf((n - 1) * sd**2 / DESIGN**2, n - 1), stats.chi2.sf((n - 1) * sd**2 / DESIGN**2, n - 1))
        B = 2000
        bs_subj = [m[rng.integers(0, n, n)].std(ddof=1) for _ in range(B)]
        ms_seed = m.reshape(nseed, 16)
        bs_seed = [ms_seed[rng.integers(0, nseed, nseed)].ravel().std(ddof=1) for _ in range(B)]
        # hierarchical (3-stage) bootstrap: known to be biased upward for between-subject variance because it
        # re-adds session and trial variance; printed only to show that, not used as the CI.
        # resample subjects, then sessions within subject, then trials within session
        hb = []
        for _ in range(500 if nseed == 400 else B):
            si = rng.integers(0, n, n); Y = X[si]
            Y = np.take_along_axis(Y, rng.integers(0, 3, (n, 3))[:, :, None].repeat(10, 2), 1)
            Y = np.take_along_axis(Y, rng.integers(0, 10, (n, 3, 10)), 2)
            hb.append(Y.mean(axis=(1, 2)).std(ddof=1))
        pc = lambda a: f"[{np.percentile(a, 2.5):.3f}, {np.percentile(a, 97.5):.3f}]"
        print(f"  {scheme} seeds 0..{nseed-1} n={n}: SD {sd:.3f} (claim {CLAIM[(scheme, nseed)]}) chi2 CI [{lo:.3f}, {hi:.3f}] | "
              f"subject-boot {pc(bs_subj)} | seed-cluster boot {pc(bs_seed)} | hierarchical boot {pc(hb)} | "
              f"p vs {'legacy theory' if scheme=='old' else 'design'} {target:.3f}: {p:.3f} | p vs design: {pd:.3g} | z-dev {(sd-target)/(target/np.sqrt(2*(n-1))):+.2f} SE")
# component realisations (subject/session/trial) read directly from the generator with other SDs zeroed
for scheme in ("old", "new"):
    so = np.array([draw(scheme, k, sd=(8., 0., 0.))[:, 0, 0] for k in range(40)]).ravel()
    se = np.array([draw(scheme, k, sd=(0., 6., 0.))[:, :, 0] for k in range(40)]).reshape(-1, 3)
    print(f"  {scheme} 640 subj: corr(subj, sess0/1/2) = " + " / ".join(f"{np.corrcoef(so, se[:, j])[0,1]:+.3f}" for j in range(3))
          + f"; median sess0/subj {np.median(se[:, 0] / so):.3f}")
print("  single-seed (16 subj) true-lead subject-mean SD, seeds 0-5:")
for scheme in ("old", "new"):
    print(f"    {scheme}: " + ", ".join(f"{D[scheme][k].mean(axis=(1,2)).std(ddof=1):.2f}" for k in range(6)))
# Sampling distribution of SD for 16 subjects under design: 95% range
q = [DESIGN * np.sqrt(stats.chi2.ppf(p, 15) / 15) for p in (.025, .975)]
print(f"  16-subject SD 95% range under design: {q[0]:.2f}-{q[1]:.2f} ms")

print("\n== E. Stream distinctness (fix) — every node state, seeds 0..399 + test seeds")
def st(seed, key): return SeedSequence(seed, spawn_key=key).generate_state(4, np.uint64).tobytes()
seen, dup, ndraw, nint = {}, 0, 0, 0
for seed in list(range(400)) + [2**32 - 1, 2**40]:
    for s in range(16):
        keys = [((s,), 0), ((s, 0), 1)]
        for j in range(3):
            keys += [((s, 1 + j), 0), ((s, 1 + j, 0), 1)] + [((s, 1 + j, 1 + t), 1) for t in range(10)]
        for key, drawn in keys:
            h = st(seed, key); ndraw += drawn; nint += 1 - drawn
            if h in seen: dup += 1
            else: seen[h] = (seed, key)
    h = SeedSequence(seed).generate_state(4, np.uint64).tobytes()
    nint += 1
    if h in seen: dup += 1
    else: seen[h] = (seed, ())
print(f"  402 seeds: drawn streams {ndraw} (subject {402*16}, session {402*48}, trial {402*480}); internal nodes incl. roots {nint}; distinct states {len(seen)}; collisions {dup}")
leg, ld = {}, 0
for seed in range(400):
    for s in range(16):
        for k in [[seed, s]] + [[seed, s, j] for j in range(3)] + [[seed, s, j, t + 1] for j in range(3) for t in range(10)]:
            h = SeedSequence(k).generate_state(4, np.uint64).tobytes()
            if h in leg: ld += 1
            else: leg[h] = k
print(f"  legacy list seeding, 400 seeds: {400*16*34} streams, collisions {ld} (expect 6400 = one per subject)")
# cross-check: FC keys == repo spawn tree keys
r = SeedSequence(3).spawn(16)[5]; sub = r.spawn(4); sess = sub[2].spawn(11)
print("  repo tree keys: subj", sub[0].spawn_key, "session1", sess[0].spawn_key, "trial(sess1,t=4)", sess[5].spawn_key)

print("\n== F. Harness-based numbers (repo detectors via subprocess; FC aggregation)")
HAR = r'''
import sys,json,numpy as np; from emg_onset_lead import Harness,SyntheticSource
res={}
for k in range(6):
    res[f"p{k}"]=[(r.subject_id,r.session_id,r.lead_ms,r.true_lead_ms) for r in Harness.run(SyntheticSource(n_subjects=16,n_sessions=3,n_trials=10,seed=k))]
    if sys.argv[1]=="pr7": res[f"r{k}"]=[(r.subject_id,r.session_id,r.lead_ms,r.true_lead_ms) for r in Harness.run(SyntheticSource(n_subjects=8,n_sessions=3,n_trials=5,seed=k))]
json.dump(res,open(sys.argv[2],"w"))'''
def nested(rows):
    from collections import defaultdict
    g = defaultdict(lambda: defaultdict(list)); miss = 0
    for su, se, l, t in rows:
        e = (l if l is not None else np.nan) - t
        if np.isfinite(e): g[su][se].append(e)
        else: miss += 1
    subs = sorted(g); a = len(subs); b = 3
    nt = np.array([len(g[s][k]) for s in subs for k in sorted(g[s])]); nh = len(nt) / np.sum(1 / nt)
    sm = {(s, k): np.mean(g[s][k]) for s in subs for k in g[s]}; su_m = np.array([np.mean([sm[(s, k)] for k in g[s]]) for s in subs])
    gm = su_m.mean()
    mse = sum(((np.array(g[s][k]) - sm[(s, k)])**2).sum() for s in subs for k in g[s]) / (nt.sum() - a * b)
    msb = nh * sum((sm[(s, k)] - su_m[i])**2 for i, s in enumerate(subs) for k in g[s]) / (a * (b - 1))
    msa = nh * b * ((su_m - gm)**2).sum() / (a - 1)
    vs, vss = max((msa - msb) / (nh * b), 0), max((msb - mse) / nh, 0)
    uu = su_m.std(ddof=1) / np.sqrt(a)
    det = [np.mean([l for (su, se, l, t) in rows if su == s and l is not None and np.isfinite(l)]) for s in subs]
    return gm, uu, np.sqrt(vs + vss / b + mse / (b * nh) + uu**2), miss, np.std(det, ddof=1)
HR = {}
for tag, wt in (("main", "wt_origin_main"), ("pr7", "wt_pr7")):
    f = f"/tmp/fc_pr67_har_{tag}.json"
    if not os.path.exists(f):
        subprocess.run([PY, "-c", HAR, tag, f], env=dict(os.environ, PYTHONPATH=f"{ROOT}/{wt}/src"), check=True)
    HR[tag] = json.load(open(f))
    per = [nested(HR[tag][f"p{k}"]) for k in range(6)]
    b = np.array([p[0] for p in per]); uu = np.array([p[1] for p in per]); un = np.array([p[2] for p in per])
    h = stats.t.ppf(.975, 5) * b.std(ddof=1) / np.sqrt(6)
    gate = 68.67
    print(f"  {tag}: bias {b.mean():+.3f} [{b.mean()-h:+.3f}, {b.mean()+h:+.3f}] seed SD {b.std(ddof=1):.3f}; u {uu.mean():.3f} (range {uu.min():.3f}-{uu.max():.3f}); "
          f"u_new {un.mean():.3f}; missed {[p[3] for p in per]}")
    print(f"     gates k=1/2/3: " + " / ".join(f"{gate+k*uu.mean():.3f}" for k in (1, 2, 3)) + "; with u_new: " + " / ".join(f"{gate+k*un.mean():.3f}" for k in (1, 2, 3))
          + "; w: " + " / ".join(f"{k*uu.mean():.3f}" for k in (1, 2, 3)))
    print(f"     detected-lead subject-mean SD seeds 0-5: " + ", ".join(f"{p[4]:.2f}" for p in per))
    if tag == "pr7":
        errs = [[l - t for (_, _, l, t) in HR[tag][f"r{k}"]] for k in range(6)]
        print(f"     recovers_known_lead 8x3x5 pooled err {np.mean(np.concatenate(errs)):+.3f}; per seed " + ", ".join(f"{np.mean(e):+.3f}" for e in errs))
        tl = np.array([[t for (_, _, _, t) in HR[tag][f"p{k}"]] for k in range(6)]).reshape(6, 16, 30) - 80
        print(f"     harness true_lead == FC generator seeds 0-5: {np.allclose(tl, D['new'][:6].reshape(6,16,30), atol=1e-9)}")

print("\n== G. Legacy row-12 scheme (10.57 vs 10.55): SD of subject means, 12,000 subjects ([seed,i] seeds 1000-1249 x 48)")
X = np.array([draw("old", sd_, nS=48) for sd_ in range(1000, 1250)]).reshape(-1, 3, 10)
m = X.mean(axis=(1, 2)); lo, hi = ci_chi2(m.std(ddof=1), m.size)
print(f"  FC legacy re-draw: SD {m.std(ddof=1):.3f} [{lo:.3f}, {hi:.3f}] vs theory {LEGACY:.3f}  (row-12 generator draw order may differ; indicative)")
