## In-family lead bias and option C guard band (SYNTHETIC; SyntheticSource 16x3x10, seeds 0..5)

| seed | trials | missed | bias (ms) | u = cluster SE (ms) | subject SD | session SD | trial SD | u_new_subject (ms) |
|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 0 | 480 | 0 | -3.912 | 0.095 | 0.000 | 0.000 | 3.030 | 0.561 |
| 1 | 480 | 0 | -3.825 | 0.167 | 0.346 | 0.000 | 3.134 | 0.689 |
| 2 | 480 | 0 | -4.033 | 0.180 | 0.489 | 0.000 | 2.997 | 0.755 |
| 3 | 480 | 0 | -3.804 | 0.126 | 0.140 | 0.000 | 2.956 | 0.572 |
| 4 | 480 | 0 | -3.902 | 0.087 | 0.000 | 0.155 | 3.153 | 0.589 |
| 5 | 480 | 0 | -4.106 | 0.176 | 0.383 | 0.244 | 3.143 | 0.726 |

- Bias over seeds: mean -3.930 ms, seed-to-seed SD 0.118 ms, 95% CI over seeds [-4.054, -3.807] ms (t, 5 df).
- u (cluster SE of one study's bias): mean 0.139 ms (range 0.087-0.180). u_new_subject: mean 0.649 ms.
- Negative bias = the lead reads short (EMG onset read late). The gate is not changed here.

### Guard band w = k*u, gate = 68.67 + w (u = mean over seeds)

| k | u (ms) | w (ms) | gate (ms) | w with u_new_subject (ms) | gate (ms) |
|---:|---:|---:|---:|---:|---:|
| 1 | 0.139 | 0.139 | 68.809 | 0.649 | 69.319 |
| 2 | 0.139 | 0.277 | 68.947 | 1.298 | 69.968 |
| 3 | 0.139 | 0.416 | 69.086 | 1.946 | 70.616 |
