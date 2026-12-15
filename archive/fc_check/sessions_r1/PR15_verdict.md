# FC verdict, ROUND 1/3: PR #15 "FC round-2 minors for #8, #9, #10, #13" (fix/fc-r2-minors), 2026-11-26 17:05 KST

**Under check:** https://github.com/bermuda-xrs/Sandevistan/pull/15. Draft, OPEN, MERGEABLE / CLEAN. Head 2d78cbd (2d78cbd1b782…), 2 commits (e7c51cb, 2d78cbd) on main 0700330 (main unchanged since). 8 files, +208/−22, no `src/`. ALL SYNTHETIC. Read-only: scratch `src_PR15/` (repo, worktrees `wt_head`, `wt_main`, `wt_pr14`, `wt_old504`, merge trees). No comments, pushes or edits.

## Method
- **#13 guard:** full rerun of `check_PR13_r2.py` at head (§A–H). My guard was extended independently from the 3 new spec rows, and agrees with the author's on every probe and sweep. New sections: §J (about 90 edge probes, head vs main vs mine), §K (false-reject region over 5 seeds × 300 runs × 2 M × 6 noise levels, Clopper-Pearson 95%, Gaussian cross-check). Plus margins measured on the author's own 4000 committed runs (`check_PR15_t10_margins.py`), 40 mutants (`check_PR15_t10_mut.py`), status-flip demos for the survivors (`…_mutdemo.py`), the author's `mut13.py` rerun, and the head tests run against the 0700330 script.
- **#8:** full rerun of `check_PR8_r2.py` + `check_PR8_r2_mut.py` at head, diffed against round 2. AST diff of the test file 0700330→head. The docstring examples were executed.
- **#9:** `check_PR9_r2.py` rerun, author numcheck / `--write` / 44 tests in a scratch archive, HE script on the head plan, plan text diff.
- **#10:** full rerun of `check_PR10_r2.py` at head (main = 0700330), plus §I: my own low-IMU CLI runs with my own parsing.
- **Suite and merge:** ruff, full pytest, merge with main and with PR #14 38b65ed (both orders), and pytest on the merged tree.
- Env: Python 3.12, numpy, scipy, pint, ruff 0.17.6.

## Claim table (diff 0700330..2d78cbd + PR body)
| # | Section | Claim | Status | Severity | Evidence | Correct value |
|---|---|---|---|---|---|---|
| 1 | scope | Docs, scripts and tests only; `docs/t10` outputs byte-identical; 0/4000 INVALID | VERIFIED | — | No `src/` in the diff. The rerun gives the 4 sha256 = committed = round-1 hashes. Author guard and mine: 0/4000 INVALID, n_pass 1000×4 | — |
| 2 | #8 count-test docstring | Example now `Generator(PCG64(ss))` with spawned `ss` and runs | VERIFIED | — | Executes. Its stream equals `default_rng(ss)`. The old `Generator(SeedSequence)` still raises AttributeError (no `capsule`) | — |
| 3 | #8 | Draw-count test unchanged; behaviour as in round 2 | VERIFIED | — | Test file AST without docstrings 0700330 == head. The only diff is 2 docstring lines. Mutants at head: N4 and P4 fail 2/11, both only `every_draw_comes_from_a_recorded_stream`. 23 FC mutants 20/20 real bugs caught. `check_PR8_r2_mut` output identical to round 2. `check_PR8_r2` §B–H numerically identical | — |
| 4 | #9 step 8 + score rules | INVALID re-run vs one fault trial / first exposure resolved | VERIFIED | — | INVALID before release: same subject, unexposed. INVALID after release: no repeat, subject closed, replaced by a new subject. INVALID sham not repeated. A drop in an INVALID trial still stops the study and fails the zero-drop rule. INVALID decided without the angle trace. "Invalid trials are repeated" is gone; the score-rules bullet matches step 8 | — |
| 5 | #9 steps 4, 6 | Sham "one per fault" vs "before and after" resolved | VERIFIED | — | Each subject is randomised 1:1 to fault-only or sham-then-fault. A sham never comes after the fault, and the session ends after the fault trial. The subject is not told the count. The assigned schedule is logged (§7) | — |
| 6 | #9 A11, open item 9 | A11 revisited for 59×1 | VERIFIED | nit | A11 now states the sham-then-fault cue, its direction (favours a false pass), ASSUMPTION, untested, open item 9; zero shams named as the alternative. Nit: IRB open item 8 still lists "sham ratio" while step 4 sets one (ASSUMPTION) and item 9 says "not decided here" | — |
| 7 | #9 | No new numbers; numcheck OK; JSON unchanged; 44 tests; 59×1 math and Phase B block unchanged | VERIFIED | — | `ba15_numcheck.py` OK. `--write` leaves `git status` clean. `docs/ba15_numbers.json` diff empty. 44 passed. `check_PR9_r2.py` output byte-identical to round 2 (0.95^59 = 0.04849 etc.). Only the step 4/6/8, score, §7, A11 and item 8/9 lines changed; no Phase B blocking text touched. HE: 933/1044 matched, same 111 unmatched as round 2 | — |
| 8 | #9 §2 open item | P(study ends on a stop contact) 9.05–11.86% | VERIFIED as computed; scope unstated | info | The number assumes exactly 59 released fault trials. Under step 8, each released INVALID fault trial adds an exposure that can still produce a drop or stop contact, and the plan does not say so | — |
| 9 | #9 round-2 nits | "48 %" row (47.95%); 9.05 vs 8.97% with U_t; "Rejected by Charlie" inference; #36 data rate | NOT ADDRESSED (not claimed) | nit | The plan still reads "48 % (window (b) edge)" (l.293), 9.05 % (l.66), "Rejected by Charlie, 2026-11-26" (l.204), and has no data-rate figure | as round 2 |
| 10 | #10 README | IMU >20 Hz exits 0; only 125/150 Hz tested; 88.3/86.9/81.1/82.6 ms at 150/50/25/20.5 Hz; errors −3.3/−10.5/−9.0 ms; no misses; true 91.6 | VERIFIED | info | FC CLI: 88.342/86.865/81.144/82.631, true 91.621, errors −3.279/−10.477/−8.990, 0/6 missed, rc 0. The author's part 4 matches. The README leaves out the worst case tested, 20.001 Hz: 75.18 ms (−16.44). "Shows that the lead can shift, not by how much" covers it | — |
| 11 | #10 script | Part 4 added; parts 1–3 unchanged; defaults unchanged | VERIFIED | — | Fresh clone, procs 1 = 2 byte-identical, tree clean. Part 1 and part 3 rows numerically = FC §A/§C; part 2 = FC §B. CLI defaults vs 0700330: trials.csv byte-identical in 4 configs | — |
| 12 | #10 round-2 nits | "about 44.4 Hz" (exact 400/9); "mean measured lead" = pooled | NOT ADDRESSED (not claimed) | nit | README unchanged on both | as round 2 |
| 13 | #13 tail check | 60% at 551/560/590 ms now INVALID | VERIFIED | — | Head INVALID, main PASS at 20.50, mine INVALID (sizes 2 and 10). 16% late at 560 ms INVALID, 15% PASS | — |
| 14 | #13 spec, code comment, round-2 bullet | Valid synthetic runs: record end at most 0.082 of the step | WRONG | minor | On the author's own 4000 committed runs (its own `guard()` wrapped): max \|tail\|/step **0.0908** (mean-of-10, 2% row). 0.082 comes from a separate fresh draw (`work/stats.py`, rng 11). Headroom to 0.15 is 1.65×, not 1.83× | 0.091 |
| 15 | #13 | T0-sample offset on valid runs at most 0.050 | VERIFIED | — | 0.0485 on the 4000 committed runs | — |
| 16 | #13 quiet check | −30 ms ramp, dip and random walk now INVALID; RW PASS 5/3000→0, 7/5000→1; seeds 218/760 passed before at 49.0 / 77.0 | VERIFIED | — | Exact: indep ×1.0 PASS main 5 → head 0 (CP 0–1.2e-3), not-INVALID 23→5; common ×0.05 PASS 7→1, not-INVALID 41→16. Seeds 218/760: main PASS at 49.00/77.00, head INVALID. White/pink noise only: 0/1000 not-INVALID | — |
| 17 | #13 spec table, code comment | "a ramp starting 30 ms before T0 read t50 21.5 ms; true about 50 ms" | MISLEADING | minor | That ramp crosses half its final value **20.0 ms** after T0. 21.5 is close to correct, and 50 ms is time from torque onset, not t50. The check rejects non-causal timing, not an early reading. Boundary: ramp −10/100 INVALID, −8/100 PASS | true t50 20.0 ms after T0 |
| 18 | #13 crossing check | One-sample spike INVALID; 4 ms burst caught, 5 ms not; spike on a trace above 37.5% can move t50 earlier | VERIFIED | info | 0.5–4.5 ms bursts INVALID, 5–15 ms PASS; spikes in 1/2/3/5 repeats INVALID. Unstated: that limit can turn a FAIL into a PASS. Ramp 40/140 (true 110.5, FAIL) + one spike at 93 ms gives PASS at 93.00 | — |
| 19 | #13 limits | "A change after T0+600 ms … (a 60% step at 599 ms still PASSES)" | VERIFIED | nit | The blind span starts inside the record: 60% late at 598 ms PASS, 595 INVALID. From the tail rule, any late part large enough to move t50 (>50% of the final) goes unseen if it arrives in the last 7.5 ms (≥T0+592.5 ms) | — |
| 20 | #13 | Valid-assist sweeps unchanged: 0/49 2nd-order, 0/38 ramps | VERIFIED | — | Same at head | — |
| 21 | #13 NEW false-reject region | 20% sensor noise: 42/300 INVALID (M=10), 6/300 (M=20); FC rerun 42 and 7; 10%: 0 (author) / 1 (FC); 0 before; "a run whose step is only 10–20 baseline SDs can be INVALID on noise alone" | Numbers VERIFIED; framing MISLEADING | minor | FC §F seed 77: 42 / 7 / 1, as quoted. Five seeds (1500 runs each), INVALID rate head (main): **M=10:** 15% 4.3% [3.4, 5.5] (0); 20% 13.2% [11.5, 15.0] (0); 25% 26.8% [24.6, 29.1] (0); 30% 46.9% [44.3, 49.4] (9.4%). **M=20:** 15% 0.4% [0.1, 0.9]; 20% 2.3% [1.6, 3.2]; 25% 8.3%; 30% 16.4% (0). Gaussian check 2Φ(−0.1·step/SD): 0.115 predicted vs 0.118 seen (M=10, 20%). (a) The region starts at 15%, not 20%. (b) "10–20 SDs" understates it: INVALID runs seen at step/SD up to 23.8 (M=20, 20%) and 30.6 (M=20, 15%); the approximation gives 4.6% at 20 SD, 1.2% at 25, 0.27% at 30. (c) The cause is not only the T0 check: the crossing-holds check is also unscaled and is a reason in 21 of 198 INVALID runs at 20% and 114 of 402 at 25% (M=10) | rejects begin about 15% noise; non-zero up to step/SD ≈ 30; T0 and hold checks both |
| 22 | #13 code comment | CONFIRM_LEVEL 1.0 would make about 16% of runs INVALID at 10% noise | VERIFIED | — | FC 228/1500 = 15.2% [13.4, 17.1]; author 47/300 | — |
| 23 | #13 tests | 8 round-2 tests fail on the old script | VERIFIED | — | Head test file vs 0700330 script: 8 failed (exactly the 8 listed), 16 passed | — |
| 24 | #13 PR body, spec | "14 mutants of the new code are all killed" (mutation-checked) | VERIFIED as stated; MISLEADING as coverage | minor | Author `mut13.py` rerun: 14/14 killed, output identical. FC's 26 mutants of the new code: **10 killed, 16 survive** both the fast tests and the regeneration test. 11 survivors flip a status on a probe (`mutdemo`): QUIET_TOL 0.06; tail tol 0.10; tail one-sided (torque that falls away after 550 ms goes unseen); TAIL start +10 ms; CONFIRM_LEVEL 0.25 / 0.5; CONFIRM_MS 5 / 20; median→mean; held frac 0.4; CONFIRM_LEVEL 0.9 (false rejects 4 vs 1 of 1500 at 10%). The author's list holds 6 extreme values (0.01/0.5, 0.0/1.0, 0.05/1.0, 0.5 ms), the claimed upper pin ("CONFIRM_LEVEL from above") misses 0.9, and nothing pins a decreasing tail. Round-2 survivors: K_NOISE 10→40 and SETTLE_TOL 0.05 are now killed by fast tests; floor `>`→`>=` still survives; `abs(step)` removal is equivalent | 10/26 FC new-code mutants killed |
| 25 | #13 quiet check (not in docs) | — | NEW behaviour | info | A single-sample glitch of ≥1.0× step on the T0 sample in 1 of 10 repeats makes a valid assist INVALID; the same glitch one sample earlier or later does not. The spec mentions "a spike on that sample" only as a reason to reject. INVALID ≠ FAIL | — |
| 26 | #13 | Per-trial t50 not added; masking unchanged | VERIFIED | — | 6×20 + 4×300 PASS at 20.50; 5×20 + 5×300 PASS. Open user decision | — |
| 27 | PR body Checks | ruff clean; full suite 214 passed, 7 xfailed; CI green | VERIFIED | — | ruff "All checks passed!". pytest head 214 passed / 7 xfailed (3.12 local). CI at 2d78cbd 4/4 success (3.11/3.12 × push/PR), finished 15:02–15:03 KST. `ruff format --check`: 2 files unformatted, the same on 0700330 (pre-existing) | — |
| 28 | PR body | "Not in this PR: README still says '24 ms without the wait'" | WRONG (stale) | nit | README on 0700330 and head already reads "about 19-20 ms without it" (l.56–57). No "24 ms" remains | — |
| 29 | merge | Merges cleanly with main and PR #14 | VERIFIED | — | GitHub CLEAN. #15+#14 on 0700330 in both orders: clean, same tree 60b6dae. No file overlap (merge-base diffs). Merged tree: 246 passed, 7 xfailed; ruff clean | — |

## Round-2 minor resolution (read from code and text at 2d78cbd)
| Source | Item | Status |
|---|---|---|
| PR8 r2 #7 (info) | Docstring example not runnable | **RESOLVED** (#2); count test unchanged (#3) |
| PR8 r2 #8 | Brittle count test kept | **UNCHANGED by design**; still Charlie's call |
| PR9 r2 #24 (minor) | "Invalid trials are repeated" vs one fault / first exposure | **RESOLVED** (#4); residual info #8 |
| PR9 r2 #23 (minor) | Sham "one per fault" vs "before and after"; A11 | **RESOLVED** (#5, #6); schedule left open for Charlie / FC (item 9) |
| PR9 r2 nits #9, #11/#16, #27, #32 | 9.05 vs 8.97; Charlie attribution; 48% label; data rate | **NOT ADDRESSED** (not claimed) (#9) |
| PR10 r2 #13 (minor) | Low IMU-rate caveat | **RESOLVED** (#10, #11) |
| PR10 r2 #4, #7, #14 (nits) | 44.44 Hz; ValueError at run time; "mean" label | **NOT ADDRESSED** (not claimed) (#12) |
| PR13 r2 #10 (minor) | Change after T0+550 invisible | **RESOLVED**; residual last ~7.5 ms of the record (#19) |
| PR13 r2 #11 (minor) | Random-walk / common drift | **RESOLVED** (PASS 0/3000, 1/5000; residual disclosed) (#16) |
| PR13 r2 #12 (minor) | Single-sample spike | **RESOLVED**; ≥5 ms burst and high-trace spike disclosed; FAIL→PASS flip unstated (#18) |
| PR13 r2 #13 (info) | Pre-T0 rise | **RESOLVED** (check added); rationale mis-stated (#17) |
| PR13 r2 #15 (info) | Thresholds unpinned | **PARTIAL**: K_NOISE and SETTLE_TOL now pinned; floor `>=` and 16 new-code mutants survive (#24) |
| PR13 open decision | Per-trial t50 | **OPEN** (Charlie) |

## Overall: **PASS** (minor and info only)
- Every claimed round-2 item is closed in the code or text, and every number cited in the diff reproduces from FC code: IMU leads, random-walk counts, 42/7/1 of 300, 8 tests failing on the old script, 14/14 author mutants.
- `docs/t10` outputs and CLI defaults are byte-identical; the full suite passes and CI is green.
- #15 merges cleanly with main and with #14.
- Issues are framing and test coverage, plus one wrong margin; none changes a pass rule or a protected value.

## Top 3 problems
1. **#24 (minor): "mutation-checked" overstates coverage.** 16 of FC's 26 mutants of the new code survive every test. 11 of them flip a status, including a one-sided tail check that misses torque falling away after 550 ms, and CONFIRM_LEVEL 0.25–0.9 and CONFIRM_MS 5–20.
2. **#21 (minor): the false-reject region is framed too narrowly.** It starts at 15% noise (4.3% INVALID, M=10), reaches 13.2% at 20%, 26.8% at 25% and 46.9% at 30%. It occurs up to step/SD ≈ 30, not just 10–20, and the unscaled crossing-holds check contributes too.
3. **#14 / #17 (minor): two wrong figures in the spec and code comments.** The record-end margin on the 4000 committed runs is 0.091, not 0.082. The −30 ms ramp's true t50 after T0 is 20.0 ms, not "about 50".

Counts: 29 claims. 16 VERIFIED, 4 VERIFIED with info (#8, #10, #18, #25 new behaviour), 2 VERIFIED with nit (#6, #19), 3 MISLEADING minor (#17, #21, #24), 1 WRONG minor (#14), 1 WRONG nit (#28), 2 NOT ADDRESSED nits (#9, #12, both unclaimed). By severity: 0 critical, 0 major, 4 minor, 4 info, 5 nits. Round-2 items: 8 of 8 claimed minors/infos resolved (one partial on test pins); unclaimed nits still open; per-trial t50 is still Charlie's decision.

## Appendix: check script
All in `/workspace/fc_check/sessions_r1/`:
- `check_PR15_t10.py` → `check_PR15_t10_out.txt`: full rerun of check_PR13_r2 at head, plus §J probes and §K false-reject region.
- `check_PR15_t10_margins.py` → `…_margins_out.txt`: margins on the author's 4000 committed runs.
- `check_PR15_t10_mut.py` → `…_mut_out.txt`: 40 mutants. `check_PR15_t10_mutdemo.py` → `…_mutdemo_out.txt`: survivor status flips.
- `check_PR15_t10_oldscript_out.txt`: head tests against the 0700330 script. `src_PR15/author_mut13_scratch.py` → `src_PR15/author_mut13_out.txt`: author's mutants, identical to the session's file.
- `check_PR15_PR8.py` → `check_PR15_PR8_out.txt`; `check_PR15_PR8_mut.py` → `…_mut_out.txt`; `check_PR15_PR8_doc.py` → `…_doc_out.txt`.
- `src_PR15/check_PR9_r2_at_PR15_out.txt` (identical to round 2); `check_PR15_PR9_HE.py` → `…_HE_out.txt`; `src_PR15/pr9_textdiff.txt`; numcheck scratch `/tmp/fc15_pr9`.
- `check_PR15_PR10.py` → `check_PR15_PR10_out.txt` (§A–I; author outputs in `src_PR15/out10/`).
- `check_PR15_merge.sh` → `check_PR15_merge_out.txt`: merges, ruff, full suite on head and on the merged tree.
- Diffs and body: `src_PR15/PR15_full.diff`, `d_t10.diff`, `d_small.diff`, `pr15_body.md`, `pr15_meta.json`.
