"""FC PR #15 round 2/3: full rerun of check_PR8_r2.py at PR #15 head 8210348 (src/ untouched since #8 merged); section I compares the test file 0700330 -> 8210348. SYNTHETIC ONLY.
Extends check_PR8.py: A-H rerun in full at the new head; C extended (missed trial); G replaced by an exact
cross-seed collision analysis over the 12 STREAM_SEEDS; I (test-file AST diff r1->r2), J (CI).
Own code; repo code only runs in subprocesses (B, C) to compare outputs. venv312 (numpy 2.5.5, scipy 1.18.1, pint 0.26.2)."""
import ast, json, os, subprocess, numpy as np, pint
from scipy import stats, optimize, signal
from numpy.random import SeedSequence, default_rng
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = HERE + "/src_PR15_r2"; PY = HERE + "/src_PR8/venv312/bin/python"
REPO = ROOT + "/repo"; HEAD8 = "8210348"
def show(rev, p): return subprocess.run(["git", "-C", REPO, "show", f"{rev}:{p}"], capture_output=True, text=True, check=True).stdout
def nodoc(t):
    m = ast.parse(t)
    for n in ast.walk(m):
        if isinstance(n, (ast.Module, ast.FunctionDef, ast.ClassDef)) and n.body and isinstance(n.body[0], ast.Expr) \
           and isinstance(getattr(n.body[0], "value", None), ast.Constant) and isinstance(n.body[0].value.value, str):
            n.body = n.body[1:] or [ast.Pass()]
    return ast.dump(m)

print("== A. Code identity (comments/docstrings only?)")
for p in ["src/emg_onset_lead/sources.py", "scripts/row12_power_sim.py", "tests/test_row12_power_sim_seeds.py"]:
    print(f"  {p}: AST(no docstrings) afafe8b == 8210348: {nodoc(show('afafe8b', p)) == nodoc(show(HEAD8, p))}")
print("  scripts/synthetic_source_spread.py: parts 1-4 functions unchanged:",
      all(ast.dump(f1) == ast.dump(f2) for f1, f2 in zip(
          [n for n in ast.parse(show('afafe8b', 'scripts/synthetic_source_spread.py')).body if isinstance(n, ast.FunctionDef) and n.name in ('offsets', 'spread', 'detected_sd', 'recovers_known_lead', 'delay')],
          [n for n in ast.parse(show(HEAD8, 'scripts/synthetic_source_spread.py')).body if isinstance(n, ast.FunctionDef) and n.name in ('offsets', 'spread', 'detected_sd', 'recovers_known_lead', 'delay')])))

print("\n== B. Pre-#7 outputs do not reproduce (README note)")
def draw(scheme, seed):
    out = np.empty((16, 3, 10))
    for s in range(16):
        so = default_rng([seed, s] if scheme == "old" else SeedSequence(seed, spawn_key=(s, 0))).normal(0, 8)
        for j in range(3):
            se = default_rng([seed, s, j] if scheme == "old" else SeedSequence(seed, spawn_key=(s, 1 + j, 0))).normal(0, 6)
            for t in range(10):
                out[s, j, t] = so + se + default_rng([seed, s, j, t + 1] if scheme == "old" else SeedSequence(seed, spawn_key=(s, 1 + j, 1 + t))).normal(0, 10)
    return out
for sc in ("old", "new"):
    print(f"  FC generator, {sc} seeding, seed 0 true-lead subject-mean SD (16x3x10): {draw(sc, 0).mean(axis=(1, 2)).std(ddof=1):.2f} ms")
DUMP = r'''
import sys,numpy as np; from emg_onset_lead import SyntheticSource, MinJerkSource
o={}
for c in (SyntheticSource, MinJerkSource):
    tr=list(c(n_subjects=16,n_sessions=3,n_trials=10,seed=0,duration_s=0.1,fs_emg=200.0,fs_imu=150.0))
    o[c.__name__+"_lead"]=np.array([t.meta["true_lead_ms"] for t in tr]); o[c.__name__+"_emg"]=np.array([t.emg for t in tr])
    o[c.__name__+"_ang"]=np.array([t.angle_or_imu for t in tr]); o[c.__name__+"_gain"]=np.array([t.meta["emg_gain"] for t in tr])
np.savez(sys.argv[1],**o)'''
Z = {}
for tag in ("504c035", "8210348"):
    wt = ROOT + ("/wt_old504" if tag == "504c035" else "/wt_head")
    subprocess.run([PY, "-c", DUMP, f"/tmp/fc15_8_{tag}.npz"], env=dict(os.environ, PYTHONPATH=wt + "/src"), check=True)
    Z[tag] = np.load(f"/tmp/fc15_8_{tag}.npz")
for c in ("SyntheticSource", "MinJerkSource"):
    eq = {k: int(np.sum(np.all(np.atleast_2d(Z['504c035'][f'{c}_{k}'].reshape(480, -1) == Z['8210348'][f'{c}_{k}'].reshape(480, -1)), axis=1))) for k in ("lead", "emg", "ang", "gain")}
    print(f"  {c} seed 0, trials identical before/after #7 (of 480): {eq}")
print("  repo seed 0 SD, 504c035 vs 8210348: %.2f -> %.2f" % tuple(
    (Z[t]["SyntheticSource_lead"].reshape(16, 30) - 80).mean(1).std(ddof=1) for t in ("504c035", "8210348")))

print("\n== C. Bias 3.9 vs 4.00 (README new paragraph)")
HAR = r'''
import sys,json; from emg_onset_lead import Harness,SyntheticSource
o={}
for k in range(6):
    o[f"p{k}"]=[(r.subject_id,r.session_id,r.trial_id,r.lead_ms-r.true_lead_ms) for r in Harness.run(SyntheticSource(n_subjects=16,n_sessions=3,n_trials=10,seed=k))]
    o[f"s{k}"]=[(r.subject_id,r.session_id,r.trial_id,r.lead_ms-r.true_lead_ms) for r in Harness.run(SyntheticSource(n_subjects=8,n_sessions=3,n_trials=5,seed=k))]
json.dump(o,open(sys.argv[1],"w"))'''
f = "/tmp/fc15_8_har.json"
subprocess.run([PY, "-c", HAR, f], env=dict(os.environ, PYTHONPATH=ROOT + "/wt_head/src"), check=True)
H = json.load(open(f))
def tci(x):
    x = np.asarray(x, float); h = stats.t.ppf(.975, x.size - 1) * x.std(ddof=1) / np.sqrt(x.size); return x.mean(), x.mean() - h, x.mean() + h
inn, out, subset_ok, nin, nout, planned = [], [], True, 0, 0, []
for k in range(6):
    big = {(a, b, c): e for a, b, c, e in H[f"p{k}"]}; small = {(a, b, c): e for a, b, c, e in H[f"s{k}"]}
    subset_ok &= all((key in big) and (np.isnan(v) and np.isnan(big[key]) or v == big[key]) for key, v in small.items())
    ins = [big[key] for key in small]; ous = [v for key, v in big.items() if key not in small]
    inn.append(np.nanmean(ins)); out.append(np.nanmean(ous)); nin += len(ins); nout += len(ous)
    E = np.array([v for v in big.values()], float).reshape(16, 3, 10); planned.append(np.nanmean(E, axis=2).mean())
d = np.array(inn) - np.array(out)
print(f"  8x3x5 trials are the same values inside 16x3x10: {subset_ok}; n {nin} / {nout}")
print("  8x3x5 mean %+.3f [%+.3f, %+.3f]; other %+.3f [%+.3f, %+.3f]; 16x3x10 planned %+.3f [%+.3f, %+.3f]" % (*tci(inn), *tci(out), *tci(planned)))
print("  paired diff %+.3f [%+.3f, %+.3f], p = %.3f (t, 5 df); Wilcoxon p = %.3f" % (*tci(d), stats.ttest_1samp(d, 0).pvalue, stats.wilcoxon(d).pvalue))
# smallest detectable difference (80% power, two-sided 0.05) with this seed-to-seed SD
sdd = d.std(ddof=1); nc = lambda delta: stats.nct.sf(stats.t.ppf(.975, 5), 5, delta / (sdd / np.sqrt(6))) + stats.nct.cdf(-stats.t.ppf(.975, 5), 5, delta / (sdd / np.sqrt(6)))
grid = np.linspace(1e-4, 4 * sdd, 4001); pw = np.array([np.nan_to_num(nc(x), nan=1.0) for x in grid]); mdd = grid[np.argmax(pw >= 0.8)]
print(f"  difference detectable with 80% power at 6 seeds: {mdd:.3f} ms (seed SD of diff {sdd:.3f})")
lo_d, hi_d = tci(d)[1:]
print(f"  width of the difference CI: {hi_d - lo_d:.3f} ms; contains 0.07 (= 3.996-3.927 gap, rounded): {lo_d <= -0.069 <= hi_d}")
# C2. Missed trial(s): own bookkeeping from the per-trial errors
miss, nout_det, alt_sess, alt_subj, alt_pool = [], 0, [], [], []
for k in range(6):
    big = {(a, b, c): e for a, b, c, e in H[f"p{k}"]}; small = {(a, b, c) for a, b, c, _ in H[f"s{k}"]}
    keys = list(big); E = np.array([big[x] for x in keys], float).reshape(16, 3, 10)
    nout_det += sum(np.isfinite(v) for x, v in big.items() if x not in small)
    sm = np.nanmean(E, axis=2); keep = np.isfinite(E).any(axis=2)
    wo_sess = sm.copy(); wo_subj = list(range(16)); pool = []
    for (s_, ss_, t_) in zip(*np.nonzero(np.isnan(E))):
        miss.append((k, keys[(s_ * 3 + ss_) * 10 + t_], int(s_), int(ss_), int(t_), (keys[(s_ * 3 + ss_) * 10 + t_] in small), int(np.isfinite(E[s_]).sum())))
        wo_sess[s_, ss_] = np.nan; wo_subj.remove(int(s_))
    alt_sess.append(np.nanmean(wo_sess, axis=1).mean()); alt_subj.append(sm.mean(axis=1)[wo_subj].mean())
    alt_pool.append(np.nanmean(E.reshape(16, 30), axis=1).mean())  # subject mean = plain mean of its detected trials
print(f"  missed trials (NaN lead) over seeds 0-5, 16x3x10: {len(miss)}; detected among the other 2160: {nout_det}")
for m in miss:
    print(f"  missed: seed {m[0]}, ids {m[1]} (index s{m[2]} ss{m[3]} t{m[4]}), in 8x3x5: {m[5]}; detected trials of its subject: {m[6]}/30")
for nm, v in (("as excluded (mean of session means)", planned), ("whole session left out", alt_sess), ("whole subject left out", alt_subj), ("subject mean = plain mean of 29 trials", alt_pool)):
    print(f"  16x3x10 bias over seeds, {nm}: {np.mean(v):+.4f} ms")
MISS = r"""
import sys,json; from emg_onset_lead import SyntheticSource,EmgOnsetDetector,ImuOnsetDetector,EmgParams,ImuParams
src=SyntheticSource(n_subjects=16,n_sessions=3,n_trials=10,seed=int(sys.argv[2])); i=int(sys.argv[3])
t=[x for j,x in enumerate(src) if j==i][0]
e=EmgOnsetDetector.run(t.emg,t.fs_emg,EmgParams(),max(1,round(0.05*t.fs_emg))); m=ImuOnsetDetector.run(t.angle_or_imu,t.fs_imu,ImuParams(),max(1,round(0.05*t.fs_imu)))
json.dump(dict(ids=[t.subject_id,t.session_id,t.trial_id],emg_rest=e.baseline_rest_ok,emg_onset=e.onset_s,imu_rest=m.baseline_rest_ok,imu_onset=m.onset_s,true_lead=t.meta["true_lead_ms"]),open(sys.argv[1],"w"))"""
for m in miss:
    subprocess.run([PY, "-c", MISS, "/tmp/fc15_8_miss.json", str(m[0]), str((m[2] * 3 + m[3]) * 10 + m[4])], env=dict(os.environ, PYTHONPATH=ROOT + "/wt_head/src"), check=True)
    print("  detector re-run on it (repo code, default params, 50 ms chunks):", json.load(open("/tmp/fc15_8_miss.json")))
bg = subprocess.run([PY, "-c", "import sys; sys.argv=['x']; sys.path.insert(0,'scripts'); import bias_guard_band as b; print([b.components(b.run(s))['missed'] for s in range(6)])"],
                    cwd=ROOT + "/wt_head", env=dict(os.environ, PYTHONPATH=ROOT + "/wt_head/src"), capture_output=True, text=True)
print("  bias_guard_band.components missed per seed 0-5:", bg.stdout.strip() or bg.stderr[-300:])

print("\n== D. Padding counts 32-bit words (README/docs/docstrings)")
same = lambda a, b: np.array_equal(SeedSequence(a).generate_state(8), SeedSequence(b).generate_state(8))
print(f"  [2**40,1,2] fills the pool: [2**40,1,2]==[2**40,1,2,0]: {same([2**40,1,2],[2**40,1,2,0])}; [2**40,1]==[2**40,1,0]: {same([2**40,1],[2**40,1,0])}; [5,3]==[5,3,0]: {same([5,3],[5,3,0])}")

print("\n== E. S6 REPORT_v2 rev 3 numbers (pint, own closed forms)")
U = pint.UnitRegistry(); Q = U.Quantity
tp, tc, TW = Q(5, "ms"), Q(2, "ms"), Q(100, "ms")
for fb in (9.8, 3.9, 9.6, 3.7, 30):  # 0.35/f = 10-90% rise of a 1st-order lag
    post = (tp + tc + 0.35 / Q(fb, "Hz")).to("ms")
    print(f"  {fb:>4} Hz: post-window {post.m:.2f} ms; total TW/2+post {(TW/2 + post).m:.2f} ms; vs 68.67 {(TW/2 + post).m - 68.67:+.2f}")
# t50 of step -> MAV(100 ms) -> delay (7 ms [+AAF]) -> 1st-order lag tau = 1/(2 pi f); FC's own numeric convolution
z, p, k = signal.butter(4, 2 * np.pi * 500, analog=True, output="zpk"); aaf = float(np.sum((-1 / p).real)) * 1e3
dt = 0.001; t = np.arange(0, 1000, dt)
for fb in (30, 9.8, 3.9):
    tau = 1e3 / (2 * np.pi * fb); ramp = np.clip(t / 100.0, 0, 1)
    h = np.exp(-t / tau) / tau * dt; y = signal.fftconvolve(ramp, h)[: t.size]
    t50 = np.interp(0.5, y, t)
    print(f"  {fb:>4} Hz: t50 no AAF {t50 + 7:.2f} ms; with AAF ({aaf:.3f} ms) {t50 + 7 + aaf:.2f} ms")
print(f"  EMG->command: 50% {(0.5*TW+tp+tc).m:.2f} ms, 90% {(0.9*TW+tp+tc).m:.2f} ms, margin to 100 {(Q(100,'ms')-0.9*TW-tp-tc).m:.2f}")
for tn in (0, 5, 10):
    Tn = Q(tn, "ms"); print(f"  FW2008 Table I overlap/no vote, Ta 100, tau 7, Tnew {tn}: best {(TW/2+tp+tc).m:.2f} avg {(TW/2+Tn/2+tp+tc).m:.2f} worst {(TW/2+Tn+tp+tc).m:.2f}")

print("\n== F. Test-file constants (theory and tolerances), own arithmetic")
th = np.sqrt((8 + 6 / 3) ** 2 + 2 * 36 / 9 + 100 / 30); des = np.sqrt(64 + 36 / 3 + 100 / 30)
print(f"  old-seeding theory {th:.4f} ms; design {des:.4f} ms")
for nm, sd, n in (("subject SD", 8, 1024), ("session SD", 6, 3072), ("trial SD", 10, 30720), ("subject-mean SD", des, 1024)):
    print(f"  4 SE of {nm} (n={n}, normal): {4 * sd / np.sqrt(2 * (n - 1)):.3f}")
print(f"  4 SE of a correlation at n=1024: {4 / np.sqrt(1024):.4f}")
def sd_se_unif(n): return np.sqrt((1 / 80 - 1 / 144) / n) / (2 / np.sqrt(12))
print(f"  4 SE of SD, U(0,1): gain n=768 {4 * sd_se_unif(768):.4f}; onset n=7680 {4 * sd_se_unif(7680):.4f}")
# value-repeat chance: count values and approximate P(any repeat at 12 decimals)
SH = (16, 3, 10); nEMG, nANG = 20, 15
n_norm = 4 * (16 + 48 + 480 + 480 * nEMG + 480 * nANG); n_unif = 4 * (48 + 480)
# pairwise prob of equal rounding for two iid N(0,1) (or standardised) = 1e-12 * int f^2 = 1e-12/(2 sqrt(pi)); offsets have SD 1 too
p_norm = 1 - np.exp(-n_norm * (n_norm - 1) / 2 * 1e-12 / (2 * np.sqrt(np.pi))); p_unif = 1 - np.exp(-n_unif * (n_unif - 1) / 2 * 1e-12)
print(f"  repeat test: {n_norm} normal values, {n_unif} uniform; P(false repeat) normal {p_norm:.2e}, uniform {p_unif:.2e}")
print(f"  count test, 16x3x10 SHORT (2+2 samples): want = {16 + 2*48 + 2*480 + 480*4}")

print("\n== G. Cross-seed reuse vs the 12 STREAM_SEEDS: exact subject-root collisions (own SeedSequence keys)")
SEEDS = [0, 1, 2, 3, 7, 8, 64, 10**6, 2**32 - 1, 2**32, 2**32 + 1, 2**40]
t2 = ast.parse(show(HEAD8, "tests/test_synthetic_source_seeds.py"))
lit = [n for n in t2.body if isinstance(n, ast.Assign) and getattr(n.targets[0], "id", "") == "STREAM_SEEDS"][0]
print(f"  STREAM_SEEDS at head == FC list: {eval(compile(ast.Expression(lit.value), 'x', 'eval')) == SEEDS}; n = {len(SEEDS)}")
def key(ss): return tuple(ss.generate_state(4))
def roots(seed, mut):  # subject root SeedSequences as each mutant builds them
    if mut[0] == "stride": return [SeedSequence(seed + mut[1] * k) for k in range(16)]
    if mut[0] == "mod": return SeedSequence(seed % mut[1]).spawn(16)
    return SeedSequence(seed).spawn(16)
def clashes(mut, seeds=SEEDS):
    own = {}; n = 0
    for sd in seeds:
        for k, r in enumerate(roots(sd, mut)):
            kk = key(r) + tuple(r.spawn_key)
            if kk in own and own[kk][0] != sd: n += 1
            own.setdefault(kk, (sd, k))
    return n
for lab, mut in (("correct tree", ("ok",)), ("N1/M19 stride 8", ("stride", 8)), ("N2/M20 stride 64", ("stride", 64)), ("N8/M21 mod 1e6", ("mod", 10**6)),
                 ("M3/F3 stride 1", ("stride", 1)), ("N7 mod 2**31", ("mod", 2**31)), ("probe stride 16", ("stride", 16)), ("probe stride 100", ("stride", 100)),
                 ("probe mod 1e7", ("mod", 10**7)), ("probe mod 1e5", ("mod", 10**5)), ("probe mod 1000", ("mod", 1000))):
    print(f"  {lab}: subject roots shared between two STREAM_SEEDS: {clashes(mut)}; with the r1 9 seeds: {clashes(mut, [x for x in SEEDS if x not in (8, 64, 10**6)])}")
diffs = {abs(a - b) for a in SEEDS for b in SEEDS if a != b}
cov = [st for st in range(1, 1001) if any(st * j in diffs for j in range(1, 16))]
print(f"  strides 1..1000 that put two STREAM_SEEDS on a shared subject root: {len(cov)} / 1000; first 30 {cov[:30]}")
print(f"  missed strides among 1..100: {[x for x in range(1, 101) if x not in cov]}")
covm = [m for m in [10**k for k in range(2, 10)] + [2**k for k in range(8, 41, 4)] if len({x % m for x in SEEDS}) < len(SEEDS)]
print(f"  moduli (10^2..10^9, 2^8..2^40 step 4) under which two STREAM_SEEDS coincide: {covm}")

print("\n== H. Farrell & Weir 2008 text checks (FC copy) and PDF identity")
import hashlib, re as _re
SRC = HERE + "/src_S6_v2/sources/"
txt = open(SRC + "farrell_weir_2008.txt").read(); flat = _re.sub(r"\s+", " ", txt)
for q in ["state-select controllers without proportional control", "intended change in class", "less than 100 ms",
          "worst-case controller delay below", "majority of the analysis window", "occurs instantly"]:
    print(f"  '{q}': {'FOUND' if q.lower() in flat.lower() else 'NOT FOUND'}")
print("  sha256 local PDF:", hashlib.sha256(open(SRC + "farrell_weir_2008.pdf", "rb").read()).hexdigest())
print("  md5 local PDF:", hashlib.md5(open(SRC + "farrell_weir_2008.pdf", "rb").read()).hexdigest())

print("\n== I. Test file 0700330 -> 8210348: what changed besides docstrings")
def body(rev):
    m = ast.parse(show(rev, "tests/test_synthetic_source_seeds.py")); nodoc_m = ast.parse(nodoc(show(rev, "tests/test_synthetic_source_seeds.py")) and show(rev, "tests/test_synthetic_source_seeds.py"))
    out = {}
    for n in m.body:
        nm = getattr(n, "name", None) or (getattr(n.targets[0], "id", None) if isinstance(n, ast.Assign) else None) or type(n).__name__ + str(n.lineno)
        if isinstance(n, (ast.FunctionDef, ast.ClassDef)) and n.body and isinstance(n.body[0], ast.Expr) and isinstance(getattr(n.body[0], "value", None), ast.Constant): n.body = n.body[1:]
        out[nm] = ast.dump(n)
    return out
b1, b2 = body("0700330"), body(HEAD8)
print(f"  top-level names r1 {len(b1)}, r2 {len(b2)}; added {sorted(set(b2) - set(b1))}; removed {sorted(set(b1) - set(b2))}")
print(f"  changed (docstrings stripped): {[k for k in b1 if k in b2 and b1[k] != b2[k]]}")
f1 = [n.name for n in ast.parse(show(HEAD8, "tests/test_synthetic_source_seeds.py")).body if isinstance(n, ast.FunctionDef) and n.name.startswith("test_")]
print(f"  test functions at head: {len(f1)} -> parametrised items: {sum(2 if 'cls' in [a.arg for a in fn.args.args] else 1 for fn in ast.parse(show(HEAD8, 'tests/test_synthetic_source_seeds.py')).body if isinstance(fn, ast.FunctionDef) and fn.name.startswith('test_'))}")
src_changed = subprocess.run(["git", "-C", REPO, "diff", "--name-only", "0700330", HEAD8], capture_output=True, text=True).stdout.split()
print(f"  files changed r1->r2: {src_changed}; any src/: {any(x.startswith('src/') for x in src_changed)}")
sp1, sp2 = ast.parse(show("0700330", "scripts/synthetic_source_spread.py")), ast.parse(show(HEAD8, "scripts/synthetic_source_spread.py"))
fn = lambda m: {n.name: ast.dump(n) for n in m.body if isinstance(n, ast.FunctionDef)}
F1, F2 = fn(sp1), fn(sp2)
print(f"  spread script functions changed r1->r2: {[k for k in F2 if F1.get(k) != F2[k]]}")

print("\n== J. CI check runs on the head (GitHub API, read-only)")
cr = json.loads(subprocess.run(["gh", "api", f"repos/bermuda-xrs/Sandevistan/commits/{HEAD8}/check-runs"], capture_output=True, text=True).stdout)
for r in cr.get("check_runs", []):
    print(f"  {r['name']}: {r['status']}/{r['conclusion']} completed {r['completed_at']} annotations {r['output']['annotations_count']}")
