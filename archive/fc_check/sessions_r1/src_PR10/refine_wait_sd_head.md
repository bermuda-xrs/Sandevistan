## EMG onset error vs refine_s (SYNTHETIC; linear ramp 150 ms, SNR 3, 200 trials per generator seed, numpy 2.5.5)

| refine_s (ms) | estimator | gen 1: n, mean (SD) ms | gen 2: n, mean (SD) ms |
|---:|---|---|---|
| 0 | line fit at the hold | 200, +36.25 (13.41) | 200, +35.60 (13.49) |
| 0.5 | RampOnset | 200, +0.15 (20.02) | 200, +1.52 (19.24) |
| 10 | RampOnset | 200, +0.50 (18.87) | 200, +2.32 (17.54) |
| 25 | RampOnset | 200, +1.17 (17.75) | 200, +2.56 (16.84) |
| 50 | RampOnset | 200, +1.36 (15.98) | 200, +2.52 (14.85) |
| 100 | RampOnset | 200, -0.07 (15.03) | 200, +0.48 (13.81) |
| 150 | RampOnset | 200, -0.68 (15.89) | 200, +0.11 (14.87) |
| 200 | RampOnset | 200, -0.35 (16.07) | 200, +0.17 (15.04) |
