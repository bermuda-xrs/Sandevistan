# S18 round 2 fact-check: session-19 REPORT_revised.md

| # | section | claim | status | severity | evidence / recomputed value | correct value if wrong |
|---|---|---|---|---|---|---|
| 1 | hdr | repo clone 3ec4ef8 clean, no PR/push; main now c3e8efe (PR #17, no emg_onset_lead file) | VERIFIED | minor | `git status` clean (0 changes); GitHub API main tip c3e8efe, 2026-12-01T17:09Z = 2026-12-02 02:09 KST (https://github.com/bermuda-xrs/Sandevistan/commits/main); PR #17 merged, closed same time |  |
| 2 | Downloads | Zenodo 15077957: 190.64 GB, 10 zips; 15070187: 139.83 GB, 10 zips, MyFunction.zip 4410 B; cc-by-4.0, open; total 330 GB | VERIFIED | minor | fresh API JSON 190.643 / 139.829 GB, license cc-by-4.0, MyFunction.zip 4410 (https://zenodo.org/records/15077957, https://zenodo.org/records/15070187) |  |
| 3 | Downloads | 207 files = 9,124,564,418 B = 9.12 GB (8.50 GiB); /workspace/datasets 9,954,442,823 B = 9.95 GB (9.27 GiB); 18 Trial 2 files 0.81 GB | VERIFIED | minor | getsize: 9,124,564,418 B (8.498 GiB); 9,954,442,823 B (9.271 GiB); 18 files 810,334,037 B |  |
| 4 | Downloads | 207/207 and 18/18 Trial 2 files match Zenodo CRC32+size; honest range reads, no spoofed UA | VERIFIED | minor | own fresh range reads of 6 central directories (473 entries each), `raw/crc_check_r2.tsv`: raw-data 207/207, raw-data-trial2 18/18; Trial 2 copies byte-identical to FC r1 files (cmp); `verify_trial2.py`/`httpzip.py` use default urllib UA |  |
| 5 | Downloads/status | ULTRA-MoCap: session 18 got 403 (awselb) on its attempts; nothing touched in session 19 | UNVERIFIABLE | minor | session-18 requests have no independent log; r1 FC saw one 200 + one 403 (nginx). /workspace/datasets/ultra-mocap has no file newer than 2026-12-01 02:04 KST (consistent), but a network call leaves no file |  |
| 6 | Status | ULTRA-MoCap: "blocked" | MISLEADING | minor | Open item 1 itself says the block looks intermittent (FC: one 200, one 403). Last known state is not "blocked" | not accessed in session 19; access intermittent |
| 7 | A / Open 2 | 10/30/50 % MVC = Tasks 1/2/3 and 7 sessions = 7 grasps per the dataset descriptor; report could not open the article | VERIFIED | minor | article opened here (HTTP 200): "10% MVC, 30% MVC, and 50% MVC, which corresponded to Task 1, Task 2, and Task 3"; "7 sessions (grasps)" (https://www.nature.com/articles/s41597-025-05733-y). Open item 2 is now closable |  |
| 8 | A | force trace placed with rate = len/duration; the documented force rate is not cited | MISLEADING | minor | descriptor Methods: "Force data was sampled at 200 Hz". Report never cites it; its fixed-rate sensitivity run uses 201 Hz, not 200 Hz (effect ~0.002 ln, immaterial). Median len/duration 201.00 is a file-length artefact | documented 200 Hz |
| 9 | A | force length: 196 files median 201.00 Hz [200.34-201.40]; 10 files 6052-6660 samples, up to 221.78 Hz; S5 D1 T3 plateau 8.68-18.33 s (rule) vs 9.57-20.23 s (201 Hz); r 0.869 vs 0.926; S4 D1 T3 6304, S5 D3 T3 6484 | VERIFIED | minor | own code `fc_r2_direct.py`: identical values; rates of the 10 listed in raw/fc_r2_direct.txt; plateau times via `fc_plateau_shift.py` |  |
| 10 | A | preprocessing (Butterworth-4 20-500 Hz causal, comb Q=10 / 41 samples, bad channel +-3 SD), 250 ms = 512-sample windows, min 38 windows, 298-319 channels per comparison | VERIFIED | minor | own pipeline from the text: per-file windows min 38 (excluding the QC-failed file); channels good in all files of both sides: min 298, max 319 (`fc_r2_misc2.py`) |  |
| 11 | A | rms_dlog = window-median per channel, ln difference, abs, channel-median, then task-mean (fix of r1 #14) | VERIFIED | minor | matches author code and my implementation; pooled median over my 48 variants 0.137-0.161 (report 0.144) |  |
| 12 | A | mmd2 = unbiased RBF (median heuristic), per-channel z with reference-side mean/SD (ddof 1), not per-window; no p-value (fix of r1 #15) | VERIFIED | minor | my `mmd2`/`zs(mode=ref)` reproduce 1.17-1.21; literal per-window z gives S6 rho 0.18, p 0.627, same as report |  |
| 13 | A | QC: S4_Day1_Session1_Task1_Trial1 excluded (256 force samples, 3.9 % nonzero EMG); 206 analysed; S4 Day-1 ref = Tasks 2-3 | VERIFIED | minor | own QC: n_force 256, nonzero 0.0393; Zenodo CRC equal so corrupt at source; 206 pass |  |
| 14 | A2 table | floor A 0.058 [0.038-0.144], MMD2 0.089, map_r 0.998, AUC 0.599; ref B 0.104 [0.039-0.184], MMD2 0.229, map_r 0.983; vs Day 1 0.144 [0.057-0.678], 1.202, 0.807; vs d-1 0.148, 1.041, 0.910 | VERIFIED | minor | exact from per_day.csv (own code); independent pipeline: floor A 0.049-0.072, B 0.102-0.116, vs Day 1 0.137-0.161, MMD2 1.17-1.21; map_r 0.802/0.907/0.997/0.986 (`fc_r2_mapr.py`). B MMD2 in my pipeline 0.29 vs 0.229 (r1 range 0.20-0.31) |  |
| 15 | A2 table / text | within-day AUC (floor A, B) "0.43-0.76", medians 0.599 / 0.591, so the AUC ceiling is not an autocorrelation artefact | MISLEADING | minor | own shrinkage-LDA, leave-one-task-out: floor A 0.42-0.73 (median 0.56-0.63); B 0.45-0.83 (200 Hz) / 0.45-0.86 (len rule), median 0.64. Medians fine; B upper end understated. Inference holds (vs Day 1 AUC min 0.90-0.94) | B AUC range up to ~0.83-0.86 |
| 16 | A2 table | S1-S3 / S4-S6 medians 0.117/0.221, MMD2 1.187/1.222, map_r 0.873/0.781 | VERIFIED | minor | recomputed from per_day.csv: identical |  |
| 17 | A2 per-subject | per-subject median rms_dlog, own floor A, own B, median/B, MMD2 median, 12 Spearman rho/p | VERIFIED | minor | recomputed from per_day.csv: all 6 rows identical (median/B 1.45/1.60/3.16/0.82/1.41/2.83) |  |
| 18 | Reading | ratios: 2.50x (0.144/0.058), 13.47x MMD2; 1.39x (0.144/0.104), 5.25x MMD2 (r1 #26, #27) | VERIFIED | minor | arithmetic exact: 2.499, 13.47, 1.390, 5.252 |  |
| 19 | Reading / Status | "only 1.4x the same-day reference" as the like-for-like comparison (r1 #55) | MISLEADING | minor | B is n=6, Day 1 only, spread 0.039-0.184; its median is the midpoint of 0.072 and 0.136 (using the 3rd/4th value gives 2.0x / 1.06x). Subject-cluster bootstrap 95 % CI of the ratio 0.97-2.30 (median 1.47). S1-S3 ratio 1.63x and S4-S6 1.57x, both above the pooled 1.39x. Disclosed as n=6, but no interval given. Status line also calls the vs-Day-1 value "day-to-day shift" (day-to-day is 0.148) | ~1.4x, interval 1.0-2.3x (n=6) |
| 20 | Reading | counts: <=pooled floor median 1; <=largest floor A 30; <= own floor A 8 (S2 D2,D4; S4 D2,D3,D4,D6,D7,D11); <= own B 9; MMD2 <= max floor A 4, <= max B 9 (r1 #25) | VERIFIED | major (fixed) | own code on per_day.csv: identical lists. FC pipeline variants 4-11 own floor (r1 8/60 agrees) |  |
| 21 | Reading | "S4 shows no day effect beyond its own repeat noise" (median 0.112 < floor A 0.144, B 0.136); headline "30/60 <= largest floor A" | MISLEADING | minor | S4's floor A and B rest on S4 D1 T3 (6304 force samples, reference plateau misplaced) and only 2 tasks. S4 floor A 0.1436 (rule) vs 0.1205 (201 Hz, author's own rerun) vs 0.087 (my 200 Hz). "<= largest floor A": 30 (rule) -> 22 (201 Hz, s19_analysis) -> 10 (my 200 Hz) / 23 (my len rule). Not in A3 text | S4 floor and the 30/60 count are force-rate dependent |
| 22 | Reading | subject-level median of medians 0.118 = 2.05x floor A, 1.14x B; no subject-level CI (r1 #54) | VERIFIED | minor | 0.1183; my variants 0.117-0.131 |  |
| 23 | Reading | MMD2 near ceiling; S1 graded 0.209-0.986, S2 partly graded 0.69-1.30 | VERIFIED | minor | S1 0.209-0.986, S2 0.691-1.295 from per_day.csv |  |
| 24 | Reading | S1-S4 0.105-0.122 = 11-13 % amplitude | VERIFIED | minor | exp(0.105)-1 = 11.1 %, exp(0.122)-1 = 13.0 % |  |
| 25 | Reading | S1/S3/S4 vs d-1 medians 0.132/0.155/0.126 vs 0.105/0.122/0.112; Spearman p 0.751/0.446/0.229 | VERIFIED | minor | recomputed exactly |  |
| 26 | Reading | SYNTHETIC power 0.14/0.44/0.94 (p<.05) and 0.03/0.12/0.59 (p<.05/12) at residual SD 0.0485 for rises 0.05/0.10/0.20 | VERIFIED | minor | SD (30-6 df) = 0.0485 reproduced. Own sims (20 000 each, 2 seeds): 0.15/0.435/0.93 and 0.024/0.11/0.575. Same low-power conclusion (r1: 0.18/0.49/0.96 at SD 0.045) |  |
| 27 | S6 | series 0.239...0.678; 3 of 9 steps down (days 3,5,10); first/last-three medians 0.239/0.564; task-median series; MMD2 series; gain_log series (fix of r1 #33) | VERIFIED | major (fixed) | exact from per_day.csv/per_task.csv; "rising but not monotonic" is correct |  |
| 28 | S6 | trend table: rho, p, Holm(12), Bonferroni(12) for S6 rms/mmd2 mean, S6 rms/mmd2 median, S2, S5; Kendall 0.644 p 0.0091 | VERIFIED | minor | recomputed exactly (S6 rms mean 0.0038 -> 0.0458; median 0.0061 -> 0.0732; S6 mmd2 median 0.0158 -> 0.1738/0.1896) |  |
| 29 | S6 | "Holm and Bonferroni over all 12 tests run"; S6 "borderline after correction" (Holm 0.046) | MISLEADING | minor | 24 trend tests were run (12 per aggregation, task-mean and task-median): Holm(24) 0.091 (S6 rms, mean) and 0.134 (median). Pipeline detail flips it: my primary (200 Hz, longest run) Holm(12) 0.042 for rms and 0.0098 for MMD2 (author 0.046); at 201 Hz the author's MMD2 Holm is 0.027. "Not established" (Open 3) is right; "borderline" is generous | not significant once aggregation choice is counted (0.09) |
| 30 | S6 amplitude | 2.8x = exp(1.0229), single largest task row (D11 T2, force ratio 1.107); subject-day 0.6767 -> 1.967x (r1 #35) | VERIFIED | minor | exact: per-task 0.4441/1.0229/0.563, mean 0.6767, exp 1.967; ratio 0.2896/0.2615 = 1.107 |  |
| 31 | force | 17/170 rows differ >10 % (all S6 T1-T2, ratios 1.107-1.386); S6 matched n=13 = 10 x Task 3 + D4T2, D10T1, D10T2, median 0.377 (all 30: 0.302); S1-S5 within 10 % (r1 #41) | VERIFIED | minor | recomputed from per_task.csv: 17/170, 1.107-1.386, matched list identical, medians 0.3774/0.3024, max |ratio-1| outside S6 0.064 |  |
| 32 | force/session | Session 2: MVC 7.25-8.97 vs 28.17-31.60 (ratio 3.63), rms_dlog 0.679 [0.587-0.737] n=3; plateau force 0.10/0.30/0.49 | VERIFIED | minor | own: MVC identical, ratio of medians 3.632; rms_dlog 0.679 [0.587,0.737]; plateau force medians 0.0998/0.296/0.489 |  |
| 33 | A3-1 | 201 Hz sensitivity values (floor A 0.062, B 0.107, vs D1 0.145, d2d 0.148, subject-level 0.117, per-subject medians, counts 8 vs 7 and 9 vs 12, Holm 0.042/0.073, D11 1.964) | VERIFIED | minor | author rerun in scratch is identical; independent 200 Hz/len variants agree in direction |  |
| 34 | A3-1 / CHANGELOG #12 | force-rate defect "is small"; "moves S5's median by 0.011 and nothing else materially"; "counts and Holm change by at most a few units" | MISLEADING | minor | author's own force_rate_compare/s19_analysis: S4 floor A -16 % (0.1436 -> 0.1205); S5 B +17 % (0.184 -> 0.216, S5 median/B 1.41 -> 1.14); <= own B 9 -> 12; <= largest floor A 30 -> 22; S6 MMD2 Holm 0.046 -> 0.027. Direction of conclusions survives; "nothing else materially" does not | several secondary numbers move 15-35 %; primary run keeps the defective rule |
| 35 | A3-2 | MMD2 kernel/z grid: bw 0.5/1/2 ref z 1.336/1.202/0.473; ratios 4.7x-50.7x vs floor A, 1.8x-10.0x vs B; S6 rho 0.82 / 0.18 / 0.82 / 0.79 | VERIFIED | minor | author rerun identical; my grid (12 settings) 6.1x-47.8x vs A, 1.9x-10.0x vs B; per-window z S6 rho 0.18 p 0.627 exactly |  |
| 36 | B | SYNTHETIC table: 130/130; median 77.40 / 77.53; IQR 18.15 / 19.44; p5/p95; share 0.754; error -4.19 / -4.11 ms; gate 68.67; realised true lead mean 82.75, median 82.31, range 43.31-125.36 (r1 #47) | VERIFIED | minor | own run of repo MinJerkSource/SyntheticSource + Harness (seed 18, 13x1x10): identical to 2 decimals; my cluster-bootstrap CI 72.00-82.84 / 71.85-82.59 vs 71.94-82.84 / 71.69-82.48 (seed-dependent) |  |
| 37 | B | npz loader md5 5d4346002c527bb70ad0db7c3851f4e9; detector reads ~4 ms short, consistent with README lateness | VERIFIED | minor | md5 equal to r1 and author rerun; README.md line 163 "-3.927 ms lateness" |  |
| 38 | B / status | no real ULTRA-MoCap latency number anywhere; everything labelled SYNTHETIC | VERIFIED | minor | report, DONE.txt, CHANGELOG checked |  |
| 39 | Repro | primary run reproduces session 18 per_day/per_task byte for byte (minus trial1_vs_trial2 rows); outputs reproduce from scripts | VERIFIED | minor | unmodified author scripts in scratch copy: per_day, per_task, summary, tables, s19_analysis, sensitivity, force_rate_compare, ultra summaries all identical (diff -rq); my own extractor+analysis rerun twice gave identical JSON |  |
| 40 | CHANGELOG/DONE | all 58 round-1 rows answered; DONE.txt consistent with report | VERIFIED | minor | 58 rows present; DONE.txt values match report except it repeats the "small" wording of the A3-1 row |  |

## Round-1 flag status (18 flags = 6 WRONG + 9 MISLEADING + 3 UNVERIFIABLE; the majors #25, #33, #55 are among them)
| flag | status in revised report | note |
|---|---|---|
| #25 major | FIXED | claim withdrawn; counts exact (8/60 own floor, 1/60, 30/60, 9/60 own B). Residual: 30/60 and S4 reading force-rate dependent (new row) |
| #33 major | FIXED | series exact, "rising but not monotonic", Holm 0.046/0.073 exact. Residual: "12 tests" undercounts the family; "borderline" generous |
| #55 major | FIXED | ref B added (0.104; 1.39x; MMD2 5.25x; n=6, Day 1 only; Trial 2 CRC 18/18 verified). Residual: 1.39x stated without interval (0.97-2.3) |
| #6 | FIXED | wording attributes 403 to session 18 and intermittency to FC; "blocked" in status line still too strong |
| #8 | FIXED | 9.12 GB (8.50 GiB), 9.95 GB total verified |
| #12 | FIXED | rule, 201.00 Hz, 10 long files, plateau shifts, r 0.869/0.926 all verified. Primary run keeps the defect by design; "small" is overstated |
| #14 | FIXED | window-median then channel-median then task-mean matches code |
| #15 | FIXED | reference-side per-channel z, ddof 1; per-window z S6 rho 0.18 p 0.627 verified |
| #27 | FIXED | x13.47 labelled primary kernel; grid ranges verified |
| #35 | FIXED | 2.78x single row vs 1.967x subject-day, computation exact |
| #36 | FIXED | same as #15 |
| #41 | FIXED | n=13 = 10 x Task 3 + D4T2, D10T1, D10T2; median 0.377 |
| #45 | FIXED | wording now documented fact; primary source verified here (report's "could not open" is stale) |
| #47 | FIXED | nominal 80, realised mean 82.75 ms verified |
| #51 | FIXED | 6 subjects; Trial 2 used |
| #52 | FIXED | round-1 table dropped |
| #54 | FIXED | n=60 = 6 x 10 stated; subject-level 0.118; no CI at n=6 |
| #58 | FIXED | wall-clock claim removed |

All 18 are fixed in text and numbers. All three majors keep a minor residual (see the table rows on reference B precision, S4/30-of-60, and the S6 test family).

## Overall verdict
**PASS WITH UNVERIFIED ITEMS.** 40 rows: 32 VERIFIED, 0 WRONG, 7 MISLEADING, 1 UNVERIFIABLE. Severity of non-verified rows: 0 critical, 0 major, 8 minor. All 18 round-1 flags (6 WRONG, 9 MISLEADING, 3 UNVERIFIABLE; majors #25, #33, #55) are fixed in text and numbers; none reopened. No new WRONG. Core numbers reproduce exactly from unmodified author scripts and from my own code.

## Inputs, method, provenance
Inputs (read-only): `/workspace/claude_sessions/19_s18-report-fixes/` REPORT_revised.md sha256 828d51b443a48e8e4e66f87af4140deda260f0f1de276afd7a12068b27566585, CHANGELOG.md sha256 449fd4fa19faa160f5e08fb958623ee366aa07a3504f140fbfeeb6dc828e81e7, DONE.txt sha256 ecb471ec319a40102b6b87fae54e5d91f77a53bc8badc70b70f607acf48b33b9 (unchanged during the check; scratch copy in `src/s19`). Data: `/workspace/datasets/cemhsey` (read-only). Round 1: `/workspace/fc_check/s18_r1/S18_r1_verdict.md` (58 rows). Times KST (UTC+9).

Method: code first for every number (own feature extractor `fc_s18_features.py` and analysis `fc_s18_analysis.py` with 200 Hz and len/duration force rates, 48-variant sweep, rerun twice: JSON byte-identical; own direct data checks, power sim, map_r, AUC, synthetic onset run, Zenodo central-directory CRC); author scripts run only afterwards, unmodified, in a scratch copy (`scratch/author_tree`) and diffed against the shipped results: identical. Primary sources opened: Zenodo records, Zenodo zip central directories, Sci Data descriptor, GitHub API. Note: one of my runs wrote bytecode into the ignored `__pycache__` of session 18's clone; I deleted those files, `git status` is clean.



## Top 3 problems
1. **The like-for-like noise comparison is thinner than its headline.** "Only 1.4x reference B" is a point estimate from n=6, Day 1 only (CI of the ratio about 0.97-2.3; 2.0x or 1.06x if one picks the 3rd or 4th B value). S4's floor A and B, and the "30 of 60 at or below the largest floor" count, depend on a force-rate defect the primary run keeps (30 -> 22 at 201 Hz; 10-23 in my pipelines).
2. **"Force-rate defect is small" is overstated.** The author's own comparison moves S4 floor A by 16 %, S5 reference B by 17 %, the own-B count 9 -> 12 and the largest-floor count 30 -> 22. The descriptor states a 200 Hz force rate, which the report never uses or cites.
3. **S6 "borderline after correction" undercounts the test family.** 24 trend tests were run (two aggregations): Holm 0.091. It flips with pipeline details (my primary 0.042 rms, 0.0098 MMD2; task-median 0.073). The report's own conclusion ("not established") is right; the word "borderline" is generous.

Other notes: Open item 2 (descriptor wording) is now verified and can be closed. Nothing was posted or changed outside `/workspace/fc_check/s18_r2/`. No round 3 is needed unless the author wants the three minor wording items above fixed.

## Appendix: check scripts (all under /workspace/fc_check/s18_r2/)

### fc_s18_features.py
```python
"""FC independent feature extraction for CEMHSEY (written from REPORT.md method text, not from author code).
Per file: QC stats; preprocessing (Butterworth-4 20-500 Hz, 50 Hz harmonic notches Q=10, bad channels mean+-3SD of raw RMS);
plateau = 0.25 s moving-average force >= 0.8*p95; 250 ms non-overlapping EMG windows inside plateau;
per-window per-channel RMS for two filter variants (causal lfilter like PreProcess.m = 'c', zero-phase = 'z').
Read-only on the data."""
import numpy as np, scipy.io as sio, scipy.signal as ss, sys, os, re, json, glob
from concurrent.futures import ProcessPoolExecutor
FS, WIN = 2048.0, 0.25
FSF_MODE = os.environ.get("FC_FSF", "200")  # "200" (fixed Hz) or "len" (len(force)/EMG duration, author rule)
BASE = "/workspace/datasets/cemhsey/raw-data"; OUT = os.environ.get("FC_OUT", "/workspace/fc_check/s18_r2/scratch/feat")
def filters():
    sos = ss.butter(4, [20, 500], btype="bandpass", fs=FS, output="sos")
    notches = [ss.iirnotch(f, 10, fs=FS) for f in range(50, 501, 50)]
    return sos, notches
def proc(path):
    name = os.path.basename(path)[:-4]; out = f"{OUT}/{name}.npz"
    if os.path.exists(out): return name, "cached"
    d = sio.loadmat(path, squeeze_me=True); emg = np.asarray(d["data_sEMG"], float); force = np.asarray(d["data_force"], float).ravel()
    mvc = float(d["MVC"])
    FSF = len(force) / (emg.shape[1] / FS) if FSF_MODE == "len" else float(FSF_MODE)
    qc = dict(n_force=len(force), nonzero_emg_frac=float(np.mean(emg != 0)), emg_shape=list(emg.shape),
              finite=bool(np.isfinite(emg).all() and np.isfinite(force).all()), mvc=mvc, fsf=FSF)
    raw_rms = np.sqrt(np.mean(emg ** 2, axis=1)); nz = raw_rms[raw_rms != 0]
    m, s = nz.mean(), nz.std(ddof=1)
    good = (raw_rms != 0) & (raw_rms <= m + 3 * s) & (raw_rms > max(m - 3 * s, 0))
    sos, notches = filters(); res = {}
    for tag in ("c", "z"):
        if tag == "c":
            y = ss.sosfilt(sos, emg, axis=1)
            for b, a in notches: y = ss.lfilter(b, a, y, axis=1)
        else:
            y = ss.sosfiltfilt(sos, emg, axis=1)
            for b, a in notches: y = ss.filtfilt(b, a, y, axis=1)
        res[tag] = y
    # force plateau
    k = int(round(WIN * FSF)); fsm = np.convolve(force, np.ones(k) / k, mode="same")
    thr = 0.8 * np.percentile(fsm, 95); pl = fsm >= thr
    # longest contiguous run (sensitivity) and all-samples (literal)
    idx = np.flatnonzero(pl); runs = np.split(idx, np.flatnonzero(np.diff(idx) > 1) + 1) if idx.size else [idx]
    lr = max(runs, key=len) if idx.size else idx
    wl = int(round(WIN * FS)); nwin_total = emg.shape[1] // wl
    def wins(mask_f):
        sel = []
        for w in range(nwin_total):
            t0, t1 = w * wl / FS, (w + 1) * wl / FS
            i0, i1 = int(np.floor(t0 * FSF)), int(np.ceil(t1 * FSF))
            if i1 <= len(mask_f) and mask_f[i0:i1].all(): sel.append(w)
        return np.array(sel, int)
    lrmask = np.zeros_like(pl); lrmask[lr] = True
    W_all, W_lr = wins(pl), wins(lrmask)
    def wrms(y, W): return np.stack([np.sqrt(np.mean(y[:, w * wl:(w + 1) * wl] ** 2, axis=1)) for w in W], 0) if len(W) else np.zeros((0, emg.shape[0]))
    np.savez_compressed(out, good=good, raw_rms=raw_rms, W_all=W_all, W_lr=W_lr,
                        wr_c=wrms(res["c"], W_all), wr_z=wrms(res["z"], W_all), wr_c_lr=wrms(res["c"], W_lr),
                        force_pl_mean=float(force[pl].mean()) if pl.any() else np.nan, force_p95=float(np.percentile(fsm, 95)),
                        force_lr_mean=float(force[lr].mean()) if lr.size else np.nan, qc=json.dumps(qc))
    return name, f"ok nwin={len(W_all)} lr={len(W_lr)} good={good.sum()} nforce={len(force)}"
if __name__ == "__main__":
    if len(sys.argv) > 2:
        assert os.environ.get("FC_OUT") == sys.argv[2], "set FC_OUT=<outdir> too"; os.makedirs(sys.argv[2], exist_ok=True)
        files = sorted(glob.glob(f"{sys.argv[1]}/*.mat") + glob.glob(f"{sys.argv[1]}/S*/*.mat"))
    else:
        files = sorted(glob.glob(f"{BASE}/S*/*.mat"))
    with ProcessPoolExecutor(3) as ex:
        for n, r in ex.map(proc, files): print(n, r, flush=True)
```

### fc_s18_analysis.py
```python
"""FC independent analysis of CEMHSEY drift claims (session 18 REPORT.md A2). Uses features from fc_s18_features.py.
Definitions implemented from the REPORT text (literal reading = PRIMARY), with a sensitivity sweep over ambiguous choices.
Outputs JSON + text to fc_out/."""
import numpy as np, glob, os, re, json, itertools, sys
from scipy import stats
from sklearn.discriminant_analysis import LinearDiscriminantAnalysis
from sklearn.metrics import roc_auc_score
FEAT = os.environ.get("FC_FEAT", "/workspace/fc_check/s18_r2/scratch/feat"); T2 = os.environ.get("FC_T2", "/workspace/fc_check/s18_r2/scratch/feat_trial2")
OUT = os.environ.get("FC_OUTDIR", "/workspace/fc_check/s18_r2/fc_out"); os.makedirs(OUT, exist_ok=True)
rx = re.compile(r"S(\d+)_Day(\d+)_Session(\d+)_Task(\d+)_Trial(\d+)")
def load(d):
    F = {}
    for p in sorted(glob.glob(f"{d}/*.npz")):
        s, day, ses, task, tr = map(int, rx.search(p).groups()); z = np.load(p)
        F[(s, day, ses, task, tr)] = {k: z[k] for k in z.files}; F[(s, day, ses, task, tr)]["qc"] = json.loads(str(z["qc"]))
    return F
F = load(FEAT); F2 = load(T2) if os.path.isdir(T2) else {}
R = {"n_files": len(F)}
# ---------- (1) QC ----------
qc = {"%d_%d_%d_%d_%d" % k: v["qc"] for k, v in F.items()}
bad = [k for k, q in qc.items() if q["n_force"] < 3000 or q["nonzero_emg_frac"] < 0.5 or not q["finite"] or q["emg_shape"] != [320, 61500]]
R["force_len_outside_6016_6048"] = {k: q["n_force"] for k, q in qc.items() if not (6016 <= q["n_force"] <= 6048)}
R["nonzero_frac_range_kept"] = [min(q["nonzero_emg_frac"] for k, q in qc.items() if k not in bad), max(q["nonzero_emg_frac"] for k, q in qc.items() if k not in bad)]
R["qc_flagged"] = {k: qc[k] for k in bad}
R["files_per_subject"] = {s: sum(1 for k in F if k[0] == s) for s in range(1, 7)}
R["files_per_subject_session1"] = {s: sum(1 for k in F if k[0] == s and k[2] == 1) for s in range(1, 7)}
R["days_per_subject_s1"] = {s: {d: sorted(k[3] for k in F if k[0] == s and k[1] == d and k[2] == 1) for d in range(1, 12)} for s in range(1, 7)}
R["n_force_range_ok_files"] = [min(q["n_force"] for k, q in qc.items() if k not in bad), max(q["n_force"] for k, q in qc.items() if k not in bad)]
R["nonzero_frac_min_ok_files"] = min(q["nonzero_emg_frac"] for k, q in qc.items() if k not in bad)
EXCL = {tuple(map(int, k.split("_"))) for k in bad}
R["n_analysed_session1"] = sum(1 for k in F if k[2] == 1 and k not in EXCL)
R["n_analysed_all"] = sum(1 for k in F if k not in EXCL)
# ---------- metric primitives ----------
def file_rms(wr, agg):  # wr: windows x channels
    return np.sqrt(np.mean(wr ** 2, 0)) if agg == "rms" else np.median(wr, 0)
def rms_dlog(a, b): return float(np.median(np.abs(np.log(a / b))))
def gain_log(a, b): return float(np.median(np.log(a / b)))
def zs(X, Y, mode):
    if mode == "window":
        f = lambda Z: (Z - Z.mean(1, keepdims=True)) / Z.std(1, keepdims=True)
        return f(X), f(Y)
    if mode == "ref":  # per channel, reference-side (X) mean and SD, ddof 1 (revised report's stated definition)
        m, s = X.mean(0), X.std(0, ddof=1) + 1e-9
        return (X - m) / s, (Y - m) / s
    if mode == "feature":
        P = np.vstack([X, Y]); m, s = P.mean(0), P.std(0); s[s == 0] = 1
        return (X - m) / s, (Y - m) / s
    return X, Y
def mmd2(X, Y, bw=1.0, unbiased=True):
    P = np.vstack([X, Y]); D = ((P[:, None, :] - P[None, :, :]) ** 2).sum(-1)
    med = np.median(D[np.triu_indices(len(P), 1)]); g = 1.0 / (2 * (bw ** 2) * (med / 2)) if False else 1.0 / ((bw ** 2) * med)
    K = np.exp(-g * D); n, m = len(X), len(Y); Kxx, Kyy, Kxy = K[:n, :n], K[n:, n:], K[:n, n:]
    if unbiased:
        return float((Kxx.sum() - np.trace(Kxx)) / (n * (n - 1)) + (Kyy.sum() - np.trace(Kyy)) / (m * (m - 1)) - 2 * Kxy.mean())
    return float(Kxx.mean() + Kyy.mean() - 2 * Kxy.mean())
# NOTE bandwidth: k(x,y)=exp(-||x-y||^2 / (bw^2 * median(||x-y||^2)))  i.e. 2*sigma^2 = median squared distance (median heuristic)
def auc_lto(ref, cur, pooled=True):
    """ref, cur: dict task -> windows x features. Leave-one-task-out shrinkage LDA."""
    tasks = sorted(set(ref) & set(cur)); scores, labels, fold = [], [], []
    if len(tasks) < 2: return np.nan
    for t in tasks:
        tr = [u for u in tasks if u != t]
        Xtr = np.vstack([ref[u] for u in tr] + [cur[u] for u in tr]); ytr = np.r_[[0] * sum(len(ref[u]) for u in tr), [1] * sum(len(cur[u]) for u in tr)]
        clf = LinearDiscriminantAnalysis(solver="lsqr", shrinkage="auto").fit(Xtr, ytr)
        Xte = np.vstack([ref[t], cur[t]]); yte = np.r_[[0] * len(ref[t]), [1] * len(cur[t])]; s = clf.decision_function(Xte)
        scores.append(s); labels.append(yte); fold.append(roc_auc_score(yte, s))
    return float(roc_auc_score(np.concatenate(labels), np.concatenate(scores))) if pooled else float(np.mean(fold))
# ---------- comparison engine ----------
def wr_key(V): return {"c": "wr_c", "z": "wr_z", "c_lr": "wr_c_lr"}[V["filt"]]
def chans(keys, V):
    g = np.ones(320, bool)
    for k in keys: g &= F[k]["good"]
    return g
def compare(s, dA, dB, V, sesA=1, sesB=1):
    """returns dict of metrics for subject s, day dA (cur) vs dB (ref); per task then aggregated over tasks."""
    tA = {k[3]: k for k in F if k[0] == s and k[1] == dA and k[2] == sesA and k[4] == 1 and k not in EXCL}
    tB = {k[3]: k for k in F if k[0] == s and k[1] == dB and k[2] == sesB and k[4] == 1 and k not in EXCL}
    tasks = sorted(set(tA) & set(tB))
    if V["chan"] == "all_both_days": g = chans([tA[t] for t in tA] + [tB[t] for t in tB], V)
    per = {}; feats_ref, feats_cur = {}, {}
    for t in tasks:
        if V["chan"] == "pair": g = chans([tA[t], tB[t]], V)
        A, B = F[tA[t]][wr_key(V)][:, g], F[tB[t]][wr_key(V)][:, g]
        a, b = file_rms(A, V["agg"]), file_rms(B, V["agg"])
        X, Y = zs(np.log(B), np.log(A), V["z"])
        per[t] = dict(rms_dlog=rms_dlog(a, b), gain_log=gain_log(a, b), mmd2=mmd2(X, Y, V["bw"], V["unb"]), n_ch=int(g.sum()),
                      force_ratio=float(F[tA[t]]["force_pl_mean"] / F[tB[t]]["force_pl_mean"]))
        feats_ref[t], feats_cur[t] = np.log(B), np.log(A)
    agg = np.median if V["task_agg"] == "median" else np.mean
    out = {m: float(agg([per[t][m] for t in tasks])) for m in ("rms_dlog", "gain_log", "mmd2")}
    out["auc"] = auc_lto(feats_ref, feats_cur) if V.get("do_auc") else np.nan
    out["tasks"] = tasks; out["per_task"] = per
    return out
def halves(s, V, src=None):
    """noise floor: first vs second half of the plateau windows of the same Day-1 Session-1 Trial-1 file, per task."""
    ks = {k[3]: k for k in F if k[0] == s and k[1] == 1 and k[2] == 1 and k[4] == 1 and k not in EXCL}
    per = {}; fr, fc = {}, {}
    gall = chans(list(ks.values()), V)
    for t, k in sorted(ks.items()):
        g = F[k]["good"] if V["chan"] == "pair" else gall
        W = F[k][wr_key(V)][:, g]; h = len(W) // 2; A, B = W[:h], W[h:2 * h]
        a, b = file_rms(A, V["agg"]), file_rms(B, V["agg"]); X, Y = zs(np.log(A), np.log(B), V["z"])
        per[t] = dict(rms_dlog=rms_dlog(b, a), mmd2=mmd2(X, Y, V["bw"], V["unb"])); fr[t], fc[t] = np.log(A), np.log(B)
    agg = np.median if V["task_agg"] == "median" else np.mean
    out = {m: float(agg([per[t][m] for t in per])) for m in ("rms_dlog", "mmd2")}
    out["auc"] = auc_lto(fr, fc) if V.get("do_auc") else np.nan; out["per_task"] = per
    return out
def trial12(s, V):
    """same-day same-placement trial-to-trial reference: Day1 S1 Trial1 vs Trial2 (FC-fetched Trial 2)."""
    per = {}
    for t in (1, 2, 3):
        k1 = (s, 1, 1, t, 1); k2 = (s, 1, 1, t, 2)
        if k1 not in F or k1 in EXCL or k2 not in F2: continue
        g = F[k1]["good"] & F2[k2]["good"]
        A, B = F2[k2][wr_key(V)][:, g], F[k1][wr_key(V)][:, g]
        a, b = file_rms(A, V["agg"]), file_rms(B, V["agg"]); X, Y = zs(np.log(B), np.log(A), V["z"])
        per[t] = dict(rms_dlog=rms_dlog(a, b), mmd2=mmd2(X, Y, V["bw"], V["unb"]), force_ratio=float(F2[k2]["force_pl_mean"] / F[k1]["force_pl_mean"]))
    if not per: return None
    agg = np.median if V["task_agg"] == "median" else np.mean
    return {m: float(agg([per[t][m] for t in per])) for m in ("rms_dlog", "mmd2")} | {"per_task": per}
def summ(x): x = np.asarray(x, float); return dict(n=int(len(x)), median=float(np.median(x)), min=float(x.min()), max=float(x.max()))
def run(V, label):
    res = {"V": V, "vs_day1": {}, "vs_prev": {}, "floor": {}, "trial12": {}}
    for s in range(1, 7):
        res["floor"][s] = halves(s, V)
        t12 = trial12(s, V) if F2 else None
        if t12: res["trial12"][s] = t12
        for d in range(2, 12):
            res["vs_day1"][(s, d)] = compare(s, d, 1, V); res["vs_prev"][(s, d)] = compare(s, d, d - 1, V)
    S = {}
    for kind in ("vs_day1", "vs_prev"):
        for m in ("rms_dlog", "mmd2", "auc"):
            vals = [v[m] for v in res[kind].values()]
            if not np.all(np.isnan(vals)): S[f"{kind}_{m}"] = summ(vals)
        for grp, ss in (("S1-S3", (1, 2, 3)), ("S4-S6", (4, 5, 6))):
            for m in ("rms_dlog", "mmd2"):
                S[f"{kind}_{grp}_{m}"] = summ([v[m] for k, v in res[kind].items() if k[0] in ss])
    for m in ("rms_dlog", "mmd2", "auc"):
        vals = [res["floor"][s][m] for s in range(1, 7)]
        if not np.all(np.isnan(vals)): S[f"floor_{m}"] = summ(vals)
    if res["trial12"]:
        for m in ("rms_dlog", "mmd2"): S[f"trial12_{m}"] = summ([res["trial12"][s][m] for s in res["trial12"]])
    S["per_subject"] = {}
    for s in range(1, 7):
        days = list(range(2, 12)); r = [res["vs_day1"][(s, d)]["rms_dlog"] for d in days]; mm = [res["vs_day1"][(s, d)]["mmd2"] for d in days]
        S["per_subject"][s] = dict(median_rms_dlog=float(np.median(r)), median_mmd2=float(np.median(mm)), floor_rms_dlog=res["floor"][s]["rms_dlog"],
                                   n_days_le_own_floor=int(sum(x <= res["floor"][s]["rms_dlog"] for x in r)), rms_series=[round(x, 4) for x in r], mmd2_series=[round(x, 4) for x in mm])
    allv = [v["rms_dlog"] for v in res["vs_day1"].values()]
    S["n_subjectdays_le_pooled_floor_median"] = int(sum(x <= S["floor_rms_dlog"]["median"] for x in allv))
    S["n_subjectdays_le_floor_max"] = int(sum(x <= S["floor_rms_dlog"]["max"] for x in allv))
    if res["trial12"]:
        S["n_subjectdays_le_own_trial12"] = int(sum(x <= res["trial12"][s]["rms_dlog"] for s in res["trial12"] for x in S["per_subject"][s]["rms_series"]))
        S["trial12_per_subject_rms_dlog"] = {s: res["trial12"][s]["rms_dlog"] for s in res["trial12"]}
        S["floor_per_subject_rms_dlog"] = {s: res["floor"][s]["rms_dlog"] for s in range(1, 7)}
    S["subject_level_median_of_medians_rms_dlog"] = float(np.median([S["per_subject"][s]["median_rms_dlog"] for s in range(1, 7)]))
    return res, S
def trend(series_by_subject):
    """Spearman (asymptotic + permutation) and Mann-Kendall vs day 2..11 for each subject."""
    rng = np.random.default_rng(18); out = {}; days = np.arange(2, 12)
    for s, y in series_by_subject.items():
        y = np.asarray(y); rho, p = stats.spearmanr(days, y)
        perm = np.array([stats.spearmanr(days, rng.permutation(y))[0] for _ in range(20000)]); pp = float((np.sum(np.abs(perm) >= abs(rho) - 1e-12) + 1) / (len(perm) + 1))
        tau, ptau = stats.kendalltau(days, y)  # Mann-Kendall S-test == Kendall tau vs time (no ties in time)
        out[s] = dict(rho=float(rho), p_asym=float(p), p_perm=pp, mk_tau=float(tau), mk_p=float(ptau))
    return out
def holm(ps):
    idx = np.argsort(ps); m = len(ps); adj = np.empty(m); run = 0
    for r, i in enumerate(idx): run = max(run, min(1, (m - r) * ps[i])); adj[i] = run
    return adj
if __name__ == "__main__":
    PRIMARY = dict(filt="c_lr", agg="median", chan="all_both_days", z="ref", bw=1.0, unb=True, task_agg="mean", do_auc=True)  # r2: revised-report definitions
    res, S = run(PRIMARY, "primary"); R["primary"] = S
    # force ratio rows vs day 1
    fr = [(s, d, t, v["force_ratio"]) for (s, d), c in res["vs_day1"].items() for t, v in c["per_task"].items()]
    dev = np.array([abs(x[3] - 1) for x in fr])
    R["force"] = dict(n_rows=len(fr), n_gt10=int((dev > 0.10).sum()), rows_gt10=[(s, d, t, round(r, 3)) for s, d, t, r in fr if abs(r - 1) > 0.10],
                      median_absdev=float(np.median(dev)), max_absdev=float(dev.max()),
                      s6_day1_force={t: float(F[(6, 1, 1, t, 1)]["force_pl_mean"]) for t in (1, 2, 3)},
                      s6_matched_rows_median_rms_dlog=float(np.median([v["rms_dlog"] for (s, d), c in res["vs_day1"].items() if s == 6 for t, v in c["per_task"].items() if abs(v["force_ratio"] - 1) <= 0.10])),
                      s6_matched_rows=[(d, t) for (s, d), c in res["vs_day1"].items() if s == 6 for t, v in c["per_task"].items() if abs(v["force_ratio"] - 1) <= 0.10],
                      s6_day11_task2=res["vs_day1"][(6, 11)]["per_task"][2])
    # trends
    tr_r = trend({s: S["per_subject"][s]["rms_series"] for s in range(1, 7)}); tr_m = trend({s: S["per_subject"][s]["mmd2_series"] for s in range(1, 7)})
    ps = np.array([tr_r[s]["p_asym"] for s in range(1, 7)] + [tr_m[s]["p_asym"] for s in range(1, 7)])
    R["trend"] = dict(rms=tr_r, mmd2=tr_m, holm12=dict(zip([f"S{s}_rms" for s in range(1, 7)] + [f"S{s}_mmd2" for s in range(1, 7)], holm(ps).round(4).tolist())),
                      bonf12=(np.minimum(ps * 12, 1)).round(4).tolist(), holm6_rms=holm(ps[:6]).round(4).tolist(),
                      crit_rho_n10={str(a): float(next(r for r in np.arange(0.30, 1.0, 0.0005) if 2 * stats.t.sf(r * np.sqrt(8 / (1 - r * r)), 8) < a)) for a in (0.05, 0.05 / 6, 0.05 / 12)})
    # power: true linear trend with day-to-day noise matched to S1/S3/S4 detrended residual SD
    rng = np.random.default_rng(7); days = np.arange(2, 12); pw = {}
    resid = np.concatenate([np.asarray(S["per_subject"][s]["rms_series"]) - np.polyval(np.polyfit(days, S["per_subject"][s]["rms_series"], 1), days) for s in (1, 3, 4)])
    sd = float(resid.std(ddof=1))
    for slope_total in (0.05, 0.1, 0.2, 0.4):  # total rise in rms_dlog over days 2-11
        hits = 0
        for _ in range(4000):
            y = slope_total * (days - 2) / 9 + rng.normal(0, sd, 10); hits += stats.spearmanr(days, y)[1] < 0.05
        pw[slope_total] = hits / 4000
    R["power"] = dict(resid_sd=sd, power_at_alpha05_by_total_rise=pw)
    # sensitivity sweep (no AUC except where noted)
    sweep = {}
    for filt, agg, chan, z, bw, unb, ta in itertools.product(("c", "z", "c_lr"), ("rms", "median"), ("all_both_days",), ("ref", "window", "feature", "none"), (1.0,), (True,), ("median", "mean")):
        V = dict(filt=filt, agg=agg, chan=chan, z=z, bw=bw, unb=unb, task_agg=ta, do_auc=False)
        _, s2 = run(V, "sw")
        sweep["|".join(map(str, V.values()))] = {k: s2[k] for k in ("vs_day1_rms_dlog", "vs_day1_mmd2", "floor_rms_dlog", "floor_mmd2", "trial12_rms_dlog", "trial12_mmd2", "vs_prev_rms_dlog", "vs_prev_mmd2", "n_subjectdays_le_own_trial12", "n_subjectdays_le_floor_max", "subject_level_median_of_medians_rms_dlog")} | {"S6": s2["per_subject"][6]["median_rms_dlog"], "le_own_floor": sum(s2["per_subject"][s]["n_days_le_own_floor"] for s in range(1, 7)), "medians": [round(s2["per_subject"][s]["median_rms_dlog"], 4) for s in range(1, 7)]}
    for z in ("ref", "window", "feature", "none"):
        for bw in (0.5, 1.0, 2.0):
            V = dict(PRIMARY, z=z, bw=bw, do_auc=False); res2, s2 = run(V, "bw")
            days = np.arange(2, 12); y6 = [res2["vs_day1"][(6, d)]["mmd2"] for d in days]
            sweep[f"kernel|z={z}|bw={bw}"] = {k: s2[k] for k in ("vs_day1_mmd2", "floor_mmd2", "trial12_mmd2")} | {"S6_spearman_mmd2": list(map(float, stats.spearmanr(days, y6)))}
    V = dict(PRIMARY, unb=False, do_auc=False); _, s2 = run(V, "biased"); sweep["biased_bw1"] = {k: s2[k] for k in ("vs_day1_mmd2", "floor_mmd2")}
    R["sweep"] = sweep
    # AUC alternative: mean of fold AUCs; and z-scored features
    def auc_alt(pooled):
        vals = []
        for s in range(1, 7):
            for d in range(2, 12):
                tA = {k[3]: k for k in F if k[0] == s and k[1] == d and k[2] == 1 and k[4] == 1 and k not in EXCL}
                tB = {k[3]: k for k in F if k[0] == s and k[1] == 1 and k[2] == 1 and k[4] == 1 and k not in EXCL}
                g = chans(list(tA.values()) + list(tB.values()), PRIMARY)
                vals.append(auc_lto({t: np.log(F[tB[t]][wr_key(PRIMARY)][:, g]) for t in tB if t in tA}, {t: np.log(F[tA[t]][wr_key(PRIMARY)][:, g]) for t in tA if t in tB}, pooled))
        return summ(vals)
    R["auc_mean_of_folds"] = auc_alt(False)
    json.dump(R, open(f"{OUT}/fc_results.json", "w"), indent=1, default=lambda o: o.tolist() if hasattr(o, "tolist") else str(o))
    # per subject-day primary table
    with open(f"{OUT}/fc_per_subjectday.csv", "w") as fh:
        fh.write("subject,kind,day,tasks,rms_dlog,gain_log,mmd2,auc\n")
        for kind in ("vs_day1", "vs_prev"):
            for (s, d), v in sorted(res[kind].items()):
                fh.write(f"{s},{kind},{d},{''.join(map(str, v['tasks']))},{v['rms_dlog']:.6f},{v['gain_log']:.6f},{v['mmd2']:.6f},{v['auc']:.6f}\n")
        for s in range(1, 7):
            v = res["floor"][s]; fh.write(f"{s},floor_halves,1,,{v['rms_dlog']:.6f},,{v['mmd2']:.6f},{v['auc']:.6f}\n")
        for s, v in res["trial12"].items(): fh.write(f"{s},trial1_vs_trial2_day1,1,,{v['rms_dlog']:.6f},,{v['mmd2']:.6f},\n")
    print(json.dumps({k: R[k] for k in R if k != "sweep"}, indent=1, default=str)[:20000])
```

### fc_r2_on_author_outputs.py
```python
"""FC r2: recompute every new number in REPORT_revised.md from the author's own revised outputs (per_day.csv, per_task.csv),
with FC code (no author code). Also checks s19 primary outputs == s18 outputs (minus the new trial1_vs_trial2 rows)."""
import csv, json, sys, numpy as np
from scipy import stats
D = sys.argv[1] if len(sys.argv) > 1 else "src/s19/results/cemhsey"
rd = lambda p: [{k: (v if k == "kind" else float(v)) for k, v in r.items()} for r in csv.DictReader(open(p))]
PD, PT = rd(f"{D}/per_day.csv"), rd(f"{D}/per_task.csv")
out = {}
# s18 equality
s18d = open("/workspace/fc_check/s18_r1/src/results_copy/cemhsey/per_day.csv").read().splitlines()
s19d = [l for l in open(f"{D}/per_day.csv").read().splitlines() if ",trial1_vs_trial2," not in l]
s18t = open("/workspace/fc_check/s18_r1/src/results_copy/cemhsey/per_task.csv").read().splitlines()
s19t = [l for l in open(f"{D}/per_task.csv").read().splitlines() if ",trial1_vs_trial2," not in l]
out["per_day_equal_s18_minus_trial2"] = s18d == s19d; out["per_task_equal_s18_minus_trial2"] = s18t == s19t
sel = lambda L, kind, **kw: [r for r in L if r["kind"] == kind and all(r[k] == v for k, v in kw.items())]
A = lambda L, m: np.array([r[m] for r in L])
def summ(x): x = np.asarray(x); return [round(float(np.median(x)), 4), round(float(x.min()), 4), round(float(x.max()), 4)]
fl = {int(r["subject"]): r for r in sel(PD, "within_trial_halves")}; tb = {int(r["subject"]): r for r in sel(PD, "trial1_vs_trial2")}
v = sel(PD, "vs_day1")
for nm, L in (("floorA", list(fl.values())), ("refB", list(tb.values())), ("vs_day1", v), ("vs_prev", sel(PD, "vs_prev_day"))):
    out[nm] = {m: summ(A(L, m)) for m in ("rms_dlog", "mmd2", "map_r", "auc")} | {"n": len(L)}
out["refB_per_subject"] = {s: round(r["rms_dlog"], 4) for s, r in tb.items()}; out["floorA_per_subject"] = {s: round(r["rms_dlog"], 4) for s, r in fl.items()}
out["refB_n_tasks"] = {s: int(r["n_tasks"]) for s, r in tb.items()}
x = A(v, "rms_dlog"); fA = np.median(A(list(fl.values()), "rms_dlog")); fB = np.median(A(list(tb.values()), "rms_dlog"))
out["ratios"] = dict(rms_vs_A=float(np.median(x) / fA), rms_vs_B=float(np.median(x) / fB), mmd_vs_A=float(np.median(A(v, "mmd2")) / np.median(A(list(fl.values()), "mmd2"))),
                     mmd_vs_B=float(np.median(A(v, "mmd2")) / np.median(A(list(tb.values()), "mmd2"))))
out["counts"] = dict(le_pooled_floorA_median=int((x <= fA).sum()), le_max_floorA=int((x <= max(r["rms_dlog"] for r in fl.values())).sum()),
    le_own_floorA=[(int(r["subject"]), int(r["day"])) for r in v if r["rms_dlog"] <= fl[int(r["subject"])]["rms_dlog"]],
    le_own_refB=[(int(r["subject"]), int(r["day"])) for r in v if r["rms_dlog"] <= tb[int(r["subject"])]["rms_dlog"]],
    mmd_le_max_floorA=int((A(v, "mmd2") <= max(r["mmd2"] for r in fl.values())).sum()), mmd_le_max_refB=int((A(v, "mmd2") <= max(r["mmd2"] for r in tb.values())).sum()))
med = {s: float(np.median([r["rms_dlog"] for r in v if r["subject"] == s])) for s in range(1, 7)}
out["per_subject_median"] = {s: round(m, 4) for s, m in med.items()}
out["per_subject_median_over_refB"] = {s: round(med[s] / tb[s]["rms_dlog"], 3) for s in range(1, 7)}
sl = float(np.median(list(med.values()))); out["subject_level"] = dict(median=sl, vs_A=sl / fA, vs_B=sl / fB)
# per-subject-day series, task-mean (= per_day) and task-median (from per_task)
days = np.arange(2, 12)
def series(s, m, agg):
    if agg == "mean": return [next(r[m] for r in v if r["subject"] == s and r["day"] == d) for d in days]
    return [float(np.median([r[m] for r in PT if r["kind"] == "vs_day1" and r["subject"] == s and r["day"] == d])) for d in days]
def holm(p):
    p = np.asarray(p); o = np.argsort(p); a = np.empty(len(p)); run = 0
    for k, j in enumerate(o): run = max(run, min(1, (len(p) - k) * p[j])); a[j] = run
    return a
for agg in ("mean", "median"):
    rows = {}; ps = []
    for m in ("rms_dlog", "mmd2"):
        for s in range(1, 7):
            y = series(s, m, agg); r, p = stats.spearmanr(days, y); kt = stats.kendalltau(days, y)
            rows[f"S{s}_{m}"] = dict(rho=round(float(r), 3), p=round(float(p), 4), tau=round(float(kt.statistic), 3), p_tau=round(float(kt.pvalue), 4)); ps.append(p)
    for k, h, b in zip(rows, holm(ps), np.minimum(1, np.array(ps) * 12)): rows[k] |= dict(holm12=round(float(h), 4), bonf12=round(float(b), 4))
    out[f"trend_task_{agg}"] = rows
    out[f"S6_rms_series_task_{agg}"] = [round(y, 3) for y in series(6, "rms_dlog", agg)]
    out[f"S6_mmd2_series_task_{agg}"] = [round(y, 3) for y in series(6, "mmd2", agg)]
y = out["S6_rms_series_task_mean"]; out["S6_decreasing_steps_at_day"] = [int(days[i + 1]) for i in range(9) if y[i + 1] < y[i]]
out["S6_first3_last3_median"] = [float(np.median(y[:3])), float(np.median(y[-3:]))]
g = [r for r in PT if r["kind"] == "vs_day1" and r["subject"] == 6 and r["day"] == 11]
out["S6_D11_gain_per_task"] = {int(r["task"]): round(r["gain_log"], 4) for r in g}; gm = float(np.mean([r["gain_log"] for r in g]))
out["S6_D11_gain_mean"] = gm; out["S6_D11_amp"] = float(np.exp(gm)); out["S6_D11_max_task_amp"] = float(np.exp(max(r["gain_log"] for r in g)))
out["S6_gain_series"] = [round(next(r["gain_log"] for r in v if r["subject"] == 6 and r["day"] == d), 3) for d in days]
# force-matched S6 rows
fm = [(int(r["day"]), int(r["task"]), r["rms_dlog"]) for r in PT if r["kind"] == "vs_day1" and r["subject"] == 6 and abs(r["force_cur"] / r["force_ref"] - 1) <= 0.10]
out["S6_force_matched"] = dict(n=len(fm), rows=[(d, t) for d, t, _ in fm], median=float(np.median([x for _, _, x in fm])),
    all_rows_median=float(np.median([r["rms_dlog"] for r in PT if r["kind"] == "vs_day1" and r["subject"] == 6])))
# power (FC code): detrended residual SD of S1, S3, S4 task-mean series; Spearman at alpha 0.05 and 0.05/12
res = np.concatenate([np.array(series(s, "rms_dlog", "mean")) - np.polyval(np.polyfit(days, series(s, "rms_dlog", "mean"), 1), days) for s in (1, 3, 4)])
for ddof in (0, 1): out[f"resid_sd_ddof{ddof}"] = float(res.std(ddof=ddof))
sd = float(res.std(ddof=1)); rng = np.random.default_rng(20261203); pw = {}
for rise in (0.05, 0.10, 0.20):
    pv = np.array([stats.spearmanr(days, rise * (days - 2) / 9 + rng.normal(0, sd, 10))[1] for _ in range(4000)])
    pw[rise] = [float((pv < 0.05).mean()), float((pv < 0.05 / 12).mean())]
out["power_sd_used"] = sd; out["power_[a05,a05/12]"] = pw
json.dump(out, open(sys.argv[2] if len(sys.argv) > 2 else "fc_out/fc_r2_on_author_outputs.json", "w"), indent=1, default=str)
for k, val in out.items(): print(k, json.dumps(val, default=str)[:900])
```

### fc_r2_family24.py
```python
"""FC r2: multiplicity if both task aggregations are counted as tests run (24 Spearman tests)."""
import json, numpy as np
o = json.load(open("fc_out/fc_r2_on_author_outputs.json"))
names, ps = [], []
for a in ("mean", "median"):
    for k, v in o[f"trend_task_{a}"].items(): names.append(f"{k}|{a}"); ps.append(v["p"])
ps = np.array(ps); idx = np.argsort(ps); adj = np.empty(len(ps)); run = 0
for r, i in enumerate(idx): run = max(run, min(1, (len(ps) - r) * ps[i])); adj[i] = run
res = {n: (p, round(float(h), 4), round(float(min(1, p * 24)), 4)) for n, p, h in zip(names, ps, adj)}
for n in ("S6_rms_dlog|mean", "S6_mmd2|mean", "S6_rms_dlog|median"): print(n, "p, Holm24, Bonf24:", res[n])
json.dump(res, open("fc_out/fc_r2_family24.json", "w"), indent=1)
```

### fc_r2_direct.py
```python
"""FC r2 direct data checks for claims in REPORT_revised.md (independent code, read-only)."""
import glob, os, numpy as np, scipy.io as sio, scipy.signal as ss, re, json
B = "/workspace/datasets/cemhsey/raw-data"; T2 = "/workspace/datasets/cemhsey/raw-data-trial2"
files = sorted(glob.glob(B + "/S*/*.mat")); print("n_files", len(files), "bytes", sum(os.path.getsize(f) for f in files), "GB", sum(os.path.getsize(f) for f in files)/1e9, "GiB", sum(os.path.getsize(f) for f in files)/2**30)
t2 = sorted(glob.glob(T2 + "/S*/*.mat")); print("n_trial2", len(t2), "bytes", sum(os.path.getsize(f) for f in t2), "GB", sum(os.path.getsize(f) for f in t2)/1e9)
tot = sum(os.path.getsize(os.path.join(r, f)) for r, _, fs in os.walk("/workspace/datasets") for f in fs)
print("datasets total bytes", tot, "GB", tot/1e9, "GiB", tot/2**30)
info = []
for f in files:
    d = sio.loadmat(f, variable_names=["data_force", "data_sEMG", "MVC"], squeeze_me=True)
    n = np.asarray(d["data_force"]).size; ne = np.asarray(d["data_sEMG"]).shape[1] if np.asarray(d["data_sEMG"]).ndim == 2 else 0
    info.append((os.path.basename(f)[:-4], n, ne, float(d["MVC"]), float(np.mean(np.asarray(d["data_sEMG"]) != 0))))
ok = [i for i in info if i[2] == 61500 and i[4] > 0.5]
print("analysed (QC ok)", len(ok), "excluded", [i[0] for i in info if i not in ok])
rate = np.array([i[1] / (i[2] / 2048) for i in ok]); inr = np.array([6016 <= i[1] <= 6048 for i in ok])
print("rate in-range files", inr.sum(), "median %.2f min %.2f max %.2f" % (np.median(rate[inr]), rate[inr].min(), rate[inr].max()))
print("rate of the 10 outside:", [(i[0], i[1], round(i[1] / (i[2] / 2048), 2)) for i, k in zip(ok, inr) if not k])
print("outside count", (~inr).sum(), "max rate", rate.max())
# percentile range of the in-range rate
print("in-range 2.5-97.5 pct", np.percentile(rate[inr], [2.5, 97.5]), "rate all-ok median", np.median(rate))
# MVC session
for ses in (1, 2):
    v = [i[3] for i in ok if re.search(r"S[123]_Day1_Session%d_" % ses, i[0])]
    print("MVC S1-3 Day1 Session", ses, "n", len(v), "min %.2f max %.2f median %.2f" % (min(v), max(v), np.median(v)))
v1 = np.median([i[3] for i in ok if re.search(r"S[123]_Day1_Session1_", i[0])]); v2 = np.median([i[3] for i in ok if re.search(r"S[123]_Day1_Session2_", i[0])]); print("ratio medians", v1 / v2)
# envelope correlation S5 D1 T3
def envcorr(n, fsl):
    d = sio.loadmat(f"{B}/{n}.mat", squeeze_me=True); e = np.asarray(d["data_sEMG"], float); f = np.asarray(d["data_force"], float).ravel()
    y = ss.sosfilt(ss.butter(4, [20, 500], btype="bandpass", fs=2048, output="sos"), e, axis=1)
    env = np.sqrt(np.mean(y[:, :61500].reshape(320, -1, 205) ** 2, axis=2)).mean(0); t = (np.arange(len(env)) + .5) * 205 / 2048
    out = {}
    for lab, fs in fsl(f).items():
        fi = np.interp(t, np.arange(len(f)) / fs, f, right=np.nan); m = ~np.isnan(fi); out[lab] = round(float(np.corrcoef(env[m], fi[m])[0, 1]), 4)
    return out
for n in ("S5/S5_Day1_Session1_Task3_Trial1", "S5/S5_Day3_Session1_Task3_Trial1", "S4/S4_Day1_Session1_Task3_Trial1"):
    print(n, envcorr(n, lambda f: {"len/dur(%.2f)" % (len(f) / (61500 / 2048)): len(f) / (61500 / 2048), "201": 201.0, "200": 200.0}))
```

### fc_r2_synth.py
```python
import sys; sys.dont_write_bytecode = True
"""FC r2 independent: SYNTHETIC onset table (report section B) using repo sources/Harness unchanged, own stats code."""
import sys, numpy as np
sys.path.insert(0, "/workspace/claude_sessions/18_datasets-drift-onset/repo-main/src")
from emg_onset_lead.harness import Harness
from emg_onset_lead.latency import LatencyConfig
from emg_onset_lead.sources import MinJerkSource, SyntheticSource
lat = LatencyConfig(); gate = lat.required_ms("total"); print("gate", gate)
for cls in (MinJerkSource, SyntheticSource):
    src = cls(n_subjects=13, n_sessions=1, n_trials=10, true_lead_ms=80.0, seed=18)
    res = Harness.run(src, lat)
    lead = np.array([r.lead_ms for r in res]); tl = np.array([r.true_lead_ms for r in res]); ok = np.isfinite(lead)
    q = np.percentile(lead[ok], [5, 25, 50, 75, 95])
    print(cls.__name__, "n valid/total", ok.sum(), len(res), "median %.2f IQR %.2f p5 %.2f p95 %.2f share>=gate %.3f" % (q[2], q[3]-q[1], q[0], q[4], np.mean(lead[ok] >= gate)),
          "err mean %.2f" % np.mean(lead[ok]-tl[ok]), "| realised true lead mean %.2f median %.2f min %.2f max %.2f" % (tl.mean(), np.median(tl), tl.min(), tl.max()))
    # subject-cluster bootstrap CI of median (own seed; compare to report CI)
    subj = np.array([r.subject_id for r in res]); us = np.unique(subj); rng = np.random.default_rng(1); meds = []
    for _ in range(2000):
        pick = rng.choice(us, len(us)); v = np.concatenate([lead[(subj == s) & ok] for s in pick]); meds.append(np.median(v))
    print("  cluster bootstrap 95%% CI median (own seed) %.2f-%.2f" % tuple(np.percentile(meds, [2.5, 97.5])))
```

### fc_r2_power_misc.py
```python
"""FC r2: (1) power sim with df-corrected residual SD from per_day.csv, (2) B/A ratio per subject group, (3) Holm 24, (4) S6 stats from per_day.csv"""
import csv, numpy as np
from scipy import stats
rows = list(csv.DictReader(open("scratch/author_tree/results/cemhsey/per_day.csv")))
v = [r for r in rows if r["kind"] == "vs_day1"]
days = np.arange(2, 12); resid = []; 
for s in (1, 3, 4):
    y = np.array([float(next(r["rms_dlog"] for r in v if int(r["subject"]) == s and int(r["day"]) == d)) for d in days])
    resid.append(y - np.polyval(np.polyfit(days, y, 1), days))
resid = np.concatenate(resid); sd_df = np.sqrt((resid ** 2).sum() / (30 - 6)); print("resid SD df-corrected (30-6): %.4f ; ddof1 pooled: %.4f" % (sd_df, resid.std(ddof=1)))
rng = np.random.default_rng(2026)
for sd in (sd_df,):
    for rise in (0.05, 0.10, 0.20):
        N = 20000; y = rise * (days - 2) / 9 + rng.normal(0, sd, (N, 10))
        # spearman p via scipy (rank-based, asymptotic t)
        from scipy.stats import rankdata
        rk = np.apply_along_axis(rankdata, 1, y); dr = rankdata(days)
        rho = np.array([np.corrcoef(dr, r)[0, 1] for r in rk]); t = rho * np.sqrt(8 / (1 - rho ** 2)); p = 2 * stats.t.sf(np.abs(t), 8)
        print("sd %.4f rise %.2f power p<.05 %.3f  p<.05/12 %.3f" % (sd, rise, (p < 0.05).mean(), (p < 0.05 / 12).mean()))
# group ratios vs B
fl = {int(r["subject"]): float(r["rms_dlog"]) for r in rows if r["kind"] == "within_trial_halves"}
tb = {int(r["subject"]): float(r["rms_dlog"]) for r in rows if r["kind"] == "trial1_vs_trial2"}
med = {s: np.median([float(r["rms_dlog"]) for r in v if int(r["subject"]) == s]) for s in range(1, 7)}
g1, g2 = [1, 2, 3], [4, 5, 6]
x = np.array([float(r["rms_dlog"]) for r in v])
for g in (g1, g2):
    xs = np.array([float(r["rms_dlog"]) for r in v if int(r["subject"]) in g]); print("group", g, "vsD1 median %.3f B median %.3f ratio %.2f ; floorA median %.3f" % (np.median(xs), np.median([tb[s] for s in g]), np.median(xs) / np.median([tb[s] for s in g]), np.median([fl[s] for s in g])))
print("B sorted", sorted(tb.values()), "B median", np.median(list(tb.values())), "ratio using B[3rd]=%.2f B[4th]=%.2f" % (np.median(x) / sorted(tb.values())[2], np.median(x) / sorted(tb.values())[3]))
# bootstrap over subjects for ratio of pooled median vs B median (cluster)
rg = np.random.default_rng(5); rs = []
sub_x = {s: np.array([float(r["rms_dlog"]) for r in v if int(r["subject"]) == s]) for s in range(1, 7)}
for _ in range(5000):
    pick = rg.integers(1, 7, 6); rs.append(np.median(np.concatenate([sub_x[s] for s in pick])) / np.median([tb[s] for s in pick]))
print("cluster bootstrap ratio vsD1/B: median %.2f 95%% %.2f-%.2f" % (np.median(rs), *np.percentile(rs, [2.5, 97.5])))
rs = []
for _ in range(5000):
    pick = rg.integers(1, 7, 6); rs.append(np.median(np.concatenate([sub_x[s] for s in pick])) / np.median([fl[s] for s in pick]))
print("cluster bootstrap ratio vsD1/A: median %.2f 95%% %.2f-%.2f" % (np.median(rs), *np.percentile(rs, [2.5, 97.5])))
# S6 per_day checks
s6 = [float(next(r["rms_dlog"] for r in v if int(r["subject"]) == 6 and int(r["day"]) == d)) for d in days]
print("S6", np.round(s6, 3), "decreases at day", [int(days[i + 1]) for i in range(9) if s6[i + 1] < s6[i]], "first3 med %.3f last3 med %.3f" % (np.median(s6[:3]), np.median(s6[-3:])))
print("spearman", stats.spearmanr(days, s6), "kendall", stats.kendalltau(days, s6))
```

### fc_r2_mapr.py
```python
"""FC r2: independent map_r (Pearson r of per-channel ln-RMS maps), vs Day1, day-to-day, floor A, ref B; also the S1-S3/S4-S6 split for rms_dlog/mmd2 from FC per-subject-day CSV."""
import json
import numpy as np, glob, re, sys
mode = sys.argv[1] if len(sys.argv) > 1 else "len"
D = f"scratch/feat_{mode}" if mode == "len" else "scratch/feat"; D2 = D.replace("feat", "feat_trial2", 1) if mode != "len" else "scratch/feat_trial2_len"
rx = re.compile(r"S(\d+)_Day(\d+)_Session(\d+)_Task(\d+)_Trial(\d+)")
def load(d):
    F = {}
    for p in glob.glob(d + "/*.npz"):
        k = tuple(map(int, rx.search(p).groups())); z = np.load(p); F[k] = (z["wr_c_lr"], z["good"], json.loads(str(z["qc"])) if False else None)
    return F
F = load(D); F2 = load(D2)
bad = {k for k in F if F[k][0].shape[0] < 10}
def lm(k, FF=F, half=None):
    W = FF[k][0]
    if half is not None: h = len(W) // 2; W = W[:h] if half == 0 else W[h:2 * h]
    return np.log(np.median(W, 0))  # window-median RMS (author-style), ln
def r(a, b, g): return float(np.corrcoef(a[g], b[g])[0, 1])
vs1, prev, fl, tb = [], [], [], []
for s in range(1, 7):
    for d in range(2, 12):
        for ref, lst in ((1, vs1), (d - 1, prev)):
            ts = [t for t in (1, 2, 3) if (s, d, 1, t, 1) in F and (s, ref, 1, t, 1) in F and (s, d, 1, t, 1) not in bad and (s, ref, 1, t, 1) not in bad]
            g = np.ones(320, bool)
            for t in ts: g &= F[(s, d, 1, t, 1)][1] & F[(s, ref, 1, t, 1)][1]
            lst.append(np.mean([r(lm((s, d, 1, t, 1)), lm((s, ref, 1, t, 1)), g) for t in ts]))
    ts = [t for t in (1, 2, 3) if (s, 1, 1, t, 1) in F and (s, 1, 1, t, 1) not in bad]
    g = np.ones(320, bool)
    for t in ts: g &= F[(s, 1, 1, t, 1)][1]
    fl.append(np.mean([r(lm((s, 1, 1, t, 1), half=0), lm((s, 1, 1, t, 1), half=1), g) for t in ts]))
    ts = [t for t in (1, 2, 3) if (s, 1, 1, t, 2) in F2 and (s, 1, 1, t, 1) in F and (s, 1, 1, t, 1) not in bad]
    tb.append(np.mean([r(lm((s, 1, 1, t, 2), F2), lm((s, 1, 1, t, 1)), F2[(s, 1, 1, t, 2)][1] & F[(s, 1, 1, t, 1)][1]) for t in ts]))
f = lambda x: "%.3f [%.3f-%.3f] n=%d" % (np.median(x), min(x), max(x), len(x))
print(mode, "map_r vsD1", f(vs1), "| prev", f(prev), "| floorA", f(fl), "| refB", f(tb))
print("  report: vsD1 0.807 [0.517-0.985]; prev 0.910 [0.537-0.994]; floorA 0.998 [0.978-0.998]; refB 0.983 [0.963-0.996]")
```

### fc_r2_aucB.py
```python
"""FC r2: AUC for reference B (Trial1 vs Trial2) and floor A, independent shrinkage-LDA leave-one-task-out; plus S1-S3/S4-S6 mmd2 splits from author per_day.csv"""
import numpy as np, glob, re, csv, sys
from sklearn.discriminant_analysis import LinearDiscriminantAnalysis
from sklearn.metrics import roc_auc_score
rx = re.compile(r"S(\d+)_Day(\d+)_Session(\d+)_Task(\d+)_Trial(\d+)")
def load(d):
    F = {}
    for p in glob.glob(d + "/*.npz"):
        k = tuple(map(int, rx.search(p).groups())); z = np.load(p); F[k] = (z["wr_c_lr"], z["good"])
    return F
def auc_lto(ref, cur):
    tasks = sorted(set(ref) & set(cur)); S, L = [], []
    for t in tasks:
        tr = [u for u in tasks if u != t]
        X = np.vstack([ref[u] for u in tr] + [cur[u] for u in tr]); y = np.r_[[0] * sum(len(ref[u]) for u in tr), [1] * sum(len(cur[u]) for u in tr)]
        clf = LinearDiscriminantAnalysis(solver="lsqr", shrinkage="auto").fit(X, y)
        S.append(clf.decision_function(np.vstack([ref[t], cur[t]]))); L.append(np.r_[[0] * len(ref[t]), [1] * len(cur[t])])
    return roc_auc_score(np.concatenate(L), np.concatenate(S))
for D, D2 in (("scratch/feat_len", "scratch/feat_trial2_len"), ("scratch/feat", "scratch/feat_trial2")):
    F, F2 = load(D), load(D2); B, A = [], []
    for s in range(1, 7):
        ts = [t for t in (1, 2, 3) if (s, 1, 1, t, 1) in F and (s, 1, 1, t, 2) in F2 and F[(s, 1, 1, t, 1)][0].shape[0] > 10]
        g = np.ones(320, bool)
        for t in ts: g &= F[(s, 1, 1, t, 1)][1] & F2[(s, 1, 1, t, 2)][1]
        B.append(auc_lto({t: np.log(F[(s, 1, 1, t, 1)][0][:, g]) for t in ts}, {t: np.log(F2[(s, 1, 1, t, 2)][0][:, g]) for t in ts}))
        g = np.ones(320, bool)
        for t in ts: g &= F[(s, 1, 1, t, 1)][1]
        hl = {t: F[(s, 1, 1, t, 1)][0] for t in ts}
        A.append(auc_lto({t: np.log(w[:len(w) // 2][:, g]) for t, w in hl.items()}, {t: np.log(w[len(w) // 2:2 * (len(w) // 2)][:, g]) for t, w in hl.items()}))
    print(D, "AUC refB median %.3f [%.3f-%.3f]" % (np.median(B), min(B), max(B)), "| floorA median %.3f [%.3f-%.3f]" % (np.median(A), min(A), max(A)), "(report: B 0.591 [0.425-0.757], A 0.599 [0.445-0.719])")
rows = [r for r in csv.DictReader(open("scratch/author_tree/results/cemhsey/per_day.csv")) if r["kind"] == "vs_day1"]
for g in ((1, 2, 3), (4, 5, 6)):
    sel = [r for r in rows if int(r["subject"]) in g]; print("group", g, "rms %.3f mmd2 %.3f map_r %.3f" % tuple(np.median([float(r[m]) for r in sel]) for m in ("rms_dlog", "mmd2", "map_r")))
```

### fc_r2_misc2.py
```python
import csv, numpy as np, glob, re, json
rows = list(csv.DictReader(open("scratch/author_tree/results/cemhsey/per_day.csv")))
pd_ = lambda kind, s, m="rms_dlog": [float(r[m]) for r in rows if r["kind"] == kind and int(r["subject"]) == s]
print("vs_prev medians S1,S3,S4:", [round(float(np.median(pd_("vs_prev_day", s))), 3) for s in (1, 3, 4)], "vs D1:", [round(float(np.median(pd_("vs_day1", s))), 3) for s in (1, 3, 4)])
for s in (1, 2): print("S%d mmd2 range vsD1 %.3f-%.3f" % (s, min(pd_("vs_day1", s, "mmd2")), max(pd_("vs_day1", s, "mmd2"))))
print("kinds", sorted(set(r["kind"] for r in rows)))
# channel counts: channels good in every file of both sides, for each vs_day1 / vs_prev comparison
rx = re.compile(r"S(\d+)_Day(\d+)_Session(\d+)_Task(\d+)_Trial(\d+)")
G = {}
for p in glob.glob("scratch/feat_len/*.npz") + glob.glob("scratch/feat_trial2_len/*.npz"):
    k = tuple(map(int, rx.search(p).groups())); z = np.load(p); G[k] = z["good"]
n = []
for s in range(1, 7):
    for d in range(2, 12):
        for ref in (1, d - 1):
            ks = [(s, dd, 1, t, 1) for dd in (d, ref) for t in (1, 2, 3) if (s, dd, 1, t, 1) in G and G[(s, dd, 1, t, 1)].sum() > 100]
            n.append(np.all([G[k] for k in ks], 0).sum())
print("channels good in all files of both sides: min %d max %d" % (min(n), max(n)))
```

### fc_r2_force_levels.py
```python
import glob, re, numpy as np, scipy.io as sio, csv
B="/workspace/datasets/cemhsey/raw-data"; out={1:[],2:[],3:[]}
for p in sorted(glob.glob(B+"/S*/S*_Day[12]_Session1_Task*_Trial1.mat")):
    s,d,ses,t=map(int,re.search(r"S(\d+)_Day(\d+)_Session(\d+)_Task(\d+)",p).groups())
    m=sio.loadmat(p,variable_names=["data_force"],squeeze_me=True); f=np.asarray(m["data_force"],float).ravel()
    if len(f)<3000: continue
    fs=200.0; out[t].append(np.median(f[int(12*fs):int(18*fs)]))
print({t:(len(v),round(float(np.median(v)),4)) for t,v in out.items()})
# session-2 rms_dlog median from per_day
rows=[r for r in csv.DictReader(open("scratch/author_tree/results/cemhsey/per_day.csv")) if r["kind"]=="within_day1_ses2_vs_ses1"]
x=np.array([float(r["rms_dlog"]) for r in rows]); print("ses2 n",len(x),"median %.3f min %.3f max %.3f"%(np.median(x),x.min(),x.max()))
# S6 D11 T2 force ratio, matched rows etc from per_task
pt=[r for r in csv.DictReader(open("scratch/author_tree/results/cemhsey/per_task.csv")) if r["kind"]=="vs_day1"]
print(pt[0].keys())
r=[r for r in pt if int(r["subject"])==6 and int(r["day"])==11 and int(r["task"])==2][0]; print({k:r[k] for k in r if "force" in k or k in("gain_log","rms_dlog")})
fr=np.array([float(r["force_ratio"]) for r in pt]); bad=np.abs(fr-1)>0.10; print("rows",len(fr),"mismatch",bad.sum(),"ratio range of mismatch %.3f-%.3f"%(fr[bad].min(),fr[bad].max()),"all S6:",set(int(r["subject"]) for r,b in zip(pt,bad) if b),"tasks",sorted(set(int(r["task"]) for r,b in zip(pt,bad) if b)), "max|ratio-1| outside S6 %.3f"%max(abs(float(r["force_ratio"])-1) for r in pt if int(r["subject"])!=6))
```

### fc_r2_zipcd.py
```python
"""Independent: read the ZIP central directory of GRASP_S<k>.zip on Zenodo via HTTP Range, list member name/CRC32/sizes,
then CRC32 + size of the local files in /workspace/datasets/cemhsey/raw-data. Read-only."""
import urllib.request, struct, zlib, json, os, sys, time
REC = "15077957"
def rng(url, a, b):
    for k in range(4):
        try:
            r = urllib.request.urlopen(urllib.request.Request(url, headers={"Range": f"bytes={a}-{b}", "User-Agent": "FactCheckerBot/1.0 (read-only verification)"}), timeout=120)
            return r.read()
        except Exception as e:
            print("retry", e, file=sys.stderr); time.sleep(5)
    raise RuntimeError(url)
def cd_listing(k, size):
    url = f"https://zenodo.org/api/records/{REC}/files/GRASP_S{k}.zip/content"
    tail = rng(url, size - 65536 - 22, size - 1)
    i = tail.rfind(b"PK\x05\x06"); eocd = tail[i:]
    n, cds, cdo = struct.unpack("<HII", eocd[10:20])[0], struct.unpack("<I", eocd[12:16])[0], struct.unpack("<I", eocd[16:20])[0]
    j = tail.rfind(b"PK\x06\x07")
    if j >= 0:
        z64off = struct.unpack("<Q", tail[j+8:j+16])[0]
        z = rng(url, z64off, z64off + 55)
        n = struct.unpack("<Q", z[32:40])[0]; cds = struct.unpack("<Q", z[40:48])[0]; cdo = struct.unpack("<Q", z[48:56])[0]
    cd = rng(url, cdo, cdo + cds - 1); out = {}; p = 0
    while p < len(cd) and cd[p:p+4] == b"PK\x01\x02":
        crc, cs, us = struct.unpack("<III", cd[p+16:p+28]); fl, xl, cl = struct.unpack("<HHH", cd[p+28:p+34])
        name = cd[p+46:p+46+fl].decode("utf-8", "replace"); x = cd[p+46+fl:p+46+fl+xl]; q = 0
        while q + 4 <= len(x):
            hid, hl = struct.unpack("<HH", x[q:q+4]); d = x[q+4:q+4+hl]
            if hid == 1:
                vals = [struct.unpack("<Q", d[t:t+8])[0] for t in range(0, len(d) - len(d) % 8, 8)]; vi = 0
                if us == 0xFFFFFFFF: us = vals[vi]; vi += 1
                if cs == 0xFFFFFFFF: cs = vals[vi]; vi += 1
            q += 4 + hl
        out[name] = dict(crc=crc, comp=cs, size=us); p += 46 + fl + xl + cl
    return n, out
    return n, out
rec = json.load(open("raw/zenodo_rec_15077957.json")); sizes = {f["key"]: f["size"] for f in rec["files"]}
res = {}
for k in range(1, 7):
    n, lst = cd_listing(k, sizes[f"GRASP_S{k}.zip"]); res[k] = lst; print(f"S{k}: CD entries {n}, parsed {len(lst)}", flush=True)
json.dump(res, open("raw/zenodo_cd_S1-S6_r2.json", "w"))
rows = []
for base in ("/workspace/datasets/cemhsey/raw-data", "/workspace/datasets/cemhsey/raw-data-trial2"):
    for k in range(1, 7):
        byname = {os.path.basename(m): v for m, v in res[k].items()}
        for f in sorted(os.listdir(f"{base}/S{k}")):
            p = f"{base}/S{k}/{f}"; c = 0
            with open(p, "rb") as fh:
                for blk in iter(lambda: fh.read(1 << 22), b""): c = zlib.crc32(blk, c)
            z = byname.get(f); sz = os.path.getsize(p)
            rows.append((os.path.basename(base), f, sz, c, z and z["size"], z and z["crc"], bool(z) and sz == z["size"] and c == z["crc"]))
with open("raw/crc_check_r2.tsv", "w") as fh:
    fh.write("set\tfile\tlocal_size\tlocal_crc\tzenodo_size\tzenodo_crc\tmatch\n")
    for r in rows: fh.write("\t".join(map(str, r)) + "\n")
for s in ("raw-data", "raw-data-trial2"):
    rr = [r for r in rows if r[0] == s]; print(s, "files", len(rr), "match", sum(r[6] for r in rr), "mismatch", [r[1] for r in rr if not r[6]])
```

### fc_plateau_shift.py
```python
"""FC: effect of the author's force-rate assumption (len/30 s) vs ~200 Hz on plateau windows, using the author's own
extract() code imported read-only from the scratch copy (no modification), with the plateau rate swapped."""
import sys, numpy as np, scipy.io as sio
sys.path.insert(0, "src/s19/scripts"); import cemhsey_drift as C
from scipy import signal
B = "/workspace/datasets/cemhsey/raw-data"
import glob
for n in [p.split("raw-data/")[1][:-4] for p in sorted(glob.glob(B + "/S*/*.mat")) if not (6016 <= np.asarray(sio.loadmat(p, variable_names=["data_force"])["data_force"]).size <= 6048) and np.asarray(sio.loadmat(p, variable_names=["data_force"])["data_force"]).size > 3000]:
    m = sio.loadmat(f"{B}/{n}.mat"); raw = np.asarray(m["data_sEMG"], float); force = np.asarray(m["data_force"], float).ravel()
    sos = signal.butter(4, [20, 500], btype="bandpass", fs=2048, output="sos"); x = signal.sosfilt(sos, raw, axis=1)
    b, a = signal.iircomb(2048 / 41, 10, ftype="notch", fs=2048); x = signal.lfilter(b, a, x, axis=1)
    good = ~C.bad_channels(raw); R = {}
    for lab, fsf in [("author_len/30", len(force) / (raw.shape[1] / 2048)), ("200Hz", 200.0), ("201Hz", 201.0)]:
        t0, t1, _ = C.plateau(force, fsf); i0, i1 = int(np.ceil(t0 * 2048)), int(np.floor(t1 * 2048)); nw = (i1 - i0) // 512
        seg = x[:, i0:i0 + nw * 512].reshape(320, nw, 512); R[lab] = (t0, t1, np.median(np.sqrt(np.mean(seg ** 2, 2)), 1))
    d = np.log(R["author_len/30"][2][good] / R["200Hz"][2][good])
    print(n, "201Hz %.2f-%.2f s;" % R["201Hz"][:2], "author %.2f-%.2f s, 200Hz %.2f-%.2f s; ln RMS(author/200Hz): median %.4f, median|.| %.4f" % (R["author_len/30"][0], R["author_len/30"][1], R["200Hz"][0], R["200Hz"][1], np.median(d), np.median(np.abs(d))))
```

### fc_force_align.py
```python
"""FC: which force sampling rate aligns force with the EMG envelope? 200 Hz fixed vs len/30 s (author)."""
import numpy as np, scipy.io as sio, scipy.signal as ss
B="/workspace/datasets/cemhsey/raw-data"
for n in ["S5/S5_Day1_Session1_Task3_Trial1","S5/S5_Day3_Session1_Task3_Trial1","S4/S4_Day1_Session1_Task3_Trial1","S4/S4_Day10_Session1_Task3_Trial1","S1/S1_Day1_Session1_Task3_Trial1"]:
    d=sio.loadmat(f"{B}/{n}.mat",squeeze_me=True); e=np.asarray(d["data_sEMG"],float); f=np.asarray(d["data_force"],float).ravel()
    sos=ss.butter(4,[20,500],btype="bandpass",fs=2048,output="sos"); y=ss.sosfilt(sos,e,axis=1)
    env=np.sqrt(np.mean(y[:, :61500].reshape(320,-1,205)**2,axis=2)).mean(0)  # ~0.1 s bins
    t=(np.arange(len(env))+0.5)*205/2048
    res={}
    for lab,fs in [("200Hz",200.0),("len/30",len(f)/30.0)]:
        tf=np.arange(len(f))/fs; fi=np.interp(t,tf,f,right=np.nan); ok=~np.isnan(fi)
        res[lab]=round(float(np.corrcoef(env[ok],fi[ok])[0,1]),4)
    # best lag/rate search
    best=max(((np.corrcoef(env, np.interp(t,np.arange(len(f))/fs,f))[0,1],fs) for fs in np.arange(180,240,0.5)))
    print(n, "n_force",len(f), res, "best fs %.1f r=%.4f"%(best[1],best[0]))
```

### run_author.sh
```bash
#!/bin/bash
# FC r2: run session-19 author scripts UNMODIFIED from the scratch copy (src/s19/scripts), outputs to scratch/author_tree only.
set -u
P=/workspace/venvs/py312/bin/python; S=/workspace/fc_check/s18_r2/src/s19/scripts; T=/workspace/fc_check/s18_r2/scratch/author_tree; export PYTHONDONTWRITEBYTECODE=1
cd /tmp
$P -I $S/cemhsey_drift.py --out $T/results/cemhsey > $T/drift_len.out 2> $T/drift_len.err &
$P -I $S/cemhsey_drift.py --force-fs fixed --out $T/results/cemhsey_force201 > $T/drift_fixed.out 2> $T/drift_fixed.err &
wait
cd $T
$P -I $S/force_rate_check.py $T/results/force_rate_check.tsv > $T/results/force_rate_check.txt 2> $T/force_rate_check.err
for d in cemhsey cemhsey_force201; do
  $P -I $S/cemhsey_report_numbers.py results/$d > results/$d/report_numbers.txt
  $P -I $S/cemhsey_force_check.py results/$d > results/$d/force_check.txt
  $P -I $S/cemhsey_s19_analysis.py results/$d > results/$d/s19_stdout.txt
  $P -I $S/cemhsey_sensitivity.py results/$d > results/$d/sens_stdout.txt 2> results/$d/sens_stderr.txt
done
$P -I $S/force_rate_compare.py > results/force_rate_compare.txt
mkdir -p results/ultra-mocap
$P -I $S/ultra_mocap_onset.py --synthetic minjerk --out results/ultra-mocap/synthetic_minjerk > results/ultra-mocap/synthetic_minjerk.log 2>&1
$P -I $S/ultra_mocap_onset.py --synthetic cd --out results/ultra-mocap/synthetic_cd > results/ultra-mocap/synthetic_cd.log 2>&1
$P -I $S/make_synthetic_npz.py results/ultra-mocap/synthetic_npz_in > /dev/null 2>&1
$P -I $S/ultra_mocap_onset.py --data results/ultra-mocap/synthetic_npz_in --out results/ultra-mocap/synthetic_npz_loader > results/ultra-mocap/synthetic_npz_loader.log 2>&1
$P -I $S/synthetic_truth_check.py > results/ultra-mocap/synthetic_truth_check.txt
echo ALLDONE > $T/ALLDONE
```
