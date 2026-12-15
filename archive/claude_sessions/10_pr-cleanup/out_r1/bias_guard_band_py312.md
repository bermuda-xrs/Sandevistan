## In-family lead bias and option C guard band (SYNTHETIC; SyntheticSource 16x3x10, seeds 0..5)

| seed | trials | missed | bias (ms) | u = cluster SE (ms) | subject SD | session SD | trial SD | u_new_subject (ms) |
|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 0 | 480 | 0 | -3.983 | 0.144 | 0.385 | 0.000 | 3.010 | 0.686 |
| 1 | 480 | 1 | -3.991 | 0.138 | 0.281 | 0.000 | 3.264 | 0.674 |
| 2 | 480 | 0 | -3.847 | 0.097 | 0.000 | 0.000 | 2.937 | 0.545 |
| 3 | 480 | 0 | -3.834 | 0.166 | 0.391 | 0.000 | 2.927 | 0.683 |
| 4 | 480 | 0 | -3.966 | 0.107 | 0.000 | 0.000 | 3.099 | 0.576 |
| 5 | 480 | 0 | -3.942 | 0.159 | 0.300 | 0.250 | 2.979 | 0.657 |

- Bias over seeds: mean -3.927 ms, seed-to-seed SD 0.070 ms, 95% CI over seeds [-4.000, -3.854] ms (t, 5 df).
- u (cluster SE of one study's bias): mean 0.135 ms (range 0.097-0.166). u_new_subject: mean 0.637 ms.
- Negative bias = the lead reads short (EMG onset read late). The gate is not changed here.

### Guard band w = k*u, gate = 68.67 + w (u = mean over seeds)

| k | u (ms) | w (ms) | gate (ms) | w with u_new_subject (ms) | gate (ms) |
|---:|---:|---:|---:|---:|---:|
| 1 | 0.135 | 0.135 | 68.805 | 0.637 | 69.307 |
| 2 | 0.135 | 0.270 | 68.940 | 1.274 | 69.944 |
| 3 | 0.135 | 0.405 | 69.075 | 1.910 | 70.580 |
