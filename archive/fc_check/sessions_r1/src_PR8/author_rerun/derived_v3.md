# derived_v3.py output (SYNTHETIC model / RevC formula; not measurements)

## A, B
| input | post-window t_proc+t_comm+0.35/f (ms) | total = t_win/2 + that (ms) | vs 68.67 | t50 (ms) |
|---|---|---|---|---|
| RevC 30 Hz | 18.67 | 68.67 | -0.00 | 62.31 |
| Chen single SEA, -3 dB 9.8 Hz | 42.71 | 92.71 | +24.04 | 72.96 |
| Chen elbow FE, -3 dB 3.9 Hz | 96.74 | 146.74 | +78.07 | 92.83 |
| Chen single SEA, 45 deg phase margin 9.6 Hz (original input) | 43.46 | 93.46 | +24.79 | 73.27 |
| Chen forearm SP 3.7 Hz (original input) | 101.59 | 151.59 | +82.92 | 94.37 |

## C. EMG -> command (window + t_proc + t_comm, no loop)
- 50 % point of the MAV ramp: 57.00 ms; 90 % point: 97.00 ms; margins to 100 ms: 43.00 and 3.00 ms
- Farrell & Weir 2008 Table I, overlap, no majority voting, Ta = 100 ms, tau = t_proc + t_comm = 7 ms (our mapping):
  - Tnew 0 ms: best 57.00, average 57.00, worst 57.00 ms
  - Tnew 5 ms: best 57.00, average 59.50, worst 62.00 ms
  - Tnew 10 ms: best 57.00, average 62.00, worst 67.00 ms
