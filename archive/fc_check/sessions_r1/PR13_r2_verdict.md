# FC verdict, ROUND 2/3: PR #13 "T10: assist arrived = torque t50 on ensemble mean" (docs/t10-assist-arrived), 2026-11-26 10:30 KST

**Under check:** https://github.com/bermuda-xrs/Sandevistan/pull/13 (draft, OPEN, MERGEABLE). Head 88e46e36 (88e46e368213…), one new commit on top of 14648ba ("validity guard … tests; FW caveat"). ALL SYNTHETIC. Read-only: scratch clone `src_PR13_r2/repo`, reruns in `src_PR13_r2/runs/`, mutants in `src_PR13_r2/mut/`. No comments or pushes.
**Method:**
- Full rerun of my round-1 independent chain, with my own guard written from the spec table (`check_PR13_r2.py` §C).
- The author's script rerun at the head, with sha256 compared against the committed files and the round-1 hashes (§B).
- About 60 adversarial probes of `assist_arrived()` (§D), noise-only Monte Carlo (§E), false-reject sweeps (§F) and the masking example (§G).
- Session-14 settle sweep: rerun, plus my own re-derivation (`check_PR13_r2_sweep.py`).
- 14 guard mutants run against `tests/test_t10_guard.py` (`check_PR13_r2_mut.py`).
- Then ruff, the full pytest suite and CI.
- FW wording checked against the FW2007 PMC text, the FW2008 DukeSpace text, Crossref, RevC and S6 REPORT_v2.

## Claim table (diff 14648ba..88e46e36)
| # | Section | Claim | Status | Severity | Evidence | Correct value |
|---|---|---|---|---|---|---|
| 1 | diff scope | Docs, script and tests only; docs/t10 unchanged | VERIFIED | — | Changed files: `docs/t10-assist-arrived.md` (+18), `scripts/t10_protocol.py`, new `tests/test_t10_guard.py`. `docs/t10/` is untouched | — |
| 2 | PR body / spec | Outputs regenerated at 88e46e3 and byte-identical | VERIFIED | — | Rerun at head: all 4 sha256 equal the committed files and the round-1 hashes (c1b1df8e…, b95f1ad8…, efb6ead5…, f7db7f6e…). The stdout is identical to session 14's saved stdout | — |
| 3 | guard | Zero, noise-only and reversed runs are now INVALID | VERIFIED | — | Zero, constant offset, white noise (SD 0.001/0.02/0.2/1) and reversed −1 (clean and noisy) all give INVALID, and my guard agrees. Monte Carlo: white 0/600 and pink 0/600 reach not-INVALID | — |
| 4 | guard | "On the synthetic runs … 0 of 4000 flagged"; min step 10.45; min step/SD 55.7; drift max 0.0810, mean 0.0132–0.0193, SD 0.0103–0.0146 | VERIFIED | — | My chain plus my guard give 0/4000 INVALID; status agrees with the author's guard on all 4000; n_pass is 1000 ×4. Min step 10.4462, min step/SD 55.7, max \|drift\|/step 0.0810 (1.85× headroom to 0.15), means 0.0132–0.0193, SDs 0.0103–0.0146 | — |
| 5 | guard, K_NOISE | 10×SD puts the t50 threshold >5 SD above baseline; P(z>5) = 2.867e-7; union bound over 1200 samples = 3.44e-4; ASSUMPTION, Gaussian | VERIFIED (arithmetic); assumption labelled | — | scipy: 2.867e-07 × 1200 = 3.44e-4; tail.py rerun is identical. Boundary probe: step/ensSD 9.8 gives INVALID, 10.2 gives PASS | — |
| 6 | guard, MIN_STEP | 0.5 = RevC T5 felt-torque limit (l.198); ASSUMPTION | VERIFIED (citation); assumption labelled | — | RevC l.198: "Felt torque ≤ 0.339 N⋅m predicted, limit 0.5 N⋅m at 1,000 deg/s²". Boundary: 0.49 and 0.50 give INVALID, 0.51 gives PASS (strict >). The floor is absolute, so it depends on the torque units (stated) | — |
| 7 | guard, settle | Drift between plateau halves ≤ 15% of step; FC slow ramp drift 0.668 gives INVALID | VERIFIED | — | 300/400 ramp: t50 375.00, drift/step +0.668, INVALID. Author's two-stage test (40% at 20 ms + 60% ramp 300–700): INVALID | — |
| 8 | guard, false rejects | Guard does not reject valid assists | VERIFIED | info | 0/4000 synthetic runs. 2nd-order responses settled by T0+350 ms with true t50 ≤ 100: 0/49 rejected (fn 1–50 Hz, ζ 0.1–1.5). Linear ramps settled by 350 ms: 0/38. Fresh synthetic chain at higher per-trial sensor noise: M=10 gives 0/300 at ≤20% and 27/300 at 30% (K_NOISE); M=20 gives 0/300 up to 30%; 50% gives 300/300 at both M | — |
| 9 | spec, "Limit that remains" | First-order: 30 false passes at every tol 5–30%; true t50 100.11–108.13 read 94.50–100.00; ≤8.63 ms early; τ 80–156 ms, drift ≤0.0395; ramps 0 false passes; "roughly 1–2 Hz" | VERIFIED | info | Author sweep rerun is byte-identical. My own re-derivation gives the same numbers: n 30, 100.11–108.13 → 94.50–100.00, 8.63 ms, τ 80–156, delay 0–45, drift 0.0395. pint: fc 1.99–1.02 Hz. RevC T7 l.200 −3 dB ≥ 30 Hz. Not stated: accepted (valid) first-order runs can report t50 up to 55.63 ms early at true t50 ≤ 200, and 81.44 ms at worst; this only affects reported values, not pass/fail | — |
| 10 | guard, late settling | Guard catches runs not settled by T0+350 ms | PARTIAL: a change after T0+550 ms is invisible, unstated | minor | 40% step at 20 ms plus 60% at 551/560/590 ms (size 2 or 10): drift/step +0.001, status PASS, t50 20.50; true t50 is 551–590. The record ends at T0+600 and the plateau window at T0+550. The spec states only the first-order residual. Size-1 traces are caught by the 0.5 floor alone | — |
| 11 | guard, noise model | Noise-only no longer passes | PARTIAL under non-Gaussian / non-stationary noise | minor | Independent random walk ×1.0: 3/300 not INVALID, 1/300 PASS. Common-mode random walk ×0.05: 6/1000 not INVALID, 1/1000 PASS. This sits outside the labelled Gaussian ASSUMPTION; the spec does not state the drift case | — |
| 12 | crossing rule | First crossing of the ensemble mean | LIMITATION, unstated | minor | One single-sample spike (8× step, 1 trial of 10, at 10 ms) on a slow run (ramp 150/150, true t50 225) gives PASS at t50 10.00. The guard has no persistence or impulsive-noise check. The rule follows RevC l.203 "first crosses" | — |
| 13 | guard, t50 > 0 | "A causal chain cannot reach the threshold on the T0 sample" | VERIFIED as scoped | info | Crossing exactly at T0 gives INVALID. A rise that starts 30 ms before T0 still passes (t50 21.50), because the check covers only the T0 sample | — |
| 14 | input checks | <10 repeats, wrong time base and non-finite values raise ValueError | VERIFIED | — | Empty (0,0), (10,0), 1-D, 3-D, 9 rows, NaN, +inf and N−1 samples all raise ValueError. A Python list is accepted | — |
| 15 | tests | "14 tests for the guard" | VERIFIED; coverage gaps | info | 13 fast tests + 1 regeneration test. 10/14 mutants are killed. Survivors: K_NOISE 10→40 survives all 14 (no test pins it from above); SETTLE_TOL 0.15→0.05 is killed only by the 30 s regeneration test; floor `>`→`>=` survives (boundary untested); `abs(step)` removal is equivalent | — |
| 16 | spec, FW caveat | "Torque t50 is not the quantity behind … FW2007 (doi:10.1109/TNSRE.2007.891391): pure delay from EMG to motor command, actuator excluded. Half-window mapping … FW2008 … state-select controllers only" | VERIFIED | — | Crossref: TNSRE 15(1):111–118, 2007-03, Farrell & Weir. FW2007 Sec. III.B: "controller delay (time from EMG development to motor drive signal) is only 1 ms"; delay "artificially added to the myo-pulse controller". FW2008 (hdl 10161/2773): "subsequent analyses examine state-select controllers without proportional control". RevC A18 l.43 and risk #7 l.228 quotes are exact. S6 REPORT_v2 l.36 L1, l.38 L2b, l.46–48 Verdict (a) item 1 and Caveat (FC N2): exact | — |
| 17 | lint | File-wide noqa replaced by per-line noqa on 3 lines | VERIFIED | — | No file-wide noqa remains; 3 × `# noqa: E501`. `ruff check --ignore-noqa` gives exactly 3 E501. `ruff check .` passes; both PR files are formatted | — |
| 18 | suite / CI | CI green | VERIFIED | — | Local pytest: 124 passed, 7 xfailed (110 + 14). CI 4/4 SUCCESS at 88e46e36 (push and pull_request × py3.11/3.12; finished 2026-11-26 03:55 KST) | — |

## Round-1 flag resolution (read from code and text at 88e46e36)
| R1 # | Severity | Flag | Status | Evidence |
|---|---|---|---|---|
| 8 | major | No step-size or sign guard: zero, noise-only and reversed runs give t50 0 and PASS | **RESOLVED** | `guard()` l.90–109; `passed = valid & (t50 <= 100)`; probes in #3. Residual: #11 |
| 9 | minor | Plateau window and record length were unstated; unsettled responses read early | **RESOLVED** (in-window); new residual #10 | Settle check l.105 plus spec table and "Limit that remains". Change after T0+550 ms not covered (#10) |
| 10 | info | Ensemble rule masks late trials; Charlie decides on per-trial logging | **STILL HOLDS, open user decision** (not a defect) | Round-1 example 6×20 + 4×400 is now INVALID, but only because 400 ms falls inside the plateau window (drift 0.20 > 0.15). Masking persists: 6×20 + 4×300 gives PASS at 20.50 vs per-trial mean 132.30; 5×20 + 5×300 gives PASS vs 160.25; 6×20 + 4×551/560 gives PASS vs true per-trial mean 232.4/236.0 |
| 11 | minor | FW 2007/2008 caveats not carried over | **RESOLVED** | Spec bullet "What the 100 ms is" (#16) |
| 3 | info | PR body "copied unchanged" | **RESOLVED** | Body: "copied from session 6 … then ruff-formatted (14648ba, logic unchanged), then given the validity guard" |
| 14 | info | File-wide `# ruff: noqa: E501` | **RESOLVED** | #17 |

## Overall: **PASS** (minor and info only)
- The round-1 major is fixed: no-assist, noise-only and reversed runs are INVALID; my guard and the author's agree on all probes and on all 4000 synthetic runs.
- Every number the author cites reproduces from my own code. The outputs are byte-identical, CI is green, and the FW caveat is accurate to the primary sources.
- Remaining items are unstated limitations of the guard and crossing rule, plus test gaps.

## Top 3 problems
1. **#10 (minor):** a change after T0+550 ms can't be seen. A 40%-early, 60%-late (551–590 ms) response PASSes at 20.50 ms; true t50 is 551–590. The spec states only the first-order residual.
2. **#12 / #11 (minor):** the first crossing isn't robust. One single-sample spike in one trial of 10 turns a true-225 ms run into a PASS at 10 ms. Random-walk drift noise alone gives PASS in 1/300 and 1/1000 cases (outside the labelled Gaussian assumption).
3. **#15 (info):** the tests don't pin the thresholds. K_NOISE 10→40 survives all 14 tests; SETTLE_TOL 0.15→0.05 is caught only by the slow regeneration test.
- Open user decision, unchanged: per-trial t50 logging. Masking still holds (6×20 + 4×300 gives PASS at 20.50 vs 132.30 per-trial).

Counts: 18 claims checked: 11 VERIFIED, 4 VERIFIED with an info note (#8, #9, #13, #15), 2 PARTIAL minor (#10, #11), 1 LIMITATION minor (#12). By severity: 0 critical, 0 major, 3 minor, 4 info. Round-1 flags: 5/5 resolved, plus 1 open user decision still holding.

## Appendix: check script
- `/workspace/fc_check/sessions_r1/check_PR13_r2.py` → `check_PR13_r2_out.txt` (§A scope, §B author rerun and hashes, §C independent chain and guard, §D probes, §E noise-only MC, §F false-reject sweeps, §G masking, §H session-14 claims).
- `check_PR13_r2_sweep.py` → `check_PR13_r2_sweep_out.txt`: independent first-order and ramp sweep.
- `check_PR13_r2_mut.py` → `check_PR13_r2_mut_out.txt`: 14 guard mutants.
- `check_PR13_r2_pytest.txt`: full suite.
- Reruns: `src_PR13_r2/runs/88e46e3/`, `stdout_88e46e3.txt`, `settle_sweep_rerun_out.txt` (identical to session 14's).
- ruff 0.17.6: `/workspace/fc_check/.venv_ruff`.
