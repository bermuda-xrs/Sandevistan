# SD stress runs for the row-12 gate (12/4/10 and subject SD 8-16 ms), SYNTHETIC

**All results are synthetic.** The design values stay 8/6/10 ms. `src/`, the 68.67 ms gate, proportional mode, the 30 ms hold, the 6 ms margin, the 10% miss cap, the 1.0 s / 12-SD baseline, the 2000/150 Hz defaults and the 16 x 3 PLANNED_SHAPE are unchanged. Nothing is merged or changed on main.

## What is in the PR
- `scripts/sd_stress.py`: simulate / score / report. It imports `scripts/row12_power_sim.py` from main unchanged and rescales its draws to each SD config.
- `tests/test_sd_stress.py`: scaled components, equality with `LeadStats.summarize`, subject-count fit.
- `docs/sd_stress.md`, `results/sd_stress/{scored.json,tables.md,raw_manifest.sha256}`: results with Clopper-Pearson 95% intervals on every proportion; raw chunks (79 MB) are not committed, their sha256 is.

## Study count, fixed before any result
1000 independent 16 x 3 x 10 studies per cell, ids 1000-1999, in the script at c818622 (pushed before the first chunk). An 8-study pipeline smoke run (ids 900000-900007, script at afafe8b, not committed) was scored and viewed before that commit; it was used only to fix a report crash and its ids are disjoint. Configs: 12/4/10 and subject SD 8, 10, 12, 14, 16 (session/trial 6/10). Rises 10/20/30/40/80 ms; true lead 74.67 ms (power) and exactly 68.67 ms (false pass); with and without detector bias.

## Key results (SYNTHETIC, `docs/sd_stress.md`)
- 8/6/10 reproduces the row-12 doc (no cell differs, Fisher p >= 0.11).
- 12/4/10: power at 16 subjects is 0.569 / 0.418 / 0.223 / 0.127 / 0.010 at 10/20/30/40/80 ms rise, and 0.610 even with no detector. Subjects for 0.8 power: 28.8 (27.4-32.1) at 10 ms and 43.9 (40.5-49.1) at 20 ms.
- Subject SD 8 to 16 ms, bias removed: power at 16 subjects 0.832 to 0.406; subjects for 0.8 power 15.1 to 46.5.
- Rise time matters only through detector bias (-0.26 to -7.95 ms).
- False pass: with bias it is 0.000-0.036 and the Clopper-Pearson upper bound is at most 0.0495 in all 30 cells, so <= 0.05 is shown. With the bias removed (oracle) it is 0.038-0.048, but the upper bound is 0.0518-0.0631 in all 30 cells, so that is consistent with 0.05 at every SD and does not show <= 0.05.
- Sensitivity to the margin: 8/6/10 at 10 ms rise is 0.807 (0.781-0.831) at the 6 ms margin and 0.738 at 5.5 ms; 12/4/10 reaches 0.8 only at a margin between 8 and 9 ms (`results/sd_stress/sensitivity.md`).

## For reviewers
- The "bias removed" rows subtract the pooled mean detector error using the true lead, so they are an oracle reference, not a correction.
- Raw data come from c818622. Main was merged into the branch afterwards (merge commit a9b502d, no rebase). The detector changes on main are parameter validation only; no bit-for-bit re-simulation on the merged head was done (the run took about 16 h wall).
- The gate in `sd_stress.py` is vectorised; it matches `LeadStats.summarize` on all 120,000 16-subject studies scored (0 mismatches, shown in `tables.md` Checks).
- Wall time of the run was inflated by VM freezes and CPU sharing (DIAG.md in the session folder, not committed); the design was not changed. The 12/4/10 inputs come from the session-4 report; the Fact Checker's caveats on them (12 ms is the upper half of the evidence, session 4 ms is the one anti-conservative change) are in `docs/sd_stress.md`.
- Fix round 2 (after Fact Checker round 1): tests 11 -> 27 (29 of 30 mutants killed, was 11 of 28), Claim checks section in `tables.md`, `sensitivity` command, wording/number fixes in the doc.

## Tests
`ruff check .` clean; `pytest -q`: 230 passed, 7 xfailed (Python 3.12, numpy 2.5.5) at the head, run locally. CI: see the checks on the PR head.

🤖 Generated with [Claude Code](https://claude.com/claude-code)

