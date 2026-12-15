# REPORT: PR cleanup (session 10). ALL SIMULATED NUMBERS ARE SYNTHETIC

Nothing was merged or force-pushed. Protected values and figshare were not touched. No work hit the STANDING RULE (no BLOCKED.md). Pre-edit copies of every local file changed outside git are in `before/`; script outputs are in `out/`.

## PRs and CI
PR #6 (755a636) and PR #7 (afafe8b) were merged by Charlie before I pushed anything, so A and B are on one new branch, as the ADDENDUM says. Nothing was pushed to the old branches.

| PR | Branch | Commits | State |
|---|---|---|---|
| https://github.com/bermuda-xrs/Sandevistan/pull/8 | `fix/seed-followups`, from main afafe8b | cf765d6 (B), e1792cb (A, head) | open, `mergeable_state` clean, not merged; for Fact Checker |

| CI check run at e1792cb (checks API) | Result |
|---|---|
| `test (3.11)` (push and pull_request) | success, success |
| `test (3.12)` (push and pull_request) | success, success |

Local, 3.11 and 3.12: 112 passed, 7 xfailed each (`out/pytest_followups_py311.log`, `_py312.log`); ruff clean. No file changed after those runs.

Local commits, **not pushed, no PR** (3.12: pytest + ruff, `out/branch_*.log`):

| Branch | Commit | Tests |
|---|---|---|
| `feat/dataset-rates` (S2) | 46f8b52b775ef4b1cf0b9a32b6992bb1dd8ca404 | 113 passed, 7 xfailed |
| `research/ml-ramp-onset` (S3) | 126e56dc33d7dd0c1dcdfaab70eeb3e6116e5999 | 104 passed, 7 xfailed |
| `research/causal-detectors` (S5) | 38cc50a80c4a116b7788086d0f0e3feeb14b5eff | 94 passed, 7 xfailed; research tests 27 passed |

`git merge-tree` finds no conflict between any of these three branches and main, `fix/seed-followups`, or each other.

## A. Follow-up to #7 (PR #8)
Files: `tests/test_synthetic_source_seeds.py`, `scripts/mutate_synthetic_source.py` (new), `scripts/synthetic_source_spread.py` (part 5), `README.md`.
- **Streams:** every raw 64-bit word that any generator consumes must be unique over 9 seeds together, so one-draw offsets and cross-seed reuse fail. A count check catches draws that bypass the recorded generators.
- **Outputs:** gain, onset, EMG noise and angle noise are checked for both source classes.
- **The 3 tests FC flagged:** the numpy-padding test and the in-file legacy control are dropped (the old seeding is mutant M0). The study-size test is kept and now covers gain, onset and noise; it does fail on a sources.py bug (M16, flat spawn).
- **Mutation proof:** 20 mutants, all caught; all 11 tests fail for at least one (`out/mutation_matrix.md`). The old test file lets 12 of the same 20 through, including the one-draw offset M5 (`out/mutation_matrix_OLD_tests.md`).
- **README:** seeded outputs from before #7 do not reproduce; seed 0 SD 9.40 -> 8.76 ms, regenerated (`out/synthetic_source_spread_py312.md`, part 2).
- **Bias 3.9 vs 4.00:** one bias read at two sizes. The 8x3x5 trials (-3.996 [-4.258, -3.734], n 720) are a subset of the 16x3x10 trials (-3.927 [-4.000, -3.854]). They differ from the other 2160 by -0.092 [-0.469, +0.284], p = 0.556: no difference shown (same file, part 5). Only 6 seeds, so a small true difference is not excluded.

## B. Follow-up to #6 (PR #8)
Files: `scripts/row12_power_sim.py`, `tests/test_row12_power_sim_seeds.py`, `docs/row12_power_sim.md`, `src/emg_onset_lead/sources.py` (one comment), README padding sentence.
- 10.57 -> 10.55 (theory) in both docstrings and one test comment. "Not fixed here" -> fixed in #7. Padding counts 32-bit words, not list items (`out/padding_words.txt`).
- The three .py files have the same AST as afafe8b once docstrings are stripped.

## C. S6 REPORT_v2 (edited in place; revision 3)
Files: `6_latency-budget/REPORT_v2.md`, `derived_v3.py` (new) -> `out/derived_v3.md`.
- Verdict (b): 42.71 ms (9.8 Hz) and 96.74 ms (3.9 Hz). The elbow row (146.74 ms, t50 93.66) is stated as outside the 82-93 / 74-88 ranges. My closed form gives t50 72.96 / 92.83 without the 0.83 ms anti-alias filter that FC's 73.79 / 93.66 include.
- Caveat in (a) and (c): Farrell & Weir 2008 covers state-select controllers without proportional control; RevC is proportional. EMG-to-command 90% point 97.00 ms.
- Farrell & Weir 2008: read in full, with Table I, from FC's copy of the DukeSpace PDF (MD5 equals the repository's checksum, `out/fw2008_md5.txt`), and cited as L2b. I did not fetch it again. Not verified: the page range 225-228 quoted via Smith 2011 (the PDF has no page numbers).
- No number of the previous v2 was dropped (token check).

## D. S2 / S3 / S5
| Item | Files | What changed |
|---|---|---|
| S2 | `PR_BODY.md`, `DONE.txt`, `REPORT_v2.md`; README on the branch | Headline on one seed set: 3.05 -> 6.28 ms (seeds 100-115); 3.01 -> 6.23 (500-515). With the #7 seeding 3.10 -> 5.87 and 3.06 -> 5.96 (`out/snr_gap_31bf3c4.txt`, `_afafe8b.txt`). SNR 15 scope, 32.9 ms marked as biased, rate errors reworded, collision marked fixed on main |
| S3 | `docs/ml-ramp-onset-results.md`, `PR_BODY.md`, `DONE.txt`, `REPORT_v2.md`, `tail.md` (the docs' source) | "Burst shape" cause removed; filter/delay step, only exponential 80 ms shape-driven; KILL scoped. FC's window caveat worded for its unfiltered arm only |
| S5 | `results/{digest,tables}.md`, `run_sim.py` strings, research README, `PR_BODY.md`, `DONE.txt`, `REPORT_v2.md` | No "live EMG delay"; white-noise scope. Tables rebuilt from the committed `report.json`; every table row identical. N5: the bias change is the estimator switch; the wait cuts SD 19-20 -> 14-15 ms |
| README 24 ms | README + `scripts/refine_wait_sd.py` on all three branches (identical) | SD 20.02 / 19.24 without the wait, 15.03 / 13.81 with it; 2 generator seeds x 200 trials (`out/refine_wait_sd.md`). Same seeds as FC's reconcile_24.py, so this reproduces FC rather than adding independent seeds |

## E. T10 (decision A): local only, no PR
T10 is in no branch of the repo (grep of every local and remote branch). It is in the local design package, so no `docs/t10-assist-arrived` branch was made.
- `/workspace/exo/EMG_Exo_Package_RevC.md` line 203 and its generator `render_revC.py`: pass criterion = torque t50 on the ensemble mean (at least 10 steps, preferably 20), limit still ≤ 100 ms, t10 and t90 reported. A one-sentence amendment was added to the change log. Before the edit the generator reproduced the file byte for byte; after it, only those two lines differ, and its number check reports no unmatched numbers.
- `6_latency-budget/t10_protocol.py`: `assist_arrived()` and the criterion. Old outputs byte-identical; new `out/t10_criterion.md`, `.json`.
- t50 passes in 1000/1000 simulated runs in every row. t90 would exceed 100 ms in 567 to 778 of 1000. So the definition decides the result on RevC's own assumptions; this is why it matters, and it is stated in the report.
- Rev A, Rev B and the Notion copies still say "EMG onset to torque ≤ 100 ms" without a definition; not edited.

## Open items
1. Charlie merges PR #8 after Fact Checker.
2. **main's README still says "24 ms without the wait"** until one of S2/S3/S5 lands; PR #8 does not change it because D is local-only.
3. `6_latency-budget/DONE.txt` still has the v1 wording (9.6/3.7 Hz, 32-44 ms, half-window convention); it was not in the task.
4. FC minor items left open: S2 #6, #10, #16, #21, #22; S3 #7 (the 0.044 oracle), #19; S5 #5, #13, #17, N4 (62 alarms, not 63).
5. The Notion copy of RevC, if any, needs the T10 change; I have no access to it.
6. `scripts/snr_gap_same_seeds.py` needs a `git archive` of 31bf3c4 or afafe8b as its argument; my extracted trees were deleted.

## Fix round PR #8 (2026-11-26, ADDENDUM 2)
Input: `/workspace/fc_check/sessions_r1/PR8_verdict.md` (PASS with minor items) and `check_PR8*.py` with their outputs. **All numbers are SYNTHETIC.** No merge, no force-push, no `src/` change in this round. Outputs are in `out_r1/` (round 0's `out/` was wiped when the box was replaced). Runs used `/workspace/venvs/py312` and `py311`, at most 2 processes.

- **PR:** https://github.com/bermuda-xrs/Sandevistan/pull/8. Open, not merged, `mergeable_state` clean.
- **New head:** e8c52e22c06dba02f96ca28f119d0272dfb82b19 (normal push, e1792cb..e8c52e2).
- **Body:** updated by PATCH; the response body equals `pr_body.md`. The previous body is in `before/pr_body_round0.md`.

**CI at e8c52e2** (checks API, `out_r1/checks.json`):

| Check run | Result |
|---|---|
| `test (3.11)` (push) | success |
| `test (3.11)` (pull_request) | success |
| `test (3.12)` (push) | success |
| `test (3.12)` (pull_request) | success |

Each run has 1 annotation: a warning that Node.js 20 actions (`actions/checkout@v4`, `actions/setup-python@v5`) are forced onto Node.js 24. It is not a test result.

**Local checks:** pytest 112 passed, 7 xfailed on 3.11 and 3.12 (`out_r1/pytest_py311.log`, `pytest_py312.log`). ruff clean (`out_r1/ruff_py312.log`).

| Item | Status | What changed | Evidence |
|---|---|---|---|
| (1) "Reuse across seeds now fails" | **Made true for the listed seeds, and the wording is scoped.** `STREAM_SEEDS` gains 8, 64 and 10**6 (12 seeds). The module docstring, the README and the PR body say that only reuse among those 12 seeds is checked | `tests/test_synthetic_source_seeds.py`, `README.md`, PR body | `scripts/mutate_synthetic_source.py` → `out_r1/mutation_matrix.md`: 23 mutants, none get through, all 11 tests fail for at least one. FC's N1 (stride 8), N2 (stride 64) and N8 (mod 10**6) are added as M19, M20 and M21; each fails the overlap test for both source classes. At e1792cb, FC found that N2 and N8 passed all 11 tests and N1 failed only the variance test, by chance (`check_PR8_mut_out.txt`) |
| (2) Count-test brittleness | **Done.** The docstring lists what breaks the test: generators not made by `default_rng` (e.g. `Generator(PCG64(seed))`, FC N4), other draw methods, or a different number of draws. It says why that is accepted (the only guard against deep-copied generators, M13 / FC N14) and how to update the test. The assert message points to the docstring | test docstring and message; PR body "Fix round" item 2 | FC N4 and N14 results in `check_PR8_mut_out.txt`; M13 in `out_r1/mutation_matrix.md` |
| (3) Excluded missed trial | **Done, from code.** `synthetic_source_spread.py` part 5 now lists each missed trial, the reason, and the bias if its session or subject were left out instead. README and PR body state the result | `scripts/synthetic_source_spread.py`, `README.md`, PR body | `out_r1/synthetic_source_spread_py312.md`. One trial of 2880: seed 1, S11-D3 T02, true lead 69.45 ms. EMG baseline-rest check failed and no EMG onset; IMU rest OK, IMU onset found. Not in 8x3x5. Other trials: 2159 of 2160 detected. Seed 1 bias −3.9909 ms as excluded; −3.9388 without its session; −3.9682 without its subject. Over seeds: −3.9271 [−4.0001, −3.8542] as excluded; −3.9184 [−3.9845, −3.8524] without the session; −3.9233 [−3.9925, −3.8542] without the subject. `scripts/bias_guard_band.py` → `out_r1/bias_guard_band_py312.md` shows the same miss (seed 1: 1 missed, −3.991; mean −3.927 [−4.000, −3.854]). Parts 1-4 of the spread output equal FC's rerun at e1792cb (`src_PR8/author_rerun/spread_head.md`) |

Also changed: the README line "no difference is shown" now adds that the difference's interval is 0.75 ms wide (−0.469 to +0.284), so a 0.07 ms gap (3.996 − 3.927) is not excluded. This is FC item 12's power point, stated with my own numbers.

**Open items after this round**
1. Fact Checker re-check of e8c52e2, then Charlie merges.
2. Reuse with seeds outside `STREAM_SEEDS` is still unchecked, by design (stated).
3. FC #21: S6 REPORT_v2 rev 3 cites `6_latency-budget/out/derived_v3.md` and `10_pr-cleanup/out/fw2008_md5.txt`. Both were wiped with the box. They can be regenerated (`derived_v3.py`; md5sum of FC's PDF) but were not, because this addendum did not cover them.
4. Round-0 open items still stand: main's README "24 ms"; S6 `DONE.txt` wording; S2/S3/S5 local and unpushed.
