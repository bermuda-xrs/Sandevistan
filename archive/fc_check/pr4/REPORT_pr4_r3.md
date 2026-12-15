# FC report 3 of 3 (final): PR #4 at head **014a70c400088817610d20cb9301f6283f32d04e**

Date: 2026-11-21 (KST). Read-only: nothing posted, pushed or commented. **All data synthetic.**
Fresh clone: `/tmp/fc_pr4_r3b` at 014a70c4 (082207e + 1 commit; base 608a151; previous FC head cd035d8).
Work started on 082207e (`/tmp/fc_pr4_r3`, `r3/`) is **superseded**. Every number below was rerun against 014a70c (`r3b/`).
The 082207e→014a70c diff is comments, README and PR body only (detect.py: one comment; no logic change). Every raw output at 014a70c is byte-identical to the 082207e run.

## Verdict on 014a70c400088817610d20cb9301f6283f32d04e: **PASS WITH UNVERIFIED ITEMS**
- No critical WRONG or UNSAFE item.
- Every number the round-3 commits added reproduces exactly with my own code. That covers the 20-cell 60-trial table, the 300-trial table, seeds 0–9, the noise tradeoff and the envelope peaks.
- Row 12 (power) still stands. It is Charlie's margin call, now measured at all six rise times.

## Top 3 problems
1. **Row 12, power at 1.6x (major; STANDS; dependence on real rise times UNVERIFIABLE).** True lead 74.67 ms, smoothstep burst, 16x3x10 study, 40 studies per cell. Pass fraction (head 014a70c vs base 608a151):

   | Rise | 68.67 | k=1 68.81 | k=2 68.95 | k=3 69.09 | Mean lead error, head / base |
   |---|---|---|---|---|---|
   | 10 ms | 0.65 (CP 0.48–0.79) vs 1.00 | 0.60 vs 1.00 | 0.60 vs 1.00 | 0.57 vs 1.00 | −0.38 / +9.91 ms |
   | **20 ms** | **0.47 (CP 0.32–0.64) vs 0.97** | 0.45 vs 0.97 | 0.40 vs 0.97 | 0.40 vs 0.95 | −1.48 / +6.07 ms |
   | **30 ms** | **0.15 (CP 0.06–0.30) vs 0.88** | 0.12 vs 0.88 | 0.12 vs 0.88 | 0.10 vs 0.88 | −3.11 / +2.93 ms |
   | 40 ms | 0.10 (CP 0.03–0.24) vs 0.80 | 0.10 vs 0.75 | 0.07 vs 0.72 | 0.07 vs 0.72 | −4.04 / +0.28 ms |
   | 80 ms | 0.00 vs 0.00 | 0 vs 0 | 0 vs 0 | 0 vs 0 | −8.04 / −7.72 ms |
   | 150 ms | 0.00 vs 0.00 | 0 vs 0 | 0 vs 0 | 0 vs 0 | −14.58 / −17.96 ms |

   - The 10/40/80/150 ms head results are byte-identical to cd035d8, as expected: sustained bursts never reach the 1.6x branch.
   - **Critique Panel's corrected rule ("median rise ≤ 20 ms: row 12 is mostly a non-issue") is not supported.** At 20 ms head passes 0.47, and even at 10 ms only 0.65.
   - Caveat for reading head vs base: base's high pass rates come partly from reading the lead **long** (+6 to +10 ms at 10–20 ms rise). That direction is anti-conservative and would also pass devices whose true lead is under 68.67 ms. Head is more accurate but has less headroom.
   - The k-gates only remove power.
2. **The 65% bound (minor; VERIFIED as documented and anti-flake; weak as a regression detector).**
   - The bound is documented as a consequence of 1.6x in the 3b472c7 commit message, the test docstring (`tests/test_emg_short_burst.py:12-17`) and the PR body. README and PLAN give 71–81% and 243/300 but not the 65% figure itself.
   - Pooled over seeds 0–9: 1164/1500 = 0.776. The chance of a false CI failure is P(X<98 | n=150, p=0.776) = 2.1e-4. "~4.6 SD below the test seed's 121" checks out: 4.50 SD using the pooled p, 4.79 using 121/150.
   - But a true detection rate of 70% still passes 91% of runs, and 65% passes 50%. The bound only catches a drop to about 60% or below.
   - It was set after seeing seeds 0–9 (worst seed 107 = 71%). That is fitting with a stated margin, not quiet fitting.
3. **Small text inaccuracies in the new tradeoff text (minor; MISLEADING/UNVERIFIED).**
   - (a) "About half of that comes from the pre-existing path" (README:75-76, PR body). This is true at +10% noise (0.14/h of 0.28/h). At +20% and 1.6x it is 31.5/h of 47/h = **67%**.
   - (b) PR body limitations: "a rare noise excursion still above threshold at the commit … seen once in ~10 h of synthetic noise". At nominal noise I saw **0 in 499 h** (95% upper bound 0.0074/h). It does happen at +10% noise (0.14/h). The source is unstated. The error runs in the conservative direction.
   - (c) "≥ 2.7x at SNR ≥ 5" is one stream's minimum (2.696 with `default_rng(1)`). Another stream gives a minimum of 2.41x. That is fine for the argument, since both are far above 1.6, but it is not a bound.

## Verdict table (r3, at 014a70c)
| # | Section | Claim | Status | Sev | Evidence | Correct value |
|---|---|---|---|---|---|---|
| T1 | CI | Runs 44868762549 (pull_request) and 44868756782 (push) are on 014a70c and green | VERIFIED | – | `gh run view`: headSha 014a70c4…, success; test(3.11) and test(3.12) success. Logs: ruff "All checks passed!", "94 passed, 7 xfailed". Jobs ran 14:00–14:02 KST | – |
| T2 | Tests | 94 passed, 7 xfailed; ruff clean | VERIFIED | – | Local: 94 passed, 7 xfailed in 73 s; `ruff check .` clean. The 7 strict xfails have the same reasons as r2; the 3.88 ms text is fixed | – |
| T3 | New commit, claim (1) | All 20 cells of the 60-trial "after" table re-run at 1.6x; only 40 ms / SNR 3 changed, 53/60 → 49/60 | **VERIFIED exactly** | – | `fc4_r2_ebtable.py` at 014a70c reproduces all 20 cells (counts, means, SDs) to the printed digit. Diff against my r2 (1.5x) run: the **only** changed line is SNR 3 / 40 ms: 53/60 −0.71 (8.3) → **49/60 +0.39 (5.6)**. The other 19 are identical | – |
| T4 | Claim (2) | Runtimes ~80 s (3.11) / 84 s (3.12) locally; grid ~28 s, short-burst ~10 s | UNVERIFIABLE exactly (machine-dependent); consistent | minor | Mine: 73 s total (Py 3.13, 8 cores); grid 30.6 s; short-burst 10.8 s. CI: 126 s (3.11) and 100 s (3.12) | – |
| T5 | Claim (3) | Envelope-peak figures are a property of the burst, unchanged: ≥2.7x at SNR ≥5; 40 ms / SNR 3 median 2.3x, minimum 1.2x (forced confirmation, 60 trials, `default_rng(1)`) | VERIFIED | minor caveat | `fc4_r3_peaks.py`, forced (factor 0): 40/3 median **2.34**, min **1.17**. SNR ≥5 min **2.696** (rng1) / 2.41 (other stream). Peaks are identical at factors 0, 1.5 and 1.6 in every cell where all trials are kept. They differ only in 40/3, where the factor censors trials | See problem 3c |
| T6 | Claim (4) | "53/60" and "3 of 229, max 1.57x" removed everywhere | VERIFIED | – | `rg "53/60\|229\|1\.57"` over the working tree: no hits. PR body: no hits. Remaining "1.5x" mentions are explicit old-vs-new comparisons (README:70,75; detect.py:59) | – |
| T7 | Factor | short_burst_peak = 1.6 in code | VERIFIED | – | detect.py:62 `short_burst_peak: float = 1.6`; used at :544 | – |
| T8 | Tradeoff | 0.016 → 0.008/h at baseline; noise peaks up to ~1.73x; 246 → 234 of 300; +10%: 0.60 → 0.28/h; +20%: 63 → 47/h; other cells 297–300 | VERIFIED | – | Rerun at 014a70c (499 h, 2 seeds), byte-identical to r2: 8 → 4 false onsets = 0.0160 → 0.0080/h (CI at 1.6x 0.0022–0.0205); max 1.728; 246 → 234/300; level 1.1 0.60 → 0.28; level 1.2 63 → 47. Other cells 299–300/300 at 1.6x (297 is the 1.7x figure) | "about half" — see problem 3a |
| T9 | Reconcile | EB 243/300 vs FC 234/300 at 40 ms / SNR 3 | **RECONCILED: both correct** | – | Different trial streams. EB uses the test's `default_rng([9,3,40])`, n=300; I reproduce **243/300** exactly, plus all 12 cells of EB's 300-trial table (counts, means, SDs). FC uses `[seed,3,40,4242]`, seeds 1–2. Fisher p = 0.42. CP 95%: 243/300 0.76–0.85; 234/300 0.73–0.83; combined 477/600 = 0.795 (0.76–0.83) | ~78–80% kept |
| T10 | Seeds 0–9 | 107–121/150 (121 on the test seed); other cells ≥149/150 (59/60 worst); worst CI edge 4.93 ms | VERIFIED exactly | – | `fc4_r3_testgen.py` / `fc4_r3_testgen_all.py`: 115,119,118,113,115,121,115,107,120,121 (homogeneity p = 0.997). Other cells min 149/150 and 59/60 (seed 5, SNR 15). Worst edge 4.93 ms (seed 5, 40/3) | – |
| T11 | Bound | 70% → 65%, documented as following from 1.6x | VERIFIED (documented) / weak | minor | Problem 2 | – |
| T12 | Short bursts | 40/60/80/100 ms × SNR 3/5/15 at 1.6x; onset error | VERIFIED | – | 40/3 234/300, error −1.00 ms (SD 9.0, CI [−2.16, +0.17]); 60/3 299/300; every other cell 300/300; every CI within ±3.3 ms | – |
| T13 | Second burst | Unchanged | VERIFIED | – | burst2/burst3 analyses byte-identical to r2; 0/320 onsets taken from the second burst | – |
| T14 | Normal grids | Unchanged vs cd035d8 | VERIFIED | – | fc40, testgrid, c150_seeds, c150_big, smooth, shortburst raw JSON byte-identical to r2 (cd035d8) | – |
| T15 | Gate | 68.67 ms unchanged; no option C code | VERIFIED | – | harness.py, cli.py, stats.py and latency.py: empty diff vs cd035d8. Gate reads onset_s (harness.py:57-58, margin :64). No guard or bias-correction code in src/ | – |
| T16 | Row 15 | bias −3.93, u 0.139, gates 68.81/68.95/69.09 | VERIFIED | – | `fc4_r2_bias.py` output byte-identical; author's script −3.930 [−4.054, −3.807], u 0.139, gates 68.809/68.947/69.086 | – |
| T17 | Doc fixes | 3.88 ms (test_harness:72-73, :89); README "within about 3.3 ms (max \|mean\| 2.23 on the test's seed; FC −3.32)" | VERIFIED (resolves r2 R12/R14) | – | Text present; 2.23 = 80 ms / SNR 3 test-seed cell; −3.32 from my r2 run | – |
| T18 | Row 12 | Power at 1.6x, 10–150 ms | STANDS | major | Problem 1 | – |
| T19 | New breakage | – | NONE FOUND | – | No logic change since cd035d8 other than the default 1.5 → 1.6. `run --synthetic --subjects 1` still crashes (TypeError on None, pre-existing at base) | – |

## Earlier rows at 014a70c
| Rows | Status |
|---|---|
| r1 1–8, 10–13, 19–22, 26 | Still valid (re-verified; numbers byte-identical) |
| r1 9, r2 R11 | Resolved |
| r1 14 / r2 R12, r1 16–17 / r2 R14 | **Resolved** (T17) |
| r1 15 | Still valid: the relaxed tests prove the code matches its spec; ground-truth tests exist for grid and short bursts (±6 ms) |
| r1 18 / r2 R16 | **Stands** (T18 / problem 1) |
| r1 23 / r2 R9–R10 | Verified (T16); rise dependence UNVERIFIABLE |
| r1 24 | UNVERIFIABLE (needs real EMG rise times: Rojas-Martínez / Lucchetti check) |
| r1 25 / r2 R4–R8 | Resolved at 1.6x (T3, T8–T12); r2 R6/R7 "1.5 above the noise tail" addressed by raising to 1.6 and describing it as a tradeoff |

## Appendix: scripts and outputs (`/workspace/fc_check/pr4/`)
- New in r3: `fc4_r3_testgen.py` → `r3b/raw/testgen_r3.json`; `fc4_r3_testgen_all.py` → `r3b/analysis_testgen_all.txt`; `fc4_r3_peaks.py` → `r3b/analysis_peaks.txt`, `r3b/raw/peaks.json`; `r3b/analyze_study.py` → `r3b/analysis_study.txt`.
- Rerun at 014a70c: `fc4_harness.py` (6 jobs), `fc4_r2_bursts.py`, `fc4_r2_noise.py` (4 runs), `fc4_r2_ebtable.py` → `r3b/analysis_ebtable.txt`, `fc4_burst2/3.py`, `fc4_r2_bias.py`, `fc4_study.py` (head, 6 rises); base 20/30 ms → `r3/raw/study_base_2030.json` (the base tree is unaffected by the retarget). Author's `scripts/bias_guard_band.py` → `r3b/author_bias.txt`.
- Logs: `pytest_r3b.txt`, `r3b/pr_body.md`, `r3b/run_bg.sh`, `r3b/bg.log`. Superseded 082207e run: `r3/`, `pytest_r3.txt`.
