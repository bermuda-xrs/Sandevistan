# CHANGELOG: FC round 1 findings (S18_r1_verdict.md, 58 rows) -> what changed in REPORT_revised.md

Source of every number: scripts in `scripts/`, outputs in `results/` (paths given). "Report A/A2/A3/B/Open" = sections of `REPORT_revised.md`. Row numbers are FC's.
Status key: FIXED = text/number changed; ADDED = new analysis; KEPT = verified, unchanged; OPEN = not fixable here (reason given).

## The 3 major findings
| # | finding | status | what changed |
|---|---|---|---|
| 25 | "Every subject-day above the floor" is false | FIXED | Claim dropped. Counts from `results/cemhsey/s19_analysis.txt`: 8/60 subject-days <= own subject's floor A (S2 D2, D4; S4 D2, D3, D4, D6, D7, D11); 1/60 <= pooled floor-A median 0.0578 (S4 D7, 0.0568); 30/60 <= largest floor A 0.1436. Matches FC's 8/60. |
| 55 | Floor = halves of one plateau; not like-for-like | ADDED | Same-day Trial 1 vs Trial 2 reference (B), n=6: rms_dlog 0.104 [0.039-0.184], mmd2 0.229 [0.129-0.583] (`results/cemhsey/summary.json`). Ratios vs Day 1 (0.144): 2.50x vs floor A, **1.39x vs B**; MMD2 13.47x vs A, 5.25x vs B. 9/60 subject-days <= own B. FC's 0.102-0.116 / 1.3-1.5x agrees. Trial 2 files: FC's already-fetched 18 files, **re-verified by me** against Zenodo CRC32+size via honest range reads, 18/18 match (`results/cemhsey/trial2_crc_check.tsv`, `scripts/verify_trial2.py`). B is Day 1 only (open item 4). |
| 33 | S6 "clear/steady monotonic rise" | FIXED | Exact series given; "rising but not monotonic" (3 of 9 steps are decreases). Holm/Bonferroni over 12 tests: S6 rms_dlog p 0.0038 -> **0.0458** (task-mean), **0.0732** (task-median); S6 mmd2 0.0458 / 0.1738. FC's 0.046 reproduced. `s19_analysis.txt` sec. 3-4. |

## All 58 rows
| # | verdict | status | note |
|---|---|---|---|
| 1 | VERIFIED repo clone 3ec4ef8 | KEPT | Report header. I did not re-clone; I used the session-18 clone read-only (`git status` clean). The `.git` directory mtime changed only because I ran `git status` (index refresh); no file content changed. |
| 2 | VERIFIED no PR | KEPT | Header: no PR, no push. |
| 3 | VERIFIED PR #17 merged | KEPT | Cited as FC's check in the header (main now c3e8efe); not in my scope to re-verify. |
| 4, 5 | VERIFIED sizes, 330 GB | KEPT | Downloads table, credited to FC. |
| 6 | UNVERIFIABLE figshare "403 blocked" | FIXED | Reworded: session 18's attempts got 403; FC got one 200 and one 403, so the block looks intermittent, not permanent. **I made no figshare call (hard ban)**; ULTRA stays blocked/unrun (Open 1). |
| 7 | VERIFIED data real | KEPT | Credited to FC (CRC 207/207). I additionally verified the 18 Trial 2 files (row 55). |
| 8 | WRONG "8.5 GB" | FIXED | 9,124,564,418 B = **9.12 GB (8.50 GiB)**, counted again by me (`find`, 207 files). /workspace/datasets total now 9.95 GB (9.27 GiB). |
| 9 | VERIFIED 122 = 23 + 99 | KEPT | Not repeated in the report body (see DOWNLOAD_LOG). |
| 10 | VERIFIED S4 D1 T1 corrupt | KEPT | In method; FC's CRC argument (corrupt at source) added. |
| 11 | VERIFIED 206 files analysed | KEPT | Method QC line. |
| 12 | WRONG force rate = len/30 | FIXED + ADDED | Method text now states the rule (len/duration), that it is ~201 Hz (median 201.00 [200.34-201.40], 196 files) and that 10 files have longer traces (up to 221.78 Hz); S5 D1 T3 plateau 8.68-18.33 s (rule) vs 9.57-20.23 s (201 Hz); my own envelope-correlation check r 0.869 vs 0.926 (`results/cemhsey/force_rate_check.tsv`). Sensitivity run with fixed 201 Hz for all files: `results/cemhsey_force201`, compare table `results/force_rate_compare.txt`: S5 median 0.259 -> 0.248, pooled 0.144 -> 0.145, counts and Holm change by at most a few units (A3). **Primary kept = session-18 rule** so numbers stay comparable with FC's verified values (Open 6). |
| 13 | VERIFIED filters | KEPT | Method text. |
| 14 | MISLEADING rms_dlog definition | FIXED | Method: window-median per channel, then ln difference, |.|, channel-median, then **task-mean** per subject-day. Task-median variant reported (A2 S6 table, `s19_analysis.txt`). |
| 15 | WRONG MMD2 "per-window z" | FIXED + ADDED | Method: per-channel z with reference-side mean/SD. Sensitivity incl. true per-window z: S6 Spearman(day, mmd2) 0.82 (code) vs 0.18 (p=0.627) per-window (`results/cemhsey/sensitivity.txt`); FC's 0.18-0.29 agrees. |
| 16 | VERIFIED unbiased RBF MMD2; no p-value | KEPT | Method says explicitly no permutation test/p-value is computed. |
| 17 | VERIFIED 0.144 [0.057-0.678] n=60 | KEPT | Table; rerun matches session 18 byte for byte. |
| 18 | VERIFIED floor 0.058 | KEPT | Table (floor A). |
| 19 | VERIFIED MMD2 1.202 | KEPT | Table. |
| 20 | VERIFIED floor MMD2 0.089 | KEPT | Table. |
| 21 | VERIFIED map_r | KEPT | Table (`summary.json`). |
| 22 | VERIFIED day-to-day | KEPT | 0.148 [0.058-0.381]; mmd2 1.041 [0.169-1.357] (`summary.json`). |
| 23 | VERIFIED S1-S3 / S4-S6 | KEPT | 0.117 / 0.221; 1.187 / 1.222; 0.873 / 0.781 (`report_numbers.txt`). Each group = 3 subjects stated. |
| 24 | VERIFIED AUC saturated | KEPT | Plus FC's ceiling argument (floor AUC 0.43-0.76). |
| 26 | VERIFIED x2.5 | FIXED | x2.50 now stated as ratio to floor A only; paired with 1.39x vs B and subject-level 0.118 (2.05x floor A, 1.14x B). |
| 27 | MISLEADING MMD2 x13 | FIXED + ADDED | x13.47 labelled as primary kernel only. Kernel/z grid (12 settings, bandwidth 0.5/1/2 x z modes): ratio vs floor A 4.7x-50.7x, vs B 1.8x-10.0x (`sensitivity.txt`); not an effect size. |
| 28 | VERIFIED MMD2 ceiling; S1 graded | KEPT | Added that S2 is partly graded (0.69-1.30), per FC. |
| 29 | VERIFIED per-subject medians | KEPT | Subject table. Task-mean vs task-median sensitivity of S5/S6 shown (S6 0.397 task-mean vs 0.270 task-median, `s19_analysis.json`). |
| 30 | VERIFIED 11-13 % | KEPT | |
| 31 | VERIFIED 12 Spearman values | KEPT | Subject table, with the correction note and Holm/Bonferroni table. |
| 32 | VERIFIED S6 rho 0.82 p=0.004 | FIXED | Corrected p 0.046 (Holm and Bonferroni, 12 tests), task-median 0.073. |
| 34 | VERIFIED 0.239 -> 0.678 | KEPT | Full series now given. |
| 35 | MISLEADING 2.8x | FIXED | 2.8x = exp(1.0229), the single largest task row (S6 D11 T2; force ratio 1.107). Subject-day: mean(0.4441, 1.0229, 0.5630) = 0.6767; exp = **1.967 ~ 1.97x**. Computation shown in A2. |
| 36 | MISLEADING S6 mmd2 trend z | FIXED | See 15. |
| 37 | VERIFIED S2/S5 lean same way | KEPT | Kept as description, with Holm 0.251 (S2) / 1.0 (S5), neither significant. |
| 38 | VERIFIED no trend S1/S3/S4; low power | ADDED | SYNTHETIC power sim (4000 sims, SeedSequence seed without trailing zeros; detrended residual SD 0.0485): power at p<0.05 = 0.14 / 0.44 / 0.94 for a total rise of 0.05 / 0.10 / 0.20 ln units; stated that ~10 % drift is not excluded. FC's 0.18 / 0.49 / 0.96 used SD 0.045; same picture. |
| 39 | VERIFIED 17/170 S6 T1-2 | KEPT | `force_check.txt`. |
| 40 | VERIFIED S6 Day-1 force | KEPT | |
| 41 | WRONG "Task 3 only" | FIXED | n=13, median 0.377 hold; rows are 10 x Task 3 (days 2-11) + D4T2 + D10T1 + D10T2. |
| 42, 43 | VERIFIED force matched, doesn't explain S6 | KEPT | |
| 44 | VERIFIED Session 2 MVC | KEPT | Recomputed: S1-S3 Day 1 MVC field 7.25-8.97 vs 28.17-31.60 (`session_mvc_summary.txt`, ratio of medians 3.63); rms_dlog 0.679. |
| 45 | MISLEADING ASSUMPTIONs | FIXED / OPEN | %MVC (10/30/50) and sessions = grasps now stated as dataset-descriptor facts (Sci Data s41597-025-05733-y). **I could not open the article** (Nature login redirect, one fetch, not circumvented), so the wording is cited via FC only (Open 2). |
| 46 | VERIFIED synthetic table | KEPT | Reran: summary.json byte-identical to session 18. Labelled SYNTHETIC. |
| 47 | MISLEADING "true lead 80 ms" | FIXED | Nominal 80; realised mean 82.75 ms (`results/ultra-mocap/synthetic_truth_check.txt`). |
| 48 | VERIFIED npz md5 | KEPT | md5 5d4346002c527bb70ad0db7c3851f4e9 both. |
| 49 | VERIFIED SYNTHETIC only | KEPT | No real ULTRA latency number anywhere. |
| 50 | VERIFIED repo unchanged | KEPT | |
| 51 | WRONG stale open items | FIXED | Open items rewritten (6 subjects; Trial 2 now used for Day 1; what is still not done). |
| 52 | UNVERIFIABLE round-1 table | FIXED | Round-1 numbers removed (not reproducible); only the method text is kept. |
| 53 | VERIFIED reproducible | KEPT | My `--force-fs len` rerun equals session 18's `per_day.csv`/`per_task.csv` (minus new Trial-2 rows) and `summary.json` blocks, `cmp` identical. |
| 54 | MISLEADING pseudo-replication | FIXED | n=60 stated as 6 subjects x 10 days; subject-level median of medians 0.118; per-subject floor/B ratios table; no subject-level CI given at n=6 (Open 5). |
| 56 | VERIFIED DONE.txt numbers | KEPT | New DONE.txt written from this report. |
| 57 | VERIFIED S5 D1 T3 n_force 6660 unreported | FIXED | Reported in method and A3 (see 12). Also listed: S4 D1 T3 6304, S5 D3 T3 6484, 7 files at 6052-6068. |
| 58 | UNVERIFIABLE wall-clock jump | FIXED | Claim removed (Open 9); no independent log exists. |

## Not changed, deliberately
- Protected values and the repo detectors: untouched. Pipeline parameters for the primary run: unchanged (so FC-verified numbers stay valid).
- ULTRA-MoCap / figshare: not accessed. No real onset latency exists anywhere in the report.
- `/workspace/datasets/scripts/fetch.sh` (spoofed UA): still present, listed as open (Open 8); outside this task.
