Fact Checker follow-up to #6 and #7 (both merged; verdicts PASS with minor items). **All numbers are SYNTHETIC.** Detectors, the gate (68.67 ms), defaults and every protected value are unchanged. The only `src/` change is one comment (same AST).

## Follow-up to #7
- `tests/test_synthetic_source_seeds.py`:
  - The stream test compares every raw 64-bit word each generator consumes, at 9 seeds together. A stream reused with a one-draw offset, or reused across seeds, now fails. Before, only the first normal draw at one seed was compared.
  - A count check makes sure no draw bypasses the recorded generators.
  - The gain, onset, EMG-noise and angle-noise draws are checked (moments, correlations, repeats), for `SyntheticSource` and `MinJerkSource`.
  - The 3 tests that could not fail on a `sources.py` seeding bug: the numpy padding test and the in-file legacy control are dropped (the old seeding is mutant M0 of the script below). The study-size test now also covers gain, onset and noise.
- `scripts/mutate_synthetic_source.py`: 20 mutants of `sources.py`. All 20 are caught, and all 11 tests fail for at least one. The old test file lets 12 of the same 20 through: the one-draw-offset mutants M5 and M5b, the 32-bit seed truncation M8, and every gain, onset or noise mutant (M9-M15, M17, M18).
- README: seeded outputs from before #7 do not reproduce. At seed 0 the true-lead subject-mean SD went from 9.40 to 8.76 ms (`scripts/synthetic_source_spread.py`, part 2).
- README: bias 3.9 vs 4.00 ms. The 8x3x5 trials (-3.996 ms, 95% CI [-4.258, -3.734]) are a subset of the 16x3x10 trials (-3.927). They differ from the other 2160 by -0.092 ms [-0.469, +0.284], p = 0.556, so no difference is shown (new part 5 of the same script).

## Follow-up to #6
- Docstrings and one test comment: 10.57 -> 10.55 ms (theory).
- `docs/row12_power_sim.md`: the `SyntheticSource` collision is no longer "not fixed here"; it was fixed in #7.
- The padding rule counts 32-bit words, not list items (docs, docstrings, README, `sources.py` comment).

## Checks
- `ruff check .` clean. `pytest -q`: 112 passed, 7 xfailed on Python 3.11 and 3.12 (PYTHONPATH=src).
- The other tables of `synthetic_source_spread.py` are unchanged from #7.

Not in this PR: README still says "24 ms without the wait" for the refine wait. The replacement (19-20 ms, with a script) is on the unpushed S2, S3 and S5 branches.

**Do not merge before Fact Checker.**

🤖 Generated with [Claude Code](https://claude.com/claude-code)
