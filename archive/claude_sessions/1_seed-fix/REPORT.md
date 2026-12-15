# REPORT: seed fix and row-12 power rerun (ALL SYNTHETIC)

Branch `sim/row12-power-seedfix`, head de14849d871d64fdbbb40bef1811e383b36eaa80, from main 504c035. Not pushed at the time of this report (see revision note). `git diff 504c035 HEAD` touches only docs/, scripts/ and tests/.

**Revision note (2026-11-22, session 8):** seed-mechanism wording corrected per FC S1 item 3 (line 'What was wrong'); no number changed. The branch is now pushed as PR #6, head f26fd42 = de14849 plus a docs/docstring-only commit. `SyntheticSource` is fixed separately in PR #7.

## Run record
- Raw: `/workspace/powersim/fix/raw/raw_*.npz` (10 files, 250 unique study ids 0-249), run by `run_fix.sh`, log `run_fix.log`. Interrupted by box restarts; finished chunks were skipped, not rerun.
- `row12_power_sim.py` was edited between chunks (unused variable, report code). Studies 0-3 and 225-228 re-simulated with the committed script are bit-identical to the stored raw (29 arrays each).
- Scored with `score` -> `scored.json`; tables from `report` -> `tables.md`.
- Interim tables on the first 75 studies were looked at while the run continued. The 250-study target was set before launch and nothing was stopped or extended because of them.
- The post-hoc grids and centred controls were added after the primary result (`audit/mc_check.py`).
- Numbers withdrawn: `/workspace/powersim-results.md` (round 1).

## Document as committed (tables come from tables.md)

# Row-12 power simulation with fixed seeds (SYNTHETIC)

**All numbers here are synthetic.** No recorded EMG or motion was used, and nothing here validates the detectors on real signals. `src/` is unchanged (detectors, the 68.67 ms gate and `short_burst_peak` = 1.6).

Script: `scripts/row12_power_sim.py`. Test: `tests/test_row12_power_sim_seeds.py`. This replaces the earlier scratch results (16 subjects: 0.72 at 10 ms rise, 0.54 at 20 ms; "21-23 / 30-31 subjects"), which are **withdrawn**.

## What was wrong
The scratch generator seeded the subject with `default_rng([seed, i])` and the session with `default_rng([seed, i, j])`. numpy's SeedSequence pads a seed list shorter than its pool (4 words of 32 bits by default) with zeros ([`mix_entropy`](https://github.com/numpy/numpy/blob/v2.5.5/numpy/random/bit_generator.pyx#L363-L370)), so `[seed, i]` and `[seed, i, 0]` are the same seed. A list that already fills the pool is different: `[1, 2, 3, 4]` and `[1, 2, 3, 4, 0]` are not the same seed. So session 0 reused the subject stream: its offset was exactly 0.75 x the subject offset, and the SD of a subject mean was 10.55 ms (theory) instead of 8.91. Fact Checker (FC) found this. The earlier explanation for the gap to the analytic power ("detector noise") was wrong.

## Method
- Seeds are a SeedSequence spawn-key tree: study -> subject -> session -> trial.
- 250 studies per cell (ids 0-249). Each is simulated once at 48 subjects x 3 sessions x 10 trials for 10 and 20 ms rise, and at 16 subjects for 30, 40 and 80 ms. Smaller sizes are the first n subjects.
- **Cells are not independent.** Sizes are nested, and all rises and both true leads share offsets, EMG noise and angle noise. Chance in the offsets moves all cells together.
- Gate: `LeadStats.summarize` with `planned=(n, 3)`. Leads are combined as in `Harness.run`; a test checks they are equal.
- Correction: bias = -0.109 x rise_est + 0.51 ms, lead - bias. rise_est is the 10-90% rise of the trial's own envelope / 0.6084, never using the detected onset. The coefficients are taken as given and were fitted on synthetic smoothstep bursts.
- Burst shape is smoothstep only, SNR 15 x U(0.7, 1.3).
- Percent intervals are 95% Clopper-Pearson.

## Results
Studies scored: 250. ALL SYNTHETIC.

### Variance check (all simulated subjects)

| Component | Realised | Design |
|---|---|---|
| Subject SD (ms) | 7.953 | 8 |
| Session SD (ms) | 6.013 | 6 |
| Trial SD (ms) | 9.978 | 10 |
| Subject-mean true-lead SD, 3x10 (ms) | 8.871 | 8.907 |
| corr(subject offset, session j offset), j = 0, 1, 2 | -0.0011, +0.0077, +0.0006 | 0 |
| corr between session offsets (0-1, 0-2, 1-2) | -0.0064, -0.0021, +0.0016 | 0 |
| Subjects pooled | 12000 | |

### Pass rate vs subjects (x 3 sessions x 10 trials), true lead 74.67 ms, gate 68.67 ms

| Subjects | Trials/study | 10 ms rise | 20 ms rise |
|---|---|---|---|
| 16 | 480 | 209/250 = 0.836 (0.784–0.880) | 167/250 = 0.668 (0.606–0.726) |
| 20 | 600 | 223/250 = 0.892 (0.847–0.928) | 189/250 = 0.756 (0.698–0.808) |
| 24 | 720 | 235/250 = 0.940 (0.903–0.966) | 206/250 = 0.824 (0.771–0.869) |
| 28 | 840 | 239/250 = 0.956 (0.923–0.978) | 217/250 = 0.868 (0.820–0.907) |
| 32 | 960 | 242/250 = 0.968 (0.938–0.986) | 228/250 = 0.912 (0.870–0.944) |
| 36 | 1080 | 247/250 = 0.988 (0.965–0.998) | 228/250 = 0.912 (0.870–0.944) |
| 40 | 1200 | 248/250 = 0.992 (0.971–0.999) | 234/250 = 0.936 (0.898–0.963) |
| 44 | 1320 | 250/250 = 1.000 (0.985–1.000) | 239/250 = 0.956 (0.923–0.978) |
| 48 | 1440 | 250/250 = 1.000 (0.985–1.000) | 245/250 = 0.980 (0.954–0.993) |

### Subjects for 0.8 power: probit-in-sqrt(subjects) binomial ML fit over all grid points; 95% CI = 2000x bootstrap over studies (each resampled study keeps all its nested sizes)

| Rise | n at 0.8 (point) | 95% bootstrap CI | Trials/study at the point | Fit chi2 p |
|---|---|---|---|---|
| 10 ms | 14.7 | 12.4–16.8 | 442 | 0.86 (chi2 3.2, 7 df; nested points are correlated, so this is indicative) |
| 20 ms | 22.8 | 20.2–25.4 | 685 | 0.92 (chi2 2.6, 7 df; nested points are correlated, so this is indicative) |

### Baseline five-row table (no correction), 16x3x10, fixed seeds

| Rise | Power at 74.67 ms | False pass at 68.67 ms | Mean lead err (ms) |
|---|---|---|---|
| 10 ms | 209/250 = 0.836 (0.784–0.880) | 12/250 = 0.048 (0.025–0.082) | -0.25 |
| 20 ms | 167/250 = 0.668 (0.606–0.726) | 6/250 = 0.024 (0.009–0.052) | -1.38 |
| 30 ms | 100/250 = 0.400 (0.339–0.464) | 0/250 = 0.000 (0.000–0.015) | -3.01 |
| 40 ms | 59/250 = 0.236 (0.185–0.294) | 0/250 = 0.000 (0.000–0.015) | -3.95 |
| 80 ms | 3/250 = 0.012 (0.002–0.035) | 0/250 = 0.000 (0.000–0.015) | -7.96 |

### Power, true lead 74.67 ms (row 12), 16x3x10, correction primary = 40 Hz envelope

| Rise | Power uncorrected | Mean lead err (ms) | Power corrected | Mean corrected lead err (ms) | Rise-est err mean ± SD (ms) |
|---|---|---|---|---|---|
| 10 ms | 209/250 = 0.836 (0.784–0.880) | -0.25 | 245/250 = 0.980 (0.954–0.993) | +2.27 | +17.8 ± 15.9 |
| 20 ms | 167/250 = 0.668 (0.606–0.726) | -1.38 | 241/250 = 0.964 (0.933–0.983) | +1.64 | +12.4 ± 16.8 |
| 30 ms | 100/250 = 0.400 (0.339–0.464) | -3.01 | 236/250 = 0.944 (0.908–0.969) | +0.72 | +8.9 ± 17.7 |
| 40 ms | 59/250 = 0.236 (0.185–0.294) | -3.95 | 234/250 = 0.936 (0.898–0.963) | +0.62 | +6.6 ± 18.4 |
| 80 ms | 3/250 = 0.012 (0.002–0.035) | -7.96 | 217/250 = 0.868 (0.820–0.907) | +0.16 | -0.8 ± 21.4 |

### False pass, true lead exactly 68.67 ms (nominal 0.05), 16x3x10, correction primary = 40 Hz envelope

| Rise | False pass uncorrected | Mean lead err (ms) | False pass corrected | Mean corrected lead err (ms) | Rise-est err mean ± SD (ms) | One-sided binomial p (>0.05), uncorr / corr |
|---|---|---|---|---|---|---|
| 10 ms | 12/250 = 0.048 (0.025–0.082) | -0.25 | 69/250 = 0.276 (0.222–0.336) | +2.27 | +17.8 ± 15.9 | 0.6 / 9.5e-32 |
| 20 ms | 6/250 = 0.024 (0.009–0.052) | -1.38 | 43/250 = 0.172 (0.127–0.225) | +1.64 | +12.4 ± 16.8 | 0.99 / 1.7e-12 |
| 30 ms | 0/250 = 0.000 (0.000–0.015) | -3.01 | 23/250 = 0.092 (0.059–0.135) | +0.73 | +8.9 ± 17.7 | 1 / 0.0039 |
| 40 ms | 0/250 = 0.000 (0.000–0.015) | -3.95 | 22/250 = 0.088 (0.056–0.130) | +0.62 | +6.6 ± 18.4 | 1 / 0.0078 |
| 80 ms | 0/250 = 0.000 (0.000–0.015) | -7.96 | 15/250 = 0.060 (0.034–0.097) | +0.16 | -0.8 ± 21.4 | 1 / 0.27 |

### Cutoff sensitivity (16x3x10, same studies)

| Rise | Cutoff | Power corrected | False pass corrected | Rise-est err mean ± SD (ms) |
|---|---|---|---|---|
| 10 ms | 20 Hz | 249/250 = 0.996 (0.978–1.000) | 153/250 = 0.612 (0.549–0.673) | +37.3 ± 24.6 (failed 0) |
| 10 ms | 40 Hz | 245/250 = 0.980 (0.954–0.993) | 69/250 = 0.276 (0.222–0.336) | +17.8 ± 15.9 (failed 0) |
| 10 ms | 80 Hz | 241/250 = 0.964 (0.933–0.983) | 31/250 = 0.124 (0.086–0.171) | +8.3 ± 10.2 (failed 0) |
| 20 ms | 20 Hz | 249/250 = 0.996 (0.978–1.000) | 121/250 = 0.484 (0.421–0.548) | +30.0 ± 25.2 (failed 0) |
| 20 ms | 40 Hz | 241/250 = 0.964 (0.933–0.983) | 43/250 = 0.172 (0.127–0.225) | +12.4 ± 16.8 (failed 0) |
| 20 ms | 80 Hz | 236/250 = 0.944 (0.908–0.969) | 25/250 = 0.100 (0.066–0.144) | +4.3 ± 10.9 (failed 0) |
| 30 ms | 20 Hz | 246/250 = 0.984 (0.960–0.996) | 72/250 = 0.288 (0.233–0.348) | +24.3 ± 26.0 (failed 0) |
| 30 ms | 40 Hz | 236/250 = 0.944 (0.908–0.969) | 23/250 = 0.092 (0.059–0.135) | +8.9 ± 17.7 (failed 0) |
| 30 ms | 80 Hz | 213/250 = 0.852 (0.802–0.894) | 14/250 = 0.056 (0.031–0.092) | +1.4 ± 11.7 (failed 0) |
| 40 ms | 20 Hz | 245/250 = 0.980 (0.954–0.993) | 61/250 = 0.244 (0.192–0.302) | +20.0 ± 26.8 (failed 0) |
| 40 ms | 40 Hz | 234/250 = 0.936 (0.898–0.963) | 22/250 = 0.088 (0.056–0.130) | +6.6 ± 18.4 (failed 0) |
| 40 ms | 80 Hz | 208/250 = 0.832 (0.780–0.876) | 13/250 = 0.052 (0.028–0.087) | -1.6 ± 12.7 (failed 0) |
| 80 ms | 20 Hz | 241/250 = 0.964 (0.933–0.983) | 35/250 = 0.140 (0.099–0.189) | +10.9 ± 30.0 (failed 0) |
| 80 ms | 40 Hz | 217/250 = 0.868 (0.820–0.907) | 15/250 = 0.060 (0.034–0.097) | -0.8 ± 21.4 (failed 0) |
| 80 ms | 80 Hz | 166/250 = 0.664 (0.602–0.722) | 5/250 = 0.020 (0.007–0.046) | -15.1 ± 17.6 (failed 0) |

Max per-study missed-trial fraction (addendum cells): 0.0021.

## Reading the subject counts
| Estimate of subjects for 0.8 power | 10 ms rise | 20 ms rise |
|---|---|---|
| **Primary** (grid 16-48, as simulated) | **14.7 (12.4-16.8)** | **22.8 (20.2-25.4)** |
| Post hoc: grid 8-48, as simulated | 15.4 (13.8-17.1) | 23.2 (20.8-25.6) |
| Post hoc: grid 16-48, offsets centred | 16.0 (14.0-17.9) | 24.6 (22.1-27.1) |
| Post hoc: grid 8-48, offsets centred | 16.2 (14.8-17.8) | 24.8 (22.1-27.4) |
| FC r1 (120 studies, grid 16-48) | 17.0 (14.3-19.4) | 25.3 (21.5-29.1) |
| Analytic nct (measured bias, design SD + detector error) | 17 | 25 |

- **The 10 ms primary value is an extrapolation.** Power is already 0.836 at 16 subjects, the smallest size in the planned grid.
- The primary values are probably a little low. The first-16-subject offsets average +0.20 ms over the 250 studies (expected 0, SE 0.14, z = 1.4). Removing that chance shift gives the "centred" rows. The post-hoc rows were added after seeing the primary result, so they are sensitivity checks and not replacements.
- For planning, about **17 subjects at 10 ms and 25 at 20 ms** is the safer reading. The planned 16 reach 0.8 at neither rise on the analytic value (0.79 and 0.63), and only at 10 ms here.
- Agreement with FC: no uncorrected power or false-pass cell differs (Fisher p >= 0.17). Corrected power is higher here at 30 ms (0.944 vs 0.842, p = 0.003) and 80 ms (0.868 vs 0.783, p = 0.048), out of 20 comparisons. Opposite chance offsets (+0.20 ms here, -0.28 ms in FC's 30 ms pool) go in that direction; this was not tested further.

## Reading the correction
- It only looks like a power gain. False pass is 0.276 at 10 ms and 0.172 at 20 ms against a nominal 0.05, and 0.092 and 0.088 at 30 and 40 ms. **At 80 ms (0.060, p = 0.27) an excess is not shown.** The earlier "at every rise" was an overstatement.
- No cutoff (20/40/80 Hz) keeps false pass at or below 0.05 at 10-20 ms rise.
- One-sided p values are unadjusted. Holm over the five primary rises leaves 10, 20, 30 and 40 ms below 0.05.
- It concerns the offline back-dated lead only, not live `detect_lead_ms`.

## Other finding: rare early IMU onsets
11 of 359,947 detected trials at 10 ms rise have a lead error of -0.5 to -1.4 s. In all 11 the angle detector fired early on angle noise, and the EMG onset was within 3.4 ms. They are kept in every number above. Each one lowers the lead and inflates the study's spread: at 16 subjects, 10 ms rise, 2 of the 4 affected studies fail where they would pass with a typical error. FC's pool has them too (max error 1.39 s).

## Seed lists elsewhere in the repo (504c035)
- `src/emg_onset_lead/sources.py:56-62`: **`SyntheticSource` has the same collision** (session-0 offset = 0.75 x subject offset; subject-mean true-lead SD 10.55 ms over 640 subjects). Not fixed here because `src/` is out of scope. It affects the subject spread of `run --synthetic`; README:191-193 quotes 8.91 ms for it.
- `tests/test_emg_grid.py:38,67`: 10 of 40 keys end in 0, with no collision between cells. `[1, 0, 0]` equals `default_rng(1)`. No subject structure.
- `tests/test_emg_short_burst.py:47`: keys end in the duration (40/60/80), never 0.
- The PR #4 bounds do not depend on between-subject spread:

| Bound | Merged seeds | Offsets fixed only | Fully re-seeded |
|---|---|---|---|
| Lead error, 6 ms (pooled mean, ms) | -3.879 | -3.907 | -3.996 |
| Triggered delay 47.0 +/- 1.5 ms (mean) | 46.56 | 46.56 (identical) | 47.36 |
| Guard band bias / u (ms) | -3.930 / 0.139 | -3.943 / 0.147 | -3.927 / 0.135 |
| 40 ms / SNR 3, at least 98/150 | 121 | no subjects | 110-128 over 10 fresh streams |

`test_pass_fail_flips` gives the same verdicts. With `SyntheticSource` re-seeded in a scratch copy, the whole suite still gives 101 passed, 7 xfailed. No bound was changed.

## Reproduce
```
python scripts/row12_power_sim.py simulate --studies 0:25 --out out/row12/raw_000.npz   # ... to 225:250
python scripts/row12_power_sim.py score out/row12/raw_*.npz --out out/row12/scored.json
python scripts/row12_power_sim.py report out/row12/scored.json --out out/row12/tables.md
```
About 45 min on 8 cores for all 250 studies.

## Evidence: raw script outputs
### audit/mc_check.py (chance offsets, post-hoc fits, FC and analytic comparison)
```
EB n=16: mean of study-mean offset +0.202 ms (expected 0, SE 0.141, z +1.43); mean within-study SD of subject means 8.683; SD of study means 2.053 (expected 2.227)
EB n=32: mean of study-mean offset +0.096 ms (expected 0, SE 0.100, z +0.96); mean within-study SD of subject means 8.760; SD of study means 1.510 (expected 1.575)
EB n=48: mean of study-mean offset +0.064 ms (expected 0, SE 0.081, z +0.79); mean within-study SD of subject means 8.826; SD of study means 1.264 (expected 1.286)
FC r10: pw48_r10.npz 120 studies, mean study-mean offset -0.096 (z -0.47)
FC r20: pw48_r20.npz 120 studies, mean study-mean offset +0.260 (z +1.28)
FC r30: pw16_r30.npz 120 studies, mean study-mean offset -0.276 (z -1.36)
FC r40: pw16_r40.npz 120 studies, mean study-mean offset -0.160 (z -0.79)
FC r80: pw16_r80.npz 120 studies, mean study-mean offset -0.067 (z -0.33)
analytic r10: bias -0.257, detector err SD 5.70, subject-mean SD 8.968; power 16/24/32/48 = [0.788, 0.919, 0.971, 0.997] n(0.8)= 17
analytic r20: bias -1.384, detector err SD 5.56, subject-mean SD 8.965; power 16/24/32/48 = [0.626, 0.789, 0.886, 0.969] n(0.8)= 25
r10 as simulated, grid 16-48 (pre-set grid): 0.8 at 14.74 subj (12.3-16.8); pass 16:209 20:223 24:235 28:239 32:242 36:247 40:248 44:250 48:250
r10 as simulated, grid 8-48 (brackets 0.8): 0.8 at 15.44 subj (13.8-17.1); pass 8:126 12:178 16:209 20:223 24:235 28:239 32:242 36:247 40:248 44:250 48:250
r10 offset-centred control, grid 16-48 (pre-set grid): 0.8 at 16.01 subj (14.0-17.9); pass 16:202 20:217 24:234 28:239 32:242 36:247 40:247 44:250 48:250
r10 offset-centred control, grid 8-48 (brackets 0.8): 0.8 at 16.24 subj (14.8-17.8); pass 8:116 12:175 16:202 20:217 24:234 28:239 32:242 36:247 40:247 44:250 48:250
r20 as simulated, grid 16-48 (pre-set grid): 0.8 at 22.84 subj (20.1-25.5); pass 16:167 20:189 24:206 28:217 32:228 36:228 40:234 44:239 48:245
r20 as simulated, grid 8-48 (brackets 0.8): 0.8 at 23.23 subj (20.8-25.6); pass 8:96 12:143 16:167 20:189 24:206 28:217 32:228 36:228 40:234 44:239 48:245
r20 offset-centred control, grid 16-48 (pre-set grid): 0.8 at 24.60 subj (22.1-27.1); pass 16:157 20:180 24:199 28:214 32:224 36:225 40:233 44:239 48:244
r20 offset-centred control, grid 8-48 (brackets 0.8): 0.8 at 24.77 subj (22.1-27.4); pass 8:91 12:128 16:157 20:180 24:199 28:214 32:224 36:225 40:233 44:239 48:244
power raw r10: EB 209/250=0.836 FC 96/120=0.800 Fisher p=0.3862
power raw r20: EB 167/250=0.668 FC 81/120=0.675 Fisher p=0.9066
power raw r30: EB 100/250=0.400 FC 39/120=0.325 Fisher p=0.1708
power raw r40: EB 59/250=0.236 FC 26/120=0.217 Fisher p=0.7919
power raw r80: EB 3/250=0.012 FC 0/120=0.000 Fisher p=0.5540
power c40 r10: EB 245/250=0.980 FC 117/120=0.975 Fisher p=0.7177
power c40 r20: EB 241/250=0.964 FC 111/120=0.925 Fisher p=0.1226
power c40 r30: EB 236/250=0.944 FC 101/120=0.842 Fisher p=0.0028
power c40 r40: EB 234/250=0.936 FC 105/120=0.875 Fisher p=0.0693
power c40 r80: EB 217/250=0.868 FC 94/120=0.783 Fisher p=0.0480
false pass raw r10: EB 12/250=0.048 FC 11/250=0.044 Fisher p=1.0000
false pass raw r20: EB 6/250=0.024 FC 3/250=0.012 Fisher p=0.5038
false pass raw r30: EB 0/250=0.000 FC 1/250=0.004 Fisher p=1.0000
false pass raw r40: EB 0/250=0.000 FC 0/250=0.000 Fisher p=1.0000
false pass raw r80: EB 0/250=0.000 FC 0/250=0.000 Fisher p=1.0000
false pass c40 r10: EB 69/250=0.276 FC 66/250=0.264 Fisher p=0.8404
false pass c40 r20: EB 43/250=0.172 FC 38/250=0.152 Fisher p=0.6275
false pass c40 r30: EB 23/250=0.092 FC 30/250=0.120 Fisher p=0.3836
false pass c40 r40: EB 22/250=0.088 FC 22/250=0.088 Fisher p=1.0000
false pass c40 r80: EB 15/250=0.060 FC 9/250=0.036 Fisher p=0.2955
pw_r10_n16: EB 209/250=0.836 analytic 0.788 two-sided binom p=0.063
pw_r10_n32: EB 242/250=0.968 analytic 0.971 two-sided binom p=0.704
pw_r10_n48: EB 250/250=1.000 analytic 0.997 two-sided binom p=1.000
pw_r20_n16: EB 167/250=0.668 analytic 0.626 two-sided binom p=0.171
pw_r20_n32: EB 228/250=0.912 analytic 0.886 two-sided binom p=0.232
pw_r20_n48: EB 245/250=0.980 analytic 0.969 two-sided binom p=0.460
MCDONE
```
Detector error SD here (5.70 / 5.56) includes the rare IMU outliers; the robust SD is 3.01 / 2.61 (audit2.py below).
### audit/seed_audit.py (buggy = merged; offfix = only offsets independent; fullfix = all streams new)
```
{
 "buggy_offsets": {
  "corr_subj_sess0": 1.0,
  "ratio_sess0_over_subj": 0.75,
  "sd_subject_mean_true_lead": 10.553443265141292,
  "n_subjects": 640
 },
 "offfix_offsets": {
  "corr_subj_sess0": 0.04553107662920422,
  "ratio_sess0_over_subj": 0.00599255832068639,
  "sd_subject_mean_true_lead": 9.183829700590687,
  "n_subjects": 640
 },
 "fullfix_offsets": {
  "corr_subj_sess0": 0.04553107662920422,
  "ratio_sess0_over_subj": 0.00599255832068639,
  "sd_subject_mean_true_lead": 9.138475567622935,
  "n_subjects": 640
 }
}
buggy lead_err {'seed_means': [-3.702, -3.806, -4.167, -4.082, -3.908, -3.609], 'pooled_mean': -3.8790539974498617, 'pass_bound': True}
offfix lead_err {'seed_means': [-3.803, -3.861, -4.217, -4.035, -4.041, -3.483], 'pooled_mean': -3.9069297399756047, 'pass_bound': True}
fullfix lead_err {'seed_means': [-3.919, -3.926, -3.687, -4.382, -4.194, -3.866], 'pooled_mean': -3.9956888228884426, 'pass_bound': True}
buggy delay {'mean': 46.562131870127416, 'min': 41.782163080256176, 'max': 49.99764901771009, 'pass_bound': True}
offfix delay {'mean': 46.562131870127416, 'min': 41.782163080256176, 'max': 49.99764901771009, 'pass_bound': True}
fullfix delay {'mean': 47.360996275877504, 'min': 42.453480270931095, 'max': 52.98445215781689, 'pass_bound': True}
grid {'n_keys': 72, 'n_distinct_states': 72, 'n_with_trailing_zero': 12}
AUDITDONE
```
### audit/flips_audit.py
```
buggy 40.0 {'passed': False, 'lb': np.float64(27.824534029861802)}
buggy 62.0 {'passed': False, 'lb': np.float64(49.88478280133158)}
buggy 120.0 {'passed': True, 'lb': np.float64(107.54187873174648)}
offfix 40.0 {'passed': False, 'lb': np.float64(34.387232618839086)}
offfix 62.0 {'passed': False, 'lb': np.float64(56.25051736659688)}
offfix 120.0 {'passed': True, 'lb': np.float64(114.12234829844141)}
fullfix 40.0 {'passed': False, 'lb': np.float64(34.93001637140555)}
fullfix 62.0 {'passed': False, 'lb': np.float64(56.64513414908535)}
fullfix 120.0 {'passed': True, 'lb': np.float64(114.92440997897812)}
FLIPSDONE
```
### audit/audit2.py (65% cell, grid keys, guard band, detector error)
```
65% cell: SEED 9 key [9, 3, 40] -> committed stream kept 121 /150
65% cell, 10 spawn-key streams: kept/150 = [125, 117, 118, 128, 110, 120, 123, 122, 124, 119] min 110 pooled 0.804 bound 98
grid: actual keys 40 distinct 40 | [1,0,0]==default_rng(1): True | trailing-zero keys 10
short-burst keys end in duration ms, never 0: [[9, 3, 40], [9, 3, 60], [9, 3, 80]] ...
component keys: ['n_trials', 'missed', 'bias', 'u', 'sd_subj', 'sd_sess', 'sd_trial', 'u_new_subject']
buggy {'n_trials': 480.0, 'missed': 0.0, 'bias': -3.9304, 'u': 0.1385, 'sd_subj': 0.2264, 'sd_sess': 0.0665, 'sd_trial': 3.069, 'u_new_subject': 0.6488}
offfix {'n_trials': 480.0, 'missed': 0.0, 'bias': -3.9431, 'u': 0.1474, 'sd_subj': 0.222, 'sd_sess': 0.1602, 'sd_trial': 3.0673, 'u_new_subject': 0.6495}
fullfix {'n_trials': 480.0, 'missed': 0.1667, 'bias': -3.9271, 'u': 0.1351, 'sd_subj': 0.2262, 'sd_sess': 0.0417, 'sd_trial': 3.036, 'u_new_subject': 0.6368}
FC pw48_r10.npz err SD 7.962, IQR/1.349 3.017, |err|>20ms frac 0.00006, max|err| 1389.3
FC pw48_r20.npz err SD 5.251, IQR/1.349 2.609, |err|>20ms frac 0.00003, max|err| 1039.9
EB r10 err SD 5.704, IQR/1.349 3.008, |err|>20ms frac 0.00003, max|err| 1397.0
EB r20 err SD 5.558, IQR/1.349 2.611, |err|>20ms frac 0.00003, max|err| 1396.7
AUDIT2DONE
```
### audit/outliers.py and outlier_cause.py
```
r10: 359947 trials, 11 with |err|>20 ms: [(51, 45, -899.7), (63, 5, -700.2), (76, 1, -1231.2), (109, 23, -817.1), (157, 9, -608.6), (175, 6, -564.7), (176, 32, -1397.0), (177, 47, -991.2), (210, 30, -536.6), (211, 40, -619.8), (216, 19, -957.7)]  (study, subject, err ms)
   n=16: studies with an outlier [63, 76, 157, 175]; pass with outlier [False, False, True, True]; pass if that trial had the median error [True, True, True, True]
   n=24: studies with an outlier [63, 76, 109, 157, 175, 216]; pass with outlier [True, True, False, True, True, True]; pass if that trial had the median error [True, True, True, True, True, True]
   n=32: studies with an outlier [63, 76, 109, 157, 175, 210, 216]; pass with outlier [True, True, False, True, True, True, True]; pass if that trial had the median error [True, True, True, True, True, True, True]
r20: 359947 trials, 12 with |err|>20 ms: [(51, 45, -897.2), (63, 5, -698.3), (76, 1, -1233.9), (109, 23, -820.2), (116, 35, 20.6), (157, 9, -613.6), (175, 6, -564.6), (176, 32, -1396.7), (177, 47, -987.8), (210, 30, -539.9), (211, 40, -624.4), (216, 19, -960.6)]  (study, subject, err ms)
   n=16: studies with an outlier [63, 76, 157, 175]; pass with outlier [False, False, True, True]; pass if that trial had the median error [False, True, True, True]
   n=24: studies with an outlier [63, 76, 109, 157, 175, 216]; pass with outlier [True, False, False, False, True, False]; pass if that trial had the median error [True, True, True, True, True, True]
   n=32: studies with an outlier [63, 76, 109, 157, 175, 210, 216]; pass with outlier [True, True, False, True, True, True, True]; pass if that trial had the median error [True, True, False, True, True, True, True]
study 51 subj 45: EMG onset err +1.4 ms, IMU onset err -898.2 ms, stored lead err -899.7
study 63 subj 5: EMG onset err +3.0 ms, IMU onset err -697.2 ms, stored lead err -700.2
study 76 subj 1: EMG onset err -2.1 ms, IMU onset err -1233.3 ms, stored lead err -1231.2
study 109 subj 23: EMG onset err -1.1 ms, IMU onset err -818.2 ms, stored lead err -817.1
study 157 subj 9: EMG onset err -1.1 ms, IMU onset err -609.8 ms, stored lead err -608.6
study 175 subj 6: EMG onset err +1.3 ms, IMU onset err -563.4 ms, stored lead err -564.7
study 176 subj 32: EMG onset err -2.5 ms, IMU onset err -1399.5 ms, stored lead err -1397.0
study 177 subj 47: EMG onset err +3.4 ms, IMU onset err -987.8 ms, stored lead err -991.2
study 210 subj 30: EMG onset err -1.4 ms, IMU onset err -538.0 ms, stored lead err -536.6
study 211 subj 40: EMG onset err -1.4 ms, IMU onset err -621.2 ms, stored lead err -619.8
study 216 subj 19: EMG onset err -1.1 ms, IMU onset err -958.8 ms, stored lead err -957.7
{'emg': 0, 'imu': 11} missed (NaN) trials at r10: 53 of 360000
```
### Mutation test: old seeding put back into the script (audit/mutation.log, end)
```
=========================== short test summary info ============================
FAILED tests/test_row12_power_sim_seeds.py::test_variance_components_match_design
FAILED tests/test_row12_power_sim_seeds.py::test_no_session_offset_correlated_with_subject
2 failed, 5 passed in 3.57s
```
### Whole suite with SyntheticSource re-seeded in a scratch copy (audit/reseed_fullsuite.log)
```
..........................xx..............................x............. [ 66%]
.........................xxxx.......                                     [100%]
101 passed, 7 xfailed in 103.31s (0:01:43)
```
### Tests at head (tests_final.log)
```
== venv 3.11
/workspace/sv-powersim/src/emg_onset_lead/__init__.py
All checks passed!
ruff exit 0
..........................xx..............................x............. [ 66%]
.........................xxxx.......                                     [100%]
101 passed, 7 xfailed in 112.63s (0:01:52)
pytest exit 0
== venv 3.12
/workspace/sv-powersim/src/emg_onset_lead/__init__.py
All checks passed!
ruff exit 0
..........................xx..............................x............. [ 66%]
.........................xxxx.......                                     [100%]
101 passed, 7 xfailed in 98.11s (0:01:38)
pytest exit 0
TESTSDONE
```

## Limits
- Smoothstep bursts, white noise and a min-jerk move only. Linear and exponential bursts and the ML-ramp sim were not run.
- Cells share draws, so they are correlated. The bootstrap CI does not remove the shared chance offset.
- Corrected power above FC at 30 ms (p = 0.003) and 80 ms (p = 0.048) is only partly explained.
- The correction coefficients' uncertainty is not propagated.
