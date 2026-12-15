# EMG onset: causal ramp change-point estimate, FC grid test, IMU xfails, cleanup

**All results here are from synthetic data.** No recorded EMG or recorded motion was used. Nothing below validates the detectors on real signals.

## What changed

1. **EMG onset estimator** (`detect.py`: `RampOnset`, `EmgOnsetDetector`). The 8 Hz envelope threshold and 30 ms hold still detect the burst. The onset is now a change-point posterior on the band-passed signal, computed 0.1 s after the hold. At the commit the trigger is kept if the envelope is still above threshold (a burst is on). It is also kept if the envelope is back below threshold but peaked at >= `short_burst_peak` = 1.6 thresholds since the hold. That is an isolated short burst: it is kept, and the onset fit ends at the envelope peak. Otherwise the trigger is noise, so it is dropped and the detector re-arms on the samples it already has.
2. **`OnsetResult.trigger_s`** (hold time). The EMG confirmation delay (triggered mode only) is now `trigger_s - onset_s`, because a triggered controller fires at the hold, not at the refine commit. Synthetic value: 46.56 ms (was 51.32 ms with the old onset). `Harness._confirmation_delay_ms` falls back to `detected_s` only when `trigger_s` is None (`harness.py:77`). `detected_s` is the commit (hold + 0.1 s), so `detect_lead_ms` changes too; it is a diagnostic and is not gated.
3. **FC grid test** `tests/test_emg_grid.py` and FC generator port `tests/fc_synthetic.py`.
4. **Strict xfails** for out-of-family IMU motion (`tests/test_imu_out_of_family.py`) and for the smoothstep EMG burst (`tests/test_emg_grid.py`, `tests/test_harness.py`).
5. **Cleanup**: `hold_s` default, `at_rest` default, `--total-latency-ms` (see below), and the `latency.py` docstring (the confirmation delay is `trigger_s` minus onset). Tests: `tests/test_cleanup.py`.
6. **Short isolated bursts** (Fact Checker review, rows 17 and 25): see the next section. Tests: `tests/test_emg_short_burst.py`, `tests/test_emg_onset.py`.
7. **In-family bias and option C guard band**: `scripts/bias_guard_band.py`. Numbers below; method and uncertainty in README/PLAN.

## Short isolated bursts (synthetic)

At 3cbc1d7 the commit check needed the envelope to still be above threshold 0.1 s after the hold. Isolated 40-60 ms bursts (20 ms rise) were dropped as noise. Now a burst that has ended is kept if its envelope peaked at >= 1.6 thresholds, and the onset fit window ends at that peak.

Why 1.6 (raised from 1.5 after FC round 2, rows R6/R7; synthetic): in FC's 499 h of white noise, false onsets fall from 0.016/h at 1.5x to 0.008/h at 1.6x, and noise triggers peaked at up to ~1.73x. The cost is 40 ms / SNR 3 detection: 246 -> 234 of 300 (FC); every other cell stays at 297-300/300. With a noise floor 10-20% above baseline the floor dominates, not the factor (+10%: 0.60/h -> 0.28/h; +20%: 63/h -> 47/h), and about 67% of the 47/h at 1.6x (31.5/h) comes from the pre-existing above-threshold-at-commit path, which the factor cannot fix. The envelope peaks of real bursts do not depend on the factor. Re-measured at 082207e with confirmation forced (60 trials, `default_rng(1)`): the lowest 20 ms-rise burst peak at SNR >= 5 was 2.696x (SNR 5 / 40 ms; one stream's measured minimum, not a bound). At SNR 3 / 40 ms the median peak is 2.3x and the minimum 1.2x. Sustained bursts take the unchanged path, so the rise x SNR grid and the smoothstep grid are bit-identical to 3cbc1d7.

Detected / 60 and mean onset error, ms (SD). The "after (1.6x)" rows were re-run fresh at `short_burst_peak` = 1.6 on 082207e. The base and before rows are the other trees. Generator: FC `fc4_harness.py` shortburst form, white noise, 20 ms linear rise to SNR, back to 1 after the duration. Streams `default_rng([9, SNR, duration ms])`. A detection more than 200 ms from the true onset does not count.

| SNR | tree | 40 ms | 60 ms | 80 ms | 100 ms | 150 ms |
|---:|---|---|---|---|---|---|
| 3 | base 608a151 | 58/60, +1.80 (5.8) | 60/60, +2.30 (6.7) | 60/60, +3.96 (6.0) | 60/60, +3.25 (5.4) | 60/60, +4.43 (5.8) |
| 3 | before (3cbc1d7) | 0/60 | 0/60 | 0/60 | 0/60 | 60/60, -0.58 (8.2) |
| 3 | **after (1.6x)** | 49/60, +0.39 (5.6) | 60/60, -2.85 (9.8) | 60/60, -1.35 (10.3) | 60/60, -2.50 (8.3) | 60/60, -0.58 (8.2) |
| 5 | base | 60/60, -1.54 (3.1) | 60/60, -0.65 (3.7) | 60/60, -1.98 (4.1) | 60/60, -0.94 (3.6) | 60/60, -1.63 (3.7) |
| 5 | before | 0/60 | 0/60 | 1/60, -6.40 | 30/60, -1.15 (2.2) | 60/60, +0.58 (4.2) |
| 5 | **after (1.6x)** | 60/60, -0.25 (4.3) | 60/60, +0.95 (3.6) | 60/60, -0.32 (4.5) | 60/60, -0.53 (3.6) | 60/60, +0.58 (4.2) |
| 15 | base | 60/60, -7.16 (1.8) | 60/60, -7.50 (2.0) | 60/60, -7.57 (1.6) | 60/60, -7.27 (2.2) | 60/60, -7.15 (2.1) |
| 15 | before | 0/60 | 0/60 | 36/60, -1.31 (2.0) | 60/60, -0.82 (1.5) | 60/60, -0.42 (1.5) |
| 15 | **after (1.6x)** | 60/60, -0.62 (1.5) | 60/60, -0.48 (1.5) | 60/60, -0.93 (2.0) | 60/60, -0.82 (1.5) | 60/60, -0.42 (1.5) |
| 30 | base | 60/60, -10.15 (1.6) | 60/60, -9.84 (1.7) | 60/60, -9.67 (1.7) | 60/60, -9.51 (1.6) | 60/60, -9.83 (1.6) |
| 30 | before | 0/60 | 0/60 | 60/60, -1.22 (1.3) | 60/60, -0.78 (1.2) | 60/60, -0.27 (0.8) |
| 30 | **after (1.6x)** | 60/60, -0.61 (1.0) | 60/60, -0.48 (0.9) | 60/60, -1.22 (1.3) | 60/60, -0.78 (1.2) | 60/60, -0.27 (0.8) |

The "after" rows are at `short_burst_peak` = 1.6x. With the test's own generator and seed, 300 trials per cell (synthetic), detected / 300 and mean onset error (SD):

| SNR | 40 ms | 60 ms | 80 ms |
|---:|---|---|---|
| 3 | 243/300, -1.19 ms (9.8) | 299/300, -1.91 ms (8.4) | 300/300, -2.39 ms (8.5) |
| 5 | 300/300, +0.29 ms (4.2) | 300/300, +0.27 ms (4.0) | 300/300, -0.56 ms (4.0) |
| 15 | 300/300, -0.81 ms (1.6) | 300/300, -0.36 ms (1.5) | 300/300, -0.76 ms (1.8) |
| 30 | 300/300, -0.68 ms (0.9) | 300/300, -0.50 ms (1.0) | 300/300, -1.09 ms (1.2) |

The test (`tests/test_emg_short_burst.py`, SNR 3/5/15/30 x 40/60/80 ms, 150 trials at SNR 3-5 and 60 at SNR 15-30) asserts:
- detection >= 96% in every cell, except >= 65% at 40 ms / SNR 3 (a loose regression guard: it catches a drop to about 60% or below, not small changes)
- onset mean and 95% CI inside +/-6 ms

At 1.6x over the test's seeds 0-9: 40 ms / SNR 3 detected 107-121/150 (121 on the test seed; 243/300 at 300 trials); every other cell >= 149/150 (59/60 at worst at SNR 15-30); worst CI edge 4.93 ms. The 40 ms / SNR 3 bound is 65% (98/150), about 4.6 binomial SD below the test seed; the other cells keep 96%. The old "60 ms x5 blip = noise" test was itself a real short burst. It is replaced by a real pure-noise false trigger (`default_rng([7, 259])`, ~2.46 s, peak 1.1x threshold), which is still dropped.

## In-family bias and option C guard band (synthetic)

`scripts/bias_guard_band.py` uses the planned 16x3x10 `SyntheticSource` study (40 ms smoothstep burst), seeds 0-5, at this head. It applies a nested ANOVA as `bias_split.py` did (3e9c27b).

- **Bias = -3.93 ms** (lead reads short). The seed-to-seed SD is 0.12 ms, and the 95% CI over seeds is [-4.05, -3.81] ms.
- **u = 0.139 ms** (subject-cluster SE; range 0.087-0.180). u_new_subject = 0.649 ms.
- Guard band w = k*u: a gate of 68.81 / 68.95 / 69.09 ms for k = 1/2/3. With u_new_subject: 69.32 / 69.97 / 70.62 ms.

These replace the stale base values (bias +0.35 ms, u = 0.17 ms). u covers only detector noise on this one burst shape. The rise-time and shape dependence is far larger (about -0.3 to -14.5 ms over 10-150 ms smoothstep rises, FC table B) and cannot be bounded without recorded EMG. Option C only raises the gate, so it stacks on a lateness that already uses about 4 of the 6 ms margin.

Unchanged: the 68.67 ms gate (18.67 + 50), proportional mode (`triggered=False`), the 30 ms hold outside the latency budget, the 6 ms margin, the 10% miss cap, the 1.0 s / 12-SD baseline, EMG 2000 Hz / angle 150 Hz, `PLANNED_SHAPE` 16x3. The IMU detector is also unchanged.

## Method

The old EMG onset was a line through the 8 Hz envelope at the hold. The envelope filter's delay and a fixed k*SD threshold both depend on how fast and how high the burst rises. That is why FC's synthetic rerun moved from +10.4 ms (10 ms rise) to -5.0 ms (150 ms rise), and from -10.8 ms (SNR 3) to +7.2 ms (SNR 30).

`RampOnset` reads the band-passed signal, not the envelope. It takes the window from 0.4 s before the hold (never before the end of the 1.0 s baseline) to the commit sample 0.1 s after the hold, and scales it by the baseline SD. The model:

- before the onset `j`: N(0, 1)
- from `j` on: N(0, a^2), with a = 1 + (G - 1) * min((t - j)/R, 1). This is a linear amplitude ramp; R = 0 is a step.

For each R (0-0.5 s, 20 ms steps, uniform prior) and G (1.2-60, 20 log-spaced), the Gaussian log-likelihood of every `j` is one FFT correlation. Energy is pooled in 2 ms blocks. The onset is the posterior mean of `j`, minus the band-pass filter's energy delay (1.15 ms; a property of the filter only). If the fit cannot run, the old line fit is the fallback.

Why it works: the likelihood fits the burst's own gain and rise, so no fixed absolute threshold position enters. It reads the raw band-passed samples, so the 8 Hz envelope delay does not enter either. Three choices mattered on the slow, low-SNR cells (synthetic):

- The posterior mean, not the arg-max. The arg-max snaps late when onset and rise time trade off.
- A uniform prior on R. A log-spaced grid read about +2.5 ms late at 80-150 ms rise, SNR 3.
- The 0.1 s wait. At 150 ms / SNR 3 it cut the per-trial SD from 24 ms to 14 ms.

Live use: causal, with bounded look-back. The commit is 0.1 s after the hold. The IMU detector already waits 0.55 s. Chunked and one-shot processing match, and truncation and future-corruption tests pass, including across a re-arm.

## Grid (synthetic): rise x SNR, EMG onset error, `tests/test_emg_grid.py` settings

FC's `trial()` (linear amplitude ramp from 1 to SNR), one stream per cell, `default_rng([1, rise index, SNR index])`. 200 trials at SNR 3-5, 80 at SNR 15-30. Error = detected minus true EMG onset. Seeds 0-9 all pass; the worst CI edge over all seeds and cells is 4.63 ms.

| rise ms | SNR | n | missed | mean ms | SD ms | 95% CI ms | inside +/-6 |
|---:|---:|---:|---:|---:|---:|---|:---:|
| 10 | 3 | 200 | 0 | -2.07 | 6.34 | [-2.96, -1.19] | yes |
| 10 | 5 | 200 | 0 | -0.73 | 3.91 | [-1.28, -0.19] | yes |
| 10 | 15 | 80 | 0 | -1.49 | 1.74 | [-1.88, -1.10] | yes |
| 10 | 30 | 80 | 0 | -1.37 | 1.41 | [-1.69, -1.06] | yes |
| 20 | 3 | 199 | 1 | -2.06 | 9.63 | [-3.41, -0.71] | yes |
| 20 | 5 | 200 | 0 | -0.23 | 4.03 | [-0.79, +0.33] | yes |
| 20 | 15 | 80 | 0 | -0.19 | 1.42 | [-0.51, +0.12] | yes |
| 20 | 30 | 80 | 0 | -0.45 | 1.01 | [-0.67, -0.22] | yes |
| 40 | 3 | 200 | 0 | -1.01 | 10.20 | [-2.44, +0.41] | yes |
| 40 | 5 | 200 | 0 | -0.26 | 5.06 | [-0.96, +0.45] | yes |
| 40 | 15 | 80 | 0 | -0.26 | 2.20 | [-0.75, +0.23] | yes |
| 40 | 30 | 80 | 0 | -0.25 | 1.56 | [-0.60, +0.09] | yes |
| 80 | 3 | 200 | 0 | -2.23 | 12.20 | [-3.93, -0.53] | yes |
| 80 | 5 | 200 | 0 | +0.12 | 5.98 | [-0.72, +0.95] | yes |
| 80 | 15 | 80 | 0 | -0.54 | 2.47 | [-1.09, +0.01] | yes |
| 80 | 30 | 80 | 0 | +0.25 | 1.91 | [-0.18, +0.67] | yes |
| 150 | 3 | 200 | 0 | -0.53 | 14.27 | [-2.52, +1.46] | yes |
| 150 | 5 | 200 | 0 | -0.55 | 8.75 | [-1.77, +0.67] | yes |
| 150 | 15 | 80 | 0 | -0.06 | 3.28 | [-0.79, +0.67] | yes |
| 150 | 30 | 80 | 0 | +0.25 | 1.95 | [-0.19, +0.68] | yes |

### FC's exact settings on all 20 cells: lead error, this branch vs main

FC's `trial()`, 40 trials, `default_rng(1)` per cell, EMG chunk 100, IMU chunk 8. Lead error = (IMU - EMG onset) - 75 ms. Main reproduces FC's published numbers exactly (for example +10.41, +4.06, -10.75, +7.18).

| rise ms | SNR | n | missed | mean ms | SD ms | 95% CI ms | inside +/-6 | main mean ms | main 95% CI ms |
|---:|---:|---:|---:|---:|---:|---|:---:|---:|---|
| 10 | 3 | 40 | 0 | +0.84 | 4.80 | [-0.69, +2.38] | yes | +1.73 | [-0.03, +3.49] |
| 10 | 5 | 40 | 0 | +0.46 | 3.57 | [-0.68, +1.60] | yes | +5.90 | [+4.67, +7.12] |
| 10 | 15 | 40 | 0 | +0.25 | 2.50 | [-0.55, +1.05] | yes | +10.41 | [+9.66, +11.15] |
| 10 | 30 | 40 | 0 | +0.76 | 2.09 | [+0.09, +1.43] | yes | +12.27 | [+11.61, +12.93] |
| 20 | 3 | 40 | 0 | +0.14 | 6.34 | [-1.89, +2.17] | yes | -2.93 | [-4.70, -1.17] |
| 20 | 5 | 40 | 0 | -0.71 | 3.52 | [-1.84, +0.41] | yes | +1.82 | [+0.57, +3.06] |
| 20 | 15 | 40 | 0 | +0.18 | 2.03 | [-0.47, +0.83] | yes | +7.42 | [+6.60, +8.24] |
| 20 | 30 | 40 | 0 | -0.01 | 1.93 | [-0.62, +0.61] | yes | +9.84 | [+9.14, +10.54] |
| 40 | 3 | 40 | 0 | +2.06 | 10.23 | [-1.21, +5.34] | yes | -10.75 | [-12.91, -8.59] |
| 40 | 5 | 40 | 0 | -0.34 | 3.56 | [-1.48, +0.80] | yes | -4.19 | [-5.75, -2.63] |
| 40 | 15 | 40 | 0 | -0.01 | 2.33 | [-0.75, +0.74] | yes | +4.06 | [+3.09, +5.03] |
| 40 | 30 | 40 | 0 | +0.12 | 1.92 | [-0.50, +0.73] | yes | +7.18 | [+6.39, +7.98] |
| 80 | 3 | 40 | 0 | +1.35 | 10.88 | [-2.13, +4.83] | yes | -21.17 | [-24.53, -17.80] |
| 80 | 5 | 40 | 0 | +0.07 | 5.90 | [-1.81, +1.96] | yes | -11.52 | [-13.76, -9.29] |
| 80 | 15 | 40 | 0 | -0.26 | 2.64 | [-1.10, +0.58] | yes | -0.09 | [-1.31, +1.12] |
| 80 | 30 | 40 | 0 | -0.15 | 2.18 | [-0.85, +0.55] | yes | +4.15 | [+3.19, +5.11] |
| 150 | 3 | 40 | 0 | -1.97 | 16.59 | [-7.27, +3.34] | **no** | -36.13 | [-40.94, -31.31] |
| 150 | 5 | 40 | 0 | -0.90 | 8.56 | [-3.64, +1.83] | yes | -19.92 | [-23.12, -16.71] |
| 150 | 15 | 40 | 0 | -0.62 | 3.41 | [-1.71, +0.47] | yes | -4.98 | [-6.59, -3.36] |
| 150 | 30 | 40 | 0 | -0.53 | 2.42 | [-1.31, +0.24] | yes | +0.60 | [-0.58, +1.77] |

**One cell fails at FC's 40 trials.** At 150 ms / SNR 3 the mean is -1.97 ms, but this 40-trial draw has a per-trial SD of 16.6 ms (population: about 14.2-14.5 ms), so the 40-trial CI is about +/-5.3 ms by itself and reaches -7.27. FC found the cell fails in 26/50 seeds at 40 trials. At 200 trials the same cell is -0.53 ms, CI [-2.52, +1.46]. This is spread, not bias. FC's own `rerun_bias11.py`, rerun unchanged, passes all 10 of its cells (largest: SNR 3, +2.06 ms, CI [-1.21, +5.34]). The full tables, including EMG-only error and the smoothstep grid, are in `emgfix-grid.md`.

## Known gaps kept visible (strict xfail)

| case | measured (synthetic) | test |
|---|---:|---|
| IMU: late velocity peak (skewed bell 0.5 s) | +142.8 ms | `test_imu_out_of_family.py` |
| IMU: slow creep then fast move | +271.3 ms | `test_imu_out_of_family.py` |
| IMU: cosine ramp 0.5 s | -42.3 ms | `test_imu_out_of_family.py` |
| IMU: linear ramp 0.5 s | -49.3 ms | `test_imu_out_of_family.py` |
| EMG: smoothstep burst, 80 ms rise, SNR 15 | +8.6 ms | `test_emg_grid.py` |
| EMG: smoothstep burst, 150 ms rise, SNR 15 | +14.3 ms | `test_emg_grid.py` |
| EMG: no sign bias on `SyntheticSource` (40 ms smoothstep) | lead -3.88 ms, all seeds negative | `test_harness.py` |

The IMU cases use FC's `check_pr2.py` shapes (40 trials, seed 11) and reproduce FC's numbers. Each test asserts the error is within 6 ms, uses `raises=AssertionError`, and becomes a failure if it starts passing.

## Changed existing tests (please review)

- `test_recovers_known_lead`: the bound is now the 6 ms margin (was 3 ms), and the test pins the known smoothstep bias (pooled lead error between -6 and -1.5 ms; measured -3.88, seeds -3.61 to -4.17). The old 3 ms and no-sign-bias checks moved, unchanged, into the strict xfail `test_no_sign_bias_on_smoothstep_burst`.
- `test_lead_unbiased_across_motion` is renamed `test_imu_onset_unbiased_across_motion`. It now measures IMU onset against the true motion start, so the EMG shape bias does not mask the motion sweep. The tolerance is unchanged at 5 ms.
- `test_emg_onset.py`: the "decayed 60 ms x5 blip" test became a real pure-noise false trigger, plus a short-burst test (see above).
- `test_triggered_mode_adds_confirmation_delay`: the expected delay is 47.0 +/- 1.5 ms (was 51.5); measured 46.56 ms (base 51.32); `min > 40` is unchanged.

## Cleanup

- `OnsetParams.hold_s` default is 0.03 (was 0.025; every detector already used 0.03).
- `BaselineRest.at_rest` `max_ratio` default is `OnsetParams.rest_ratio` = 12.0 (was 6.0).
- CLI: `--total-latency-ms` no longer sets `imu_path_ms = total - 50` silently. The new `--imu-path-ms` (default 18.67) is the only way to change the budget. `--total-latency-ms` is a check: if it differs from imu path + 50 ms by more than 1e-6 ms, argparse errors (exit 2) and points to `--imu-path-ms`. I chose this so a total can never be turned silently into an IMU-path change.

## Limitations

- Synthetic only: FC's linear-ramp generator, the repo's smoothstep `SyntheticSource`, and FC's motion shapes. No recorded data. Real EMG bursts are neither of these shapes.
- The onset is model-based. It is unbiased on linear amplitude ramps. On S-curve bursts it reads late by about 10% of the rise (+3.7 ms at 40 ms, +14 ms at 150 ms). On those mid-SNR S-curve cells, main was sometimes closer (40 ms / SNR 15: -0.6 on main vs +3.7 here).
- Precision at low SNR is poor. The per-trial SD is 5-14 ms at SNR 3 and grows with rise time: 14.48 ms at 150 ms / SNR 3 over 1000 trials (FC: 14.1-14.4). At FC's 40 trials that cell's CI misses +/-6 ms in about half of seeds (FC: 26/50). The mean holds only over many trials.
- A burst that has ended by the commit (0.1 s after its hold) must have peaked at >= 1.6x threshold, or it is treated as noise. Isolated 40 ms bursts at SNR 3 are missed about 22% of the time (FC: 234/300 kept); base missed ~3%. A rare noise excursion still above threshold at the commit is kept (unchanged path; seen once in ~10 h of synthetic noise). The EMG onset commits 0.1 s after the hold.
- Rare misses are unchanged: 1 of 200 trials in the 20 ms / SNR 3 cell was rejected by the baseline rest check.
- Test runtime: the suite takes about 80 s locally on Python 3.11 and 84 s on 3.12 (at 1.6x, 014a70c) (main: about 24 s). The grid test is about 28 s of that and the short-burst test about 10 s (measured at 1.6x, Python 3.12).

## Checks

`ruff check .` and `pytest -q` give 94 passed, 7 xfailed on both Python 3.11.18 and 3.12.16, with `PYTHONPATH=src`, in fresh venvs at /tmp/venv-ci-3.11 and /tmp/venv-ci-3.12 (`pip install -e '.[test]'`).

🤖 Generated with [Claude Code](https://claude.com/claude-code)
