# S18 round 1 fact-check: Engineer Bot session 18 REPORT.md (focus A2)

Report: `/workspace/claude_sessions/18_datasets-drift-onset/REPORT.md` = `/workspace/share/session18_REPORT.md`, sha256 2bb9ab42a72cd2061591bc050556ceaa76b06a4bc5320695555489aef80d6e49 (both). Data: `/workspace/datasets/cemhsey/raw-data` (read-only). Author scripts copied to `src/scripts_copy/` and run unmodified in scratch. Independent code written first (appendix). Times KST.

Abbrev.: FC = this check's independent code; "variants" = 24 FC pipeline variants (causal/zero-phase/longest-run filter × window-RMS vs window-median × task mean/median × z none/per-window); per_day.csv = author output, rerun bit-identical.

| # | section | claim | status | severity | evidence / recomputed value | correct value if wrong |
|---|---|---|---|---|---|---|
| 1 | header | repo cloned at main 3ec4ef8, clean; COMMON_RULES names afafe8b | VERIFIED | minor | repo-main HEAD 3ec4ef8, `git status` clean | |
| 2 | header | session 18: no PR, no push | VERIFIED | minor | only recent merge is PR #17 (bermuda-xrs, "Final cleanup after #14, #15, #16", opened 2026-12-01 07:41 KST), not session 18 | |
| 3 | brief 11 | PR #17 merged, c3e8efe, 2026-12-02 02:09 KST | VERIFIED | minor | API (unauthenticated): merged=true, merged_at 2026-12-01T17:09:04Z = 02:09:04 KST, merge sha c3e8efe8…, parents 3ec4ef8+a32f205, now main tip. 17 files changed, none under emg_onset_lead/ | |
| 4 | Downloads | 15077957: cc-by-4.0, open, 190.64 GB, 10 zips; 15070187: 139.83 GB, 10 zips, MyFunction.zip 4410 B | VERIFIED | minor | fresh Zenodo API JSON (raw/zenodo_rec_*.json) | |
| 5 | Downloads | total 330 GB > 20 GB cap | VERIFIED | minor | 330.47 GB | |
| 6 | Downloads/status | ULTRA-MoCap figshare API: HTTP 403 (awselb) → blocked | UNVERIFIABLE | minor | 2 requests to api.figshare.com/v2/articles/28751156 at 02:45 KST: first **200 application/json** (6495 B, server nginx), second 403 (nginx). The block is intermittent, not permanent. No further tries, nothing downloaded | |
| 7 | A2 data | data is real CEMHSEY GRASP (Zenodo 15077957) | VERIFIED | minor | CRC32+size of all 207 local files = Zenodo zip central directories (HTTP Range reads, 473 entries per zip): 207/207 match (raw/crc_check.tsv) | |
| 8 | A2/status | "207 files and 8.5 GB on disk" | WRONG | minor | raw-data = 9,124,564,418 B = 9.12 GB (8.50 GiB). "/workspace/datasets 8.5 GiB" is correct (8.516 GiB) | 9.1 GB (8.5 GiB) |
| 9 | A2 | TASK2 fetched 122 = 23 + 99; 110 ok + 12 on resume | VERIFIED | minor | DOWNLOAD_LOG consistent; 85+122=207 on disk; 99 = 3×33 | |
| 10 | A2 | S4_Day1_Session1_Task1_Trial1 corrupt (256 force samples ≈8.5 Hz, 3.9 % nonzero EMG), listed failed by Zenodo, excluded | VERIFIED | minor | FC: n_force 256, nonzero 0.0393. Zenodo description lists it under "Failed files". Local CRC = Zenodo CRC, so it is corrupt at the source, not in transfer. The other 206: nonzero 0.983–0.995, shape 320×61500, finite, n_force 6016–6660. Exclusion justified | |
| 11 | A2 | 206 analysed; per subject S1–S3 36 (33 + 3 Day1 Ses2), S4–S6 33; S4 Day-1 ref = Tasks 2–3 | VERIFIED | minor | FC counts: each subject × day 1–11 has Tasks 1–3 in Session 1, except S4 D1 (T2, T3) | |
| 12 | A method (omission) | plateau located from force at fs = len(force)/30 s | WRONG | minor | 10 files have n_force outside 6016–6048 (up to 6660). Force–EMG-envelope correlation is best at ~201–203 Hz, not len/30 (S5 D1 T3: r 0.921 at 200 Hz vs 0.869 at 222 Hz). Author's S5 D1 T3 plateau is 8.67–18.32 s vs 9.62–20.33 s: it takes in the ramp. Day-1 ref ln-RMS bias −0.063 (S5 Task 3, used in all 10 S5 comparisons + S5 floor). S5 D3 T3 −0.013 | plateau at ≈200 Hz force rate |
| 13 | A method | Butterworth-4 20–500 Hz causal, 50 Hz comb Q=10, bad ch ±3 SD, 250 ms windows, channels good in all files of both sides | VERIFIED | minor | code matches. Comb period 41 samples → notches at 49.95 Hz multiples | |
| 14 | A method | rms_dlog = median over channels of \|ln RMS ratio\| | MISLEADING | minor | code: per-channel median of window RMS, then **mean over tasks** per subject-day (not stated). Pooled median varies 0.137–0.161 over variants. S5/S6 medians depend on it (#29) | state window-median + task-mean |
| 15 | A method | mmd2 on "per-window z-scored" ln-RMS | WRONG | minor | code z-scores **per channel with the reference side's mean/SD**. The literal per-window reading gives the same pooled median (1.204–1.214) but changes the S6 mmd2 trend (#36) | per-channel, reference-side z-score |
| 16 | A method | unbiased RBF MMD² | VERIFIED | minor | k = exp(−d²/median d²) (pooled median heuristic), unbiased U-statistic. **No permutation test or p-value is run for MMD²** | |
| 17 | A2 | median rms_dlog vs Day 1 = 0.144 [0.057–0.678], n=60 | VERIFIED | minor | author rerun bit-identical. FC primary 0.145 [0.051–0.594], variants 0.137–0.161. n=60 = 6 subjects × 10 days (see #54) | |
| 18 | A2 | noise floor rms_dlog 0.058 [0.038–0.144], n=6 | VERIFIED | minor | FC 0.049–0.072 over variants | |
| 19 | A2 | MMD² vs Day 1 1.202 [0.209–1.407] | VERIFIED | minor | FC 1.204–1.214 (z variants), 1.09–1.10 without z. bw 0.5→1.51, bw 2→0.46. Biased estimator 1.216 | |
| 20 | A2 | MMD² floor 0.089 [0.028–0.266] | VERIFIED | minor | FC 0.084–0.090 (z variants) | |
| 21 | A2 table | map_r 0.998 / 0.807 / 0.910 and ranges | VERIFIED | minor | matches summary.json. Not recomputed independently | |
| 22 | A2 table | day-to-day 0.148 [0.058–0.381], MMD² 1.041 [0.169–1.357] | VERIFIED | minor | per_day.csv 0.1479 [0.0585–0.3815], 1.041. FC 0.130–0.152 | |
| 23 | A2 table | S1–S3 / S4–S6: 0.117/0.221, 1.187/1.222, 0.873/0.781 | VERIFIED | minor | recomputed from per_day.csv. Each group is 3 subjects | |
| 24 | A2 | AUC median 1.000, min 0.904 (vs Day 1), min 0.701 (day-to-day); "saturated" | VERIFIED | minor | 58/60 = 1.000 (auc_shape 59/60). FC sklearn shrinkage LDA: median 1.0, min 0.975 (pooled), 0.998 (fold mean). Split is leave-one-task-out, so no window leakage. Z-stats come from the training fold only. Classifiers are per subject (no subject confound). Floor AUC 0.45–0.72, so the ceiling is not a temporal-autocorrelation artefact | |
| 25 | A2 Reading | "Every subject-day is above the noise floor" | WRONG | **major** | author's own per_day.csv: S4 D7 0.0568 < pooled floor 0.0578. 30/60 ≤ floor max 0.144. **8/60 ≤ own-subject floor** (S2 D2, D4; S4 D2, D3, D4, D6, D7, D11). FC variants: 0–5 / 9–35 / 4–11 | median is above the floor. 8/60 subject-days are not above their own subject's floor |
| 26 | A2 Reading | ×2.5 (0.144/0.058) | VERIFIED | minor | 2.499. Subject-level median of medians 0.118 → 2.0× | |
| 27 | A2 Reading | MMD² ×13 the floor | MISLEADING | minor | arithmetic 13.47 holds, but the ratio is set by kernel choices: bw 0.5 → 44×, bw 2 → 11×, pooled per-feature z → 7.7×. The median heuristic caps MMD² near ~1.3 for separated samples. Not an effect size | |
| 28 | A2 Reading | MMD² near ceiling; only S1 graded (0.21–0.99) | VERIFIED | minor | S1 0.209–0.986. S2 is partly graded too (0.69–1.30) | |
| 29 | A2 table | per-subject median rms_dlog S1–S6 0.105/0.115/0.122/0.112/0.259/0.397; mmd2 0.318/1.224/1.198/1.222/1.194/1.266 | VERIFIED | minor | exact from per_day.csv and report_numbers rerun. FC task-mean variants: S5 0.239–0.259, S6 0.366–0.392. Task-median variants: S5 0.16–0.21, S6 0.26–0.28 (aggregation-sensitive) | |
| 30 | A2 Reading | S1–S4 0.105–0.122 ≈ 11–13 % amplitude | VERIFIED | minor | e^0.105 = 1.11, e^0.122 = 1.13 | |
| 31 | A2 table | 12 Spearman rho/p values | VERIFIED | minor | recomputed exactly from per_day.csv, n=10 each | |
| 32 | A2 | S6 Spearman 0.82, p=0.004, uncorrected | VERIFIED | minor | rho 0.818, p 0.0038, n=10. Kendall/MK tau 0.644, p 0.009. **Holm and Bonferroni over the 12 tests run: p = 0.046**. FC variants: rho 0.685–0.818, Holm 0.042–0.29. Significant only with task-mean aggregation | |
| 33 | A2 Reading / DONE | "S6 has a clear monotonic rise" / "rises steadily" | MISLEADING | **major** | series D2–D11: 0.239, 0.203, 0.362, 0.181, 0.339, 0.465, 0.490, 0.564, 0.432, 0.678 (not monotonic). It survives a 12-test correction only marginally (0.046) and not under task-median variants (Holm 0.10–0.29). One subject, one session, Trial 1 only | positive trend, borderline after correction |
| 34 | A2 | S6 0.239 (Day 2) → 0.678 (Day 11) | VERIFIED | minor | table_vs_day1.md / per_day.csv | |
| 35 | A2 / DONE | gain_log 1.023 on D11 T2 → amplitude ≈2.8× Day 1 | MISLEADING | minor | e^1.023 = 2.78, but this is the single maximum task row, and it is force-mismatched (ratio 1.107). S6 D11 subject-day gain_log 0.677 → 1.97× | ≈2.0× at subject-day level |
| 36 | A2 table | S6 Spearman(day, mmd2) 0.82, p=0.004 | MISLEADING | minor | reproduced only with the code's reference-side z. Per-window z as the report text states: rho 0.18–0.29 (p ≥ 0.4). No z: 0.79–0.84 | |
| 37 | A2 Reading | S2 (0.70) and S5 (0.53) lean the same way | VERIFIED | minor | values exact. Holm 0.25 / 1.0. FC primary S2 0.60, S5 0.28 | |
| 38 | A2 Reading | S1/S3/S4: no significant trend; day-to-day ≈ vs Day 1 | VERIFIED | minor | Spearman p 0.75/0.45/0.23, Kendall p 0.86/0.48/0.29. vs-prev medians 0.132/0.155/0.126 vs 0.105/0.122/0.112. **Low power**: detrended residual SD 0.045 gives power 0.18 / 0.49 / 0.96 for a total 10-day rise of 0.05 / 0.10 / 0.20 (α 0.05, uncorrected). A ~10 % drift is not excluded | |
| 39 | A2 force | 17/170 rows differ > 10 %, all S6 Tasks 1–2 | VERIFIED | minor | FC: 17/170, same rows. Rerun of force_check identical | |
| 40 | A2 force | S6 Day 1 force 0.083/0.262 vs ~0.10/0.29 later; 11–39 % excess | VERIFIED | minor | FC 0.082/0.260. Ratios 1.10–1.39 | |
| 41 | A2 force | S6 force-matched rows "Task 3 only, n=13", median 0.377 | WRONG | minor | n=13 and median 0.377 hold (FC 0.375), but the rows are 10× Task 3 + D4T2, D10T1, D10T2 | "mostly Task 3 (10/13)" |
| 42 | A2 force | S1–S5 every row force-matched within 10 % | VERIFIED | minor | max \|ratio−1\| outside S6 < 0.10 | |
| 43 | A2 force | force does not explain the S6 trend | VERIFIED | minor | S6 T1/T2 force ratios flat over D2–D11 (1.10–1.39, no trend) while rms_dlog rises. Matched rows median 0.377 | |
| 44 | A2/A | Day 1 Session 2: MVC field 7.3–9.0 vs 28.2–31.6 (~3.5× lower), rms_dlog 0.68 | VERIFIED | minor | FC MVC 7.25–8.97 vs 28.17–31.60 (3.6×). summary 0.679 | |
| 45 | A/A2 | ASSUMPTION: Tasks = 10/30/50 % MVC; sessions = grasps "not defined in the record" | MISLEADING | minor | both are stated in the data descriptor (Sci Data s41597-025-05733-y): ramp to a 10 s hold at 10/30/50 % MVC; 7 sessions = 7 grasps | documented, not assumptions |
| 46 | B | synthetic MinJerk / CD table (130/130, medians 77.40/77.53, IQR, p5/p95, CI, share 0.754, error −4.19/−4.11 ms) | VERIFIED | minor | matches summary.json files exactly | |
| 47 | B | "true lead 80 ms" | MISLEADING | minor | 80 is nominal. The mean true lead in the generated set is 82.75 ms. Errors are computed against the actual truth (correct) | nominal 80, realised mean 82.75 ms |
| 48 | B | npz-loader leads identical (md5) | VERIFIED | minor | md5 5d4346002c527bb70ad0db7c3851f4e9 for both | |
| 49 | status/B | onset run on SYNTHETIC only; no real ULTRA-MoCap latency claim | VERIFIED | minor | labelled SYNTHETIC throughout. No real-data onset number anywhere in report/DONE | |
| 50 | B | repo Harness/detectors used unchanged | VERIFIED | minor | imports emg_onset_lead.{harness,latency,sources}. PR #17 (merged after the clone) touches no emg_onset_lead file | |
| 51 | Open items | "Drift results are from 2–3 subjects"; within-day reference "needs Trial 2 (not downloaded)" | WRONG | minor | stale: A2 has 6 subjects. Trial 2 is fetchable (FC fetched 18 files, CRC ok) | 6 subjects |
| 52 | A (round 1) | n=3/23/22 table, 66 force rows max 0.065, 303–317 channels | UNVERIFIABLE | minor | outputs overwritten by TASK2 (labelled superseded). Current report_numbers gives 298–319 channels | |
| 53 | A2 | outputs reproduce from scripts | VERIFIED | minor | cemhsey_drift.py rerun: per_day/per_task/summary/tables sha256-identical. report_numbers.py and force_check.py stdout identical | |
| 54 | A2 (omission) | pooled n=60 summaries and "every subject-day" | MISLEADING | minor | pseudo-replication: 10 days nested in 6 subjects (3 per S1–S3/S4–S6 group). Subject-level n=6: median of subject medians 0.118 (2.0× floor). No subject-level inference or CI given | |
| 55 | A2 (omission) | drift vs noise floor is an apples-to-apples comparison | MISLEADING | **major** | the floor is halves of one plateau (no re-placement, no repeat). Same-day, same-placement Day 1 Trial 1 vs Trial 2 (FC-fetched): rms_dlog median 0.102–0.116 over variants. So vs-Day-1 drift is **1.3–1.5×** trial-to-trial, not 2.5×. 11–22/60 subject-days ≤ own-subject trial-to-trial. MMD² trial-to-trial 0.20–0.31 (vs-Day-1 still ~4×) | ref = trial-to-trial: ×1.3–1.5 |
| 56 | DONE.txt | numbers consistent with report | VERIFIED | minor | 207/206, 0.144/0.058, 0.105–0.122, 0.259, 0.397, 0.82/0.004, 1.202/0.089 match. Repeats #33, #35 | |
| 57 | A2 | S5_Day1_Session1_Task3_Trial1 force length 6660 (outside 6016–6048) unreported | VERIFIED | minor | file loads and EMG is normal. Anomaly real but not flagged in report. Impact under #12 | |
| 58 | status | wall-clock jump 03:24 → 07:10 KST, ~1.5 h work | UNVERIFIABLE | minor | no independent log | |

## Overall

**PASS WITH UNVERIFIED ITEMS.** 58 rows: 40 VERIFIED, 6 WRONG, 9 MISLEADING, 3 UNVERIFIABLE. Severity of non-verified rows: 0 critical, 3 major (#25, #33, #55), 15 minor. No critical WRONG. The core numbers (0.144, 0.058, 1.202, 0.089, per-subject medians, Spearman values, force rows, AUC) reproduce exactly on rerun and within method tolerance independently. The interpretation around them is overstated.

## Top 3 problems

1. **Noise-floor claims (#25, #55).** "Every subject-day is above the noise floor" is false on the author's own output: 8/60 are at or below their own subject's floor, and 30/60 are at or below the floor max. The floor is within-trial halves. A same-day Trial 1 vs Trial 2 reference (fetched here) is 0.10–0.12, which makes day drift 1.3–1.5× trial-to-trial rather than 2.5×.
2. **S6 "clear/steady monotonic rise" (#33, #35, #41).** The series is not monotonic. After correcting over the 12 tests run, Holm p = 0.046 (borderline), and only with the unstated task-mean aggregation. Under task-median it is 0.10–0.29. The "2.8×" figure is the single maximum, force-mismatched task row; at subject-day level it is 2.0×. The force-matched rows are not "Task 3 only".
3. **Method text vs code, and unreported defects (#12, #14, #15, #36, #54).** MMD z-scoring is per channel on the reference side, not per window. This choice alone decides the S6 MMD² trend (0.82 vs 0.18–0.29). Task aggregation (mean) is unstated and moves S5/S6 medians by ~0.05–0.1. Force-rate = len/30 misplaces the plateau in long-force files (S5 D1 T3 ref −6 %). Pooled n=60 is 6 subjects; no subject-level inference.

## Files

- Independent scripts: `fc_s18_features.py`, `fc_s18_analysis.py`, `fc_s6_sensitivity.py`, `fc_on_author_csv.py`, `fc_force_align.py`, `fc_plateau_shift.py`, `fc_zip_cd.py`, `fc_fetch_trial2.py`.
- Outputs: `fc_out/fc_results.json`, `fc_out/fc_per_subjectday.csv`, `fc_out/fc_s6_sensitivity.json`, `raw/*` (Zenodo/GitHub JSON, crc_check.tsv, stdout logs, author rerun stdout), `scratch/author_run/` (author rerun outputs).
- Inputs snapshot: `src/` (report copy, scripts_copy, results_copy, inputs_sha256.txt).

## Appendix: full independent check scripts
