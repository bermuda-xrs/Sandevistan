# FC gate check: PR #11 `research/ml-ramp-onset` (S3), head 126e56d, 2026-11-26 KST

Base: merge-base 504c035. Reference: S3 REPORT_v2, `S3_v2_verdict.md` (PASS), `check_S3_v2.py`. **SYNTHETIC.** Read-only scratch in `src_PR11/`.

## Method
1. Diff 504c035...126e56d (`src_PR11/pr11.diff`). Adds `docs/ml-ramp-onset-results.md`, `scripts/ml_ramp_{onset,row12_sim,row12_checks}.py`, `scripts/refine_wait_sd.py`, `tests/test_ml_ramp_onset.py`, and the README refine paragraph. **No `src/` change.** The last commit (df2891e→126e56d) changes only README, docs and the new script.
2. **Code identity:** `ml_ramp_onset.py`, `ml_ramp_row12_sim.py` and `bias_guard_band.py` at head are byte-identical to the session's `frozen/scripts` (commit b175d36, the code that produced the passed numbers). `frozen/src` is byte-identical to 504c035 `src/`.
3. **Rerun:** `check_S3_v2.py` needs the author's raw `out/raw/*.npz`. That was lost in the box restore, and a full 1000-study regeneration is about 110 min unloaded (well over 3 h on today's box load). I started it and then stopped it. Instead, head code re-simulated the session's stored pilot studies 100000–100011. All 5 arrays (`fit`, `gain`, `imu`, `off`, `studies`) are **bit-identical** to `pilot.npz` (`check_PR11_pilot.py`).
4. **Numbers:** `check_PR11.py` parses the head docs primary table and the PR body. It recomputes every one-sided CP lower bound and kill flag (scipy), the group ranges and the worst-cell interval. It also checks the diagnostic table against FC `check_S3_diag_out.txt`.
5. pytest, ruff, CI.

## Verdict table
| # | Section | Claim | Status | Severity | Evidence / correct value |
|---|---|---|---|---|---|
| 1 | Result | KILL, 12 of 20 cells; worst exp 80 SNR 3, 145/1000 = 0.145 (0.124–0.168) | VERIFIED | — | 20 rows parsed. All 20 CP lower bounds recomputed within 5e-5, and the kill flags are consistent. 12 kills. Worst two-sided CP 0.124–0.168 |
| 2 | PR body table | Exp +0.70..+1.39, FP 0.083–0.145, 10/10; smooth 10 +0.42..+0.65, 0.069–0.079, 2/2; smooth 20–80 −0.74..+0.11, 0.026–0.051, 0/8 | VERIFIED | — | Exact match to the docs table (`check_PR11_out.txt`) |
| 3 | Power | 0.875–0.944 in killed cells, inflated by the bias | VERIFIED | — | Range 0.875–0.944 |
| 4 | Diagnostic table | 5 bursts × 2 SNR, full vs unfiltered | VERIFIED | — | 10/10 cells match `check_S3_diag_out.txt` exactly |
| 5 | Cause | Pipeline earlier than unfiltered in all 18 cells by 0.09–1.01 (median 0.605) | VERIFIED | — | Recomputed from FC output: 18/18 negative, −1.01..−0.09, median −0.605 |
| 6 | Round-2 leftover 9b | docs L158, PR body, DONE.txt must not say "early reading comes from the burst shape" | **RESOLVED** | — | Phrase absent from docs (old L158 replaced by the "Cause of the early reading" bullet), PR body and DONE.txt. The PR body states the filter/delay cause, exp-80-only shape, and exp 10/40 mixed, 20/30 not in the diagnostic |
| 7 | Leftover #7 | 0.044 oracle docstring | **NOT RESOLVED** | minor | `ml_ramp_row12_checks.py` docstring still says "The zero-error false pass is the gate's own rate; the kill limit 0.05 should be read against it". The gate's own rate is 0.050; 0.044 is MC luck (CI 0.032–0.059). Body/docs "gate is not the cause" is fine |
| 8 | Leftover #18 | EURASIP "sign-in" | **RESOLVED** | — | "sign-in" is removed. Vol. 2001, issue 2, article 867853 added (matches Crossref per S3_v2 #18) |
| 9 | Docs "Why it fails" bullet 1 | "The model is a straight ramp. In this implementation …" | Residual framing | minor | It still leads the causes list with model/shape mismatch and puts the smoothstep 10 ms early crossing under it. Two bullets later the docs attribute smoothstep 10 ms to the filter/delay step. That's tension, not a contradiction. Suggest moving the smoothstep 10 sentence into the cause bullet |
| 10 | Docs provenance | Diagnostic and shift sources cited as `/workspace/fc_check/...` and `/workspace/claude_sessions/8_seedfix-prs/...` | Not reproducible from the repo | minor | The committed docs point at box-local paths that aren't in the repo (and s8's `out/s3_pipeline_shift.txt` is gone after the restore). Values verified here from FC's file |
| 11 | README refine paragraph | Same as PR #10/#12 | VERIFIED | — | `refine_wait_sd.py` output at head byte-identical to PR #10's (13.41/13.49; 20.02/19.24; 15.03/13.81) |
| 12 | Scope / protected | No `src/` or protected value change | VERIFIED | — | `git diff` on src empty |
| 13 | Tests / lint / CI | 10 tests; 104 passed / 7 xfailed; ruff clean; CI 4/4 | VERIFIED | — | 6 defs → 10 cases; head suite 104 passed, 7 xfailed; ruff "All checks passed!"; check-runs at 126e56d all success |

## Overall: **PASS**
The code is byte-identical to the frozen code that produced the passed numbers, and it regenerates the stored pilot raw output bit for bit. Every docs and PR-body number checks against the docs table and FC's diagnostic. The round-2 major leftover (9b, "burst shape") is gone from docs, PR body and DONE.txt. Remaining items are minor.

## Top 3
1. **#7 still open:** the checks docstring still tells readers to read the 0.05 limit against the 0.044 oracle (the gate's own rate is 0.050).
2. **#9:** "Why it fails" still opens with the straight-ramp model and lists smoothstep 10 ms under it, while the cause bullet blames the filter/delay step.
3. **#10 / rerun scope:** the committed docs cite box-local FC/s8 paths. The full 1000-study kill sim was not regenerated (raw lost); the evidence is code identity plus a bit-identical 12-study pilot rerun.

## Appendix: check scripts
- `check_PR11.py` → `check_PR11_out.txt`
- `check_PR11_pilot.py` → `check_PR11_pilot_out.txt` (rerun: `src_PR11/rerun/pilot_head.npz`, log `pilot_head.log`; stopped full-run script `src_PR11/rerun/run_full_head.sh`)
- `src_PR11/pr11.diff`, `src_PR11/PR_BODY_live.md`, `src_PR11/pytest_head.txt`, `src_PR11/ruff_head.txt`, `src_PR11/refine_wait_sd_head.md`
- Round-2 basis: `check_S3_v2.py` / `check_S3_v2_out.txt`, `check_S3_diag_out.txt`
