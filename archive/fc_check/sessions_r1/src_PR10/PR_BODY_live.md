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
  - `summary.json` now records `demo.fs_emg_hz` and `demo.fs_imu_hz`.
- `detect.py`
  - `EmgOnsetDetector` raises a `ValueError` only if the band can't be built at the rate. The upper edge is still capped at 0.45·fs, so the band is unchanged at every rate ≥ 1000 Hz, and a low rate such as 100 Hz is accepted with a 20–45 Hz band (Fact Checker S2 #27).
  - `ImuOnsetDetector` raises if `smooth_hz` is at or above Nyquist.
  - Detector behaviour at valid rates is unchanged.
- `README.md`: a short "Sample rates are parameters" paragraph.
- `tests/test_dataset_rates.py`: 19 new tests.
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
Mean lead error (measured − true), 16 seeds × 72 trials per cell. Each rate is paired by trial with 2000/150 Hz (the true lead and onset draws are shared), and the t-test is on the 16 seed means:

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

- **This check is at SNR 15 only.** No detectable shift in the mean there. The per-trial SD is 3–17% larger.
- The HS02 recording sits about 3 times below that SNR (burst/baseline 4.7 against 15; first-order the same quantity). At SNR 4.7 Fact Checker's paired shift for 1000/125 Hz is +0.64 ms (95% CI −0.25 to +1.52), with SD 7.12 against 6.23 ms (`check_S2_out.txt` §I).
- Per-trial lead-error SD on the **same seeds** (100–115, 1152 trials): 3.05 ms at SNR 15 and 6.28 ms at SNR 4.7; on seeds 500–515 it is 3.01 and 6.23 ms. With the seeding after #7 the same check gives 3.10 → 5.87 and 3.06 → 5.96 ms (`10_pr-cleanup/scripts/snr_gap_same_seeds.py` → `out/snr_gap_{31bf3c4,afafe8b}.txt`).
- The ≈ −4 ms offset is the smoothstep-burst bias that is already documented.
- Script: `/workspace/claude_sessions/2_real-rise-times/scripts/final_checks.py`. Output: `.../out/final_checks.txt` (b).

## Known issue on this branch's base, fixed on main by #7
`SyntheticSource` seeds the subject offset with `[seed, s]` and the session with `[seed, s, ss]`. At `ss = 0` numpy treats these as the same seed, so session 0's offset is exactly 0.75 × the subject offset (corr 1.0000; `final_checks.txt` (c)). This is the collision FC found in `fc4_study.py`/`ps_study.py`. Fixing it changes every default synthetic draw, so it needs its own PR. **It was fixed in #7 (merged 2026-11-23), after this branch was cut from 504c035.** The numbers here are from the old seeding.

## Checks
- Full `pytest -q` with `PYTHONPATH=src` on the clean commit eaceb3f (`out/pytest_commit.txt`): 113 passed, 7 xfailed on Python 3.11 and on 3.12.
- Base 504c035 on 3.12 (`out/pytest_base504c035.txt`): 94 passed, 7 xfailed. The 7 xfails were already there, and 94 + 19 new tests = 113.
- The second commit changes only the README, a test docstring and a test comment. After it, the new test file passes on both Pythons (`out/pytest_docs_commit.txt`).
- `ruff check .` passes on both commits (ruff 0.17.6).
- `/tmp/venv-ci-3.11` and `3.12` were missing after a box restart and were rebuilt with numpy, scipy, pytest and ruff, without an editable install. Versions are in `out/versions.txt`.

🤖 Generated with [Claude Code](https://claude.com/claude-code)


---
For Fact Checker review. Do not merge until Charlie approves. Numbers are SYNTHETIC where labelled.
