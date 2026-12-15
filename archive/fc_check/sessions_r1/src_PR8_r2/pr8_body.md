Fact Checker follow-up to #6 and #7 (both merged; verdicts PASS with minor items). Updated after FC's PR #8 verdict (PASS with minor items); see "Fix round" below. **All numbers are SYNTHETIC.** Detectors, the gate (68.67 ms), defaults and every protected value are unchanged. The only `src/` change is one comment (same AST).

## Follow-up to #7
- `tests/test_synthetic_source_seeds.py`:
  - **Stream overlap test:** compares every raw 64-bit word each generator consumes, pooled over the 12 seeds in `STREAM_SEEDS`.
    - A stream reused with a one-draw offset now fails.
    - **Reuse between any two of those 12 seeds now fails:** neighbouring seeds, strides 8 and 64, and seeds equal modulo 2**32 or 10**6.
    - Reuse with a seed outside that list is not checked.
    - Before this PR, only the first normal draw was compared, one seed at a time.
  - **Count test:** makes sure no draw bypasses the recorded generators. It is deliberately brittle; see below.
  - **Gain, onset, EMG-noise and angle-noise draws** are checked (moments, correlations, repeats), for `SyntheticSource` and `MinJerkSource`.
  - **The 3 tests that could not fail on a `sources.py` seeding bug:** the numpy padding test and the in-file legacy control are dropped; the old seeding is mutant M0 of the script below. The study-size test now also covers gain, onset and noise.
- `scripts/mutate_synthetic_source.py` has 23 mutants of `sources.py`. All 23 are caught, and all 11 tests fail for at least one.
  - M19-M21 are FC's N1, N2 and N8 (cross-seed reuse at stride 8, at stride 64, and modulo 10**6). The overlap test catches all three.
  - The original 20 mutants: the old test file let 12 of them through: M5, M5b, M8, M9-M15, M17 and M18.
- README: seeded outputs from before #7 do not reproduce. At seed 0 the true-lead subject-mean SD went from 9.40 to 8.76 ms (`scripts/synthetic_source_spread.py`, part 2).
- README: bias 3.9 vs 4.00 ms.
  - The 8x3x5 trials (-3.996 ms, 95% CI [-4.258, -3.734]) are a subset of the 16x3x10 trials (-3.927).
  - They differ from the other 2160 trials (2159 detected) by -0.092 ms [-0.469, +0.284], p = 0.556, so no difference is shown.
  - That interval is 0.75 ms wide, so a 0.07 ms difference is not excluded either (part 5 of the same script).

## Follow-up to #6
- Docstrings and one test comment: 10.57 -> 10.55 ms (theory).
- `docs/row12_power_sim.md`: the `SyntheticSource` collision is no longer "not fixed here"; it was fixed in #7.
- The padding rule counts 32-bit words, not list items (docs, docstrings, README, `sources.py` comment).

## Fix round (FC PR #8 verdict, items 5, 8, 12)
1. **Cross-seed claim (item 5).**
   - Seeds 8, 64 and 10**6 are added to `STREAM_SEEDS`.
   - FC's N1 (stride 8), N2 (stride 64) and N8 (modulo 10**6) used to pass the overlap test; as M19-M21 they now fail it.
   - The docstrings, README and this body say the check covers only the listed seeds.
2. **Count test brittleness (item 8).** `test_every_draw_comes_from_a_recorded_stream` counts only `normal`/`uniform` draws from generators made by `np.random.default_rng`. It therefore also fails for a correct change that:
   - builds generators another way, e.g. `Generator(PCG64(seed))` (FC N4);
   - draws with another method (`standard_normal`, `random`, `integers`); or
   - draws a different number of values (a new noise channel or per-trial parameter).

   This is accepted because it is the only guard against draws that bypass the recorded generators: a deep-copied generator reuses words that the overlap test never sees (M13, FC N14). After such a change:
   - route the generators through `default_rng`, or add the method to `_Recorder`, or update the expected count;
   - then rerun `scripts/mutate_synthetic_source.py`.

   The test's docstring and failure message say the same.
3. **Missed trial (item 12).** One of the 2880 trials in the 16x3x10 bias (seeds 0-5) has no lead: seed 1, S11-D3 T02.
   - It was rejected by the EMG baseline-rest check (the EMG detector found no onset; the IMU side was fine).
   - It is excluded from every 16x3x10 number, as `bias_guard_band.py` also does (1 missed trial, seed 1). It is not one of the 8x3x5 trials.
   - Its subject mean uses 29 of 30 trials.
   - Leaving out its whole session or its whole subject instead moves the bias over seeds from -3.927 to -3.918 or -3.923 ms.
   - Source: `synthetic_source_spread.py` part 5, now in README.

## Checks
- `ruff check .` clean.
- `pytest -q`: 112 passed, 7 xfailed on Python 3.11 and 3.12 (PYTHONPATH=src).
- Parts 1-4 of `synthetic_source_spread.py` are unchanged from #7 and from FC's rerun at e1792cb.

Not in this PR: README still says "24 ms without the wait" for the refine wait. The replacement (19-20 ms, with a script) is on the unpushed S2, S3 and S5 branches.

**Do not merge before Fact Checker.**

🤖 Generated with [Claude Code](https://claude.com/claude-code)

