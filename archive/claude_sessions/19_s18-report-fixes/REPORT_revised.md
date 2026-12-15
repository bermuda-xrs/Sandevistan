# Session 19 (revision of session 18): CEMHSEY drift (N2) + ULTRA-MoCap onset (N1/N7), fixed per Fact Checker round 1

Date 2026-12-02 (KST). Analysis only: no PR, no push, no repo change, no merge. Sessions 18's folder was not modified (work on copies).
Basis: session 18 `REPORT.md` (copy: `REPORT_s18_original.md`) and the FC verdict `/workspace/fc_check/s18_r1/S18_r1_verdict.md` (read-only; FC = Fact Checker).
Every FC finding (58 rows) is answered in `CHANGELOG.md`.
Protected values untouched (68.67 ms gate, proportional mode, 30 ms hold, 6 ms margin, 10% miss cap, 1.0 s/12-SD baseline, 2000/150 Hz defaults,
16x3 PLANNED_SHAPE). The ULTRA onset script still uses the repo `LatencyConfig()` defaults unchanged (its output `gate_ms` is 68.67).
Repo: session 18's read-only clone `18_datasets-drift-onset/repo-main` at main 3ec4ef8 was reused as is (`git status` clean). I did not re-clone. FC reports that main has
since moved to c3e8efe (PR #17) and that PR #17 touches no `emg_onset_lead/` file (FC verdict rows 2, 3, 50); that is FC's check, not mine.
PRs: none. CI: none.

## Status in one paragraph
CEMHSEY drift is rerun on all 6 subjects (206 analysed files) with the session-18 pipeline unchanged as the primary run, which reproduces session 18's `per_day.csv`
and `per_task.csv` byte for byte (apart from the new Trial 1 vs Trial 2 rows). New in this revision: (1) a **same-day Trial 1 vs Trial 2 reference** next to the within-trial-halves floor;
(2) the S6 trend restated as **rising but not monotonic**, with Holm and Bonferroni over all 12 tests and task-mean vs task-median variants;
(3) method text corrected to match the code; (4) a sensitivity run with the force sample rate fixed at 201 Hz; (5) kernel and z-scoring sensitivity of MMD²; (6) a SYNTHETIC power simulation.
Main conclusion changes: the pooled median day-to-day shift is **2.5x the within-trial-halves floor but only 1.4x the same-day trial-to-trial reference**;
8 of 60 subject-days are not above their own subject's floor; the S6 rise is borderline after multiplicity correction (Holm 0.046) and not significant with task-median aggregation (0.073).
ULTRA-MoCap: **blocked** (not touched in this session at all). The onset script is checked end to end on SYNTHETIC data only. **No real ULTRA-MoCap latency number exists.**

## Downloads
| dataset | listed via API | total listed | taken | log |
|---|---|---|---|---|
| CEMHSEY Part I 15077957 | 200, cc-by-4.0, open | 190.64 GB (10 zips) | GRASP S1-S6 subset (207 files, below) + 18 Trial 2 files | /workspace/datasets/cemhsey/DOWNLOAD_LOG.md |
| CEMHSEY Part II 15070187 | 200, cc-by-4.0, open | 139.83 GB (10 zips) | MyFunction.zip only (4410 B) | same |
| ULTRA-MoCap 28751156 | session 18: 403 (`server: awselb/2.0`) on its attempts | unknown | nothing; **not touched in session 19 (hard ban)** | /workspace/datasets/ultra-mocap/DOWNLOAD_LOG.md |

Listed sizes and licences: FC re-fetched the Zenodo records and confirmed 190.64 GB / 139.83 GB, cc-by-4.0, open (FC rows 4, 5); the total of both records is 330 GB, far over the 20 GB cap.
Session 18's subset: GRASP S1-S6 x Days 1-11 x Session 1 x Tasks 1-3 x Trial 1, plus Day 1 Session 2 for S1-S3 = **207 files = 9,124,564,418 B = 9.12 GB (8.50 GiB)** in
`/workspace/datasets/cemhsey/raw-data` (session 18 wrote "8.5 GB"; that was the GiB value). FC checked CRC32 and size of all 207 files against the Zenodo zip central directories: 207/207 match (FC row 7, not redone by me).
Session 19 added **18 Trial 2 files** (Day 1 Session 1, Tasks 1-3, S1-S6; 0.81 GB) in `/workspace/datasets/cemhsey/raw-data-trial2/`. They are **FC's already-fetched copies**
(`/workspace/fc_check/s18_r1/scratch/trial2`, copied, FC's folder untouched). I verified them myself: `scripts/verify_trial2.py` read the Zenodo central directories of GRASP_S1..S6.zip with honest HTTP Range GETs
(default urllib User-Agent, no spoofing, no member data downloaded) and compared CRC32 and size: **18/18 match** (`results/cemhsey/trial2_crc_check.tsv`). S2's directory read needed 3 tries (read timeout/BadZipFile on tries 1-2, `raw/verify_trial2.log`).
`/workspace/datasets` is now 9,954,442,823 B = 9.95 GB (9.27 GiB), under the 20 GB cap. No browser UA anywhere; no figshare call. The old `/workspace/datasets/scripts/fetch.sh` spoofs Chrome and was not used (still present, see open items).

## A. CEMHSEY drift (N2): method (as the code does it) - `scripts/cemhsey_drift.py`
Session 18's round-1 numbers (85 files, S1-S3) are **dropped from this report**: their output files were overwritten by the later run and cannot be reproduced (FC row 52). The method below applies to all numbers in section A2.
- **Data:** CEMHSEY GRASP (Zenodo 10.5281/zenodo.15077957, CC BY 4.0): `data_sEMG` 320 x 61,500 samples at 2048 Hz (30.03 s), `data_force`, `MVC` field. Tasks 1/2/3 are 10/30/50 % MVC and the 7 sessions are 7 grasps **according to the dataset descriptor** (Sci Data, s41597-025-05733-y; cited as read by FC, verdict row 45; **I could not open the article**, Nature redirected to a login page, so I did not verify the wording myself).
  These two items are therefore documented facts, not assumptions. My own measured plateau force is 0.10 / 0.30 / 0.49 of the file's force scale for Tasks 1/2/3 (`results/cemhsey/session_check.csv`, medians 0.0996 / 0.296 / 0.489).
- **Preprocessing** (mirrors the authors' `PreProcess.m`): 4th-order Butterworth 20-500 Hz band-pass, causal; 50 Hz comb notch Q=10 with period round(2048/50) = 41 samples (notches at multiples of 49.95 Hz); bad channels = whole-trial RMS outside mean +/- 3 SD of non-zero channels.
- **Force plateau:** 0.25 s moving average of the force; plateau = longest contiguous run with smoothed force >= 0.8 x its 95th percentile. The force trace is placed in time with a **force sample rate**.
  Primary (session-18 rule): `len(force) / (n_emg/2048)`. For the 196 files with 6016-6048 force samples this is a median **201.00 Hz [200.34-201.40]** (`results/cemhsey/force_rate_check.txt`). **10 files have a force trace outside 6016-6048 samples (6052-6660)**:
  for these len/duration is up to 221.78 Hz, which misplaces the plateau. Worst: S5 Day 1 Task 3 (6660 samples; the Day-1 reference of all 10 S5 comparisons): plateau 8.68-18.33 s with the session-18 rule against 9.57-20.23 s at 201 Hz (`results/force_rate_compare.txt`); its force/EMG-envelope correlation is r 0.869 with len/duration and 0.926 at 201 Hz (`force_rate_check.tsv`).
  FC found the same (verdict row 12: 9.62-20.33 s, bias -0.063 in Day-1 ln RMS; FC's own scripts). Impact is tested in section A3 (it is small). S4 Day 1 Task 3 (6304) and S5 Day 3 Task 3 (6484) are affected too.
- **Windows:** 250 ms non-overlapping windows (512 samples) inside the plateau (min 38 windows per file); per window, per channel RMS (and MAV).
- **Channels:** each comparison uses only channels that are good in every file of both sides (298-319 of 320 channels, `report_numbers.txt`).
- **Metrics**, per subject, task and comparison, then **averaged over the 3 tasks (task-mean)** to one value per subject-day (session 18 did not say this; FC row 14):
  - `rms_dlog`: per channel, the **median over windows** of the window RMS; ln; difference current minus reference; absolute value; **median over channels** (`mav_dlog` same with MAV). So it is a window-median, then a channel-median, then a task-mean. (Not a "median over channels of |ln RMS ratio|" of window-RMS.)
  - `gain_log`: same without the absolute value (signed global amplitude change, median over channels, task-mean). `exp(gain_log)` is a geometric-mean amplitude ratio.
  - `map_r`: Pearson r of the per-channel ln-RMS maps.
  - `mmd2`: unbiased MMD^2 with an RBF kernel exp(-d^2 / median(d^2)) (median over all pooled pairs of squared distances; bandwidth factor 1), on the per-window ln-RMS vectors **z-scored per channel using the reference side's mean and SD (ddof 1)**. It is **not** a per-window z-score (FC row 15). No permutation test and no p-value is computed for MMD^2.
    The size of MMD^2 depends on this z-scoring and on the kernel (section A3).
  - `auc`: shrinkage-LDA domain classifier (ref vs current windows), leave-one-task-out, pooled out-of-fold scores, per subject x comparison.
  - `*_shape`: mmd2/auc after subtracting each window's mean ln-RMS over channels.
- **Noise floor A (within-trial halves):** first vs second half of the plateau windows of the same Day 1 Session 1 trial (no re-placement, no repeat).
- **Reference B (new, same-day trial-to-trial):** Day 1 Session 1 **Trial 1 (reference) vs Trial 2**, Tasks 1-3, same pipeline, same day and same electrode placement. n = 6 (one per subject; Day 1 only).
  S4 uses Tasks 2-3 only (its Trial 1 Task 1 is excluded, below).
- QC gate: `S4_Day1_Session1_Task1_Trial1.mat` is excluded (256 force samples ~ 8.5 Hz, 3.9 % non-zero EMG; Zenodo lists it as a failed file; local CRC = Zenodo CRC, so it is corrupt at the source: FC row 10). 206 files analysed.
- ASSUMPTION: why trials/days differ (skin, electrode, gel, adaptation) is not tested.

## A2. Results (6 subjects, primary run = session-18 pipeline; `results/cemhsey/`)
Comparison medians over subject-days, [min-max], from `results/cemhsey/summary.json`. **The pooled n=60 is 6 subjects x 10 days (not 60 independent units).**

| comparison | n | rms_dlog | mmd2 | map_r | auc |
|---|---|---|---|---|---|
| floor A: halves of the same Day 1 trial | 6 | 0.058 [0.038-0.144] | 0.089 [0.028-0.266] | 0.998 [0.978-0.998] | 0.599 [0.445-0.719] |
| **reference B: Day 1 Trial 1 vs Trial 2 (same day, same placement)** | 6 | **0.104 [0.039-0.184]** | **0.229 [0.129-0.583]** | 0.983 [0.963-0.996] | 0.591 [0.425-0.757] |
| day d vs Day 1, all subjects | 60 | 0.144 [0.057-0.678] | 1.202 [0.209-1.407] | 0.807 [0.517-0.985] | 1.000 [0.904-1.000] |
| day d vs day d-1, all subjects | 60 | 0.148 [0.058-0.381] | 1.041 [0.169-1.357] | 0.910 [0.537-0.994] | 1.000 [0.701-1.000] |
| vs Day 1, S1-S3 / S4-S6 (3 subjects each) | 30 / 30 | 0.117 / 0.221 | 1.187 / 1.222 | 0.873 / 0.781 | |

(`report_numbers.txt` gives the S1-S3 / S4-S6 split and the per-subject medians; the split values in the last row are from it.)
**Do not rank by AUC:** it is 1.000 at the median vs Day 1 (min 0.904) and day to day (min 0.701), saturated. The within-day floor A and reference B have AUC 0.43-0.76 (medians 0.599, 0.591), so the ceiling is not a window-autocorrelation artefact (FC row 24).

Per subject, vs Day 1, 10 days each (`report_numbers.txt`), with the subject's own floor A and reference B (`s19_analysis.txt`):

| subject | median rms_dlog | own floor A | own ref B | median / ref B | median mmd2 | Spearman(day, rms_dlog) | Spearman(day, mmd2) |
|---|---|---|---|---|---|---|---|
| S1 | 0.105 | 0.049 | 0.072 | x1.45 | 0.318 | 0.12 (p=0.751) | 0.19 (p=0.603) |
| S2 | 0.115 | 0.071 | 0.072 | x1.60 | 1.224 | 0.70 (p=0.025) | 0.12 (p=0.751) |
| S3 | 0.122 | 0.054 | 0.039 | x3.16 | 1.198 | 0.27 (p=0.446) | 0.04 (p=0.907) |
| S4 | 0.112 | 0.144 | 0.136 | x0.82 | 1.222 | 0.42 (p=0.229) | -0.16 (p=0.651) |
| S5 | 0.259 | 0.061 | 0.184 | x1.41 | 1.194 | 0.53 (p=0.117) | 0.44 (p=0.200) |
| S6 | 0.397 | 0.038 | 0.140 | x2.83 | 1.266 | 0.82 (p=0.004) | 0.82 (p=0.004) |

The p-values are per subject (n = 10 days), uncorrected. Corrected values for all 12 tests are in the S6 subsection.

### Reading: noise floor
- **Two references, two answers.** Against the within-trial-halves floor A the pooled median rms_dlog is **2.50x** (0.144 / 0.058) and the median MMD^2 **13.47x** (1.202 / 0.089).
  Against the same-day trial-to-trial reference B the ratios are **1.39x** for rms_dlog (0.144 / 0.104) and **5.25x** for MMD^2 (1.202 / 0.229). Floor A has no re-placement and no repeat, so it understates what a repeat of the same session already gives;
  B is the more like-for-like comparison. FC found the same direction with its own pipeline (verdict row 55: trial-to-trial 0.102-0.116 over its variants, vs-Day-1 drift 1.3-1.5x). B is **n=6, Day 1 only**; ASSUMPTION: Day-1 trial-to-trial spread is representative of later days.
- **The claim "every subject-day is above the floor" is withdrawn.** Counts of the 60 subject-days (`results/cemhsey/s19_analysis.txt`):
  - rms_dlog at or below the pooled floor-A median (0.0578): 1 (S4 Day 7, 0.0568); at or below the largest subject floor A (0.1436): 30.
  - **At or below their own subject's floor A: 8** (S2 D2, D4; S4 D2, D3, D4, D6, D7, D11).
  - At or below their own subject's reference B: 9 (the same 8 plus S5 D5).
  - MMD^2 at or below the largest floor-A MMD^2 (0.266): 4; at or below the largest reference-B MMD^2 (0.583): 9.
- **Subject level (n=6, not 60).** The median of the six per-subject medians is **0.118** (2.05x the pooled floor-A median, 1.14x the reference-B median). S4's median (0.112) is below its own floor A (0.144) and own reference B (0.136), so S4 shows no day effect beyond its own repeat noise.
  No subject-level inference interval is given (n=6).
- **MMD^2 is near its ceiling:** five of six subjects sit at about 1.2-1.4 on almost every day; only S1 is graded (0.209-0.986; S2 is partly graded, 0.69-1.30 per day). MMD^2 separates "same placement" from "re-placed" but barely ranks days; rms_dlog is the most graded metric.
  Its ratio to the floor is **kernel- and normalisation-dependent** (A3): 4.7x to 50.7x vs floor A across the settings I tried, so it is not an effect size.
- **Subjects differ a lot.** S1-S4 have median rms_dlog 0.105-0.122 (about 11-13 % per-channel amplitude, exp(0.105)-1 to exp(0.122)-1). S5 is 0.259 and S6 0.397.
- In S1, S3 and S4 the day-to-day shift (vs day d-1, medians 0.132 / 0.155 / 0.126, from `per_day.csv`) is about as large as the shift vs Day 1 (0.105 / 0.122 / 0.112) and the trend is not significant (Spearman p 0.751 / 0.446 / 0.229), consistent with re-placement noise.
  **Low power (SYNTHETIC simulation, `sensitivity.txt`):** with day noise SD 0.0485 (detrended residual of S1, S3, S4), a true 10-day rise of 0.05 / 0.10 / 0.20 ln units (about 5 / 11 / 22 % amplitude) would be detected by an uncorrected Spearman test at p<0.05 with power 0.14 / 0.44 / 0.94
  (0.03 / 0.12 / 0.59 at p<0.05/12). A slow drift of about 10 % over the 10 days is therefore **not excluded** for S1, S3, S4.

### Reading: S6 (rising, not monotonic)
S6 rms_dlog vs Day 1, days 2-11 (task-mean per subject-day, as run; `s19_analysis.txt`):
`0.239, 0.203, 0.362, 0.181, 0.339, 0.465, 0.490, 0.564, 0.432, 0.678`.
Steps between consecutive days: 3 of 9 are decreases (days 3, 5 and 10). First-three-day median 0.239, last-three-day median 0.564. **S6 rises but is not monotonic.** (Session 18's "clear monotonic rise" / "rises steadily" is withdrawn.)
Task-median per subject-day: `0.113, 0.201, 0.242, 0.115, 0.279, 0.377, 0.596, 0.501, 0.260, 0.564`. S6 MMD^2 (task-mean): `1.072, 1.118, 1.234, 0.980, 1.234, 1.358, 1.297, 1.407, 1.349, 1.395`.

Trend tests: Spearman(day, metric), n=10, scipy asymptotic p, 12 tests = 6 subjects x {rms_dlog, mmd2}. Multiplicity corrections over **all 12 tests run**:

| test | aggregation over tasks | rho | uncorrected p | Holm (12) | Bonferroni (12) |
|---|---|---|---|---|---|
| S6 rms_dlog | task-mean (as run) | 0.818 | 0.0038 | **0.046** | 0.046 |
| S6 mmd2 | task-mean (as run) | 0.818 | 0.0038 | 0.046 | 0.046 |
| S6 rms_dlog | task-median | 0.794 | 0.0061 | **0.073** | 0.073 |
| S6 mmd2 | task-median | 0.733 | 0.0158 | 0.174 | 0.190 |
| S2 rms_dlog | task-mean | 0.697 | 0.0251 | 0.251 | 0.301 |
| S5 rms_dlog | task-mean / task-median | 0.527 / 0.709 | 0.117 / 0.022 | 1.0 / 0.217 | 1.0 / 0.260 |

Kendall tau (Mann-Kendall) for S6 rms_dlog is 0.644 (p=0.0091) under both aggregations. All tests other than the two S6 tests have Holm >= 0.217 (the S6 MMD^2 test under task-median has 0.174). So S6 is **borderline after correction with task-mean aggregation (0.046) and not significant with task-median (0.073)**.
FC's own variants gave Holm 0.042-0.29 (FC row 32, 33). It is one subject, one session, Trial 1 only. The S6 MMD^2 trend additionally depends on the z-scoring: with per-window z-scoring (the reading the session-18 text gave) Spearman is 0.18 (p=0.627) at the primary kernel; without any z-scoring 0.79 (A3).
The 'S2 (0.70) and S5 (0.53) lean the same way' sentence is kept only as a description: neither is significant after correction.

### Reading: S6 amplitude (2.0x, not 2.8x)
- Session 18's "2.8x" is exp(1.023), the **single largest task row** (S6 Day 11 Task 2: gain_log 1.0229, exp = 2.781; that row is also force-mismatched, force ratio 1.107). It is not the subject-day value.
- Subject-day value: gain_log of S6 Day 11 = mean over its 3 tasks of per-task median_ch ln(RMS_d / RMS_ref) = mean(0.4441, 1.0229, 0.5630) = **0.6767**, so exp(0.6767) = **1.967 ~ 1.97x** Day 1 (geometric-mean amplitude ratio over channels and tasks). `s19_analysis.txt`, section 4.
- S6 gain_log by day 2-11: -0.225, -0.043, 0.344, 0.142, 0.323, 0.449, 0.463, 0.559, 0.424, 0.677 (also not monotonic).

### Reading: force check (`force_check.txt`, `report_numbers.txt`)
- 17 of 170 vs-Day-1 task rows differ in plateau force by more than 10 %; all 17 are S6 Tasks 1-2. S6's Day 1 force was low (0.083 / 0.262 against about 0.10 / 0.29 later). The excess is 11-39 % (ratios 1.107-1.386).
- Force-matched S6 rows (|ratio-1| <= 0.10): **n = 13, mostly Task 3**: Task 3 on all ten days 2-11 (10 rows) plus Day 4 Task 2, Day 10 Task 1 and Day 10 Task 2. Their median rms_dlog is **0.377** (all 30 S6 task rows: 0.302). The S6 T1/T2 force ratios show no trend over days while rms_dlog rises, so force does not explain the S6 rise.
  (Session 18 wrote "Task 3 only", which was wrong.) For S1-S5 every row is force-matched within 10 %.
- Day 1 Session 2 is a different condition and not a same-condition reference: for S1-S3 the MVC field is 7.25-8.97 against 28.17-31.60 in Session 1 (ratio of medians 3.63; `session_mvc_summary.txt`); its rms_dlog median is 0.679 [0.587-0.737] (n=3). (S4-S6 have no Session 2 files.)
  Sessions are different grasps per the dataset descriptor (FC-cited, see A).

## A3. Sensitivity (all additional runs; none change the direction of the conclusions)
1. **Force sample rate fixed at 201 Hz for every file** (`--force-fs fixed`, `results/cemhsey_force201/`, side by side in `results/force_rate_compare.txt`). Primary vs 201 Hz: floor A 0.058 vs 0.062; reference B 0.104 vs 0.107; vs Day 1 0.144 vs 0.145 (mmd2 1.202 vs 1.203); day-to-day 0.148 vs 0.148;
   subject-level median of medians 0.118 vs 0.117; per-subject medians S1-S6 0.105/0.115/0.122/0.112/0.259/0.397 vs 0.104/0.111/0.122/0.110/0.248/0.395; subject-days <= own floor A 8 vs 7; <= own reference B 9 vs 12;
   S6 Holm(12) rms_dlog task-mean 0.046 vs 0.042 and task-median 0.073 vs 0.073; S6 Day-11 amplitude 1.967 vs 1.964. So the S5 reference-window defect moves S5's median by 0.011 (0.259 to 0.248) and nothing else materially. I kept the session-18 rule as the primary so that all numbers stay comparable with FC's verified values.
2. **MMD^2 kernel and z-scoring** (`results/cemhsey/sensitivity.txt`; kernel exp(-d^2/(bw^2 median d^2)), bw 1 = primary; z modes: `ref` = code, `window` = per-window, `pooled` = pooled per channel, `none`). Median MMD^2 vs Day 1 / floor A / reference B and ratios:
   - ref z, bw 0.5 / 1 / 2: 1.336 / 1.202 / 0.473 vs floor A 0.044 / 0.089 / 0.055, i.e. ratio vs floor A 30.4x / 13.5x / 8.6x, vs reference B 8.9x / 5.3x / 3.3x. The primary setting reproduces `summary.json` (asserted in the script).
   - per-window z, bw 1: 1.219 / 0.086 / 0.317, ratios 14.2x / 3.8x; pooled z, bw 1: 0.366 / 0.078 / 0.178, ratios 4.7x / 2.1x; no z, bw 1: 1.110 / 0.093 / 0.207, ratios 12.0x / 5.4x. Across all 12 settings the ratio vs floor A spans 4.7x-50.7x and vs reference B 1.8x-10.0x. **The "x13" is the primary kernel's value, not a stable effect size.**
   - S6 Spearman(day, mmd2) at bw 1: ref z 0.82 (p=0.004), per-window z 0.18 (p=0.627), pooled z 0.82 (p=0.004), no z 0.79 (p=0.006).
3. **Task aggregation** (mean as run vs median): section A2, S6 subsection. 4. **Power** (SYNTHETIC): section A2, noise-floor reading.

## B. ULTRA-MoCap onset (N1/N7): `scripts/ultra_mocap_onset.py` - SYNTHETIC ONLY
The script uses the repo `Harness`, `EmgOnsetDetector`, `ImuOnsetDetector` and `LatencyConfig()` **unchanged**. The gate is `required_ms("total")` = 68.67 ms in proportional mode. lead = angle onset - EMG onset.
It reports n, misses, median, IQR, p5-p95, mean/SD, the share >= gate and a subject-cluster bootstrap 95% CI of the median, all labelled ESTIMATE (not the PLAN.md 16x3 test). Input is per-trial npz.
**A converter from the raw ULTRA-MoCap format is still to be written** once the files are available. ULTRA-MoCap was not accessed in session 19.

**All numbers below are SYNTHETIC** (repo sources, 13 subjects x 1 session x 10 trials, **nominal** true lead 80 ms, seed 18; the **realised** mean true lead of the generated trials is **82.75 ms**, median 82.31, range 43.31-125.36,
`results/ultra-mocap/synthetic_truth_check.txt`). They only show that the pipeline runs and say nothing about ULTRA-MoCap. Rerun outputs are byte-identical to session 18's `summary.json` files.

| run | n valid/total | median | IQR | p5 / p95 | CI95 median | share >= 68.67 | error vs actual truth (mean) | file |
|---|---|---|---|---|---|---|---|---|
| MinJerkSource | 130/130 | 77.40 | 18.15 | 57.89 / 101.98 | 71.94-82.84 | 0.754 | -4.19 ms | results/ultra-mocap/synthetic_minjerk/summary.json |
| SyntheticSource (crit. damped) | 130/130 | 77.53 | 19.44 | 57.88 / 103.13 | 71.69-82.48 | 0.754 | -4.11 ms | results/ultra-mocap/synthetic_cd/summary.json |

Errors are computed against each trial's actual truth, so they do not depend on the 80 ms nominal. The npz loader path (`--data`) gives per-trial leads identical to the direct MinJerk run: md5 of the lead_ms column is 5d4346002c527bb70ad0db7c3851f4e9 for both (the npz files carry no truth column).
The detector reads about 4 ms short on these SYNTHETIC trials, consistent with the README's known lateness. ASSUMPTION/risk: the repo detectors need >= 1.0 s of rest at trial start. ULTRA-MoCap trials may not have that, and such trials would count as misses.

## Exact rerun commands
```
P=/workspace/venvs/py312/bin/python; cd /workspace/claude_sessions/19_s18-report-fixes; export PYTHONDONTWRITEBYTECODE=1
# data: session-18 subset exists (scripts/fetch_*.sh = session 18's, unchanged). Trial 2: FC's files, CRC-verified against Zenodo:
$P -I scripts/verify_trial2.py /workspace/fc_check/s18_r1/scratch/trial2 /workspace/datasets/cemhsey/raw-data-trial2 results/cemhsey/trial2_crc_check.tsv
$P -I scripts/force_rate_check.py results/cemhsey/force_rate_check.tsv > results/cemhsey/force_rate_check.txt
# primary run (session-18 pipeline + Trial 2 rows), features cached in results/cemhsey/features (delete to recompute)
cd /tmp && $P -I /workspace/claude_sessions/19_s18-report-fixes/scripts/cemhsey_drift.py --out /workspace/claude_sessions/19_s18-report-fixes/results/cemhsey; cd -
# 201 Hz sensitivity run
cd /tmp && $P -I /workspace/claude_sessions/19_s18-report-fixes/scripts/cemhsey_drift.py --force-fs fixed --out /workspace/claude_sessions/19_s18-report-fixes/results/cemhsey_force201; cd -
$P -I scripts/cemhsey_session_check.py
for d in cemhsey cemhsey_force201; do
  $P -I scripts/cemhsey_report_numbers.py results/$d > results/$d/report_numbers.txt
  $P -I scripts/cemhsey_force_check.py results/$d > results/$d/force_check.txt
  $P -I scripts/cemhsey_s19_analysis.py results/$d
  $P -I scripts/cemhsey_sensitivity.py results/$d
done
$P -I scripts/force_rate_compare.py > results/force_rate_compare.txt
# ULTRA-MoCap onset, SYNTHETIC only
$P -I scripts/ultra_mocap_onset.py --synthetic minjerk --out results/ultra-mocap/synthetic_minjerk
$P -I scripts/ultra_mocap_onset.py --synthetic cd --out results/ultra-mocap/synthetic_cd
$P -I scripts/make_synthetic_npz.py results/ultra-mocap/synthetic_npz_in
$P -I scripts/ultra_mocap_onset.py --data results/ultra-mocap/synthetic_npz_in --out results/ultra-mocap/synthetic_npz_loader
$P -I scripts/synthetic_truth_check.py > results/ultra-mocap/synthetic_truth_check.txt
```
Session-18 reproduction check: `--force-fs len` output (the default) equals session 18's `per_day.csv` and `per_task.csv` with the new `trial1_vs_trial2` rows removed (`cmp` identical) and `summary.json` per-kind blocks identical.
Scripts (session 18 originals changed as described): `cemhsey_drift.py` (adds `--force-fs`, `--data-trial2`, Trial-2 kind), `cemhsey_report_numbers.py` / `cemhsey_force_check.py` (take a result dir; one extra line), new: `verify_trial2.py`, `force_rate_check.py`, `force_rate_compare.py`,
`cemhsey_s19_analysis.py`, `cemhsey_sensitivity.py`, `synthetic_truth_check.py`. FC's scripts were read as a cross-check only (not run, not copied); where I cite FC numbers they are FC's.

## Open items
1. **ULTRA-MoCap:** Charlie's browser download into `/workspace/datasets/ultra-mocap/raw-data/`, then a converter, then a real run (`BLOCKED_ultra-mocap.md` in session 18). Session 18 saw HTTP 403 on its attempts; FC reports its own two requests at 02:45 KST gave one 200 and one 403, so the block looks intermittent (FC row 6). Session 19 made no figshare call (hard ban).
2. **Dataset descriptor** (%MVC and sessions = grasps): cited via FC; the Nature page redirected to a login, so I could not read it. Someone with access should confirm the wording.
3. **S6 slow drift is not established.** Borderline after correction (Holm 0.046, task-mean) and not significant with task-median (0.073); one subject, Trial 1 only, one session. Check Trial 2 and other sessions before calling it drift; the cause (skin, electrode, gel, adaptation) is untested.
4. **Reference B is Day 1 only, n=6.** Trial 2 files of other days were not fetched (by plan). ASSUMPTION that Day-1 trial-to-trial spread represents later days. A within-day reference on every day would need those files.
5. **Low power** for S1, S3, S4: a drift of about 10 % over 10 days is not excluded (SYNTHETIC power 0.44 at p<0.05 uncorrected). No subject-level inference or CI at n=6 is given.
6. **Force-rate defect:** 10 files have long force traces; the primary run keeps session 18's len/duration rule (S5 and S4 Day-1 reference windows slightly misplaced). Effect measured in A3 and is small. A fixed rate for all files should become the default if the analysis is extended.
7. Not downloaded by plan: GRASP S7-S13, GESTURE S1-S6, Sessions 2-7 (except S1-S3 Day 1 Session 2), all Trial 2 files except the 18 above. More subjects are needed before population-level conclusions (6 subjects now, not 2-3 as session 18's stale text said).
8. `/workspace/datasets/scripts/fetch.sh` still contains a spoofed Chrome UA. Recommend deleting or fixing it. I did not touch it.
9. Removed: session 18's note about the wall-clock jump 03:24 to 07:10 KST (FC row 58, unverifiable, not a research item).
