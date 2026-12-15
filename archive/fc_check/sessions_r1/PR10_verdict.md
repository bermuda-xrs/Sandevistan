# FC gate check: PR #10 `feat/dataset-rates` (S2), head 46f8b52, 2026-11-26 KST

Base: merge-base 504c035 (main is now afafe8b, after #6 and #7). Reference: S2 REPORT_v2, `S2_v2_verdict.md` (PASS), `check_S2_v2.py`. Everything here is SYNTHETIC except the HS02 facts quoted from the passed S2 work. Read-only: scratch copies in `src_PR10/` (repo, `base_504c035`, `main_afafe8b`) and `merge_sim/`. No comments or pushes.

## Method
1. Diff 504c035...46f8b52 (`src_PR10/pr10.diff`). Files: README, `scripts/refine_wait_sd.py` (new), `src/emg_onset_lead/{cli,detect,sources}.py`, `tests/test_dataset_rates.py` (new). `git diff 31bf3c4 46f8b52` touches only the README and the new script, so the src and tests are the ones FC passed in S2 round 2.
2. CLI on base vs head, and on main vs main+#10, in 4 configurations: default, `--triggered`, `--seeds 3`, `--true-lead-ms 62`. Compared trials.csv bytes and summary.json (`check_PR10_cli.py`). Then rate edge cases on head.
3. FC's own paired rate-shift code (`check_PR10_rates.py`) on head (old seeding) and on main+#10 (#7 seeding), seeds 100–115, 4x3x6 trials, both sources, 4 rates.
4. `scripts/refine_wait_sd.py` run at head; `pytest` (PYTHONPATH=src) and `ruff check`; CI check-runs.

## Verdict table
| # | Section | Claim | Status | Severity | Evidence / correct value |
|---|---|---|---|---|---|
| 1 | src defaults | Defaults unchanged (2000/150 Hz); detector behaviour at valid rates unchanged | VERIFIED | — | trials.csv byte-identical, base vs head, in all 4 configurations. summary.json is identical apart from the 2 new `demo.fs_*` keys. Same result for main afafe8b vs main+#10. Explicit `--fs-emg 2000 --fs-imu 150` gives the same output as the defaults |
| 2 | Protected values | 68.67 gate, proportional, 30 ms hold, 6 ms margin, 10% cap, baseline, 16x3 untouched | VERIFIED | — | No diff line touches latency/stats/harness constants. `sources.py` only names the defaults (same values) and adds `check_rate` + `__post_init__` |
| 3 | PR body table | 8 rows: shifts, CIs, SD 3.05→3.57 etc., misses 1/1 | VERIFIED | — | FC's own code on head reproduces all 8 rows to 2 dp (`check_PR10_rates_out.txt`). Max \|shift\| is 0.138, every CI contains 0, and SD is +3.4 to +17.1% |
| 4 | README rates paragraph | "shift at most 0.14 ms … SD 3–17% larger" | VERIFIED at head; **does not reproduce once merged onto main** | **major (docs)** | On main+#10 (#7 seeding), same seeds and design: max \|shift\| **0.170 ms** (SyntheticSource 2000/125 −0.17, MinJerk 2000/125 −0.17). All CIs still contain 0. SD change **−1.0 to +6.6%** (MinJerk 1000/150 is ×0.990). Misses are 0, not 1. The PR body says the numbers are pre-#7, but the README paragraph doesn't say so. Fix: label the numbers "old seeding (pre-#7)", or regenerate them on main. The conclusion ("no detectable shift in the mean") holds under both |
| 5 | README refine paragraph (the 24 ms fix) | 19.2/20.0 without the wait, 13.8/15.0 with it, \|mean\| ≤ 1.6, line fit ~36 ms late, 0.15/0.2 s SD 14.9–16.1 | VERIFIED | — | `refine_wait_sd.py` at head: 0.5 ms 20.02/19.24 (means +0.15/+1.52); 100 ms 15.03/13.81 (−0.07/+0.48); 0 ms line fit 13.41/13.49, +36.25/+35.60; 150/200 ms 15.89/14.87/16.07/15.04. Byte-identical to FC `s5/reconcile_24` values (13.4–13.5 / 19.2–20.0 / 13.8–15.0) |
| 6 | Round-2 leftover #27 | "Clear errors for unusable rates" (100 Hz accepted silently) | RESOLVED in PR body; **PARTLY** in README | minor | The PR body now says 100 Hz is accepted with a 20–45 Hz band. README: "A rate too low for the EMG band … raises a ValueError" is literally true, but only below 44.4 Hz. On head, CLI `--fs-emg 100` gives mean lead 90.4 ms, `50` gives 411 ms, and `45` misses 2/6, all with exit 0. README should say low rates are accepted with a narrowed band and can give badly wrong leads |
| 7 | Round-2 leftover #30 | SNR-15-only note | RESOLVED | — | README: "This check is at SNR 15 only." The PR body adds it in bold, with FC's SNR-4.7 +0.64 (−0.25..+1.52), SD 7.12 vs 6.23 (matches `check_S2_v2_out.txt` §I) |
| 8 | PR body | SNR-gap SD 3.05→6.28 / 3.01→6.23 (old); 3.10→5.87 / 3.06→5.96 (#7 seeding) | VERIFIED | — | Same as S2_v2 N1/N2 (FC part J: 3.045→6.276, 3.014→6.228; on 524059c 3.103→5.873, 3.064→5.959). `src/` at afafe8b equals 524059c |
| 9 | Validation | Bad rates (≤0, nan, inf) → argparse error, exit 2; IMU smooth ≥ Nyquist raises | VERIFIED | nit | 0/−5/nan/inf → exit 2 with message. But `--fs-imu 20/10/5` → **uncaught ValueError traceback, exit 1**, not an argparse error. The body only promises exit 2 for non-finite/≤0, so this isn't an overclaim |
| 10 | Tests | "19 new tests"; 113 passed / 7 xfailed | VERIFIED | — | 19 by parametrize count; head suite 113 passed, 7 xfailed. Merged main+#10+#11+#12: 139 passed, 7 xfailed (146 collected = 117 on main + 19 + 10) |
| 11 | Lint / CI | ruff clean; CI 4/4 | VERIFIED | — | `ruff check` (0.17.6) "All checks passed!". Check-runs at 46f8b52: test 3.11/3.12 × push/pull_request, all success (2026-11-23 07:26–07:28 KST) |
| 12 | Script provenance | `refine_wait_sd.py` "reproduces FC rather than adding independent seeds" | VERIFIED (disclosed) | — | Its docstring credits FC's generator and seeds. It is a reproduction, not an independent replicate |

## Overall: **PARTIAL**
The code does what it claims. Defaults are byte-identical on base and on main, protected values are untouched, the PR-body table reproduces exactly, and the 24 ms README fix reproduces. One required docs fix: the README rates numbers (≤ 0.14 ms, SD 3–17%) come from pre-#7 seeding and don't reproduce on main after merge (0.17 ms; −1 to +7%), and the README doesn't say so. The qualitative claim stands.

## Top 3
1. **README rates numbers are pre-#7 and unlabelled (#4).** On main+#10: max shift 0.17 ms (claim ≤ 0.14), SD −1.0 to +6.6% (claim 3–17%), 0 misses. Label them or regenerate.
2. **Low-rate behaviour is still under-described in the README (#6).** 45–100 Hz EMG runs with exit 0 and wildly wrong leads (90 ms at 100 Hz, 411 ms at 50 Hz on a 2x1x3 run). The PR body is now honest; the README isn't.
3. **CLI Nyquist errors surface as tracebacks (#9).** For example `--fs-imu 20` exits 1. Cosmetic.

## Appendix: check scripts
- `check_PR10_cli.py` → `check_PR10_cli_out.txt` (outputs in `pr10_cli/`)
- `check_PR10_rates.py` → `check_PR10_rates_out.txt`
- `src_PR10/refine_wait_sd_head.md`, `src_PR10/pytest_head.txt`, `src_PR10/ruff_head.txt`, `src_PR10/pr10.diff`, `src_PR10/PR_BODY_live.md`
- Merge trees: `check_PR10_11_12_merge.sh` (see `PR10_11_12_conflicts.md`)
- Round-2 basis: `check_S2_v2.py` / `check_S2_v2_out.txt`. Not rerun: the src/tests are byte-identical to the 31bf3c4 it ran on (`git diff 31bf3c4 46f8b52` = README + new script only)
