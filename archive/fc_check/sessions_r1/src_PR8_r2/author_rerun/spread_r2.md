## SyntheticSource spread (SYNTHETIC; 16x3x10, numpy 2.5.5)

Design subject-mean SD 8.907 ms. Old seeding in theory: 10.551 ms.

### 1. True-lead subject-mean SD, seeds 0..39

| seeding | subjects | SD (ms) | 95% CI | corr(subject, session 0/1/2) | median sess. 0 / subj. |
|---|---:|---:|---|---|---:|
| old list seeding | 640 | 10.553 | [10.005, 11.166] | +1.000 / +0.007 / -0.058 | 0.750 |
| this checkout | 640 | 9.138 | [8.664, 9.669] | +0.046 / +0.089 / +0.027 | 0.006 |

### 2. True-lead subject-mean SD of one seed (16 subjects)

| seeding | seed 0 | seed 1 | seed 2 | seed 3 | seed 4 | seed 5 |
|---|---:|---:|---:|---:|---:|---:|
| old list seeding, true lead | 9.40 | 7.97 | 12.03 | 10.95 | 11.75 | 9.10 |
| this checkout, true lead | 8.76 | 7.98 | 8.71 | 6.89 | 6.97 | 9.53 |
| this checkout, detected lead | 8.76 | 8.00 | 8.47 | 7.13 | 6.86 | 9.39 |

### 3. Lead error, 8x3x5, seeds 0-5 (test_recovers_known_lead)

Pooled -3.996 ms; per seed -3.919, -3.926, -3.687, -4.382, -4.194, -3.866 ms.

### 4. EMG confirmation delay (mean, min-max), seed 0

- 4x2x5: 47.36 ms (42.45-52.98)
- 16x3x10: 47.22 ms (40.58-55.25)

### 5. Lead bias by study size, seeds 0-5 (t 95% CI over seed means)

| trials | n | bias (ms) | 95% CI |
|---|---:|---:|---|
| 16x3x10, mean of subject means (bias_guard_band.py) |  | -3.927 | [-4.000, -3.854] |
| 16x3x10, mean of trials | 2880 | -3.926 | [-3.999, -3.854] |
| 8x3x5 (subset of the 16x3x10 trials) | 720 | -3.996 | [-4.258, -3.734] |
| the other 16x3x10 trials | 2160 | -3.903 | [-4.043, -3.763] |
| 8x3x5 minus the others, paired by seed |  | -0.092 | [-0.469, +0.284] |

t test of the difference over 6 seeds: p = 0.556. 8x3x5 pooled over trials -3.996 ms. Missed trials: 1 (the other trials: 2159 of 2160 detected).

- Missed: seed 1, S11 S11-D3 T02 (true lead 69.45 ms; in 8x3x5: False). EMG rest OK False, IMU rest OK True, EMG onset found False, IMU onset found True. Its subject mean uses 29 of 30 trials. Seed 1 bias -3.9909 ms with the trial left out; -3.9388 without its session; -3.9682 without its subject.
- 16x3x10 bias over seeds with the missed trial's whole session left out instead: -3.9184 ms [-3.9845, -3.8524] (as excluded: -3.9271 [-4.0001, -3.8542]).
- 16x3x10 bias over seeds with the missed trial's whole subject left out instead: -3.9233 ms [-3.9925, -3.8542] (as excluded: -3.9271 [-4.0001, -3.8542]).
