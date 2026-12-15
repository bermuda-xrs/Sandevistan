# Dataset sample rates (SYNTHETIC)

## 1. Paired rate check, seeds 100-115, 4x3x6 trials, SNR 15

| Source | Rates (Hz) | Mean error, 2000/150 -> rate (ms) | Shift (95% CI) ms | Per-trial SD, 2000/150 -> rate (ms) | SD ratio | Misses, 2000/150 / rate |
|---|---|---|---|---|---|---|
| SyntheticSource | 1000/125 | -3.93 -> -4.06 | -0.13 (-0.38..+0.13) | 3.10 -> 3.31 | 1.066 | 0 / 0 of 1152 |
| SyntheticSource | 2048/125 | -3.93 -> -3.93 | +0.01 (-0.18..+0.20) | 3.10 -> 3.24 | 1.045 | 0 / 0 of 1152 |
| SyntheticSource | 2000/125 | -3.93 -> -4.10 | -0.17 (-0.38..+0.05) | 3.10 -> 3.19 | 1.027 | 0 / 0 of 1152 |
| SyntheticSource | 1000/150 | -3.93 -> -3.86 | +0.07 (-0.18..+0.32) | 3.10 -> 3.16 | 1.019 | 0 / 0 of 1152 |
| MinJerkSource | 1000/125 | -3.85 -> -3.95 | -0.10 (-0.37..+0.18) | 3.31 -> 3.48 | 1.053 | 0 / 0 of 1152 |
| MinJerkSource | 2048/125 | -3.85 -> -3.93 | -0.08 (-0.34..+0.19) | 3.31 -> 3.40 | 1.027 | 0 / 0 of 1152 |
| MinJerkSource | 2000/125 | -3.85 -> -4.02 | -0.17 (-0.43..+0.09) | 3.31 -> 3.42 | 1.035 | 0 / 0 of 1152 |
| MinJerkSource | 1000/150 | -3.85 -> -3.89 | -0.04 (-0.37..+0.29) | 3.31 -> 3.27 | 0.990 | 0 / 0 of 1152 |

Max |shift| 0.170 ms; every 95% CI contains 0: True; per-trial SD change -1.0% to +6.6%; misses per cell 0-0 of 1152.

## 2. CLI at low EMG rates, 2x1x3 trials, seed 0

| --fs-emg (Hz) | exit | pooled mean lead (ms) | mean true lead, all trials (ms) | missed / trials |
|---|---|---|---|---|
| 2000 | 0 | 88.3 | 91.6 | 0 / 6 |
| 100 | 0 | 111.7 | 91.6 | 0 / 6 |
| 50 | 0 | 213.1 | 91.6 | 1 / 6 |
| 45 | 0 | 328.2 | 91.6 | 0 / 6 |

## 3. Test-suite draws, seeds 0-1, 4x3x6 trials

| Source | Rates (Hz) | mean error (ms) | per-trial SD (ms) | missed / trials |
|---|---|---|---|---|
| SyntheticSource | 2000/150 | -3.57 | 3.27 | 0 / 144 |
| SyntheticSource | 1000/125 | -4.01 | 3.61 | 0 / 144 |
| SyntheticSource | 2048/125 | -3.82 | 3.08 | 0 / 144 |
| MinJerkSource | 2000/150 | -3.57 | 3.38 | 0 / 144 |
| MinJerkSource | 1000/125 | -3.87 | 3.79 | 0 / 144 |
| MinJerkSource | 2048/125 | -3.82 | 3.71 | 0 / 144 |

## 4. CLI at low IMU rates, 2x1x3 trials, seed 0

| --fs-imu (Hz) | exit | pooled mean lead (ms) | mean true lead, all trials (ms) | missed / trials |
|---|---|---|---|---|
| 150 | 0 | 88.3 | 91.6 | 0 / 6 |
| 125 | 0 | 90.6 | 91.6 | 0 / 6 |
| 100 | 0 | 89.8 | 91.6 | 0 / 6 |
| 50 | 0 | 86.9 | 91.6 | 0 / 6 |
| 25 | 0 | 81.1 | 91.6 | 0 / 6 |
| 20.5 | 0 | 82.6 | 91.6 | 0 / 6 |
| 20.001 | 0 | 75.2 | 91.6 | 0 / 6 |
