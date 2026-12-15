# Make EMG and IMU sample rates harness parameters (defaults unchanged)

## Why
The synthetic harness assumed EMG at 2000 Hz and angle/IMU at 150 Hz. The public datasets we are lining up use other rates:
- Lucchetti et al. 2025 (*Scientific Data*, doi:10.1038/s41597-025-06174-3): EMG at 1000 Hz and markers at 125 Hz. Verified in HS02.mat (`EmgFreq` = 1000, `KinFreq` = 125); see `/workspace/datasets-results.md` §a.
- Rojas-Martínez et al. 2020 (*Scientific Data*, doi:10.1038/s41597-020-00717-6): HD-EMG at 2048 Hz (dataset readme.pdf).

`SyntheticSource` already had `fs_emg`/`fs_imu` fields, but the CLI could not set them, nothing validated them, and a rate too low for the filters failed inside scipy with an unhelpful message.

## What changed
- `sources.py`
  - Adds the named defaults `DEFAULT_FS_EMG = 2000.0` and `DEFAULT_FS_IMU = 150.0`, with the same values as before.
  - Adds `check_rate()`, which accepts only finite rates > 0.
  - `SyntheticSource`/`MinJerkSource` now validate both rates in `__post_init__`.
- `cli.py`
  - New flags `--fs-emg` and `--fs-imu`. Both default to the old values and are passed to `SyntheticSource`.
  - A bad value (not finite, or <= 0) is an argparse error (exit 2).
  - The default detectors are built once after the rate check, so a rate they can't use (`--fs-imu` ≤ 20 Hz, `--fs-emg` below about 44.4 Hz) is also an argparse error (exit 2), not a traceback (Fact Checker PR10 #9).
  - `summary.json` now records `demo.fs_emg_hz` and `demo.fs_imu_hz`.
- `detect.py`
  - `EmgOnsetDetector` raises a `ValueError` only if the band can't be built at the rate. The upper edge is still capped at 0.45·fs, so the band is unchanged at every rate ≥ 1000 Hz, and a low rate such as 100 Hz is accepted with a 20–45 Hz band (Fact Checker S2 #27).
  - `ImuOnsetDetector` raises if `smooth_hz` is at or above Nyquist.
  - Detector behaviour at valid rates is unchanged.
- `README.md`: a short "Sample rates are parameters" paragraph. Its numbers are on main's seeding (#7) and come from `scripts/dataset_rates_check.py`. It says that EMG rates below 1000 Hz run with a narrowed band, can give badly wrong leads with exit 0, and are not tested for accuracy (Fact Checker S2 #27, PR10 #6).
- `scripts/dataset_rates_check.py` (new): part 1 is the paired rate table below, part 2 the low-rate CLI runs, and part 3 the draws behind the test-file comment.
- `tests/test_dataset_rates.py`: 23 new tests (19, plus 4 cases for the low-rate argparse errors).
- **This branch now merges `origin/main` (afafe8b: #6 and #7)** in a normal merge commit (256ca50), so it runs on the #7 `SeedSequence` seeding. No rebase or force-push.
  - Defaults are still 2000/150, and a trial at those defaults is still 8000/600 samples long.
  - Trials at 1000/125 and 2048/125 Hz carry their rates and are the right length.
  - Lead accuracy at 1000/125 and 2048/125 for `SyntheticSource` and `MinJerkSource`: no misses on the two test seeds, mean error inside the existing `SMOOTHSTEP_LEAD_BIAS_MS` band (−6, −1.5) ms, SD < 6 ms.
  - Bad rates are rejected by `check_rate`, both sources, both detectors and the CLI.
  - The CLI default and override reach `summary.json`, and the gate stays at 68.67 ms.

## Not changed
These protected values are untouched:
- the 68.67 ms gate (18.67 + 50)
- proportional mode as the default
- the 30 ms hold
- the 6 ms margin
- the 10% miss cap
- the 1.0 s / 12-SD baseline
- `PLANNED_SHAPE` 16×3

Existing tests weren't edited. No real-data loader ships: the CLI is still `--synthetic` only.

## Evidence (SYNTHETIC)
Mean lead error (measured − true), 16 seeds (100–115) × 72 trials per cell, **on main's seeding (#7), at 90493dc**. Each rate is paired by trial with 2000/150 Hz, so the true lead and onset draws are shared, and the t-test is on the 16 seed means. Source: `scripts/dataset_rates_check.py` part 1.

| Source | Rates | Mean error, default → this | Shift (95% CI) ms | Per-trial SD, default → this | Misses, default / this (of 1152) |
|---|---|---|---|---|---|
| SyntheticSource | 1000/125 | −3.93 → −4.06 | −0.13 (−0.38..+0.13) | 3.10 → 3.31 | 0 / 0 |
| SyntheticSource | 2048/125 | −3.93 → −3.93 | +0.01 (−0.18..+0.20) | 3.10 → 3.24 | 0 / 0 |
| SyntheticSource | 2000/125 | −3.93 → −4.10 | −0.17 (−0.38..+0.05) | 3.10 → 3.19 | 0 / 0 |
| SyntheticSource | 1000/150 | −3.93 → −3.86 | +0.07 (−0.18..+0.32) | 3.10 → 3.16 | 0 / 0 |
| MinJerkSource | 1000/125 | −3.85 → −3.95 | −0.10 (−0.37..+0.18) | 3.31 → 3.48 | 0 / 0 |
| MinJerkSource | 2048/125 | −3.85 → −3.93 | −0.08 (−0.34..+0.19) | 3.31 → 3.40 | 0 / 0 |
| MinJerkSource | 2000/125 | −3.85 → −4.02 | −0.17 (−0.43..+0.09) | 3.31 → 3.42 | 0 / 0 |
| MinJerkSource | 1000/150 | −3.85 → −3.89 | −0.04 (−0.37..+0.29) | 3.31 → 3.27 | 0 / 0 |

Max |shift| 0.170 ms, every 95% CI contains 0, and the per-trial SD changes by −1.0% to +6.6%. These match Fact Checker's main+#10 values (`check_PR10_rates_out.txt`).

<details><summary>Same check on the old seeding (pre-#7, head 46f8b52), superseded</summary>

| Source | Rates | Mean error, default → this | Shift (95% CI) ms | Per-trial SD, default → this | Misses, default / this (of 1152) |
|---|---|---|---|---|---|
| SyntheticSource | 1000/125 | −4.03 → −4.03 | +0.00 (−0.29..+0.29) | 3.05 → 3.57 | 1 / 1 |
| SyntheticSource | 2048/125 | −4.03 → −3.93 | +0.10 (−0.16..+0.35) | 3.05 → 3.36 | 1 / 1 |
| SyntheticSource | 2000/125 | −4.03 → −4.03 | −0.01 (−0.15..+0.14) | 3.05 → 3.15 | 1 / 1 |
| SyntheticSource | 1000/150 | −4.03 → −3.90 | +0.14 (−0.11..+0.39) | 3.05 → 3.40 | 1 / 1 |
| MinJerkSource | 1000/125 | −3.91 → −4.00 | −0.09 (−0.36..+0.18) | 3.21 → 3.69 | 1 / 1 |
| MinJerkSource | 2048/125 | −3.91 → −4.01 | −0.10 (−0.31..+0.11) | 3.21 → 3.49 | 1 / 1 |
| MinJerkSource | 2000/125 | −3.91 → −3.96 | −0.05 (−0.26..+0.15) | 3.21 → 3.39 | 1 / 1 |
| MinJerkSource | 1000/150 | −3.91 → −3.85 | +0.07 (−0.11..+0.25) | 3.21 → 3.55 | 1 / 1 |

Max |shift| 0.14 ms, SD +3.4% to +17.1%. Source: `/workspace/claude_sessions/2_real-rise-times/scripts/final_checks.py` → `out/final_checks.txt` (b). Fact Checker reproduced it at 46f8b52.
</details>

- **This check is at SNR 15 only.** No detectable shift in the mean there, on either seeding.
- The HS02 recording sits about 3 times below that SNR (burst/baseline 4.7 against 15; first-order the same quantity). At SNR 4.7 Fact Checker's paired shift for 1000/125 Hz is +0.64 ms (95% CI −0.25 to +1.52), with SD 7.12 against 6.23 ms (`check_S2_out.txt` §I; old seeding, not rerun on #7 seeding).
- Per-trial lead-error SD on the **same seeds** (100–115, 1152 trials): 3.05 ms at SNR 15 and 6.28 ms at SNR 4.7; on seeds 500–515 it is 3.01 and 6.23 ms. With the seeding after #7 the same check gives 3.10 → 5.87 and 3.06 → 5.96 ms (`10_pr-cleanup/scripts/snr_gap_same_seeds.py` → `out/snr_gap_{31bf3c4,afafe8b}.txt`).
- The ≈ −4 ms offset is the smoothstep-burst bias that is already documented.
- **Rates below 1000 Hz** (`scripts/dataset_rates_check.py` part 2; CLI, 2×1×3 trials, seed 0, mean true lead 91.6 ms; exit 0 in every case): the mean measured lead is 88.3 ms at 2000 Hz, 111.7 ms at 100 Hz, 213.1 ms at 50 Hz (1 of 6 trials missed) and 328.2 ms at 45 Hz. On the old seeding the same script at 46f8b52 gives 90.4 / 411.2 / 645.9 ms (2 of 6 missed at 45 Hz), which are Fact Checker's PR10 #6 values. The band narrows below 1000 Hz, and nothing there is tested for accuracy.

## Seeding (#7)
This branch was cut from 504c035, before #7 fixed the `SyntheticSource` seed collision (session 0's offset was exactly 0.75 × the subject offset). It now merges `origin/main` afafe8b (merge commit 256ca50), so its tests and README numbers use the #7 seeding. The old-seeding table above is kept for reference only.

## Checks
- At 90493dc, full `pytest -q` with `PYTHONPATH=src`: **133 passed, 7 xfailed** on Python 3.11.18 and on 3.12.16. That is 140 collected: main's 117, plus 19, plus 4 new.
- `ruff check .` passes (ruff 0.17.6).
- Merge simulation, new head vs #11 (126e56d) and #12 (38cc50a) onto main afafe8b: all 6 orders are clean and give the same tree. `scripts/refine_wait_sd.py` is byte-identical in all three.
- Earlier rounds: at eaceb3f, 113 passed / 7 xfailed on 3.11 and 3.12, and base 504c035 had 94 passed / 7 xfailed.

🤖 Generated with [Claude Code](https://claude.com/claude-code)


---
For Fact Checker review. Do not merge until Charlie approves. Numbers are SYNTHETIC where labelled.
