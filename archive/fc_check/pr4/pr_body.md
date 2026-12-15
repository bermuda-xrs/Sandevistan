# EMG onset: causal ramp change-point estimate, FC grid test, IMU xfails, cleanup

**All results here are from synthetic data.** No recorded EMG or recorded motion was used. Nothing below validates the detectors on real signals.

## What changed

1. **EMG onset estimator** (`detect.py`: `RampOnset`, `EmgOnsetDetector`). The 8 Hz envelope threshold and 30 ms hold still detect the burst. The onset is now a change-point posterior on the band-passed signal, computed 0.1 s after the hold. If the burst has decayed by the commit sample, the trigger is dropped and the detector re-arms.
2. **`OnsetResult.trigger_s`** (hold time). The EMG confirmation delay (triggered mode only) is now `trigger_s - onset_s`, because a triggered controller fires at the hold, not at the refine commit. Synthetic value: about 47 ms (was about 51.5 ms with the old onset). `detected_s` is the commit (hold + 0.1 s), so `detect_lead_ms` changes too; it is a diagnostic and is not gated.
3. **FC grid test** `tests/test_emg_grid.py` and FC generator port `tests/fc_synthetic.py`.
4. **Strict xfails** for out-of-family IMU motion (`tests/test_imu_out_of_family.py`) and for the smoothstep EMG burst (`tests/test_emg_grid.py`, `tests/test_harness.py`).
5. **Cleanup**: `hold_s` default, `at_rest` default, and `--total-latency-ms` (see below). Tests: `tests/test_cleanup.py`.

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

**One cell fails at FC's 40 trials.** At 150 ms / SNR 3 the mean is -1.97 ms, but the per-trial SD is 16.6 ms, so the 40-trial CI is about +/-5.3 ms by itself and reaches -7.27. At 200 trials the same cell is -0.53 ms, CI [-2.52, +1.46]. This is spread, not bias. FC's own `rerun_bias11.py`, rerun unchanged, passes all 10 of its cells (largest: SNR 3, +2.06 ms, CI [-1.21, +5.34]). The full tables, including EMG-only error and the smoothstep grid, are in `emgfix-grid.md`.

## Known gaps kept visible (strict xfail)

| case | measured (synthetic) | test |
|---|---:|---|
| IMU: late velocity peak (skewed bell 0.5 s) | +142.8 ms | `test_imu_out_of_family.py` |
| IMU: slow creep then fast move | +271.3 ms | `test_imu_out_of_family.py` |
| IMU: cosine ramp 0.5 s | -42.3 ms | `test_imu_out_of_family.py` |
| IMU: linear ramp 0.5 s | -49.3 ms | `test_imu_out_of_family.py` |
| EMG: smoothstep burst, 80 ms rise, SNR 15 | +8.6 ms | `test_emg_grid.py` |
| EMG: smoothstep burst, 150 ms rise, SNR 15 | +14.3 ms | `test_emg_grid.py` |
| EMG: no sign bias on `SyntheticSource` (40 ms smoothstep) | lead -3.7 ms, all seeds negative | `test_harness.py` |

The IMU cases use FC's `check_pr2.py` shapes (40 trials, seed 11) and reproduce FC's numbers. Each test asserts the error is within 6 ms, uses `raises=AssertionError`, and becomes a failure if it starts passing.

## Changed existing tests (please review)

- `test_recovers_known_lead`: the bound is now the 6 ms margin (was 3 ms), and the test pins the known smoothstep bias (pooled lead error between -6 and -1.5 ms; measured -3.66). The old 3 ms and no-sign-bias checks moved, unchanged, into the strict xfail `test_no_sign_bias_on_smoothstep_burst`.
- `test_lead_unbiased_across_motion` is renamed `test_imu_onset_unbiased_across_motion`. It now measures IMU onset against the true motion start, so the EMG shape bias does not mask the motion sweep. The tolerance is unchanged at 5 ms.
- `test_triggered_mode_adds_confirmation_delay`: the expected delay is 47.0 +/- 1.5 ms (was 51.5); `min > 40` is unchanged.

## Cleanup

- `OnsetParams.hold_s` default is 0.03 (was 0.025; every detector already used 0.03).
- `BaselineRest.at_rest` `max_ratio` default is `OnsetParams.rest_ratio` = 12.0 (was 6.0).
- CLI: `--total-latency-ms` no longer sets `imu_path_ms = total - 50` silently. The new `--imu-path-ms` (default 18.67) is the only way to change the budget. `--total-latency-ms` is a check: if it differs from imu path + 50 ms by more than 1e-6 ms, argparse errors (exit 2) and points to `--imu-path-ms`. I chose this so a total can never be turned silently into an IMU-path change.

## Limitations

- Synthetic only: FC's linear-ramp generator, the repo's smoothstep `SyntheticSource`, and FC's motion shapes. No recorded data. Real EMG bursts are neither of these shapes.
- The onset is model-based. It is unbiased on linear amplitude ramps. On S-curve bursts it reads late by about 10% of the rise (+3.7 ms at 40 ms, +14 ms at 150 ms). On those mid-SNR S-curve cells, main was sometimes closer (40 ms / SNR 15: -0.6 on main vs +3.7 here).
- Precision at low SNR is poor. The per-trial SD is 5-17 ms at SNR 3 and grows with rise time. The mean holds only over many trials.
- A burst must still be above threshold 0.1 s after its hold, or the trigger is dropped and the detector re-arms. The EMG onset commits 0.1 s after the hold.
- Rare misses are unchanged: 1 of 200 trials in the 20 ms / SNR 3 cell was rejected by the baseline rest check.
- Test runtime: the suite takes about 72 s locally on Python 3.11 (main: about 24 s). The grid test is about 30 s of that.

## Checks

`ruff check .` and `pytest -q` (77 passed, 7 xfailed) on Python 3.11 and 3.12, with `PYTHONPATH=src`.

🤖 Generated with [Claude Code](https://claude.com/claude-code)

