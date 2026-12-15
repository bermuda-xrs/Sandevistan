# FC report 2 of 3: PR #4 recheck at head cd035d8 (on 3cbc1d7; base 608a151)

Date: 2026-11-21 (KST). Read-only review: nothing was posted, pushed or commented. **All data synthetic.**
Fresh clone at `/tmp/fc_pr4_r2` (cd035d8020780b79914a858072bfc4f8ccc0abb4). The author's script was run in a scratch copy, `/tmp/fc_pr4_r2_scratch`. I ran my own harness first and compared with the author's numbers afterwards.

## Verdict: **PASS WITH UNVERIFIED ITEMS**. No critical WRONG/UNSAFE. Row 12/18 is **unchanged and still needs Charlie's margin call.**

The fix round does what it claims:
- Short isolated bursts are detected again (row 25 resolved).
- Every claimed short-burst number reproduces exactly.
- The guard-band numbers reproduce exactly with my own estimator.
- All 6 earlier grid jobs are bit-identical to 3cbc1d7, except the short-burst job, which was meant to change.

The 1.5x factor is a tradeoff point *inside* the noise tail, not a margin above it. It is safe at the nominal noise level, but false onsets rise steeply if the noise floor drifts above the baseline.

## Top 3 problems
1. **Row 12 stands (major, MISLEADING "conservative").** A device with a true lead of 74.67 ms, on the 40 ms smoothstep burst, passes:

   | Gate | Head cd035d8 | Base |
   |---|---|---|
   | 68.67 | 4/40 = 0.10 (CP 0.03–0.24) | 32/40 = 0.80 |
   | k=1 (68.81) | 0.10 | 0.75 |
   | k=2 (68.95) | 0.075 | 0.73 |
   | k=3 (69.09) | 0.075 | 0.73 |

   At 10 ms rise head passes 0.65 / 0.60 / 0.60 / 0.58 (68.67 / k=1 / k=2 / k=3). At 80 and 150 ms rise, 0/40 at every gate in both trees. The per-study raw results are identical to 3cbc1d7. The k-gates only take power away; they do not add any.
2. **1.5x is a fitted point, not a margin (major, MISLEADING).**
   - At nominal white noise (level 1.0, 499 h, 2 seeds), 248 hold-triggers had decayed peaks up to **1.73x**. 4 were ≥ 1.57x. The "max 1.57x" is one sample's maximum, not a ceiling.
   - At 1.5x: **8 false onsets = 0.016/h (95% CI 0.007–0.032)**, about 0.0045 per 1000 study trials. EB's 3/490 h is consistent with this (p = 0.23).
   - Across the sweep, false onsets fall about 7x from 1.4x to 1.7x: 0.030 → 0.016 → 0.004/h.
   - If the post-baseline noise floor is 10% above baseline, 1.5x gives **0.60/h** (CI 0.46–0.77; 0.5 per 1000 trials). At +20% it gives **62/h** (52 per 1000 trials). At +20%, 31/h comes from the pre-existing above-threshold path, which the factor cannot fix.
   - Detection is flat from 1.4x to 1.7x in every cell except 40 ms / SNR 3: 257 → 246 → 220 / 300 (86% → 82% → 73%).
   - So raising the factor to 1.6–1.7 would cost only that one cell and would halve or quarter the false onsets.
3. **Option C risk if it is ever built as a bias correction (major, UNVERIFIABLE/UNSAFE-if-adopted, not a PR defect).**
   - The script is correct: gate = 68.67 + k·u with u = 0.139. It changes no gate.
   - If option C instead *adds back* the −3.93 ms in-family bias, it is only right for 40 ms smoothstep bursts.
   - With real 10 ms rises, a device whose true lead is exactly 68.67 ms would pass **45%** of the time instead of 5% (38% with the k=3 band).
   - With a 40 ms rise, the bias-corrected k=3 gate passes 25/40 at a true lead of 74.67 ms.
   - Which case applies depends on the real rise times.

## Verdict table (r2)
| # | Section | Claim | Status | Sev | Evidence (r2) | Correct value |
|---|---|---|---|---|---|---|
| R1 | CI | 44833209482 (pull_request) and 44833205659 (push) are on cd035d8 and green | VERIFIED | – | `gh run view`: headSha cd035d80…, success, test(3.11) and test(3.12) | – |
| R2 | Tests | 94 passed, 7 xfailed; ruff clean | VERIFIED | – | Local: 94 passed, 7 xfailed (91 s), 101 collected. `ruff check .` passes. New: 12 test_short_isolated_burst, 1 short_burst_kept, 1 noise_trigger_dropped, 8 chunk-invariance (were 4); the old "60 ms blip = noise" test was removed | – |
| R3 | Xfails | Still strict and still failing for real | VERIFIED | – | `--runxfail`: +8.55 [7.86, 9.25]; +14.30; \|−3.88\| > 3; IMU +142.8 / +271.3 / −42.3 / −49.3. Values are identical to 3cbc1d7 | – |
| R4 | Row 17/25 | EB table: 40 ms 53/60 at SNR 3 and 60/60 at SNR 5–30; 60 and 80 ms 60/60 | VERIFIED exactly | – | My reproduction (`fc4_r2_ebtable.py`, streams [9, SNR, ms]) matches all 20 cells: counts, means and SDs | – |
| R5 | Row 17/25 | Wider check: 2 seeds × 150, 40/60/80/100 ms, SNR 3/5/15 | VERIFIED | – | At 1.5x: 40 ms/SNR 3 246/300 (124 and 122/150, inside EB's 117–130 range); every other cell 300/300. Onset error within ±3.3 ms (CI) in every cell. Base 291–300/300 but with −7.5 ms bias at SNR 15 | – |
| R6 | Row 17 | Noise: 3/229 triggers ≥ 1.5x, max 1.57x, about 490 h | MISLEADING | major | Mine: 8/248 ≥ 1.5x, max **1.728x** over 499 h. Rate 0.016/h (CI 0.007–0.032). Seed 1: 0/94 with max 1.46; seed 2: 8/154 with max 1.73. The tail depends on the baseline SD draw | Max is ~1.73x, not a bound |
| R7 | Row 17 | 1.5 sits above the noise tail | MISLEADING | major | Factor sweep 1.4 / 1.45 / 1.5 / 1.55 / 1.6 / 1.7x. False onsets/h at level 1.0: 0.030 / 0.024 / 0.016 / 0.014 / 0.008 / 0.004. At level 1.1: 1.13 / 0.84 / 0.60 / 0.39 / 0.28 / 0.20. At level 1.2: 93 / 76 / 63 / 54 / 47 / 39. Detection at 40 ms / SNR 3: 257 / 253 / 246 / 242 / 234 / 220 of 300; all other cells 297–300 | Tradeoff point; 1.6–1.7 is nearly free |
| R8 | Row 17 | Normal bursts unaffected | VERIFIED | – | fc40, testgrid, c150 (60 cells) and smooth (80 cells) raw outputs are **bit-identical** to 3cbc1d7. Second-burst cases stay within ±5 ms (median −0.2 to −1.1 ms; was −0.8 to −1.5), with 0/320 onsets taken from the second burst | – |
| R9 | Row 15/23 | bias −3.93 [−4.05, −3.81], u 0.139, u_new 0.649, gates 68.81 / 68.95 / 69.09 | VERIFIED | – | My own nested-ANOVA estimator (`fc4_r2_bias.py`, pint gate): −3.930, SD 0.118, CI [−4.054, −3.807]; u 0.1385 (0.087–0.180); u_new 0.6488; gates 68.809 / 68.947 / 69.086 (u) and 69.319 / 69.968 / 70.616 (u_new). The author's script output is identical | – |
| R10 | Row 15 | The method fits | VERIFIED with caveat | minor | u is the SE of the study's mean bias, so it is right for the uncertainty of a fixed-bias correction. u_new is the predictive SD of one new subject's bias, not the right quantity for a 16-subject mean. The gates use u. The gates **do not apply** the −3.93 bias, so they only add to the power loss (README and PR say so). It covers one burst shape only | – |
| R11 | Minor | latency.py:16 docstring | RESOLVED | – | latency.py:16-18 now say trigger_s, with detected_s as fallback | – |
| R12 | Minor | −3.66 vs −3.88 | PARTLY | minor | README:88 says "about 3.9 ms short". tests/test_harness.py:72-73 and the xfail reason at :89 still say "3.7 ms" | 3.88 |
| R13 | Minor | SD 16.5 note | RESOLVED | – | README:81-82: "14.2–14.5 ms … one 40-trial draw showed 16.6". Mine: 14.13–14.43 | – |
| R14 | Minor | Low-SNR ranges | PARTLY | minor | Smoothstep values are now labelled SNR 15 (accurate). README:79 still says the linear-ramp mean is "within 2.3 ms"; mine is −3.32 at 10/3 (n 200, SE 0.61) | ±3.3 |
| R15 | Grid | 20-cell grids unchanged | VERIFIED | – | 40-trial seed-1 table and the 200/80 test grid match the PR to ≤ 0.005 ms and are bit-identical to 3cbc1d7. Only 150/3 is outside ±6 (26/50 seeds) | – |
| R16 | Row 12 | 0.80 → 0.10 at 40 ms | **STANDS** | major | See Top 3 #1. Analytic (fc4_power): head 0.24 vs base 0.88 at SNR 15 / 40 ms | – |
| R17 | New | Anything broken in harness, CLI, stats or consumers | NONE FOUND | – | harness.py, cli.py and stats.py are unchanged since 3cbc1d7 (empty diff). Gate still reads onset_s (harness.py:57-58). The `--subjects 1` crash is still pre-existing (TypeError on None lower_bound_ms) | – |

## Earlier rows (REPORT_pr4.md) at cd035d8
| Old # | Status now |
|---|---|
| 1–6 | Still valid (re-verified at the new head and CI runs) |
| 7 | Still valid; text fixed (R13) |
| 8 | Still valid |
| 9 | Resolved (R11) |
| 10–12 | Still valid; detected_s/trigger_s/onset_s consumers unchanged |
| 13 | Still valid (46.56 ms) |
| 14 | Partly fixed (R12) |
| 15 | Still valid; relaxed tests still only prove the code matches its new spec. New ground-truth tests now cover short bursts (test_emg_short_burst, ±6 ms) |
| 16–17 | Partly fixed (R14) |
| 18 | Stands (R16) |
| 19–22 | Still valid; numbers unchanged |
| 23 | Updated: guard band refreshed and verified (R9/R10); rise-dependence still UNVERIFIABLE |
| 24 | Still UNVERIFIABLE (needs recorded or public EMG) |
| 25 | **Resolved** (R4/R5), but with the new noise tradeoff (R6/R7) |
| 26 | Still valid (pre-existing crash) |
| 27 | Runtime is now 91 s (was 66 s) |

## Appendix: scripts (`/workspace/fc_check/pr4/`)
- Rerun at the new head: `fc4_harness.py` (all 6 jobs → `r2/raw/*_head.json`), `r2/analyze.py` → `r2/analysis_grid.txt`, `r2/analyze2.py` → `r2/analysis_smooth.txt`, `r2/fc4_power.py` → `r2/analysis_power.txt`, `fc4_study.py` → `r2/raw/study_head.json` and `r2/analysis_study.txt`, `fc4_burst2.py` and `fc4_burst3.py` → `r2/analysis_burst{2,3}.txt`.
- New: `fc4_r2_bursts.py` + `analyze_r2_bursts.py` → `r2/analysis_bursts.txt` (factor sweep); `fc4_r2_noise.py` + `analyze_r2_noise.py` → `r2/analysis_noise.txt` and `r2/analysis_noise_combined.txt` (instrumented noise triggers, Poisson CIs); `fc4_r2_ebtable.py` → `r2/analysis_ebtable.txt`; `fc4_r2_bias.py` → `r2/bias_fc.json`; author's script output in `r2/author_bias_guard_band.md`.
- Test logs: `pytest_r2.txt`, `tests_r2.txt`, `r2/runxfail.txt`, `pr_body_r2.md`.
