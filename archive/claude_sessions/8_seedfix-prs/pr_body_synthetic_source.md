**All numbers are synthetic.** No recorded EMG or motion. Detectors, the gate, defaults and protected values (68.67 ms, proportional mode, 30 ms hold, 6 ms margin, 10% miss cap, 1.0 s / 12-SD baseline, 2000/150 Hz, 16x3) are unchanged.

## Why
`SyntheticSource` seeded the subject with `default_rng([seed, s])` and session 0 with `default_rng([seed, s, 0])`. numpy pads a seed list shorter than its 4-word pool with zeros ([`mix_entropy`, numpy v2.5.5](https://github.com/numpy/numpy/blob/v2.5.5/numpy/random/bit_generator.pyx#L363-L370)), so both are the same stream. Session 0's offset was 0.75 x the subject offset. The subject-mean true-lead SD was 10.55 ms, where the README quotes the 8.91 ms design value. Found by Fact Checker (S1 verdict, item 13).

## What changed
- `src/emg_onset_lead/sources.py`: streams come from a `SeedSequence` spawn tree, subject > session > trial. Only the seeding changed. Spawn keys are mixed in after the pool, so they do not have this problem.
- `tests/test_synthetic_source_seeds.py` (9 tests): 8/6/10 ms components, the subject-mean SD, no subject/session correlation, no stream used twice (5 seeds), the numpy padding rule, and independence from study size. The old seeding is a negative control. With the old `sources.py` put back, 6 of the 9 fail.
- `scripts/synthetic_source_spread.py`: regenerates the spread, lead-error and confirmation-delay numbers quoted for `SyntheticSource`.
- README, PLAN and test comments: numbers regenerated. No test bound was changed.

## Numbers (synthetic)
Subject-mean true-lead SD, 16x3x10 (`synthetic_source_spread.py`; `--pool-seeds 400` for the second row):

| Pooled seeds | Subjects | Old seeding (95% CI) | Now (95% CI) |
|---|---:|---|---|
| 0-39 | 640 | 10.553 [10.005, 11.166] | 9.138 [8.664, 9.669] |
| 0-399 | 6400 | 10.586 [10.406, 10.773] | 8.961 [8.808, 9.119] |

Theory: 10.551 old, 8.907 design. One seed (16 subjects) is a noisy draw: seeds 0-5 now give 6.89-9.53 ms true lead.

| `bias_guard_band.py`, seeds 0-5 | 504c035 | Now |
|---|---|---|
| Bias (ms), 95% CI over seeds | -3.930 [-4.054, -3.807] | -3.927 [-4.000, -3.854] |
| u / u_new_subject (ms) | 0.139 / 0.649 | 0.135 / 0.637 |
| Gate with w = k*u, k = 1/2/3 (ms) | 68.809 / 68.947 / 69.086 | 68.805 / 68.940 / 69.075 |

The gate value itself stays at 68.67 ms.

- `test_recovers_known_lead` pooled lead error: -3.996 ms (comment said 3.88). Bound unchanged.
- Confirmation delay: 47.36 ms (4x2x5), 47.22 ms (16x3x10). The 47.0 +/- 1.5 bound is unchanged.

## For reviewers
- Every synthetic trial at a given seed is a new draw, so outputs from earlier versions do not reproduce at the same seed.
- At seeds 0-39, corr(subject, session 1) is +0.089. At 0-399 it is +0.013, which is consistent with sampling noise.
- README figures from the PR #4 era that do not use `SyntheticSource` (the EMG grid, short bursts, the rise table) are untouched.
- Independent of #6 (row-12 power sim); the two PRs touch no common files.

## Tests
`ruff check .` clean. `pytest -q`: 103 passed, 7 xfailed on Python 3.11 and 3.12 (PYTHONPATH=src). That is the 94 + 7 at 504c035 plus 9 new.

🤖 Generated with [Claude Code](https://claude.com/claude-code)
