# Session 9: SD stress runs for the row-12 gate (SYNTHETIC)

**All simulated numbers are SYNTHETIC.** Protected values untouched (68.67 ms gate, proportional mode, 30 ms hold, 6 ms margin, 10% miss cap, 1.0 s/12-SD baseline, 2000/150 Hz defaults, 16x3 PLANNED_SHAPE); design SDs stay 8/6/10 ms; `src/` unchanged. Nothing merged, no force-push, figshare untouched.

## Deliverable
- **Draft PR: https://github.com/bermuda-xrs/Sandevistan/pull/16** (base main, head `sim/sd-stress`, state draft, not merged).
- **Head SHA: 358acf5ef9ae16ac25962d22682c65c4cd7fcfc1.** Commits: c818622 (script, tests, pre-registered plan, pushed before any result) -> a9b502d (merge of origin/main 0700330, no rebase) -> c102ee1 (report summary tables, formatting only) -> 358acf5 (doc, scored.json, tables.md, raw manifest).
- **CI at 358acf5** (checks API): `test (3.11)` success, `test (3.12)` success, for both the push run and the pull_request run (4 check runs, all completed/success).
- Local at a9b502d (py3.12, numpy 2.5.5): `ruff check .` clean; `pytest -q` 214 passed, 7 xfailed (`logs/pytest_merged.log`). `tests/test_sd_stress.py` + `tests/test_row12_power_sim_seeds.py`: 18 passed (before the merge).

## What was run
- `scripts/sd_stress.py` (in the PR). Study count fixed before the 1000-study run (an 8-study pipeline smoke run, ids 900000-900007 at afafe8b, was scored before the plan commit; see Fix round 2): **1000 independent 16x3x10 studies per cell, ids 1000-1999** (row-12 doc used 0-249). Configs 12/4/10, 8/6/10, 10/6/10, 12/6/10, 14/6/10, 16/6/10. Rises 10/20/30/40/80 ms. True lead 74.67 ms (power) and 68.67 ms (false pass), with and without detector bias ("bias removed" is an oracle: pooled mean detector error subtracted using the true lead). Subjects for 0.8 power: probit-in-sqrt(n) fit over n = 8..512, 1000-resample subject bootstrap CI, noncentral-t cross-check, measured power at ceil(n). Clopper-Pearson 95% CIs on every proportion.
- Simulation: `run.sh` -> `sd_stress.py run --procs 6`, 40 chunks of 25 studies, raw at `raw-data/` (79 MB, sha256 in `results/sd_stress/raw_manifest.sha256`, all 40 chunks carry head c81862254a32, numpy 2.5.5). Log `logs/run.log`: ALLDONE, wall 936m51s, end 2026-11-26 16:41 KST. The first attempt (3 chunks, 2026-11-23) was lost when the box was replaced; the full run was redone from scratch with the same design, only the output path changed (`out/` -> `raw-data/`, in run.sh, not in the repo).
- Scoring: `sd_stress.py score` (6 procs, about 3 min) -> `results/scored.json`; `sd_stress.py report` -> `results/tables.md`. Both copied to the PR under `results/sd_stress/`. scored.json was made by the c818622 code; the report text by 358acf5's `report` (same scored.json).

## Results (SYNTHETIC; source: `results/tables.md`, also `docs/sd_stress.md` in the PR)
Power at 16 subjects, with bias, true lead 74.67 ms (CIs in tables.md):

| SD | 10 ms | 20 ms | 30 ms | 40 ms | 80 ms |
|---|---|---|---|---|---|
| 12/4/10 | 0.569 | 0.418 | 0.223 | 0.127 | 0.010 |
| 8/6/10 | 0.807 | 0.650 | 0.361 | 0.202 | 0.008 |
| 10/6/10 | 0.670 | 0.508 | 0.272 | 0.154 | 0.010 |
| 12/6/10 | 0.555 | 0.408 | 0.206 | 0.119 | 0.011 |
| 14/6/10 | 0.437 | 0.342 | 0.171 | 0.111 | 0.013 |
| 16/6/10 | 0.385 | 0.278 | 0.145 | 0.102 | 0.017 |

Subjects for 0.8 power, with bias (95% CI); "not reachable" at 80 ms (mean lead 1.85-1.92 ms below the gate):

| SD | 10 ms | 20 ms | 30 ms | 40 ms |
|---|---|---|---|---|
| 12/4/10 | 28.8 (27.4-32.1) | 43.9 (40.5-49.1) | 97.6 (88.6-117.6) | 203.1 (171.9-257.1) |
| 8/6/10 | 16.4 (15.6-17.5) | 23.9 (22.9-26.4) | 54.9 (50.2-62.1) | 109.5 (99.1-133.3) |
| 10/6/10 | 22.6 (21.5-24.8) | 34.1 (31.7-37.6) | 77.3 (69.4-89.5) | 152.9 (136.4-195.5) |
| 12/6/10 | 30.6 (28.5-33.5) | 45.6 (42.3-51.4) | 101.2 (92.2-123.6) | 207.0 (179.6-270.6) |
| 14/6/10 | 39.4 (36.5-43.8) | 59.7 (54.3-67.8) | 131.9 (117.9-165.1) | 280.7 (227.5-363.7) |
| 16/6/10 | 50.3 (45.8-56.3) | 75.6 (67.7-87.0) | 165.4 (146.7-211.7) | 335.1 (279.0-475.3) |

Bias removed (oracle), all rises about equal: power at 16 = 0.832 / 0.703 / 0.582 / 0.473 / 0.406 and subjects for 0.8 = 15.1 / 20.8 / 27.7 / 36.5 / 46.5 for subject SD 8 / 10 / 12 / 14 / 16 (6/10 session/trial); 12/4/10: 0.597-0.606 and 26.5-26.6; no-detector 12/4/10: 0.610 (0.579-0.640) and 26.3 (25.1-29.3).
False pass at 68.67 ms: with bias 0.000-0.036, CP upper bound 0.0037-0.0495 (0 of 30 cells above 0.05, so <= 0.05 is shown); bias removed 0.038-0.048 but CP upper bound 0.0518-0.0631 (30 of 30 cells above 0.05; no detector 6 of 6): consistent with the nominal 0.05 at every SD, not shown <= 0.05 (`results/tables.md` Claim checks).
Row-12 consistency: 8/6/10 here vs the row-12 doc, 10 comparisons, two-sided Fisher p 0.11-1.00 (smallest 0.11, false pass at 20 ms).
Checks (tables.md): vectorised gate vs `LeadStats.summarize` 0 mismatches in 120,000 studies; no subject without usable trials; max missed-trial fraction 0.00018; 0 non-rising bootstrap fits; probit chi2 p < 0.01 in 0 of 54 fits. Realised subject-mean SD 12.40 (12.27-12.54) at 12/4/10 (design 12.36) and 8.93 (8.84-9.03) at 8/6/10 (design 8.91). Per cell, 87 of 480,000 trials are missed, 13 have error below -100 ms and 1 above +100 ms (all kept).
Diagnosis of the slow first run: `DIAG.md` (acceptance by Charlie: confirmed (Charlie, 2026-11-28, relayed via Seren)): the code is 51 s/study/core and config-independent; the 2 h chunk coincided with VM freeze events.

## Assumptions and caveats
- ASSUMPTION: the SD sweep values (8-16, and 12/4/10) are inputs taken from the session-4 report (`claude_sessions/4_published-variance/REPORT.md` section 1); this run does not test them against data. Its literature claims are not re-checked here.
- One burst shape (smoothstep, SNR 15 x U(0.7, 1.3)) and one motion shape; the real rise-time distribution is unknown.
- Cells share draws (paired); subject sweeps for n != 16 are disjoint cuts of the same 16,000 subjects, so large n has few studies (31 at n = 512).
- Counts above about 100 subjects rest on the tail of the fit; the noncentral-t counts are +0.6% to +9.8% above the fit counts (Claim checks).

## Open items
1. Raw data were produced at c818622, before main (0700330) was merged in. The diff of detect.py/sources.py/row12_power_sim.py on main shows only parameter validation, constants and comments, but no bit-for-bit re-simulation on the merged head was done (not asked, and about 16 h).
2. The row-12 doc's 8/6/10 numbers were not replaced; a decision on whether to quote the 1000-study values is for Charlie / Fact Checker.
3. Raw chunks are only in `raw-data/` (not committed, 79 MB); the committed manifest allows checking them.
4. Fact Checker review pending; PR is a draft.

## Files (folder /workspace/claude_sessions/9_sd-stress)
`raw-data/` (40 chunks), `results/scored.json`, `results/tables.md`, `logs/run.log`, `logs/score.log`, `logs/pytest_merged.log`, `DIAG.md`, `run.sh`, `scratch/` (timing scripts and outputs), worktree /workspace/sv-sdstress.

## Fix round 2 (2026-11-26, after Fact Checker round 1 of 3, `/workspace/fc_check/sessions_r1/PR16_verdict.md`)

**Status (2026-11-27 17:33 KST):** pushed. PR #16 head `fed38af3d670936af481cec6be52fcc3da296ad4` (fast-forward of 358acf5), CI 4/4 green (test 3.11, 3.12). Still a draft; not merged.
Sim not rerun; raw chunks untouched (`sha256sum -c` of the committed manifest: 40/40 OK). `src/`, `row12_power_sim.py`, the design values and all protected values unchanged.

- Local head: `fed38af3d670936af481cec6be52fcc3da296ad4` (branch sim/sd-stress; parent chain 358acf5 -> d52844d -> fed38af).
- Local checks at fed38af: `ruff check .` clean; `pytest -q` **230 passed, 7 xfailed** (Python 3.12.16, numpy 2.5.5; `logs/pytest_round2.log`).

| # | FC item | Fix | Where |
|---|---|---|---|
| 1 | tests killed 11/28 mutants | `tests/test_sd_stress.py` 11 -> 27 tests (score_cell with injected data: bias sign, bias-removal sign, no 1 ms effect offset, missed/early/late counts; per-config offsets in `simulate_subject`; `scaled_design` all three levels; `_onset`; subject mean = mean of session means; strict gate bound; bootstrap procedure; `realised`; `load` missing/duplicate chunk; chunk plan, grid; ROW12_DOC checked against the row-12 doc; committed `tables.md` must equal `report` output on committed `scored.json`; `sensitivity`). FC's 28 mutants plus 2 of mine: **29 of 30 killed** (`scratch/mut_round2.py`, `logs/mut_round2.log`, `logs/mut_round2b.log`). The survivor, `c >= 2` guard dropped, is equivalent (one subject gives a NaN SD, which fails the gate anyway). `>` vs `>=` was equivalent in FC's list but is now killed by an exact-boundary test. All four named cases are killed: all configs on design offsets, sign flips (bias removal, detector error), a 1 ms effect offset, the duplicate-chunk assert. | `tests/test_sd_stress.py` |
| 2 | false-pass wording | With bias: CP upper bound 0.0037-0.0495, 0 of 30 cells above 0.05 (<= 0.05 shown). Bias removed: 0.0518-0.0631, 30 of 30 above 0.05 (no detector 0.0529-0.0598, 6 of 6): consistent with 0.05, not shown <= 0.05. Reworded in `docs/sd_stress.md` and the PR body. | `results/sd_stress/tables.md` Claim checks |
| 3 | numbers + smoke run | "within 0.01" -> **0.013** (12/4/10, 40 ms rise); nct over fit **+0.6% to +9.8%** (with bias +1.5 to +9.8, bias removed +1.1 to +6.3, no detector +0.6 to +6.4); other configs differ from design by up to 0.006 ms (mean), **0.013 ms (median)**, 0.004 ms (SD). Code agrees with FC on all three. The 8-study smoke run (ids 900000-900007, uncommitted script at afafe8b, `scratch/smoke.*`) is disclosed in the doc: scored and viewed before the plan commit, used only to find a report crash (division by zero for a subject size with no study); study count and configs were already in the script; "fixed before any result" reworded accordingly. | `docs/sd_stress.md`, Claim checks |
| 4 | session-4 input caveats | Added to `docs/sd_stress.md` Question section, attributed to `S4_verdict.md` items 12, 19, 20 (quoted, not re-derived): 12 ms is the upper half of the evidence (midrange 10.85, median 11.45; pure subject SD about 11.3 ms since one-session SDs contain session and trial variance); session 4 ms is the one anti-conservative change; Almosnino SEM/SD 0.74 fits 8/6/10 (0.72), not 12/4/10 (0.505). In this run 12/4/10 vs 12/6/10 at 10 ms rise with bias: 0.569 vs 0.555. | `docs/sd_stress.md` |
| 5 | "accepted by Charlie" | confirmed (Charlie, 2026-11-28, relayed via Seren); until then the only source was the TASK.md ADDENDUM 2 text relayed via Seren. | REPORT.md |
| 6 | sensitivity | New `sd_stress.py sensitivity` -> `results/sd_stress/sensitivity.md` (stored chunks re-scored with detected leads shifted by margin - 6 ms; approximation for detected rows, exact for no-detector). 8/6/10, 10 ms rise, with bias: **0.807 (0.781-0.831)** at 6 ms, **0.738 (0.710-0.765)** at 5.5 ms. 12/4/10, 10 ms rise, with bias: 0.424 / 0.569 / 0.686 / 0.796 / 0.871 at 5 / 6 / 7 / 8 / 9 ms; no detector 0.451 / 0.610 / 0.725 / 0.811 / 0.891. "16 subjects do not reach 0.8 at 12/4/10" holds below a margin between 8 and 9 ms. These match FC's independent sweep to the values it quoted. | `docs/sd_stress.md`, `sensitivity.md` |

Also fixed: heading "fixed before any result existed" (now "before the 1000-study run"); PR body false-pass sentence (draft in `draft/pr_body.md`, to be PATCHed after the push); the "other configs differ by at most 0.01 ms" caption.
Open after round 2: everything in "Open items" above except the smoke-run disclosure.
