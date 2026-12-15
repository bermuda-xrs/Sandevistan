# FC verdict: PR #8 `fix/seed-followups`, ROUND 2 of 3 (head e8c52e22, round-1 head e1792cb, base afafe8b), 2026-11-26 KST

**Under check:** https://github.com/bermuda-xrs/Sandevistan/pull/8. 3 commits (cf765d6, e1792cb, e8c52e2), 8 files, +497/−99. GitHub: open, not draft, mergeable, state CLEAN, base main afafe8b (main unchanged). Fix-round diff e1792cb..e8c52e22: 4 files (README.md, scripts/mutate_synthetic_source.py, scripts/synthetic_source_spread.py, tests/test_synthetic_source_seeds.py), no `src/`. **Everything is SYNTHETIC.** Read-only: no comments, reviews, pushes.

## Method
- Fresh clone + `pull/8/head` in `src_PR8_r2/repo`; worktrees `wt_r2` (e8c52e22), `wt_r1` (e1792cb), `wt_old504` (504c035). Diffs: `src_PR8_r2/r1_r2.diff`, `src_PR8_r2/pr8_full_r2.diff`; PR body `src_PR8_r2/pr8_body.md`.
- **Own code, full rerun (`check_PR8_r2.py`)**: round-1 sections A–H rerun at the new head; C extended (missed trial: own bookkeeping, detector re-run, `bias_guard_band` miss count); G replaced by an exact subject-root collision analysis over the 12 `STREAM_SEEDS` (own SeedSequence keys, strides 1–1000, moduli); I (test-file AST diff r1→r2); J (CI check runs).
- **Own mutants (`check_PR8_r2_mut.py`)**: the same 23 FC mutants (F0–F6, N1–N14, T2, T3; text unchanged) at the new head, plus probes P1 stride 16, P2 mod 10⁷, P3 stride 100 (outside the list), P4 EMG noise via `standard_normal` (benign, named in the count-test docstring). Pool of 3, 205 s.
- **Author scripts in scratch copies (`git archive e8c52e22` → `/tmp/fc8r2_*`)**: `mutate_synthetic_source.py` with the head tests, with the e1792cb test file, and with the afafe8b test file; `synthetic_source_spread.py`. Diffed against the round-1 reruns.
- **Suite**: `ruff check .` and full `pytest -q` (PYTHONPATH=src) on the archive. CI via the GitHub check-runs API, annotations read.
- Env: Python 3.12, numpy 2.5.5, scipy 1.18.1, pint 0.26.2, ruff 0.17.6.

## Claim table
| # | Section | Claim | Status | Severity | Evidence | Correct value |
|---|---|---|---|---|---|---|
| 1 | PR body | Only `src/` change is one comment (same AST); detectors, gate, defaults unchanged | VERIFIED | — | AST (no docstrings) afafe8b == e8c52e22 for `sources.py`, `row12_power_sim.py`, `test_row12_power_sim_seeds.py`; r1→r2 touches no `src/` file (A, I) | — |
| 2 | PR body, mutate script | 23 mutants, all caught; all 11 tests fail for ≥ 1 | VERIFIED | — | Author script at head: "Mutants that get through: none. Tests that never fail: none.", exit 0, 459 s; 23 mutant rows (`mut_muthead.md`) | — |
| 3 | PR body, fix round 1 | M19–M21 = FC N1/N2/N8; they used to pass the overlap test, now the overlap test catches all three | VERIFIED | — | Head: M19 3/11, M20 2/11, M21 2/11, all incl. both `no_stream_overlaps…`. With the e1792cb test file: M20, M21 survive all 11 (exit 1), M19 caught only by `variance_components_match_design`. FC N1/N2/N8 at head: 3/11, 2/11, 2/11 (r1: 1/11, 0/11, 0/11) | — |
| 4 | PR body | Old test file let 12 of the original 20 through (M5, M5b, M8, M9–M15, M17, M18) | VERIFIED | — | afafe8b test file at head: survivors are exactly those 12 plus M20, M21 (14, exit 1) | — |
| 5 | Test docstring, constant, README, PR body | 12 `STREAM_SEEDS`; reuse between any two caught (neighbours, strides 8 and 64, equal mod 2³² or 10⁶); seeds outside the list not checked | VERIFIED | info | List at head == `[0,1,2,3,7,8,64,10**6,2**32−1,2**32,2**32+1,2**40]`. Shared subject roots among the 12: stride 8 → 24, 64 → 15, mod 10⁶ → 16, correct tree → 0. Out-of-list reuse passes all 11 tests: P2 mod 10⁷ 0/11, P3 stride 100 0/11. Strides 1–1000 covered: 22 (incl. 16 by chance: P1 3/11) (G) | — |
| 6 | Count-test docstring, failure message, PR body | Deliberately brittle: fails a correct change that builds generators another way, uses another draw method, or draws a different count; it is the only guard against copied generators | VERIFIED | — | N4 `Generator(PCG64(seed))` 2/11 and P4 `standard_normal` 2/11, both only `every_draw_comes_from_a_recorded_stream`; N14 caught only by that test. Assert message present (I). Only code change in the test file besides docstrings: `STREAM_SEEDS` and the assert message (I) | — |
| 7 | Count-test docstring | Example "a spawned `SeedSequence` passed to `Generator`" | MISLEADING | info | `np.random.Generator(SeedSequence)` raises AttributeError (no `capsule`), so it is not a correct change the test would reject; the working form is `Generator(PCG64(ss))` (= N4) | `Generator(PCG64(spawned_seedseq))` |
| 8 | README, PR body | 8x3x5 −3.996 [−4.258, −3.734]; 16x3x10 −3.927; diff vs other 2160 −0.092 [−0.469, +0.284], p = 0.556 | VERIFIED | — | FC C: identical; planned −3.927 [−4.000, −3.854]; subset identity True | — |
| 9 | README, PR body | Other 2160 trials: 2159 detected | VERIFIED | — | FC: 2159 / 2160; author part 5: same | — |
| 10 | README, PR body | Difference CI 0.75 ms wide, so 0.07 ms not excluded | VERIFIED | — | Width 0.754 ms; −0.069 inside [−0.469, +0.284]. 80%-power MDD 0.515 ms (C) | — |
| 11 | README, PR body | Missed trial: seed 1, S11-D3 T02, rejected by EMG baseline-rest check (EMG no onset, IMU fine); not in 8x3x5; its subject mean uses 29 of 30 | VERIFIED | — | FC: 1 NaN over seeds 0–5, ids (S11, S11-D3, T02) = index s10 ss2 t1; s ≥ 8 so not in 8x3x5; 29/30. Detector re-run: emg_rest False, emg_onset None, imu_rest True, imu_onset 1.846 s; true lead 69.45 ms | — |
| 12 | README, PR body | Excluded from every 16x3x10 number, as `bias_guard_band.py` does (1 missed, seed 1) | VERIFIED | — | `bias_guard_band.components` missed per seed 0–5: [0, 1, 0, 0, 0, 0] | — |
| 13 | README, PR body | Whole session / whole subject left out instead: −3.927 → −3.918 / −3.923 ms | VERIFIED | — | FC: −3.9184 / −3.9233; author: same. Plain 29-trial subject mean: −3.9265 | — |
| 14 | README, PR body | Pre-#7 outputs do not reproduce; seed-0 SD 9.40 → 8.76 ms | VERIFIED | — | Repo 504c035 vs e8c52e22: 9.40 → 8.76; 0/480 trials identical (lead, EMG, angle, gain) for both sources; FC generator 9.40 / 8.76 (B) | — |
| 15 | README, docs, docstrings | Padding counts 32-bit words; `[2**40,1,2]` fills the pool | VERIFIED | — | `[2**40,1,2]`==`[…,0]` False; `[2**40,1]`==`[…,0]` True; `[5,3]`==`[5,3,0]` True (D) | — |
| 16 | Test docstrings | 10.55 ms theory; tolerances ≈ 4 SE; repeat chance < 0.001; count 2992 | VERIFIED | — | 10.5515 / 8.9069; 0.707, 0.306, 0.161, 0.788, 0.125, 0.0186, 0.0059; P(false repeat) 6.8e-4; 2992 (F). Seeds of the repeat test unchanged (0–3) | — |
| 17 | PR body, Checks | `ruff check .` clean; `pytest -q` 112 passed, 7 xfailed (3.11, 3.12) | VERIFIED (3.12 local; 3.11 via CI) | — | ruff "All checks passed!"; pytest "112 passed, 7 xfailed in 225.19s". CI 4/4 success (3.11 ×2, 3.12 ×2), completed 09:03–09:04 KST 2026-11-26; the 4 annotations are Node.js 20 deprecation warnings | — |
| 18 | PR body, Checks | Parts 1–4 of `synthetic_source_spread.py` unchanged from #7 and r1 | VERIFIED | — | A: True. r1→r2 changed functions: `bias_by_size`, `miss_detail` (new), `report` only (I). Author rerun diff vs r1: only the part-5 miss lines added (`spread_r1_r2.diff`) | — |
| 19 | PR body | "Not in this PR: README still says 24 ms without the wait" | VERIFIED | — | README:56–57 at head still reads "24 ms without the wait" | — |
| 20 | S6 rev 3 (rerun, not in diff) | 42.71 / 96.74 ms; 57.00 / 97.00 / 62.00 / 67.00; Farrell & Weir 2008 quotes, PDF identity | VERIFIED | — | E, H unchanged: all values and 6/6 quotes; sha256 dbf748da…, md5 6c11255f… | — |
| 21 | S6 rev 3 (not in diff) | `out/derived_v3.md`, `10_pr-cleanup/out/fw2008_md5.txt` | UNVERIFIABLE (paths) | info | Still absent; S6 folder unchanged since 2026-11-25 03:02 KST; content confirmed independently in r1 | — |

## Round-1 flag resolution (read from code/text, not the changelog)
| R1 # | Flag | R2 status | Evidence |
|---|---|---|---|
| 5 | Cross-seed claim overclaimed (minor, MISLEADING); N2 stride 64 and N8 mod 10⁶ passed all 11; N1 caught by chance | **RESOLVED** | Body bullet now "Reuse between any two of those 12 seeds now fails … Reuse with a seed outside that list is not checked"; README and test docstring scoped the same. Seeds 8, 64, 10⁶ added; N1/N2/N8 (and M19–M21) now fail both overlap tests by design (G: 24/15/16 shared roots) |
| 8 | Count test brittle; fails correct `Generator(PCG64)` refactor (minor) | **RESOLVED (disclosed; brittleness kept by design)** | Docstring, assert message and body state the brittleness, why it is kept, and what to do. N4 and P4 still fail the count test, as stated. Whether to accept that is Charlie's call |
| 12 | Bias comparison underpowered; 1 missed trial excluded without mention (info) | **RESOLVED** | README: CI width 0.75 ms and "0.07 ms is not excluded"; missed-trial paragraph with identity, cause, handling and sensitivity; spread part 5 lists it. All values reproduce (#9–#13) |
| 21 | S6 report dangling `out/` paths (info) | **OPEN (outside PR)** | Not addressed; the file is outside the repo and outside this PR |
| Limits | 3.11 only via CI; CI annotations unread | **CLOSED / UNCHANGED** | Annotations read: Node.js 20 deprecation only. 3.11 still CI-only |

## Overall: **PASS**
- All 3 PR-scoped round-1 flags (#5, #8, #12) are resolved in the code and text.
- Every number in the fix-round diff reproduces from FC's own code and the author's rerun: 2159/2160; 0.754 ms; seed 1 S11-D3 T02; 29/30; −3.9184 / −3.9233; 23/23 mutants; 12/20 on the old file.
- FC mutants at head: 20 of 20 real bugs caught (r1: 18 of 20, N2 and N8 survived); benign N4 fails the count test as now documented; N5, N10 pass.
- No new major or minor issues. 21 claims: 19 VERIFIED, 1 MISLEADING (info), 1 UNVERIFIABLE (info, outside PR).

## Top 3 problems
1. **Cross-seed coverage is still a fixed list (#5, info).** Disclosed now, but out-of-list reuse such as stride 100 or seed mod 10⁷ passes all 11 tests; only 22 of strides 1–1000 are covered.
2. **Count-test docstring example is not a runnable change (#7, info).** "A spawned `SeedSequence` passed to `Generator`" raises AttributeError rather than being a correct refactor the test rejects.
3. **S6 rev 3 still cites two missing `out/` files (#21, info, outside this PR).** Content was confirmed independently in round 1.

## Unverified / limits
- Python 3.11 not run locally; covered by green CI only.
- Merge-conflict re-check among #8–#13 is not part of this verdict.

## Appendix: check script
- `/workspace/fc_check/sessions_r1/check_PR8_r2.py` → `check_PR8_r2_out.txt` (sections A–J, exit 0, 279 s).
- `/workspace/fc_check/sessions_r1/check_PR8_r2_mut.py` → `check_PR8_r2_mut_out.txt` (23 FC mutants + P1–P4, exit 0, 205 s).
- `/workspace/fc_check/sessions_r1/src_PR8_r2/run_author_r2.sh`; author reruns in `src_PR8_r2/author_rerun/`: `mut_muthead.md` (0 survivors, exit 0), `mut_mutr1tests.md` (M20, M21 survive, exit 1), `mut_mutafafe.md` (14 survive, exit 1), `spread_r2.md`; diffs vs round 1 `spread_r1_r2.diff`, `mut_r1_r2.diff`.
- Suite logs: `src_PR8_r2/logs/pytest_r2.log`, `src_PR8_r2/logs/ruff_r2.log`. Diffs: `src_PR8_r2/r1_r2.diff`, `src_PR8_r2/pr8_full_r2.diff`.
- Note: a first suite run was killed externally (SIGTERM, exit 143, at 37 s) on the shared box; the rerun above is complete.
