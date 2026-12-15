Final cleanup after #14, #15, #16 (FC leftovers)
Draft. One cleanup PR for the Fact Checker leftovers after #14, #15 and #16 were merged (Charlie: "merge #14, #15, #16", relayed by Seren). Base is main at 3ec4ef8 (checked by fetch before commit and push). Not to be merged by this session. All simulated numbers are SYNTHETIC.

## #14 (angle detector, `docs/angle_detector_risk.md`)
- New fine 41-k crossing sweep in `scripts/angle_detector_risk.py` (4001 phases x 512 x 512 mounts, 3 processes). Result in `results/angle_detector_risk.json` (`r3.sweep_fine`): **at least 5 of 41 k fail** (k 0.7743, 0.8141, 1.0398, 1.2257, 1.2655), **worst 0.16121149 ms at k 1.2257**, below the lattice bound 0.16135 ms. The coarse grid's 4 of 41 / 0.16094 ms is kept and labelled a lower bound that undercounts. Headline, section 10 item 1 and the round-3 correction text now use the fine numbers.
- A10 (arrest torque 15-50 N·m) stays labelled an unsourced ASSUMPTION. PR #9 thresholds untouched (U_t 0.15999 ms, guard 0.02627 deg).
- Test: `test_r3_fine_sweep_counts_at_least_the_coarse_failures`.

## #15 (T10 guard, `docs/t10-assist-arrived.md`, `scripts/t10_protocol.py` comments)
- "Every threshold pinned from both sides" reworded: the tests bracket thresholds, they do not pin values. FC's 34 new mutants (22 survive, 20 flip a status) are disclosed, citing `PR15_r2_verdict.md` row 5. Three new non-zero-baseline tests kill two of them (`results/final_cleanup/mutants.txt`); the rest are not addressed.
- The two survivors of the first mutant set are equivalent for status only, not for `reasons` (FC: 6580 and 2913 of 20 000 traces).
- Nits, with numbers from `scripts/final_cleanup_t10_probes.py` -> `results/final_cleanup/t10_probes.txt`: spike FAIL->PASS window 87.5-100 ms; pre-T0 boundary stated for a 100 ms rise (10 ms valid, 10.5 ms INVALID; rise 50 ms is INVALID already at 9.5 ms); step/SD "up to 32" in the code comment; late-change blind span is 7.5 x P/L ms (5 ms for a 60 % step, 7.5 ms for L = P).
- Guard code unchanged (comments only); `test_committed_outputs_unchanged` still passes.

## #16 (SD stress, `docs/sd_stress.md`, `tests/test_sd_stress.py`)
- Four new tests for `sensitivity`: every row against an independent recomputation (own rise, own config offsets, 74.67 ms lead), the margin grid, the committed `sensitivity.md` against `scored.json` at 6 ms, and the quoted counts. They kill all four FC mutants (`results/final_cleanup/mutants.txt`).
- "12/4/10 reaches 0.8 only between 8 and 9 ms" scoped: with bias and a 10 ms rise 0.796 (8 ms) -> 0.871 (9 ms); no detector 0.780 (7.5 ms) -> 0.811 (8 ms); the 20 ms rise is still 0.789 at 9 ms. Source: `results/sd_stress/sensitivity.md`. The sim was not rerun.
- DIAG.md acceptance by Charlie: confirmed (Charlie, 2026-11-28, relayed via Seren). Stale "NOT PUSHED" lines were removed from the session-9 REPORT.md (a session file, not in this PR).

## Checks
- `ruff check .`: clean. `pytest -q`: 311 passed, 7 xfailed (`results/final_cleanup/pytest_full.log`).
- `python scripts/angle_detector_risk.py --check`: "OK: results and doc reproduce" (`results/final_cleanup/angle_check.log`).

🤖 Generated with [Claude Code](https://claude.com/claude-code)

