"""FC independent check of PR #8 (e1792cb, base main afafe8b) and S6 REPORT_v2 revision 3. SYNTHETIC ONLY.
Own code; repo code only runs in subprocesses (sections B, C) to compare outputs.
Run from src_PR8/ with venv312 (numpy 2.5.5, scipy 1.18.1, pint 0.26.2)."""
import ast, json, os, subprocess, numpy as np, pint
from scipy import stats, optimize, signal
from numpy.random import SeedSequence, default_rng
ROOT = os.path.dirname(os.path.abspath(__file__)) + "/src_PR8"; PY = ROOT + "/venv312/bin/python"
REPO = ROOT + "/../src_PR67/repo"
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
    print(f"  {p}: AST(no docstrings) afafe8b == e1792cb: {nodoc(show('afafe8b', p)) == nodoc(show('e1792cb', p))}")
print("  scripts/synthetic_source_spread.py: parts 1-4 functions unchanged:",
      all(ast.dump(f1) == ast.dump(f2) for f1, f2 in zip(
          [n for n in ast.parse(show('afafe8b', 'scripts/synthetic_source_spread.py')).body if isinstance(n, ast.FunctionDef) and n.name in ('offsets', 'spread', 'detected_sd', 'recovers_known_lead', 'delay')],
          [n for n in ast.parse(show('e1792cb', 'scripts/synthetic_source_spread.py')).body if isinstance(n, ast.FunctionDef) and n.name in ('offsets', 'spread', 'detected_sd', 'recovers_known_lead', 'delay')])))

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
for tag in ("504c035", "e1792cb"):
    wt = ROOT + ("/wt_old504" if tag == "504c035" else "/wt_pr8")
    if not os.path.exists(wt): subprocess.run(["git", "-C", REPO, "worktree", "add", "-q", wt, tag], check=True)
    subprocess.run([PY, "-c", DUMP, f"/tmp/fc8_{tag}.npz"], env=dict(os.environ, PYTHONPATH=wt + "/src"), check=True)
    Z[tag] = np.load(f"/tmp/fc8_{tag}.npz")
for c in ("SyntheticSource", "MinJerkSource"):
    eq = {k: int(np.sum(np.all(np.atleast_2d(Z['504c035'][f'{c}_{k}'].reshape(480, -1) == Z['e1792cb'][f'{c}_{k}'].reshape(480, -1)), axis=1))) for k in ("lead", "emg", "ang", "gain")}
    print(f"  {c} seed 0, trials identical before/after #7 (of 480): {eq}")
print("  repo seed 0 SD, 504c035 vs e1792cb: %.2f -> %.2f" % tuple(
    (Z[t]["SyntheticSource_lead"].reshape(16, 30) - 80).mean(1).std(ddof=1) for t in ("504c035", "e1792cb")))

print("\n== C. Bias 3.9 vs 4.00 (README new paragraph)")
HAR = r'''
import sys,json; from emg_onset_lead import Harness,SyntheticSource
o={}
for k in range(6):
    o[f"p{k}"]=[(r.subject_id,r.session_id,r.trial_id,r.lead_ms-r.true_lead_ms) for r in Harness.run(SyntheticSource(n_subjects=16,n_sessions=3,n_trials=10,seed=k))]
    o[f"s{k}"]=[(r.subject_id,r.session_id,r.trial_id,r.lead_ms-r.true_lead_ms) for r in Harness.run(SyntheticSource(n_subjects=8,n_sessions=3,n_trials=5,seed=k))]
json.dump(o,open(sys.argv[1],"w"))'''
f = "/tmp/fc8_har.json"
subprocess.run([PY, "-c", HAR, f], env=dict(os.environ, PYTHONPATH=ROOT + "/wt_pr8/src"), check=True)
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

print("\n== G. Cross-seed stride mutant N1 (seed k subject s == seed k+8 subject s-1): variance test catch rate over disjoint 64-seed pools")
def comp(seeds, stride):
    subj, sess, trial = [], [], []
    for k in seeds:
        for s in range(16):
            node = SeedSequence(k + stride * s) if stride else SeedSequence(k).spawn(16)[s]
            sn, *sessn = node.spawn(4)
            subj.append(default_rng(sn).normal(0, 8))
            row, rowt = [], []
            for se in sessn:
                ssn, *tn = se.spawn(11)
                row.append(default_rng(ssn).normal(0, 6)); rowt.append([default_rng(x).normal(0, 10) for x in tn])
            sess.append(row); trial.append(rowt)
    return np.array(subj), np.array(sess), np.array(trial)
want = np.sqrt(64 + 12 + 100 / 30)
def fails(subj, sess, trial):
    ms = (subj[:, None, None] + sess[:, :, None] + trial).mean(axis=(1, 2)).std(ddof=1); bad = []
    for nm, g, e, t in (("subj", subj.std(ddof=1), 8, .7), ("sess", sess.std(ddof=1), 6, .31), ("trial", trial.std(ddof=1), 10, .17), ("mean", ms, want, .79)):
        if abs(g - e) > t: bad.append(nm)
    for a, b in [(subj, sess[:, j]) for j in range(3)] + [(sess[:, i], sess[:, j]) for i, j in ((0, 1), (0, 2), (1, 2))]:
        if abs(np.corrcoef(a, b)[0, 1]) > .125: bad.append("corr")
    return bad
for stride, label in ((8, "N1 stride 8"), (0, "correct tree")):
    res = [fails(*comp(range(64 * p, 64 * p + 64), stride)) for p in range(30)]
    print(f"  {label}: pool 0-63 fails {res[0]}; fail rate over 30 pools {sum(bool(r) for r in res)}/30")
uniq = len({k + 8 * s for k in range(64) for s in range(16)})
print(f"  N1 pool 0-63: {uniq} distinct subject nodes of 1024")

print("\n== H. Farrell & Weir 2008 text checks (FC copy) and PDF identity")
import hashlib, re as _re
SRC = ROOT + "/../src_S6_v2/sources/"
txt = open(SRC + "farrell_weir_2008.txt").read(); flat = _re.sub(r"\s+", " ", txt)
for q in ["state-select controllers without proportional control", "intended change in class", "less than 100 ms",
          "worst-case controller delay below", "majority of the analysis window", "occurs instantly"]:
    print(f"  '{q}': {'FOUND' if q.lower() in flat.lower() else 'NOT FOUND'}")
print("  sha256 local PDF:", hashlib.sha256(open(SRC + "farrell_weir_2008.pdf", "rb").read()).hexdigest())
print("  md5 local PDF:", hashlib.md5(open(SRC + "farrell_weir_2008.pdf", "rb").read()).hexdigest())
