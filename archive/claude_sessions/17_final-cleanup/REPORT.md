# Session 17: final cleanup PR (FC leftovers after #14, #15, #16)

**PR:** https://github.com/bermuda-xrs/Sandevistan/pull/17 (draft, not merged). Head `a32f2058ae2904e75c7cc39d591433f8e0124548`, branch `fix/final-cleanup` (no upstream), base main `3ec4ef8cb3bd17e6a3e691e5977605478ae2b7c5` (confirmed by `git fetch` before commit and before push; main had not moved). One commit, normal push, no force.
**CI at the head (checks API):** `test (3.11)` x2 success, `test (3.12)` x2 success (4/4), completed 2026-11-30 22:44-22:45 UTC.
**Local checks:** `ruff check .` clean. `pytest -q`: 311 passed, 7 xfailed (`/workspace/sv-final-cleanup/results/final_cleanup/pytest_full.log`). `python scripts/angle_detector_risk.py --check`: "OK: results and doc reproduce" (`angle_check.log`).
Addendum 1 of TASK.md (Charlie confirmed DIAG.md, 02:07 KST Nov 28, relayed by Seren) applied. All simulated numbers below are SYNTHETIC. No sim rerun (sd_stress chunks untouched). Protected values and PR #9 thresholds unchanged.

## Numbers and sources (all paths under `/workspace/sv-final-cleanup`)
| Item | Number | Source |
|---|---|---|
| #14 failing k, fine grid | at least 5 of 41 (k 0.7743, 0.8141, 1.0398, 1.2257, 1.2655) | `scripts/angle_detector_risk.py` -> `results/angle_detector_risk.json` `r3.sweep_fine`, log `results/final_cleanup/angle_regen.log` |
| #14 worst crossing | 0.16121149 ms at k 1.2257 (U_t 0.15999 ms; lattice bound 0.16135 ms) | same |
| #14 coarse grid (kept, labelled lower bound) | 4 of 41, 0.16094 ms | same, `r3.sweep` |
| #15 spike FAIL->PASS window | 87.5 to 100 ms (85 INVALID, 100.5 FAIL) | `scripts/final_cleanup_t10_probes.py` -> `results/final_cleanup/t10_probes.txt` |
| #15 pre-T0 ramp boundary | 100 ms rise: 10 ms PASS (offset 0.0983), 10.5 ms INVALID; rise 50: INVALID at 9.5; rise 200: valid at 12 | same |
| #15 late-change blind span | 7.5 x P/L ms: 5 ms (L/P 1.5), 7.5 ms (1.0), 12.5 ms (0.6), 15 ms (0.5) | same |
| #15 step/SD | "up to 32" in the code comment (FC measured 32.1) | `PR15_r2_verdict.md` row 8 (FC) |
| #15 mutant counts (FC's, quoted not rerun) | 34 new mutants: 11 killed, 1 by regen test, 22 survive (2 equivalent, 20 flip a status); `reasons` differs in 6580 / 2913 of 20 000 traces | `/workspace/fc_check/sessions_r1/PR15_r2_verdict.md` rows 4, 5 |
| New mutants killed here | 6 of 6 (2 t10 baseline, 4 sd_stress sensitivity) | `scripts/final_cleanup_mutants.py` -> `results/final_cleanup/mutants.txt` |
| #16 12/4/10, 10 ms rise, with bias | 0.796 (8 ms), 0.871 (9 ms) | `results/sd_stress/sensitivity.md` |
| #16 12/4/10 no detector | 0.780 (7.5 ms), 0.811 (8 ms); 20 ms rise 0.789 at 9 ms | same |

## What changed, per item
- **#14:** fine 41-k sweep added to the script (3 processes); headline, section 10 item 1, round-3 correction and overrun text regenerated from the template. A10 still labelled an unsourced assumption. New test for the fine sweep.
- **#15:** wording reworded (brackets, not pinned values; FC's second mutant set disclosed; equivalence is for status only), 5 nits fixed in `docs/t10-assist-arrived.md` and `scripts/t10_protocol.py` comments (comments only, guard code identical, regeneration test passes). Three non-zero-baseline tests. I chose rewording plus a few tests, not killing all 22 survivors.
- **#16:** four new sensitivity tests (all rows vs independent recomputation, margin grid, committed `sensitivity.md` vs `scored.json` at 6 ms, quoted counts); 0.8-power sentence scoped per row in `docs/sd_stress.md`.
- **Session file (not in the PR):** `/workspace/claude_sessions/9_sd-stress/REPORT.md`: removed the stale "NOT PUSHED" / "blocked on the token" / "unpushed" / "not available until pushed" text (a backup of the original is at `/workspace/venvs/REPORT_session9_before.md`); the two UNCONFIRMED DIAG.md-acceptance lines now read "confirmed (Charlie, 2026-11-28, relayed via Seren)". No UNCONFIRMED lines exist in the repo.

## Assumptions and open items
- ASSUMPTION: "at least 5 of 41" is a grid lower bound; a finer grid could only add failures (all values stay below the lattice bound 0.16135 ms).
- A10 arrest torque still has no source (open for HE / Charlie).
- 20 of FC's 22 surviving PR #15 mutants are still not killed (disclosed in the doc). Per-trial t50 logging and the brittle #8 count test remain Charlie's calls.
- The FC mutant counts and the 20 000-trace `reasons` differential are quoted from FC's verdict, not re-run here.
- `ruff format --check` flags 31 files; this pre-dates the PR and is not enforced by CI.
- Mid-session a `git stash` ran while `--check` was loading; `--check` was complete-and-OK afterwards and files were restored, status verified.
