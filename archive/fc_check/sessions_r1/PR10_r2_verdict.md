# FC gate check, round 2/3: PR #10 `feat/dataset-rates` (S2), head 90493dc6, 2026-11-26 KST

Previous: `PR10_verdict.md` (round 1, head 46f8b52, PARTIAL). New commits: 256ca50 (a plain merge of origin/main afafe8b; `git show --remerge-diff` is empty, so no hand edits) and 90493dc (README regenerated, new `scripts/dataset_rates_check.py`, CLI builds the detectors early, 4 new tests). Everything here is SYNTHETIC. Read-only: scratch in `src_PR10_r2/` (repo, worktrees `head_90493dc`, `main_afafe8b`, `r1_46f8b52`, outputs in `out/`). No comments, pushes or edits.

## Method
1. FC's own paired rate code (from `check_PR10_rates.py`) rerun at 90493dc: seeds 100–115, 4x3x6, both sources, 4 rates. FC's own low-rate CLI runs, with FC parsing trials.csv and summary.json itself. FC's recompute of the test-suite draws (seeds 0–1).
2. The author's `scripts/dataset_rates_check.py` run from a fresh clone at 90493dc with no PYTHONPATH, at `--procs 1` and `--procs 2`, then diffed against step 1 and against the README text.
3. CLI boundary runs for `--fs-imu` and `--fs-emg`. The thresholds were derived with pint and Fraction.
4. Defaults: CLI on main afafe8b vs head in 4 configurations. Python API at too-low rates.
5. pytest on 3.11.18 and 3.12.16, ruff 0.17.6, CI check-runs, and the PR body read line by line.
Script: `check_PR10_r2.py` → `check_PR10_r2_out.txt`.

## Verdict table
| # | Section | Claim | Status | Severity | Evidence | Correct value |
|---|---|---|---|---|---|---|
| 1 | README rates paragraph | Shift at most 0.17 ms; every 95% CI contains 0; no misses; SD −1.0% to +6.6%; bias about −4 ms; SNR 15 only; `dataset_rates_check.py` part 1, current seeding | VERIFIED | — | FC code at head: max \|shift\| 0.170, all CIs contain 0, misses 0/0 in each cell of 1152, SD ×0.990–×1.066, base means −3.93/−3.85. All 8 rows match round-1 main+#10 string for string. The author's part 1 matches FC numerically in every row, and its summary line is identical | — |
| 2 | Provenance / reproducibility | README numbers come from a committed script that runs from a clean checkout | VERIFIED | — | Fresh clone, no PYTHONPATH: rc 0, no stderr. `--procs 1` and `2` are byte-identical, stdout equals the `--out` file, and the tracked tree is unchanged after the run. Every README number equals the script output after the README's own rounding (0.170→0.17; −1.0%/+6.6%; 91.6/88.3/111.7/213.1/328.2) | — |
| 3 | README low-rate values (S2 #27 / R1 #6) | 2x1x3, seed 0, mean true lead 91.6 ms: 88.3 at 2000 Hz, 111.7 at 100, 213.1 at 50 (1 of 6 missed), 328.2 at 45; exit 0; nothing below 1000 Hz tested for accuracy | VERIFIED | — | FC CLI runs: 88.34 / 111.66 / 213.11 / 328.20; true mean 91.621 in every run; missed 0/0/1/0 of 6; rc 0 each. Author part 2 matches | — |
| 4 | README rule | EMG "below about 44.4 Hz" and IMU "20 Hz or less" raise ValueError; in the CLI, argparse error exit 2 | VERIFIED | nit | IMU: 19.999, 20, 20.0 → rc 2, "below Nyquist", no traceback, no output written; 20.001 → rc 0. Exact rule fs_imu > 20 Hz (strict), which matches "20 Hz or less". EMG: exact cutoff 0.45·fs > 20 ⇒ fs > 400/9 = 44.444… Hz. 44, 44.4, 44.444, 44.4444444444 → rc 2; 44.4445 → rc 0. "About 44.4" is loose but right | Optional: "at or below 400/9 ≈ 44.44 Hz" |
| 5 | CLI validation | 0, negative, non-numeric, nan, inf, default | VERIFIED | — | 0/−1/−20/nan/inf → rc 2, "must be a finite sample rate > 0 Hz". 'abc' and '' → rc 2, argparse "invalid float value". 1e-300 → rc 2 (Nyquist). Default → rc 0, demo fs 2000/150. Help text gives the defaults. Code, README, PR body and test comments state the same rule | — |
| 6 | R1 #9 | Too-low rates are now argparse errors, not tracebacks | RESOLVED | — | Was `--fs-imu 20/10/5` → traceback, exit 1. Now rc 2 with the reason. The new test `test_cli_rates_too_low_for_filters_are_argparse_errors` (4 cases) checks rc 2, no "Traceback", and no output dir | — |
| 7 | Python API | "raises a ValueError" | VERIFIED | nit | `SyntheticSource(fs_imu=20)` / `(fs_emg=44)` construct fine. The ValueError comes when `Harness.run` builds the detectors. True as written, but it fires at run time, not at construction | — |
| 8 | Defaults | Unchanged after merging main | VERIFIED | — | main afafe8b vs head: trials.csv byte-identical in default, `--triggered`, `--seeds 3`, `--true-lead-ms 62` (default sha 262e0ca7…). summary.json is identical apart from the two `demo.fs_*` keys. Explicit 2000/150 equals the default | — |
| 9 | Test-file docstring / comment | "≤0.17 ms … −1.0% to +6.6%; no missed trials"; "3.08–3.79 ms measured; 2000/150 Hz gives 3.27–3.38" | VERIFIED | — | FC recompute, pooled over seeds 0–1 as the test does: other rates 3.08–3.79, base 3.27/3.38, 0/144 missed. Author part 3 matches | — |
| 10 | PR body evidence table + old-seeding block | 8 rows on #7 seeding; old-seeding block labelled superseded; old low-rate values 90.4/411.2/645.9 (2 of 6 missed at 45 Hz) | VERIFIED | — | The rows equal FC's numbers. The old block sits under a "superseded" `<details>`. The author's part 2 run against a scratch copy of 46f8b52 gives 90.4/411.2/645.9 and 2/6 at 45 Hz, the same as FC round-1 `check_PR10_cli_out.txt` | — |
| 11 | Tests / lint / CI | 133 passed, 7 xfailed (140 = 117 + 19 + 4); 23 new tests; ruff clean | VERIFIED | — | 3.11.18: 133 passed / 7 xfailed; 3.12.16: same. `test_dataset_rates.py` collects 23. ruff "All checks passed!". CI at 90493dc: test 3.11/3.12 × 2 events, 4/4 success (2026-11-26 09:49–09:50 KST) | — |
| 12 | PR body merge simulation | New head vs #11 and #12 onto main: all 6 orders clean, same tree; `refine_wait_sd.py` byte-identical | VERIFIED | — | See `PR8_13_conflicts.md` (all 720 orders of #8–#13 clean, one final tree). `refine_wait_sd.py` sha 36920d07… is unchanged since round 1 | — |
| 13 | New: IMU low-rate accuracy | (README is silent on IMU rates between 20 and 125 Hz) | GAP | minor (docs) | Accepted with exit 0 and shifts the lead. 2x1x3, seed 0, same draws: 88.3 ms at 150 Hz, but 75.2 at 20.001, 82.6 at 20.5, 83.4 at 21, 81.1 at 25. The README's accuracy caveat only covers EMG below 1000 Hz. IMU accuracy is tested at 125/150 only | Add one clause: IMU rates below 125 Hz are untested for accuracy and can shift the lead (synthetic) |
| 14 | New: label | "mean measured lead" | VERIFIED | nit | It is the pooled mean of subject means (the summary's `mean_lead_ms`). At 50 Hz, with one miss, the plain trial mean is 211.5 against 213.1. The script header says "pooled mean lead", the README just says "mean" | Optional: "pooled mean lead" |

## Flag resolution (round 1 → round 2, from the text at 90493dc)
| R1 # | Flag | Severity | Status | Evidence |
|---|---|---|---|---|
| 4 | README rates numbers are pre-#7 and unlabelled | major (docs) | **RESOLVED** | Regenerated on #7 seeding: 0.17 ms, −1.0% to +6.6%, no misses. Labelled "with the current `SeedSequence` seeding" with the script named. Reproduces exactly from a clean clone (rows 1–2) |
| 6 | Low-rate behaviour under-described in the README | minor | **RESOLVED** | The README now says the band narrows below 1000 Hz, leads can be badly wrong with no error, gives the 100/50/45 Hz values, and says nothing below 1000 Hz is tested (row 3). Residual: the same gap exists for IMU rates (row 13, minor) |
| 9 | CLI Nyquist errors surface as tracebacks | nit | **RESOLVED** | rc 2, no traceback (rows 4–6) |
| others (1–3, 5, 7, 8, 10–12) | — | — | Still VERIFIED | Defaults byte-identical (row 8); refine script unchanged; test counts (row 11) |

## Overall: **PASS** (minor and nits only)
All 3 round-1 flags are resolved in the text. Every README rate and low-rate number reproduces exactly from FC's own code and from the author's committed script on a clean checkout. The argparse rule matches the code, README, PR body and tests at every boundary tested. The only new item is a minor docs gap on IMU low-rate accuracy.

Counts: 14 rows. 12 VERIFIED (3 with nits: rows 4, 7, 14), 1 RESOLVED, 1 GAP (minor). 0 critical, 0 major. Flags: 3/3 resolved.

## Top 3
1. **IMU low-rate accuracy isn't mentioned (#13, minor).** `--fs-imu` just above 20 Hz runs with exit 0 and moves the lead 5–13 ms on a 2x1x3 run (75.2 ms at 20.001 Hz against 88.3 at 150). The README caveat covers EMG only.
2. **The EMG cutoff wording is loose (#4, nit).** The exact rule is fs > 400/9 ≈ 44.44 Hz, so 44.40–44.44 is also rejected. Just above it (44.4445 Hz) the run exits 0 with 3/6 missed and a 730 ms mean. The README's "badly wrong, with no error" already covers that.
3. **Labels (#7, #14, nits).** The ValueError fires at `Harness.run`, not at source construction. "Mean measured lead" is the pooled mean of subject means.

## Appendix: check script
- `check_PR10_r2.py` → `check_PR10_r2_out.txt` (parts A–H). JSON in `src_PR10_r2/out/check_PR10_r2.json`
- Author script outputs: `src_PR10_r2/out/author_p1.md`, `author_p2.md`, `author_p{1,2}_stdout.txt`, `author_part2_on_46f8b52.md`
- `src_PR10_r2/out/pytest_head.txt`, `ruff_head.txt`; `src_PR10_r2/r2_last_commit.diff`; `src_PR10_r2/repo/PR_BODY_r2.md`
- Round-1 basis: `check_PR10_rates.py` / `check_PR10_rates_out.txt` (main+#10 section), `check_PR10_cli_out.txt`
- Merge / semantic interaction: `check_PR8_13_merge.sh` → `PR8_13_conflicts.md`
