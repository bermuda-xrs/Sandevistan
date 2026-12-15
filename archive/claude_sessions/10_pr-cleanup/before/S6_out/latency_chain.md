# latency_chain.py output (ALL SYNTHETIC MODEL OUTPUT)
## A. Centroid (first-moment) delay of each linear element; centroids add exactly under convolution
- MA window t_win/2 (continuous): 50.000 ms
- MA window, 200 taps at 2 kHz ((N-1)/2/fs): 49.750 ms
- t_proc + t_comm (pure delay): 7.000 ms
- torque loop 1st order 30 Hz (tau): 5.305 ms
- torque loop 2nd order zeta 0.7, -3 dB 30 Hz (2 zeta/wn): 7.502 ms
- AAF 4th-order Butterworth 500 Hz (DC centroid): 0.832 ms
- AAF group delay range over 20-450 Hz: 0.832-1.244 ms
- 10-90 % rise of 1st-order 30 Hz loop (ln9*tau = 0.3497/f_bw; RevC uses 0.35/f_bw): 11.657 ms (RevC term 11.667 ms)
- Sum (MA + delay + 1st-order loop): 62.305 ms; + AAF: 63.137 ms; budget (RevC/repo) 68.67 ms

## B. Deterministic step response of the chain (EMG amplitude step at t0): ms to reach X % of step change
| scenario | t10 | t50 | t63.2 | t90 | t50 margin vs 68.67 | t90 vs 100 ms |
|---|---|---|---|---|---|---|
| S0 RevC assumptions: MAV 100 ms, 7 ms, 1st-order 30 Hz, AAF | 22.79 | 63.11 | 76.31 | 103.11 | +5.56 | -3.11 |
| S0b same, no AAF term (RevC formula elements only) | 21.94 | 62.26 | 75.46 | 102.26 | +6.41 | -2.26 |
| S1 S0 with 2nd-order zeta 0.7 loop, -3 dB 30 Hz | 25.84 | 65.30 | 78.50 | 105.30 | +3.37 | -5.30 |
| S2 S0 with RMS envelope instead of MAV | 12.83 | 38.50 | 53.26 | 94.20 | +30.17 | +5.80 |
| S3 S0 + output update every 5 ms (mean over phase) | 25.25 | 65.58 | 78.78 | 105.63 | +3.09 | -5.63 |
| S4 S0 + output update every 10 ms (mean over phase) | 27.70 | 68.08 | 81.29 | 108.12 | +0.59 | -8.12 |
| S5 measured ExoBoot cmd->current 27 ms (Beck 2023) replaces t_comm+driver+loop; t_proc 5 ms kept | 42.80 | 82.80 | 96.00 | 122.80 | -14.13 | -22.80 |
| S6 same, 27+5 = 32 ms (Beck mean+1 SD) | 47.80 | 87.80 | 101.00 | 127.80 | -19.13 | -27.80 |
| S7 single-SEA bandwidth 9.6 Hz (Chen 2019), 1st-order | 30.05 | 74.07 | 87.44 | 116.14 | -5.40 | -16.14 |
| S8 elbow-exo SEA system bandwidth 3.7 Hz (Chen 2019), 1st-order | 40.88 | 95.17 | 110.09 | 166.13 | -26.50 | -66.13 |

## B2. Ramp EMG onsets (S0 chain): ms from EMG onset (ramp start) to X % of plateau torque
| EMG amplitude rise | shape | t10 | t50 | t90 | t50 minus amplitude-50% time |
|---|---|---|---|---|---|
| 10 ms | linear | 27.76 | 68.13 | 108.13 | 63.08 |
| 10 ms | smooth | 27.78 | 68.13 | 108.13 | 63.08 |
| 40 ms | linear | 40.91 | 83.13 | 125.31 | 63.08 |
| 40 ms | smooth | 41.92 | 83.13 | 124.17 | 63.08 |
| 80 ms | linear | 52.78 | 103.11 | 153.48 | 63.06 |
| 80 ms | smooth | 57.29 | 103.12 | 148.95 | 63.07 |
| 150 ms | linear | 67.64 | 138.13 | 208.62 | 63.13 |
| 150 ms | smooth | 78.88 | 138.11 | 197.39 | 63.11 |

## C. Monte Carlo T10 bench measurement (SYNTHETIC; 2000 trials/cell; 2 kHz; band-limited Gaussian carrier;
##    S0 chain without AAF; torque-sensor noise SD 1 % of step; baseline = 0.15-0.40 s, plateau = t0+0.35..0.55 s)
##    first = first upward crossing after t0; robust = last below-threshold sample before torque first reaches 95 %
| EMG rise (smoothstep) | SNR | X | first-crossing mean (SD) [2.5-97.5 %] ms | robust mean (SD) ms |
|---|---|---|---|---|
| 0 ms | 3 | 10 % | 21.24 (5.42) [11.5-32.5] | 22.62 (5.27) |
| 0 ms | 3 | 50 % | 61.83 (8.68) [46.5-80.5] | 62.86 (8.81) |
| 0 ms | 3 | 90 % | 111.49 (36.84) [79.5-218.5] | 123.78 (56.54) |
| 0 ms | 15 | 10 % | 21.24 (2.49) [17.0-26.5] | 22.36 (2.65) |
| 0 ms | 15 | 50 % | 61.56 (5.91) [50.5-73.5] | 62.60 (6.04) |
| 0 ms | 15 | 90 % | 106.60 (26.16) [85.5-179.5] | 118.59 (48.72) |
| 40 ms | 3 | 10 % | 39.23 (8.32) [20.0-52.5] | 41.58 (6.35) |
| 40 ms | 3 | 50 % | 81.99 (8.65) [66.0-99.5] | 83.04 (8.76) |
| 40 ms | 3 | 90 % | 133.35 (37.98) [100.0-254.5] | 146.08 (56.81) |
| 40 ms | 15 | 10 % | 40.20 (2.47) [35.5-45.5] | 41.81 (2.52) |
| 40 ms | 15 | 50 % | 82.00 (5.78) [71.5-94.5] | 83.05 (5.90) |
| 40 ms | 15 | 90 % | 128.87 (26.00) [106.5-212.5] | 140.24 (45.73) |
| 150 ms | 3 | 10 % | 72.84 (16.97) [22.5-96.5] | 79.51 (11.97) |
| 150 ms | 3 | 50 % | 136.76 (9.67) [119.5-157.0] | 138.29 (9.82) |
| 150 ms | 3 | 90 % | 205.05 (40.73) [160.0-329.5] | 217.82 (53.51) |
| 150 ms | 15 | 10 % | 75.64 (4.22) [67.5-84.0] | 80.05 (4.08) |
| 150 ms | 15 | 50 % | 136.80 (6.11) [125.0-149.5] | 138.20 (6.29) |
| 150 ms | 15 | 90 % | 201.49 (29.44) [167.0-294.0] | 214.20 (43.71) |

## C2. Step (bench) case, SNR 15: sensitivity of first-crossing t10/t50/t90 to torque-sensor noise
| sensor noise SD (% of step) | t10 mean (SD) | t50 mean (SD) | t90 mean (SD) |
|---|---|---|---|
| 0 % | 21.70 (2.37) | 61.90 (5.91) | 108.21 (28.68) |
| 2 % | 19.85 (2.60) | 60.37 (5.82) | 102.50 (17.20) |
| 5 % | 10.82 (5.91) | 55.92 (6.06) | 96.27 (9.81) |
| 10 % | 2.60 (2.85) | 46.81 (7.01) | 86.74 (9.34) |
