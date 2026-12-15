# Session 15: PR #10 fix round 1 (after FC PARTIAL), 2026-11-26 KST

PR: https://github.com/bermuda-xrs/Sandevistan/pull/10 (still **DRAFT**, open, not merged)
Branch `feat/dataset-rates`: 46f8b52 → **90493dc6979f54d3d6eef16974fdc5643e304899** (normal fast-forward push; no force-push or rebase).

New commits:
- `256ca50`: merge of `origin/main` afafe8b (#6, #7) into the branch. It was a clean merge commit, and its tree is c2a0036, the same tree as FC's `merge_sim/main_plus_10`.
- `90493dc`: regenerated README numbers, new `scripts/dataset_rates_check.py`, the CLI low-rate fix and a test.

All simulated numbers below are **SYNTHETIC**. Protected values were not changed: the 68.67 ms gate, proportional mode, 30 ms hold, 6 ms margin, 10% miss cap, 1.0 s/12-SD baseline, 2000/150 Hz defaults and 16x3 `PLANNED_SHAPE`. The only `src/` change is in `cli.py`: it builds the default detectors once to validate the rates.

## CI on 90493dc (GitHub check-runs API, saved in `results/checks.json`)
| Check | Event | Result | Completed (UTC) |
|---|---|---|---|
| test (3.11) | push (run 45731252217) | success | 2026-11-26T00:50:50Z |
| test (3.12) | push | success | 2026-11-26T00:49:50Z |
| test (3.11) | pull_request (run 45731257028) | success | 2026-11-26T00:50:39Z |
| test (3.12) | pull_request | success | 2026-11-26T00:50:48Z |

The `claude` and `cursor` check suites on the commit have no runs and no conclusion. They are not CI.

## Per-item status
| Item | Status | What was done | Source of every number |
|---|---|---|---|
| MAJOR: README rate numbers were pre-#7 and unlabelled (FC #4) | **FIXED (regenerated)** | I merged `origin/main` into the branch to get the #7 seeding and wrote a committed script for the numbers. The README now says: max shift **0.17 ms**, every 95% CI contains 0, per-trial SD change **−1.0% to +6.6%**, **no misses**, SNR 15 only. The test-file docstring was updated the same way. | `scripts/dataset_rates_check.py` part 1 at 90493dc (tree = 256ca50) → `results/dataset_rates_check.md` §1: max \|shift\| 0.170 ms, all CIs contain 0: True, SD −1.0% to +6.6%, misses 0–0 of 1152. All 8 rows match FC's main+#10 output (`/workspace/fc_check/sessions_r1/check_PR10_rates_out.txt`) to 2 dp. My code is my own implementation of the same paired design. |
| ADDENDUM 1: PR #10 body | **FIXED** | The main evidence table is now on main's seeding. The old table is kept in a collapsed block labelled "old seeding (pre-#7, 46f8b52), superseded". The "Known issue" section became a "Seeding (#7)" section. FC's SNR-4.7 figures are labelled old seeding. Low-rate results and the new checks were added. | Body before and after: `results/pr10_body_before.md`, `results/pr10_body_after.md`. API response `results/pr10_after.json` (draft: true, merged: false) |
| ADDENDUM 1: stay mergeable with #11/#12 in any order | **VERIFIED** | Merge simulation in a scratch clone, onto main afafe8b, with #11 at 126e56d and #12 at 38cc50a (checked as current via the API). All 6 orders are clean and give the same tree, 074b894. The refine paragraph appears once. `refine_wait_sd.py` is byte-identical in all 3 heads (1 distinct SHA-256). I didn't touch the shared refine hunk or script, or the #11/#12 branches. | `scripts/merge_sim_10_11_12.sh 90493dc` → `results/merge_sim_out.txt` |
| Minor: finish the #27 fix in the README (FC #6) | **FIXED, values differ from FC's** | The README now says: below 1000 Hz the band narrows and leads can be badly wrong with exit 0, and nothing below 1000 Hz is tested for accuracy. **On the merged branch (#7 seeding)** the 2x1x3 seed-0 CLI run gives a mean measured lead of 88.3 ms at 2000 Hz, **111.7 ms at 100 Hz, 213.1 ms at 50 Hz (1/6 missed) and 328.2 ms at 45 Hz (0/6 missed)**, against a mean true lead of 91.6 ms. FC's 90 / 411 ms and 2/6 are from the **old seeding**: the same script at 46f8b52 gives 90.4 / 411.2 / 645.9 ms with 2/6 missed at 45 Hz, which reproduces FC exactly. So the README uses the values the code gives on the branch, not FC's. | `scripts/dataset_rates_check.py` part 2 → `results/dataset_rates_check.md` §2 (90493dc). The same script, copied into a temporary 46f8b52 worktree, → `results/dataset_rates_check_part2_at_46f8b52.md` |
| Nit: `--fs-imu` ≤ 20 Hz traceback (FC #9) | **FIXED + test** | After `check_rate`, `cli.py` builds `EmgOnsetDetector(fs_emg)` and `ImuOnsetDetector(fs_imu)` inside the existing `try`, so their `ValueError` becomes `p.error`. `--fs-imu 20/10/5` and `--fs-emg 44` (which also gave a traceback) now exit 2 with the reason. The new test `test_cli_rates_too_low_for_filters_are_argparse_errors` (4 cases) checks exit 2, the message, no "Traceback" and no output dir. | Manual run: `--fs-imu 20` → "error: IMU smooth_hz 10 Hz must be below Nyquist (10 Hz)" rc=2; `--fs-emg 44` → "error: EMG band (20.0, 450.0) Hz does not fit fs = 44 Hz …" rc=2 |
| Test comment numbers | **UPDATED** | The `test_lead_accuracy_at_dataset_rates` comment had pre-#7 figures. It now says "3.08-3.79 ms measured; 2000/150 Hz gives 3.27-3.38". | `scripts/dataset_rates_check.py` part 3 → `results/dataset_rates_check.md` §3 |
| Local tests | **PASS** | `PYTHONPATH=src pytest -q`: **133 passed, 7 xfailed** on 3.11.18 and on 3.12.16. That is 140 collected = main's 117 + #10's 19 + 4 new. `ruff check .` (0.17.6): all checks passed on both. | `results/pytest_py311.txt`, `results/pytest_py312.txt`, `results/versions.txt` (numpy 2.4.6 / scipy 1.17.1 on 3.11; numpy 2.5.5 / scipy 1.18.1 on 3.12) |

## Notes
- **Merge of main into #10:** I merged `origin/main` into the branch with a normal merge commit (256ca50), as TASK allowed. As a result, PR #10's diff against main no longer contains #6/#7 changes. Its tree is identical to FC's simulated main+#10.
- **Script provenance:** part 3 of `scripts/dataset_rates_check.py` (`suite_seed_draws` and `--parts`) appeared in the file while I was writing it; I hadn't written it in my first draft. I reviewed it and it does what its docstring says. All three parts ran together in one invocation, and that invocation produced `results/dataset_rates_check.md`.
- **Processes:** the rate check ran with `--procs 2`, which is 2 worker processes plus an idle parent. Tests ran one after the other, 3.12 then 3.11.
- External claims: the dataset rates (Lucchetti 2025 doi:10.1038/s41597-025-06174-3; Rojas-Martinez 2020 doi:10.1038/s41597-020-00717-6) are unchanged README text from the passed S2 work. I added no new external claims.
- Nothing was merged. Figshare was not touched.

## Open items
- FC's SNR-4.7 paired shift (+0.64 ms, CI −0.25..+1.52) is still on the old seeding. It is labelled that way in the PR body and was not rerun.
- `results/` and `merge_scratch/` (scratch clone) are in this session folder, not in the repo. The README cites only the committed script.
- PR #10 still needs an FC re-check and Charlie's approval before any merge.
