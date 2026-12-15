# FC gate — PR #7 (SyntheticSource seed fix + regression test) — 2026-11-22 (KST)

**ALL DATA SYNTHETIC.** Read-only: no comments, approvals, pushes or repo edits.
- **Target:** https://github.com/bermuda-xrs/Sandevistan/pull/7, branch `fix/synthetic-source-seeds`, head **524059cd81a9f853a07a1934c78c447b4b135e60** (fetched from GitHub `pull/7/head`; one commit on base main 504c035). Open, `mergeable_state` clean.
- **Session report:** `/workspace/claude_sessions/8_seedfix-prs/REPORT.md` §2.
- **FC scratch:** `/workspace/fc_check/sessions_r1/src_PR67/` (worktrees `wt_pr7`, `wt_origin_main` = 504c035, `wt_combined`; mutants in `/tmp/fc_mut_M*`; venv 3.12.16, numpy 2.5.5, scipy 1.18.1, pint 0.26.2).

## Method
1. **Independent checks first**, `check_PR67.py` → `check_PR67_out.txt`:
   - §B: design SD with pint, and the old-seeding theory via a coefficient vector.
   - §C: FC's own generator of the offset draws for both seedings (list seeds; spawn keys (s,0), (s,1+j,0), (s,1+j,1+t)), seeds 0–399. It is compared with the repo's `SyntheticSource` at 504c035 and 524059c, run in subprocesses.
   - §C intervals: χ² CI, subject bootstrap, seed-cluster bootstrap and a 3-stage hierarchical bootstrap, plus χ² tests against the design and theory values.
   - §E: every spawn-tree node state for 402 seeds, plus a legacy collision count.
   - §F: Harness runs at both commits with FC's own nested ANOVA and aggregation.
   - §G: a legacy re-draw for the 10.57 nit.
2. `check_PR67_corr.py`: subject/session correlation p-values.
3. `check_PR67_mut.py`: 7 mutants of `SyntheticSource.__iter__` against the 9 new tests. The new test file was also run against the 504c035 `src`.
4. Full pytest at 524059c and at a local #6 + #7 merge; `ruff`; the GitHub check-runs API.
5. **Author scripts rerun afterwards** (`src_PR67/author_rerun/`): `synthetic_source_spread.py` (40 and 400 seeds) and `bias_guard_band.py` at 524059c and at 504c035. All 4 outputs are **byte-identical** to the author's `out/*.md`.

## Verdict table
| # | Section | Claim | Status | Severity | Evidence (recomputed) | Correct value |
|---|---|---|---|---|---|---|
| 1 | Scope | Only seeding changed; detectors, defaults, gate, protected values and test bounds unchanged | VERIFIED | — | The `src/` diff is only `SyntheticSource.__iter__` (+12/−6). Dataclass defaults are untouched. `tests/test_harness.py` changes only a comment and an xfail reason string; `SMOOTHSTEP_LEAD_BIAS_MS` (−6.0, −1.5) and the 47.0 ± 1.5 delay bound are unchanged. The gate is still `LatencyConfig().total_ms` = 68.67. | — |
| 2 | Design | Design subject-mean SD 8.907 ms | VERIFIED | — | pint: √(8² + 6²/3 + 10²/30) ms = **8.9069 ms**; the coefficient vector gives the same. | — |
| 3 | Theory | Old seeding in theory 10.551 ms; docstring formula √((8 + 6/3)² + 2·36/9 + 100/30) | VERIFIED | — | Coefficient vector (session 0 = 0.75 × subject): **10.5515 ms**. | — |
| 4 | Generator | FC re-implementation = repo | VERIFIED | — | 400 seeds × 480 trials, both seedings: max \|diff\| 2.8e-14 / 2.1e-14 ms. This is float rounding from adding and then subtracting the 80 ms true lead. Harness `true_lead_ms` equals FC's generator for seeds 0–5. | — |
| 5 | Spread, 640 | Old 10.553 [10.005, 11.166] → now 9.138 [8.664, 9.669] | VERIFIED | — | FC: **10.553 [10.005, 11.166]** and **9.138 [8.664, 9.669]**. | — |
| 6 | Spread, 6400 | Old 10.586 [10.406, 10.773] → now 8.961 [8.808, 9.119] | VERIFIED | — | FC: **10.586 [10.406, 10.773]** and **8.961 [8.808, 9.119]**. | — |
| 7 | Sampling error | 9.138 vs 8.907 at 640 is within sampling error | VERIFIED | — | +0.93 SE, χ² two-sided p = **0.345**. The subject bootstrap [8.610, 9.633] and the seed-cluster bootstrap [8.646, 9.635] both contain 8.907. At 6400: +0.68 SE, p = 0.492, and both bootstraps contain it. The estimator is the SD (ddof 1) of subject means over 30 trials, which equals the mean of the 3 session means because the design is balanced (asserted in the script). The old seeding is far from the design (p = 1.2e-10 at 640, 1.5e-95 at 6400) and consistent with its theory (p = 0.98 / 0.70). **Caveat:** the 3-stage hierarchical bootstrap excludes 8.907 ([9.280, 10.407]). It is biased upward because it re-adds the session and trial variance, so it cannot serve as a CI; at 6400 it even excludes its own point estimate ([9.478, 9.842] vs 8.961). The subject-level bootstrap is the right one, since subjects are iid. | — |
| 8 | Correlations | Old corr(subject, session 0) = +1.000, ratio 0.750; now +0.046 / +0.089 / +0.027 at 640 and +0.022 / +0.013 / +0.003 at 6400; "+0.089 consistent with sampling noise" | VERIFIED | — | FC gets the same values. +0.089 has p = 0.024 alone and Holm p = 0.073 over 3. At 6400 the Holm p is 0.225. Independence also follows from #9. | — |
| 9 | Streams | No two nodes share a stream after the fix | VERIFIED | — | 402 seeds (0–399, 2**32−1, 2**40): **218,688 drawn streams** (6,432 subject, 19,296 session, 192,960 trial). With 26,130 internal and root nodes that makes 244,818 states, all distinct: **0 collisions**, including across seeds. Legacy list seeding: 217,600 streams, **6,400 collisions** (exactly one per subject). The repo's tree keys match FC's: subject (s,0), session (s,1+j,0), trial (s,1+j,1+t). | — |
| 10 | README demo | Single seed 0–5: 6.89–9.53 ms true, 6.86–9.39 ms detected; the old claim "a couple of milliseconds" was unsupported | VERIFIED | — | True lead, FC: 8.76, 7.98, 8.71, 6.89, 6.97, 9.53. Detected lead, FC aggregation: 8.76, 7.99, 8.47, 7.13, 6.86, 9.39. Seed 1's 7.99 vs the author's 8.00 comes from one missed trial and a different averaging order; the range is unaffected. The 95% range of a 16-subject SD under the design is 5.75–12.06 ms, so the old "couple of ms" was implausible. | — |
| 11 | Bias / guard band | Bias −3.927 [−4.000, −3.854], seed SD 0.070, u 0.135 (0.097–0.166), u_new 0.637; gates 68.805 / 68.940 / 69.075 and 69.307 / 69.944 / 70.580; w 0.135 / 0.270 / 0.405 | VERIFIED | — | FC's own ANOVA on Harness output gives the same values to 3 dp. The old values (−3.930 [−4.054, −3.807], u 0.139, u_new 0.649, gates 68.809 / 68.947 / 69.086, 69.319 / 69.968 / 70.616) match README line 140, PLAN's old line and the report table (README rounds them to 68.81 / 68.95 / 69.09 and 69.32 / 69.97 / 70.62). | — |
| 12 | Test comments | Smoothstep lead bias comment 3.88 → 4.00 ms (measured −3.996) | VERIFIED | nit | FC: pooled −3.996 ms (8×3×5, seeds 0–5). README l.114 still says "about 3.9 ms short", which is the 16×3×10 bias (−3.927). Two shapes, both right; neither is labelled. | — |
| 13 | Confirmation delay | 47.36 ms (4×2×5), 47.22 ms (16×3×10) | VERIFIED (author script rerun only) | — | `synthetic_source_spread.py` rerun is byte-identical. FC did not re-derive the delay independently. The test bound 47.0 ± 1.5 passes. | — |
| 14 | README / PLAN numbers | All quoted numbers match code output | VERIFIED | — | All 45 decimals on added README lines and all 7 on added PLAN lines trace to code output at the stated rounding. New values come from #5, #6, #10 and #11; the rest are the retained old values (#11), the 68.67 gate, the 0.75 ratio (#8), the 10.55 / 8.91 theory and design values (#2, #3), and the stale base-608a151 values 0.35 / 0.17 (historical, unchanged). The PR body matches as well. The other README figures (EMG grid, short bursts, rise table) don't use `SyntheticSource`. | — |
| 15 | Regression test | 6 of 9 new tests fail on old seeding; 9/9 pass at head | VERIFIED | — | The new test file run against the 504c035 `src`: **6 failed, 3 passed** (`test_variance_components_match_design` plus the 5 `test_no_stream_is_used_twice` params). At head: 9/9 pass. Mutant M0 (old body) gives the same 6. | — |
| 16 | Regression test | "guards this" (README); tests catch stream reuse | VERIFIED, with gaps | minor | FC mutants:<br>• **M1** (tree form: subject reuses session 0's stream): 6 fail.<br>• **M2** (trailing zero moved to the trial stream: `[seed,s,ss,t]` ≡ padded `[seed,s,ss]`): 4 fail. The 2**40 param correctly passes, because a 2-word seed removes the collision.<br>• **M4** (trial streams shared across sessions): 6 fail.<br>• **M6** (trials 1–9 reuse trial 0's stream): 6 fail.<br>• **M3** (cross-seed overlap, subject tree rooted at seed+s): caught only by the variance test, through a chance corr(subject, session) of −0.261, because subjects repeat across the 64 pooled seeds. The stream test is single-seed, so it can't see cross-seed reuse.<br>• **M5** (session 0 offset taken from the subject stream's 2nd draw, so one stream is reused): **9/9 pass**. `_shared_first_draws` compares only the first normal draw of each stream, so the name "no stream is used twice" overclaims.<br>**Can't fail on a sources.py seeding bug:** `test_numpy_pads_short_seed_lists_with_zeros` (tests numpy) and `test_legacy_seeding_fails_these_checks` (an in-file copy of the old code; it only shows the checks are sensitive). `test_trials_do_not_depend_on_study_size` also passes on the old seeding; it is a property test, not a collision guard.<br>**Not covered:** only `true_lead_ms` is read, so the gain, EMG-noise and angle-noise draws are unchecked. | Real guards are 6 of 9. Optional, for the author: compare full stream states, or more than one draw, and add a cross-seed check. |
| 17 | Suite | 103 passed / 7 xfailed (3.11 and 3.12); "94 + 7 at 504c035 plus 9 new" | VERIFIED (3.12) | — | FC 3.12 / numpy 2.5.5: **103 passed, 7 xfailed** (`pytest_pr7.log`). 94 + 9 = 103 matches S1 verdict #15 (94/7 at 504c035). `ruff check .` is clean. The #6 + #7 merge gives 110/7. GitHub check-runs at 524059c: 4/4 success (`test (3.11)` ×2, `test (3.12)` ×2), completed 20:39–20:40 KST. FC did not run 3.11 locally; CI covers it. The author's py311 and py312 spread tables differ only in the numpy-version header. | — |
| 18 | Docstring nit | Test docstring 10.57 vs measured 10.55 | VERIFIED (nit sits in #6, not #7) | nit | PR #7's `test_synthetic_source_seeds.py` says **10.55** (the theory, 10.5515), which is correct. "10.57" appears only in PR #6's `row12_power_sim.py` and `test_row12_power_sim_seeds.py` docstrings, where it is FC r1's unlabelled measured value. For SyntheticSource, the measured values are 10.553 (640) and 10.586 (6400), both consistent with 10.551. | 10.55 (theory) |
| 19 | Reproducibility | Old seeded outputs don't reproduce | VERIFIED (disclosed in PR body, not README) | minor | By construction: seed 0's subject-mean SD goes from 9.40 to 8.76 ms, and every `SyntheticSource` / `MinJerkSource` draw changes. The PR body "For reviewers" section says so; README doesn't. | README note: "seeded outputs from before #7 differ" |

## Overall: **PASS**
- No WRONG items. Every number in README, PLAN, the test comments and the PR body recomputes in FC's own code and matches the author's scripts byte for byte.
- The fix removes the collision (0 of 244,818 node states collide, against 6,400 of 217,600 legacy streams).
- It recovers the design SD: 9.138 is +0.93 SE from 8.907 at 640 (p = 0.345), and 8.961 is +0.68 SE at 6400 (p = 0.492).
- The tests catch the real bug and 4 of 6 other collision mutants on their own. They are weaker than their names suggest (#16).

## Top 3 problems
1. **The stream test is narrower than its name** (#16, minor). It compares only the first normal draw of each stream at one seed. A reused stream offset by one draw passes 9/9 (M5). Cross-seed reuse is caught only by chance through the variance test (M3). The gain, EMG and angle-noise draws are never checked. 3 of the 9 tests can't fail on a `sources.py` seeding bug.
2. **Seed-breaking change, not in README** (#19, minor). Every seeded synthetic output changes (seed 0: 9.40 → 8.76 ms). This is stated only in the PR body.
3. **The 10.57 / 10.55 nit sits in PR #6, not #7** (#18), plus unlabelled shape-specific bias figures (#12: 3.9 vs 4.00). PR #7 itself uses 10.55, which is correct.

## Files
In `/workspace/fc_check/sessions_r1/`:
- `check_PR67.py` → `check_PR67_out.txt`
- `check_PR67_corr.py` → `check_PR67_corr_out.txt`
- `check_PR67_mut.py` → `check_PR67_mut_out.txt`

In `src_PR67/`:
- `pytest_pr7.log`, `pytest_newtests_on_504c035.log`, `pytest_combined.log`
- `author_rerun/` (`sss40.md`, `sss400.md`, `bgb_pr7.md`, `bgb_main.md`, `seedseq_padding.txt`)

## Appendix: check script
Run each from `src_PR67/` with `venv312/bin/python`.

### check_PR67.py
```python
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
```

### check_PR67_corr.py
```python
"""FC: is corr(subject, session j) at the fixed seeding consistent with 0? Own generator (spawn keys as in 524059c)."""
import numpy as np; from scipy import stats
from numpy.random import SeedSequence, default_rng
for nseed in (40, 400):
    so = np.array([default_rng(SeedSequence(k, spawn_key=(s, 0))).normal() for k in range(nseed) for s in range(16)])
    se = np.array([[default_rng(SeedSequence(k, spawn_key=(s, 1 + j, 0))).normal() for j in range(3)] for k in range(nseed) for s in range(16)])
    for j in range(3):
        r, p = stats.pearsonr(so, se[:, j])
        print(f"seeds 0..{nseed-1} n={so.size} corr(subj, sess{j}) {r:+.3f} p={p:.3f}")
    ps = [stats.pearsonr(so, se[:, j])[1] for j in range(3)]
    print(f"   Holm-min p over 3: {min(1, 3*min(ps)):.3f}")
```

### check_PR67_mut.py
```python
"""FC mutation tests for PR #7's tests/test_synthetic_source_seeds.py. Each mutant replaces the body of
SyntheticSource.__iter__ in a scratch copy of 524059c and runs the 9 new tests. SYNTHETIC ONLY."""
import os, re, shutil, subprocess, sys
ROOT = os.path.dirname(os.path.abspath(__file__)) + "/src_PR67"
BASE = ROOT + "/wt_pr7"; PY = ROOT + "/venv312/bin/python"
HEAD = "    def __iter__(self) -> Iterator[Trial]:\n"
TAIL = "    def _trial(self, rng, s, ss, t, offset_ms, gain) -> Trial:\n"
I = " " * 8
M = {
 "M0_old_list_seeding (504c035)": """
        for s in range(self.n_subjects):
            subj_off = np.random.default_rng([self.seed, s]).normal(0, self.subject_sd_ms)
            for ss in range(self.n_sessions):
                rng_s = np.random.default_rng([self.seed, s, ss])
                sess_off = rng_s.normal(0, self.session_sd_ms)
                gain = rng_s.uniform(0.7, 1.3)
                for t in range(self.n_trials):
                    rng = np.random.default_rng([self.seed, s, ss, t + 1])
                    yield self._trial(rng, s, ss, t, subj_off + sess_off, gain)
""",
 "M1_tree_subject_reuses_session0_stream": """
        for s, subject in enumerate(np.random.SeedSequence(self.seed).spawn(self.n_subjects)):
            subj_seed, *session_nodes = subject.spawn(1 + self.n_sessions)
            s0 = session_nodes[0].spawn(1)[0]
            subj_off = np.random.default_rng(np.random.SeedSequence(self.seed, spawn_key=s0.spawn_key)).normal(0, self.subject_sd_ms)
            for ss, session in enumerate(session_nodes):
                sess_seed, *trial_seeds = np.random.SeedSequence(self.seed, spawn_key=session.spawn_key).spawn(1 + self.n_trials)
                rng_s = np.random.default_rng(sess_seed)
                sess_off = rng_s.normal(0, self.session_sd_ms)
                gain = rng_s.uniform(0.7, 1.3)
                for t, trial_seed in enumerate(trial_seeds):
                    yield self._trial(np.random.default_rng(trial_seed), s, ss, t, subj_off + sess_off, gain)
""",
 "M2_trial_list_trailing_zero ([seed,s,ss,t] == padded [seed,s,ss])": """
        for s in range(self.n_subjects):
            subj_off = np.random.default_rng([self.seed, s, 99]).normal(0, self.subject_sd_ms)
            for ss in range(self.n_sessions):
                rng_s = np.random.default_rng([self.seed, s, ss])
                sess_off = rng_s.normal(0, self.session_sd_ms)
                gain = rng_s.uniform(0.7, 1.3)
                for t in range(self.n_trials):
                    rng = np.random.default_rng([self.seed, s, ss, t])
                    yield self._trial(rng, s, ss, t, subj_off + sess_off, gain)
""",
 "M3_cross_seed_overlap (subject tree rooted at seed+s)": """
        for s in range(self.n_subjects):
            subject = np.random.SeedSequence(self.seed + s)
            subj_seed, *session_nodes = subject.spawn(1 + self.n_sessions)
            subj_off = np.random.default_rng(subj_seed).normal(0, self.subject_sd_ms)
            for ss, session in enumerate(session_nodes):
                sess_seed, *trial_seeds = session.spawn(1 + self.n_trials)
                rng_s = np.random.default_rng(sess_seed)
                sess_off = rng_s.normal(0, self.session_sd_ms)
                gain = rng_s.uniform(0.7, 1.3)
                for t, trial_seed in enumerate(trial_seeds):
                    yield self._trial(np.random.default_rng(trial_seed), s, ss, t, subj_off + sess_off, gain)
""",
 "M4_trial_streams_shared_across_sessions": """
        for s, subject in enumerate(np.random.SeedSequence(self.seed).spawn(self.n_subjects)):
            subj_seed, *nodes = subject.spawn(1 + self.n_sessions + self.n_trials)
            session_nodes, trial_seeds = nodes[:self.n_sessions], nodes[self.n_sessions:]
            subj_off = np.random.default_rng(subj_seed).normal(0, self.subject_sd_ms)
            for ss, session in enumerate(session_nodes):
                rng_s = np.random.default_rng(session)
                sess_off = rng_s.normal(0, self.session_sd_ms)
                gain = rng_s.uniform(0.7, 1.3)
                for t, trial_seed in enumerate(trial_seeds):
                    yield self._trial(np.random.default_rng(trial_seed), s, ss, t, subj_off + sess_off, gain)
""",
 "M5_session_offset_from_subject_stream_2nd_draw (one rng, no reseed)": """
        for s, subject in enumerate(np.random.SeedSequence(self.seed).spawn(self.n_subjects)):
            subj_seed, *session_nodes = subject.spawn(1 + self.n_sessions)
            r = np.random.default_rng(subj_seed)
            subj_off = r.normal(0, self.subject_sd_ms)
            for ss, session in enumerate(session_nodes):
                sess_seed, *trial_seeds = session.spawn(1 + self.n_trials)
                rng_s = np.random.default_rng(subj_seed) if ss == 0 else np.random.default_rng(sess_seed)
                if ss == 0:
                    rng_s.normal()
                sess_off = rng_s.normal(0, self.session_sd_ms)
                gain = rng_s.uniform(0.7, 1.3)
                for t, trial_seed in enumerate(trial_seeds):
                    yield self._trial(np.random.default_rng(trial_seed), s, ss, t, subj_off + sess_off, gain)
""",
 "M6_trials_1..9_reuse_trial0_stream": """
        for s, subject in enumerate(np.random.SeedSequence(self.seed).spawn(self.n_subjects)):
            subj_seed, *session_nodes = subject.spawn(1 + self.n_sessions)
            subj_off = np.random.default_rng(subj_seed).normal(0, self.subject_sd_ms)
            for ss, session in enumerate(session_nodes):
                sess_seed, *trial_seeds = session.spawn(1 + self.n_trials)
                rng_s = np.random.default_rng(sess_seed)
                sess_off = rng_s.normal(0, self.session_sd_ms)
                gain = rng_s.uniform(0.7, 1.3)
                for t, trial_seed in enumerate(trial_seeds):
                    rng = np.random.default_rng(trial_seed) if t == 0 else np.random.default_rng(trial_seeds[0])
                    yield self._trial(rng, s, ss, t, subj_off + sess_off, gain)
""",
}
pat = re.compile(r"(\d+) (passed|failed|xfailed|error)")
for name, body in M.items():
    d = f"/tmp/fc_mut_{name.split('_')[0]}"; shutil.rmtree(d, ignore_errors=True)
    shutil.copytree(BASE + "/src", d + "/src"); shutil.copytree(BASE + "/tests", d + "/tests")
    p = d + "/src/emg_onset_lead/sources.py"; t = open(p).read()
    a, b = t.index(HEAD) + len(HEAD), t.index(TAIL)
    open(p, "w").write(t[:a] + body.lstrip("\n") + "\n" + t[b:])
    r = subprocess.run([PY, "-m", "pytest", "-q", "-p", "no:cacheprovider", "tests/test_synthetic_source_seeds.py", "-rf", "--tb=line"],
                       cwd=d, env=dict(os.environ, PYTHONPATH=d + "/src"), capture_output=True, text=True)
    fails = [l.split("::")[1].split(" ")[0] for l in r.stdout.splitlines() if l.startswith("FAILED")]
    print(f"{name}: {dict((k, v) for v, k in pat.findall(r.stdout.splitlines()[-1]))} failed={fails}")
```
