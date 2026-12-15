# FC report: PR #4 `fix/emg-onset-robust` (head 3cbc1d7a → main 608a151)

Date: 2026-11-20 (KST). Read-only review: nothing posted, pushed or commented. **All data synthetic.** No recorded EMG exists, so anything about real burst shape, rise time or burst length is UNVERIFIABLE.
Fresh clone: `/tmp/fc_pr4` (head, `pr4` = 3cbc1d7) plus worktree `/tmp/fc_pr4_base` (608a151). Engineer Bot's working dirs were not used.
My harness is `fc4_harness.py`. It has its own generator and drives the detector from either tree. My numbers came out before I compared them with the PR body.

## Verdict: **PASS WITH UNVERIFIED ITEMS**. No critical WRONG/UNSAFE. Two **major MISLEADING** items need Charlie's attention before the margin call.

Every headline number reproduces to within 0.005 ms: the 20-cell grids, the 40-trial table with main, the xfail values and CI. The code does what the PR says.

The problem is the "reads late, so it's conservative" framing. On the project's own synthetic burst (a 40 ms smoothstep at SNR 15), a device with a true lead of 74.67 ms passes the gate **80% of the time at base but 10% at head** (full pipeline, 40 studies each).

## Top 3 problems
1. **Power collapse at the study's own synthetic burst (major, MISLEADING).** Reading late is safe against a false pass, but it uses up the 6 ms headroom. Full pipeline (16×3×10, SD 8/6/10 ms, true lead 74.67 ms, proportional 68.67 ms gate), P(pass):
   - 40 ms smoothstep: base 32/40 = 0.80, head 4/40 = 0.10 (CP 0.03–0.24)
   - 10 ms: base 1.00, head 0.65
   - 80 ms: 0/40 for both trees
   - 150 ms: 0/40 for both trees

   Head shifts the lead by −4.04 ms at 40 ms rise. Base shifted it by +0.28.
2. **Isolated short bursts are now missed, and the threshold is not "~0.13 s" (major, MISLEADING / UNVERIFIABLE physiologically).** With a 20 ms rise:
   - Head detects 0/60 bursts at 40 or 60 ms duration.
   - At 80 ms it detects 36/60 (SNR 15) and 0/60 (SNR 5).
   - At 100 ms it detects 21/60 (SNR 5) and 60/60 (SNR 15). From 120 ms up it detects 60/60.
   - Base detects 60/60 at every duration.

   The PR's own test (`test_emg_onset.py::_blip_then_burst`) treats a 60 ms ×5 burst as noise to be dropped. No test covers a real short burst. Mitigating: when a second agonist burst follows within 0.15–0.30 s (triphasic ballistic pattern), head still returns the first burst's onset: median −0.8 to −1.5 ms, 0/160 trials late. Isolated ~80 ms bursts are physiologically plausible (Hallett 1975 first agonist burst ~80 ms, ≤100 ms; https://jnnp.bmj.com/content/83/2/122).
3. **The 150 ms / SNR 3 "miss" happens on half of all 40-trial runs, not just seed 1 (minor; the PR's attribution is VERIFIED).** It is spread, not bias. The mean is −0.18 ms (1000 trials, CI [−1.06, +0.70]), the SD is 14.1–14.4 ms and the distribution is near-normal (skew ≈ 0). The 40-trial lead CI leaves ±6 ms in **26/50 seeds = 0.52 (95% CP 0.37–0.66)**; the predicted value from the 1000-trial mean and SD is 0.51. The "SD 16.5" is seed 1's draw; the population SD is about 14.2. FC's 40-trial setting cannot judge this cell. 200 or more trials are needed.

## Verdict table

| # | Section | Claim | Status | Sev | Evidence | Correct value |
|---|---|---|---|---|---|---|
| 1 | CI | Runs 44700252927 (pull_request) and 44700245981 (push) are green on 3cbc1d7 | VERIFIED | – | `gh run view`: headSha 3cbc1d7aa792…, conclusion success, jobs test(3.11) and test(3.12) success | – |
| 2 | Tests | 77 passed, 7 xfailed; ruff clean | VERIFIED | – | Local head: 77 passed, 7 xfailed (66 s). Base: 44 passed (26 s). `ruff check .` passes. `pytest_head.txt`, `pytest_base.txt` | – |
| 3 | Tests | Test inventory | VERIFIED | – | +48 −8 collected (44→84). New: test_cleanup (6), test_emg_grid (20 + 2 xfail), test_emg_onset (7), test_imu_out_of_family (4 xfail), test_no_sign_bias_on_smoothstep_burst (xfail). Renamed: test_lead_unbiased_across_motion (8) → test_imu_onset_unbiased_across_motion (8). Changed: test_recovers_known_lead, test_triggered_mode_adds_confirmation_delay. No skips anywhere. `tests_head.txt`, `tests_base.txt` | – |
| 4 | Xfails | 7 strict xfails that fail for the stated reason | VERIFIED | – | All `strict=True, raises=AssertionError`. With `--runxfail`, each fails on its real assertion, not trivially: smoothstep 80 ms +8.55 [7.86, 9.25]; 150 ms +14.30 [13.44, 15.16]; sign bias \|−3.88\| > 3; IMU +142.8, +271.3, −42.3, −49.3 (size assertion passed first). `runxfail.txt` | – |
| 5 | Grid | 20-cell test-settings grid (EMG error, rng [1, ri, si], 200/80 trials) | VERIFIED | – | All 20 cells match to ≤0.005 ms, including 20/3 n=199 with 1 miss. Base on the same grid: 11/20 cells outside ±6 (e.g. 150/3 +37.98). `analysis_grid.txt` | – |
| 6 | Grid | FC 40-trial seed-1 table, head and main | VERIFIED | – | All 20 head and 20 main cells match to ≤0.005 ms. Head: only 150/3 is outside (−1.97, SD 16.59, [−7.27, +3.34]). Main: 12/20 outside | – |
| 7 | 150/3 | "Spread, not bias"; SD 16.5 | VERIFIED (SD is seed-specific) | minor | Mean ≈ 0, skew 0.1–0.3, 13% of trials with \|err\| > 20 ms: broad spread, not a tail. 26/50 seeds fail at 40 trials (CP 0.37–0.66) | Population SD ≈ 14.1–14.4 ms. A 40-trial run fails about 50% of the time |
| 8 | Flags | `--imu-path-ms` added (default 18.67); `--total-latency-ms` is now check-only (exits 2 on mismatch); `hold_s` 0.025→0.03; `at_rest` max_ratio 6→12 | VERIFIED | – | cli.py:30-31 and 43-47, detect.py:34 and 103. README:126-127 and PLAN:23 document them. Default budget 68.67 (test_cleanup) | – |
| 9 | Flags | Docs are consistent | MISLEADING | minor | latency.py:16 still says the confirmation delay is "EMG detected time minus back-dated EMG onset". It is now trigger_s | Should say trigger_s |
| 10 | (A) / EB(1) | The gated lead reads onset_s, not detected_s | VERIFIED | – | Head harness.py:57-58 `lead=(is_-es)*1000` from `.onset_s`; margin `lead - req` at L63-64; detected_s only at L59/62 (diagnostic detect_lead_ms) and as the **fallback at L77** (EB said trigger_s only, so it is a minor omission). Base: lead at L56-57, margin L62-63, detected_s at L58/61 and L68/70. Gate consumers: stats.py:128-129 (lead_ms), stats.py:114 (delay). The CLI prints only pooled stats. bias_split.py reads lead_ms and emg_onset_s | – |
| 11 | (A) | Proportional is the default and the project setting | VERIFIED | – | latency.py:21 `triggered=False`; cli.py:35 `--triggered` is opt-in | – |
| 12 | (A) | Commit-time shift of detected_s | VERIFIED (not gated) | – | test_emg_onset L26: detected − trigger = 0.1 s exactly. Only detect_lead_ms moves, by +100 ms on the EMG side | – |
| 13 | 4a | Triggered delay 51.5 → 47.0 ± 1.5 | VERIFIED, justified | minor | Measured at base 51.32 and head 46.56. The −4.75 ms equals the later onset. In triggered mode the lateness cancels in lead − req (both drop by b). The lower test edge is 45.5, so there is 1.06 ms of slack | 46.56 |
| 14 | 4a | Lead bound 3 → 6 ms, with the bias pinned to (−6, −1.5); "measured −3.66" | VERIFIED as spec; number off | minor | Pooled for seeds 0-5 is **−3.88** (seed range −3.61 to −4.17), 1.9 ms from the −6 edge. It encodes a known bias on the project's own generator | −3.88 |
| 15 | 4a | The relaxed tests show correctness | MISLEADING (CP point) | major | The 3 relaxed tests, and the renamed motion test (EMG side removed), show the code matches its **new** spec. They do not show the new behaviour is right. Tests that check onset against ground truth: test_emg_grid (linear ramp only), test_emg_onset clean step and burst (±6 ms), test_recovers_known_lead (lead vs truth, with the bias pinned), and the smoothstep xfails. None use non-synthetic data, and none covers a short real burst | – |
| 16 | EB(2) | Smoothstep onset error by rise (SNR range): 10 ms −0.2..+0.5; 20 ms 0..+1.2; 40 ms +3.3..+4.0; 80 ms +6.6..+9.4; 150 ms +12.6..+15.5 | MISLEADING (understated at low SNR) | minor | Mine, 200 trials/cell, SNR 3-30: 10 ms −2.06..+0.34; 20 ms +1.02..+1.79; 40 ms +3.36..+4.60; 80 ms +7.14..+9.39; 150 ms +12.54..+17.81. About 10% of rise at SNR 15 (9.4–10.8% for 30-150 ms) | As listed |
| 17 | EB(2) | The linear ramp stays within ±2.3 ms | MISLEADING | minor | Mine: 10/3 cell −3.32 (SD 8.66, n 200; PR seed −2.07). All other cells ≤1.92 | ±3.3 on my seed |
| 18 | EB(2) / CP | "Late, so the lead reads short, which is conservative for the gate" | MISLEADING | **major** | True for false passes. But at true 74.67 ms, P(pass) at 40 ms smoothstep drops from base 0.80 to head 0.10 (full pipeline). Analytic (noncentral t, n=16, SD 8.91): head 0.24 vs base 0.88; with no bias 0.82. `analysis_study.txt`, `analysis_power.txt` | See (B) |
| 19 | CP | Powering lead 74.67 ms, gate 68.67 ms, 6 ms gap | VERIFIED | – | exo-decision-log.md:6 (74.67 = 68.67 + 6); latency.py 18.67 + 50; pint check: 74.67 − 68.67 = 6 ms | – |
| 20 | CP | The shift at 80 ms (+6.6..+9.4) and 150 ms (+12.6..+15.5) exceeds the gap, so a 74.67 ms device mostly fails | VERIFIED (synthetic) | major | 80 ms and 150 ms: 0/40 pass at head **and at base** (CP 0–0.09) | – |
| 21 | CP | The head-vs-base change is what eats the headroom | MISLEADING / partly | major | Depends on rise and SNR. At SNR 15, rise ≥ 80 ms, base was as late or later (80: +7.34 vs +7.62; 150: +18.40 vs +14.52). At SNR 3-5 base was far later. The headroom loss is **new** at 30-60 ms rise and at SNR 30 (40/15: −0.63 → +3.80; 40/30: −3.73 → +3.36). At 10-20 ms rise base read early (−6 to −12 ms), so the lead read long, which is anti-conservative; head fixes that | – |
| 22 | CP | Rise at which the shift reaches 6 ms | VERIFIED (computed) | – | Head: 62.1 (SNR 3), 53.9 (5), 62.3 (15), 69.5 (30) ms. Base: 23.9, 36.5, 70.0, 106.0 ms | ≈54–70 ms at head |
| 23 | CP / opt C | A rise-dependent bias adds on top of the ±11 ms and hurts option C | MISLEADING | major | The ±11 ms *was* base's rise/SNR dependence (lead −10.75..+12.27 on linear ramps). Head removes it on linear ramps (\|lead\| ≤ 2.06). On smoothstep, head's rise slope is 0.10 ms/ms vs base's 0.20 (SNR 15), so it **replaces** a larger rise sensitivity rather than adding to it. A subject-level rise SD of 20/40 ms gives a subject-bias SD of 2.0/4.0 ms at head vs 3.9/7.9 at base. The bias-split guard band (u = 0.17 ms, base bias +0.35) is **stale at head**: head's in-family bias is about −3.9 ms. Option C (gate = 68.67 + w) only raises the gate, so it stacks on the lateness and power falls further. If C instead *adds back* an estimated bias, a wrong estimate could be anti-conservative | Real rise distribution: UNVERIFIABLE |
| 24 | (B) | Shift at the "study's actual rise times" | UNVERIFIABLE | major | No recorded EMG. The only study rise in the repo is SyntheticSource's 40 ms smoothstep (sources.py `/0.04`, SNR 15·U(0.7, 1.3)). There, the lead shift is head −4.04 ± 0.54 ms (SD across studies; per-trial SD 5.5) vs base +0.28 ± 0.57 | Needs recorded EMG |
| 25 | 4c | Bursts shorter than ~0.13 s are dropped | MISLEADING | major | The drop is at ~80-100 ms duration (see Top 3 #2), set by envelope > thr at hold + 0.1 s (detect.py:516-524 `_confirm`, refine_s = 0.1 at detect.py:50). Base detects everything. Untested as a real burst. Rescued when a second agonist burst follows within 0.3 s | Isolated 50% point ≈ 80 ms (SNR 15) to ≈ 100 ms (SNR 5) |
| 26 | 4d | The `run --synthetic --subjects 1` crash is pre-existing and still open | VERIFIED | minor | Both trees: TypeError formatting None `lower_bound_ms` (base cli.py:75, head cli.py:85), exit 1 | – |
| 27 | Other | Suite runtime ~72 s (main ~24 s) | VERIFIED | – | 66 s vs 26 s locally | – |

## (B) Lead shift by rise (smoothstep, SNR 15, 200 trials, EMG-onset error; the lead moves by the negative of this)
| rise ms | head mean (SD) | base mean (SD) | head P(pass @74.67) analytic | base |
|---:|---|---|---:|---:|
| 10 | +0.30 (2.13) | −10.01 (1.85) | 0.79 | 1.00 |
| 20 | +1.27 (1.47) | −6.11 (1.89) | 0.65 | 1.00 |
| 40 | +3.80 (2.88) | −0.63 (2.52) | 0.24 | 0.88 |
| 60 | +5.65 (2.72) | +3.72 (3.38) | 0.07 | 0.25 |
| 80 | +7.62 (3.02) | +7.34 (4.06) | 0.010 | 0.013 |
| 100 | +9.78 (3.77) | +10.60 (4.63) | 0.001 | 0.000 |
| 150 | +14.52 (4.22) | +18.40 (5.06) | 0.000 | 0.000 |

Results for every SNR are in `analysis_smooth.txt` and `analysis_power.txt`.

Compared with ±11 ms and the 6 ms margin: head's shift passes 6 ms at about 62 ms rise (SNR 15). At 40 ms rise it uses 3.8 of the 6 ms. Under option C, any w > 0 shrinks the remaining headroom further.

## Appendix: scripts and outputs (`/workspace/fc_check/pr4/`)
- `fc4_harness.py`: own generator (linear or smoothstep, finite bursts) driving each tree's detector. Jobs: fc40, testgrid, c150_seeds, c150_big, smooth, shortburst. Raw output in `raw/*.json`.
- `analyze.py` → `analysis_grid.txt` (parses the PR body tables and diffs them against mine; 150/3 seeds, Clopper-Pearson).
- `analyze2.py` → `analysis_smooth.txt`, `smooth_summary.json` (smoothstep vs linear, 6 ms crossing, short bursts).
- `fc4_study.py` → `raw/study_{head,base}.json`, `analysis_study.txt` (full-pipeline gate pass at 74.67 ms).
- `fc4_power.py` (pint) → `analysis_power.txt`.
- `fc4_burst2.py`, `fc4_burst3.py` → `analysis_burst2.txt`, `analysis_burst3.txt` (multi-burst cases).
- `pytest_head.txt`, `pytest_base.txt`, `tests_head.txt`, `tests_base.txt`, `runxfail.txt`, `pr_body.md`.
