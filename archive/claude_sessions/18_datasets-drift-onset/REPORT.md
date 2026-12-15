# Session 18: first analysis pass, CEMHSEY drift (N2) + ULTRA-MoCap onset (N1/N7)

Date 2026-12-01 (KST). Model Opus 5.5. Analysis only: no PR, no push, no repo change.
Repo: I cloned it read-only to `repo-main/` at **main 3ec4ef8** (COMMON_RULES names afafe8b, but main has moved on). `git status` is clean, and
no protected value was touched (68.67 ms gate, proportional mode, 30 ms hold, 6 ms margin, 10% miss cap,
1.0 s/12-SD baseline, 2000/150 Hz defaults, 16x3 PLANNED_SHAPE, PR #9 thresholds).
PRs: none. CI: none (no PR opened).

## Status in one paragraph
CEMHSEY: round 1 downloaded 85 files / 3.5 GB (S1-S3). TASK2 (2026-12-02) completed the subset to 207 files / 8.5 GB (S1-S6) and reran
the drift analysis (**section A2 has the current numbers**).
ULTRA-MoCap: **blocked**. The figshare API returned HTTP 403 at the load balancer on one honest default-UA attempt for each
of 2 endpoints, so nothing was downloaded (see `BLOCKED_ultra-mocap.md`). The onset script is written
and checked end to end on SYNTHETIC data only. **No real ULTRA-MoCap latency number exists yet.**

## Downloads
| dataset | listed via API | total listed | taken | log |
|---|---|---|---|---|
| CEMHSEY Part I 15077957 | 200, cc-by-4.0, open | 190.64 GB (10 zips) | S1-S3 members only | /workspace/datasets/cemhsey/DOWNLOAD_LOG.md |
| CEMHSEY Part II 15070187 | 200, cc-by-4.0, open | 139.83 GB (10 zips) | MyFunction.zip only (4410 B) | same |
| ULTRA-MoCap 28751156 | **403** (`server: awselb/2.0`) | unknown | nothing | /workspace/datasets/ultra-mocap/DOWNLOAD_LOG.md |

The total (330 GB) is far over the 20 GB cap. The subset plan was GRASP S1-S3 × Days 1-11 × Session 1 × Tasks 1-3 × Trial 1, plus Day 1
Session 2 (108 files, 4.79 GB). Zenodo throughput was about 1-2 MB/s with stalls, so the fetch was stopped at **85/108 files**.
S1 is missing Day 5 Task 2. S2 is complete. S3 has Day 1, Day 2 (T1, T3), Day 3 (T1), Day 10 and Day 11 (T2, T3). The missing list is in
`/workspace/datasets/cemhsey/meta/missing_after_fetch.txt`. Skipped entirely: GRASP S4-S13, GESTURE S1-S6, Sessions 2-7
(except Day 1 Session 2), and all Trial 2 files. Licence text and record URLs are saved in `/workspace/datasets/<name>/SOURCE.md` and
`LICENSE_CC-BY-4.0_legalcode.txt`. No browser UA was used anywhere. The old `/workspace/datasets/scripts/fetch.sh` spoofs Chrome,
so I did not use it.

## A. CEMHSEY drift (N2): `scripts/cemhsey_drift.py` (round 1, superseded by section A2)
> **Round-1 note (2026-12-02):** the numbers in this section come from the round-1 run on 85 files (S1-S3 only). That run's
> output files in `results/cemhsey/` were **overwritten** by the TASK2 run (section A2). Use A2. The A text is kept for history.
> Its method description still applies.
How it works: the preprocessing copies the authors' `PreProcess.m`: Butterworth 4th order 20-500 Hz, a 50 Hz comb notch with Q=10, and bad channels
outside mean ± 3 SD. The plateau is taken from the 0.25 s-smoothed force at ≥ 0.8 × p95. The script uses 250 ms windows and computes per-channel RMS and MAV.
Each comparison uses only channels that are good in all files on both sides (303-317 of 320, `report_numbers.txt`).
- `rms_dlog`: median over channels of |ln RMS ratio| (`mav_dlog` is the same for MAV)
- `gain_log`: signed version of `rms_dlog`
- `map_r`: spatial-map correlation
- `mmd2`: unbiased RBF MMD² on per-window z-scored ln-RMS
- `auc`: shrinkage-LDA domain classifier, leave-one-task-out
- `*_shape`: the same metrics after removing each window's mean gain.

Outputs are in `results/cemhsey/`: `table_vs_day1.md`, `table_consecutive.md`, `per_day.csv`, `per_task.csv`,
`summary.json`, `session_check.csv` and `report_numbers.txt`.

Key numbers (from `summary.json` as median [min-max] over subject-days, and `report_numbers.txt`):
| comparison | n | rms_dlog | mmd2 | map_r | auc |
|---|---|---|---|---|---|
| noise floor: first vs second half of the same Day 1 trial | 3 | 0.054 [0.049-0.071] | 0.103 [0.060-0.266] | 0.982 [0.978-0.998] | 0.604 [0.445-0.719] |
| day d vs Day 1 | 23 | 0.108 [0.066-0.307] | 0.986 [0.209-1.31] | 0.917 [0.517-0.985] | 1.000 [0.753-1.000] |
| day d vs day d-1 | 22 | 0.115 [0.066-0.306] | 1.01 [0.169-1.339] | 0.923 [0.505-0.977] | 1.000 [0.701-1.000] |

Per subject, vs Day 1 (medians, `report_numbers.txt`):
- S1, 10 days: rms_dlog 0.105, mmd2 0.318
- S2, 10 days: rms_dlog 0.115, mmd2 1.224
- S3, 3 days: rms_dlog 0.119, mmd2 1.170

The plain per-day tables for vs Day 1 and day-to-day are `results/cemhsey/table_vs_day1.md` and `table_consecutive.md`.
Plateau force matched across days: median |force ratio − 1| was 0.012 and the maximum 0.065 over 66 task rows (`report_numbers.txt`), so force does
not drive the shift.

Reading:
- **Placement drift is real and well above the noise floor.** The median per-channel amplitude change vs Day 1 is
  about 0.11 ln units, about 2× the within-trial floor. MMD² is about 10× the floor.
- **There is no monotonic trend over 11 days.** Day-to-day shift is about as large as shift vs Day 1. This fits re-placement noise, not slow
  drift. With n=2-3 subjects this is a first look only.
- **The domain-classifier AUC saturates at 1.0** for almost every day pair, including the gain-normalised version. With 300+ channels,
  any re-placement is perfectly separable, so AUC does not rank days. Use rms_dlog and MMD² as the graded metrics.
- **Day 1 Session 2 is not a same-condition reference.** Its `MVC` field is 7.3-9.0 against 28.2-31.6 in Session 1,
  rest RMS is similar, and active RMS is lower (`session_check.csv`). Sessions are different conditions. That they are different grasps is an ASSUMPTION; the record
  does not define sessions. Its numbers in the tables (rms_dlog 0.68 median) must not be read as "within-day drift".
- ASSUMPTION: Tasks 1/2/3 are 10/30/50% MVC. The measured plateau force is 0.10/0.30/0.49 of the file's force scale (`session_check.csv`);
  the %MVC meaning is not stated in the record.

## A2. CEMHSEY drift, TASK2 round (2026-12-02): 6 subjects, full subset
**Data (real, not synthetic):** CEMHSEY GRASP S1-S6, Days 1-11, Session 1, Tasks 1-3, Trial 1, plus Day 1 Session 2 for S1-S3.
That is 207 files and 8.5 GB on disk. All of `/workspace/datasets` is 8.5 GiB, under the 20 GB cap. The 23 files missing in round 1 were fetched, and S4-S6 were added.
Fetch details are in `/workspace/datasets/cemhsey/DOWNLOAD_LOG.md` ("TASK2 round"): 110/122 on the first pass and all 12 failures on one resume pass,
at about 0.94 MB/s per worker with 2 workers. No UA spoofing. No figshare.
**Excluded by QC (new gate in `cemhsey_drift.py`):** `S4_Day1_Session1_Task1_Trial1.mat`. It has 256 force samples (8.5 Hz) and 3.9% nonzero
EMG, and the Zenodo record lists it as failed. S4's Day 1 reference is therefore Tasks 2-3 only. 206 files were analysed (`summary.json` qc).

Outputs (`results/cemhsey/`):
- `table_vs_day1.md` and `table_consecutive.md`: the plain per-day tables, 6 subjects
- `per_day.csv`, `per_task.csv`, `summary.json`
- `report_numbers.txt` (from `scripts/cemhsey_report_numbers.py`)
- `force_check.txt` (from `scripts/cemhsey_force_check.py`)

The metrics and the method are unchanged from A.
**Do not rank by AUC.** It is 1.000 at the median, both vs Day 1 (min 0.904, n=60) and day to day (min 0.701), so it is saturated.

| comparison (median [min-max] over subject-days) | n | rms_dlog | mmd2 | map_r | source |
|---|---|---|---|---|---|
| noise floor: halves of the same Day 1 trial | 6 | 0.058 [0.038-0.144] | 0.089 [0.028-0.266] | 0.998 [0.978-0.998] | summary.json |
| day d vs Day 1, all subjects | 60 | 0.144 [0.057-0.678] | 1.202 [0.209-1.407] | 0.807 [0.517-0.985] | summary.json |
| day d vs day d-1, all subjects | 60 | 0.148 [0.058-0.381] | 1.041 [0.169-1.357] | 0.910 [0.537-0.994] | summary.json |
| vs Day 1, S1-S3 / S4-S6 | 30 / 30 | 0.117 / 0.221 | 1.187 / 1.222 | 0.873 / 0.781 | report_numbers.txt |

Per subject, vs Day 1, 10 days each (`report_numbers.txt`):

| subject | median rms_dlog | median mmd2 | Spearman(day, rms_dlog) | Spearman(day, mmd2) |
|---|---|---|---|---|
| S1 | 0.105 | 0.318 | 0.12 (p=0.751) | 0.19 (p=0.603) |
| S2 | 0.115 | 1.224 | 0.70 (p=0.025) | 0.12 (p=0.751) |
| S3 | 0.122 | 1.198 | 0.27 (p=0.446) | 0.04 (p=0.907) |
| S4 | 0.112 | 1.222 | 0.42 (p=0.229) | −0.16 (p=0.651) |
| S5 | 0.259 | 1.194 | 0.53 (p=0.117) | 0.44 (p=0.200) |
| S6 | 0.397 | 1.266 | 0.82 (p=0.004) | 0.82 (p=0.004) |

Each p-value is per subject with 10 days and is uncorrected for 6 subjects × 2 metrics. Read them as descriptive.

Reading:
- **Every subject-day is above the noise floor.** The pooled median rms_dlog vs Day 1 is 0.144, about 2.5× the 0.058 within-trial floor. Median MMD² is 1.202,
  about 13× the 0.089 floor.
- **MMD² is also near its ceiling.** Five of six subjects sit at about 1.2-1.4 on almost every day, and only S1 is graded (0.21-0.99). MMD² separates
  "same placement" from "re-placed" but barely ranks days. **rms_dlog is the most graded metric** and the one to use for day-to-day size.
- **Subjects differ a lot.** S1-S4 have a median rms_dlog of 0.105-0.122, about 11-13% per-channel amplitude change. S5 is at 0.259 and S6 at 0.397.
- **Re-placement noise vs drift:** in S1, S3 and S4, day-to-day shift is about as large as shift from Day 1, with no significant trend, which is consistent with re-placement
  noise. **S6 has a clear monotonic rise**: rms_dlog goes from 0.239 on Day 2 to 0.678 on Day 11 (`table_vs_day1.md`) and gain_log reaches 1.023 on
  Day 11 Task 2 (`force_check.txt`), i.e. amplitude about 2.8× Day 1. S2 (rho 0.70) and S5 (0.53) lean the same way, so slow drift on top of
  re-placement can't be ruled out for some subjects. ASSUMPTION / not tested: the cause (skin, electrode, gel, adaptation) is unknown.
- **Force check:** 17 of 170 task rows vs Day 1 differ in plateau force by more than 10%, and all 17 are S6 Tasks 1-2. S6's Day 1 force was low
  (0.083 / 0.262 against about 0.10 / 0.29 later). That 11-39% force excess is far too small to give a 2.8× amplitude rise, and S6's
  force-matched rows (Task 3 only, n=13) still have median rms_dlog 0.377 (`force_check.txt`). So S6's trend is not explained by force.
  For S1-S5 every row is force-matched within 10%.
- Still valid from round 1: Day 1 Session 2 is a different condition (its MVC field is about 3.5× lower) and is not a same-condition reference
  (S1-S3 only; S4-S6 have no Session 2 files). ASSUMPTION: Tasks 1/2/3 are 10/30/50% MVC.

## B. ULTRA-MoCap onset (N1/N7): `scripts/ultra_mocap_onset.py`
The script uses the repo `Harness`, `EmgOnsetDetector`, `ImuOnsetDetector` and `LatencyConfig()` **unchanged**. The gate is
`required_ms("total")` = 68.67 ms in proportional mode. lead = angle onset − EMG onset. It reports n, misses, median, IQR,
p5-p95, mean/SD, the share ≥ gate, and a subject-cluster bootstrap 95% CI of the median, all labelled ESTIMATE (not the
PLAN.md 16x3 test). Input is per-trial npz. **A converter from the raw ULTRA-MoCap format is still to be written** once the files are available.

**All numbers below are SYNTHETIC** (repo sources, 13 subjects × 1 session × 10 trials, true lead 80 ms, seed 18). They show only
that the pipeline runs. They say nothing about ULTRA-MoCap.
| run | n valid/total | median | IQR | p5 / p95 | CI95 median | share ≥ 68.67 | error vs truth (mean) | file |
|---|---|---|---|---|---|---|---|---|
| MinJerkSource | 130/130 | 77.40 | 18.15 | 57.89 / 101.98 | 71.94-82.84 | 0.754 | −4.19 ms | results/ultra-mocap/synthetic_minjerk/summary.json |
| SyntheticSource (crit. damped) | 130/130 | 77.53 | 19.44 | 57.88 / 103.13 | 71.69-82.48 | 0.754 | −4.11 ms | results/ultra-mocap/synthetic_cd/summary.json |

The npz loader path (`--data`) gives per-trial leads identical to the direct run: md5 of the lead_ms column matches
(`results/ultra-mocap/synthetic_npz_loader/`). The detector reads about 4 ms short on these SYNTHETIC trials, which is consistent with the
README's known lateness. ASSUMPTION/risk: the repo detectors need ≥ 1.0 s of rest at trial start. ULTRA-MoCap trials may not
have that, and such trials would count as misses.

## Exact rerun commands
```
P=/workspace/venvs/py312/bin/python; cd /workspace/claude_sessions/18_datasets-drift-onset
bash scripts/fetch_cemhsey_subset.sh            # round-1 subset fetch (S1-S3), skips complete files
bash scripts/fetch_task2.sh                     # TASK2 fetch (missing S1-S3 files + S4-S6), skips complete files, timeout 600 s per file
cd /tmp && $P -I /workspace/claude_sessions/18_datasets-drift-onset/scripts/cemhsey_drift.py --out /workspace/claude_sessions/18_datasets-drift-onset/results/cemhsey
$P -I /workspace/claude_sessions/18_datasets-drift-onset/scripts/cemhsey_session_check.py
cd /workspace/claude_sessions/18_datasets-drift-onset
$P -I scripts/cemhsey_report_numbers.py > results/cemhsey/report_numbers.txt
$P -I scripts/cemhsey_force_check.py > results/cemhsey/force_check.txt
$P -I scripts/ultra_mocap_onset.py --synthetic minjerk --out results/ultra-mocap/synthetic_minjerk
$P -I scripts/ultra_mocap_onset.py --synthetic cd --out results/ultra-mocap/synthetic_cd
$P -I scripts/make_synthetic_npz.py results/ultra-mocap/synthetic_npz_in
$P -I scripts/ultra_mocap_onset.py --data results/ultra-mocap/synthetic_npz_in --out results/ultra-mocap/synthetic_npz_loader
# real data, once converted:  $P -I scripts/ultra_mocap_onset.py --data /workspace/datasets/ultra-mocap/npz --out results/ultra-mocap/real
```
`cemhsey_drift.py` caches features in `results/cemhsey/features/`. Delete that folder to recompute them from the .mat files.

## Open items
1. ULTRA-MoCap: Charlie's browser download into `/workspace/datasets/ultra-mocap/raw-data/`, then a converter, then a real run (`BLOCKED_ultra-mocap.md`).
2. ~~CEMHSEY: 23 subset files missing~~ fetched in TASK2. The subset is complete for S1-S6. Only the corrupt source file S4 D1 T1 is excluded.
2b. Not downloaded (by plan): GRASP S7-S13, GESTURE S1-S6, Sessions 2-7 (except S1-S3 Day 1 Session 2), all Trial 2 files.
2c. S6 (and maybe S2/S5) show a monotonic amplitude rise over 11 days. Check whether this holds on Trial 2 / other sessions before
    using it as evidence of slow drift. MMD² and AUC are near their ceilings. Use rms_dlog for day-to-day size.
3. A proper same-condition within-day reference needs the Trial 2 files (not downloaded).
4. Drift results are from 2-3 subjects. More subjects (S4-S13) are needed before any conclusion.
5. `/workspace/datasets/scripts/fetch.sh` still contains a spoofed Chrome UA. Recommend deleting it or fixing it so no one reuses it.
6. The session wall clock jumped (03:24 → 07:10 KST) while the box was idle. Runtime of the actual work was about 1.5 h.
