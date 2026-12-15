# FC verdict: PR #14 round 3 of 3 (FINAL) "Synthetic angle-detector risk for the B-A15 / B9 drop-past-10° score" (research/angle-detector-risk), 2026-11-26 18:55 KST

**Under check:** https://github.com/bermuda-xrs/Sandevistan/pull/14 (draft, OPEN, MERGEABLE/CLEAN). Head **6c7069e** (`6c7069e2b683b83521ec4427657d0db3350b70b5`, committed 18:21 KST) = 38b65ed + one fast-forward commit. Base afafe8b. Author: session 13. REPORT `/workspace/claude_sessions/13_angle-detector-risk/REPORT.md` (updated 18:30 KST, "Fix round 3" section). **This is round 3 of 3, the final round.** ALL SYNTHETIC. Read-only: scratch clone `src_PR14_r3/repo`, author rerun `src_PR14_r3/runs/author/` (`--check`), suite run `src_PR14_r3/runs/pytest/`, merge worktrees `src_PR14_r3/merge14/` (main + #14), `merge/` (main + #14 + #15), `merge_rev/` (main + #15 + #14). No comments, pushes or edits.

## What was checked
- **All FC code rerun at 6c7069e** (inputs read from the new head):
  - Round-1 FC scripts: `check_PR14_r3rerun.py`, `_add`, `_bound` and `_catch`. Output is byte-identical to round 2, and the section A constants are still equal to PR #9's.
  - Round-2 FC scripts: `check_PR14_r3_budget.py`, `_faults` and `_cleanflag`. Budget and faults output is byte-identical to round 2. Cleanflag has the same numeric lines plus an extra printed header.
- **New FC code:**
  - `check_PR14_r3_sweep.py`: a recount of the 41-k sweep on the PR's grid (401 × 64 × 64) and on two finer grids (2001 × 128², 1001 × 256²). Also the k-sensitivity table, the named rows, and the lattice-aware bounds, loosening and Rev C ratio, computed with pint.
  - `check_PR14_r3_refine.py`: 4001 × 512² refinement of the 5 fails and the rows that pass narrowly.
  - `check_PR14_r3_opts.py`: every option at all 41 k, not only at the 3 k the PR uses.
  - `check_PR14_r3_limsens.py`: FC's own chain for the new "sensitivity to the limit" rows and the larger clean pools.
  - `check_PR14_r3_pr9diff.sh`: compares PR #9's files and constants on main, 335d4e58, afafe8b, 38b65ed and 6c7069e.
- **Author's code and checks:** the author's `--check`, the full suite, ruff, CI through gh, the PR body, the REPORT, the doc diff and the test diff. Also merges with main and with PR #15 at 8210348, in both orders.

## Verdict table
| # | Section | Claim | Status | Severity | Evidence | Correct value |
|---|---|---|---|---|---|---|
| 1 | REPORT FR3, PR body | CI 4/4 green; ruff clean; **154 passed / 7 xfailed**; 44 angle tests (32 + 12); `--check` OK; JSON only adds `r3` | VERIFIED | — | gh: test 3.11/3.12 SUCCESS on push run 45791995572 and PR run 45792004900, finished 18:28–18:30 KST. FC rerun: `OK: results and doc reproduce` (18:39–18:46 KST); **154 passed, 7 xfailed** (114 s, `PYTHONPATH=src`); ruff 0.17.6 `All checks passed!`. JSON 38b65ed→6c7069e: added `['r3']`, removed none, changed none. 10 new test functions = 12 items (one parametrized ×3) | — |
| 2 | doc 10.1, REPORT, commit msg | PR #9 thresholds untouched; no PR #9 file touched | VERIFIED | — | The 5 PR #9 files (added by merge a7b41e0) have the same blob ids on main 0700330 and on 335d4e58. They are absent from afafe8b, 38b65ed and 6c7069e. PR #14 touches only its own 5 files, with zero overlap. After main + #14, the PR #9 files are identical to main. `U_T_S` 0.1599868492362151e-3, `GUARD_DEG` 0.026270778655533122, FS 15000 and BITS 17 are unchanged 38b65ed→6c7069e and equal main's budget. The new `W10_MIN_PR9` 160.37267871298388 = main's `w10_min`. No loosening applied | — |
| 3 | **r2 #7** doc 10.1 table | k 1.5862 crossing row now **FAIL 0.16079** | VERIFIED | — | FC 2001×128²: 0.16079; 1001×256²: **0.16082** (FAIL). Every other row also matches FC: k_lo 0.15713, k 0.7345 0.16006, 1.0001 0.15513, k_hi 0.16036, 1.2655 0.14873, one channel 0.14457 | — |
| 4 | doc headline, 10.1, req. 1, REPORT §1, PR body | "**4 of 41** k fail (0.7743, 1.0398, 1.2257, 1.2655), worst **0.16094 ms** at k 1.2257" | WRONG (as a count) | minor | This reproduces exactly on the PR's own coarse grid (401 × 64², same in FC's `_sweep` 401×64 run), but that grid's maximum is only a lower bound. Finer grids give **5 of 41**: 2001×128² and 1001×256² both add k **0.8141**, at 0.16009 / 0.16016. At 4001×512² the k 0.8141 row is 0.16021, and the max is **0.16121 ms at k 1.2257**. All are below the lattice bound 0.16135. **FC's own round-2 verdict (#7) quoted the same coarse "4 of 41 / 0.16094" as fact, so this error is FC's and was carried into the PR.** It strengthens the FAIL and does not change any conclusion. The doc does label the sweep grid "coarser" | "at least 5 of 41 k fail (adds 0.8141); worst ≥ 0.16121 ms at k 1.2257 (grid lower bound; sup ≤ 0.16135)" |
| 5 | **r2 #6** doc 10.1, REPORT §2, PR body | 0.16004 vs 0.16025: different rows (k_lo vs k_hi) plus k rounding; a 3.2e-5 change in k flips the row; k-sensitivity table | VERIFIED | — | FC table, 2001×128² / 1001×256²: k_lo +0 0.15713/0.15709 pass; +1e-6 0.15736/0.15736; +1e-5 0.15939/0.15942; **+3.2e-5 (= 0.7345) 0.16006/0.16009 FAIL**; +1e-4 0.15443/0.15449. MC values 0.15979 (k 0.7345) and 0.16025 (k_hi) are both below their grid sups, consistent with being lower bounds. The "random-draw difference" wording is gone from doc, REPORT (struck and annotated) and body | — |
| 6 | doc 10.1 | Lattice-aware bound 0.16135 ms (one channel 0.14471); options' bounds 0.16135 / 0.15303 / 0.14468 / 0.14230 | VERIFIED | — | FC pint: 0.16135 / 0.14471 / pivot 18 bit 0.16135 / both 18 bit 0.15303 / 20 kHz 0.14468 / latency 0 0.14230. Every grid max at every k is ≤ 0.16135 | — |
| 7 | doc 10.1 options | Pivot 18 bit fails; both 18 bit, 20 kHz, latency 0 and interpolation pass (exact at k_lo / 1.0001 / k_hi) | VERIFIED | — | Same as round 2 (FC 0.16029 / 0.15136 / 0.14366 / 0.14124 / 0.10750). **New FC check across all 41 k** (1001×96²): both 18 bit max 0.15283, 20 kHz 0.14440, latency 0 0.14204, interp 0.10835 (drop ≥ −0.02493), so all pass at every k. Pivot 18 bit fails at 5 k (crossing) and 14 k (drop). The doc's open item "an option has to be checked across the k-range" is answered favourably for the 4 passing options on this grid, and the 3 hardware options are also proved by their lattice bounds | — |
| 8 | doc headline, 10.1 | Drop-at-200 −0.02630° at every k ≠ 1 (one channel −0.02355) | VERIFIED | — | All 40 k ≠ 1 give −0.02630 on the 401×64, 2001×128 and 1001×256 grids. The sweep midpoint is exactly k = 1.0 (−0.02355). Note: on the 4001×512 grid, k 0.8141 reaches only −0.02355, because the −0.02630 worst case sits on a narrow phase set that the 4001 phase grid (not nested with 2001) misses. The infimum is still −0.02630, which the coarser grids attain | — |
| 9 | **r2 #9** doc 10.1, REPORT §4 | Loosening on both bases: 0.1771 (w10_min 160.373) / 0.1766 (165.046); guard 0.0290 | VERIFIED | — | FC pint: 0.17711 / 0.17663 ms; 0.02902° | — |
| 10 | **r2 #16/#19** doc 10.2, 10.4, REPORT §4 | Limits are draw-dependent grid maxima (unit 2746.58 °/s²). Two-channel 24000 clean: max 57678.2 = 21.00 units, 0 over 58000 (CP ≤ 0.015 %). One-channel 16000: max 41198.7 = 15.00 units, **2** over 38500 (CP ≤ 0.045 %) | VERIFIED | — | Unit 2746.5820. FC two-channel 24000: max 54931.6 (20 units), 0 over (≤ 0.0154 %). FC one-channel 16000 (new seeds): max **41198.7 = 15.00 units**, 1 over 38500 (≤ 0.035 %). Fisher p vs the PR's 2/16000 is 1.000. The round-2 FC pool had 0/16000. CP(2/16000) upper 0.0451 % and CP(0/24000) 0.0154 % are correct. The "not zero, about 0.01 %" wording holds | — |
| 11 | doc 10.4, REPORT §4 | Sensitivity to the limit (stuck, one channel, 1 count, n 4000): after-check misses 7.5–21.2 % at 38500; 9.1–23.8 % at 41500; 12.4–32.4 % at 50000; frozen-count check still 0 missed | VERIFIED (CIs overlap) | info | FC own chain: T_h 30 13.4/15.8/23.2 (PR 13.1/15.4/22.0); T_h 15 21.1/24.0/32.5 (21.2/23.9/32.4); T_h 50 13.4/15.5/22.6 (12.8/15.4/21.7); window to T_END **8.5/9.9/14.2** (PR 7.5/9.1/12.4). Two of the PR's values fall just outside FC's CI, but the CIs overlap (PR 6.7–8.3 vs FC 7.6–9.4; PR 11.4–13.5 vs FC 13.2–15.4). This is the same small FC-vs-PR model gap in the freeze-to-end row seen in round 2. FC ranges: 8.5–21.1 / 9.9–24.0 / 14.2–32.5 %. Conclusion unchanged | (FC: 8.5–21.1 / 9.9–24.0 / 14.2–32.5 %) |
| 12 | **r2 #24** doc l.8, REPORT, PR body | PR #9 "merged to main at 335d4e5, 10:49 KST, merge a7b41e0" | VERIFIED | — | `git grep "not merged"` at 6c7069e finds only the new test asserting its absence. Doc l.8 now reads "merged to main at `335d4e5` … `a7b41e0`". REPORT open item 5 is struck and corrected, and the PR body item 3 says merged. The remaining "not merged" lines in the REPORT refer to PR #14 itself, which is correct | — |
| 13 | **r2 #25** REPORT | Stale round-1 lines marked | VERIFIED | — | REPORT l.62 (A1–A8 → "[round 3] superseded … A1–A13"), l.70 (struck "PR #9 is not merged"), l.73 (struck test sentence), l.117 (k 1.5862 row annotated), l.120 (random-draw wording annotated), l.146, l.153 | — |
| 14 | **r2 #23** A10 | Arrest torque 15–50 N·m | UNVERIFIABLE | minor | Still no source. It is explicitly an ASSUMPTION (doc §9 A10 "no source"; REPORT §4 "not a blocker"). No source was invented. The stuck rates scale with it (FC at 50000: T_h 15 32.5 % vs T_h 50 22.6 %) | Needs a source (HE / Charlie) |
| 15 | **r2 #27** short v. 8 | Rev C "≤ 0.1 deg" stated as resolution-or-accuracy; fails either way; 0.1/guard = 3.8 | VERIFIED | — | Doc short v. 8 text present. FC 0.1/0.0262708 = 3.807 | — |
| 16 | new tests | 12 new test items | VERIFIED | info | Assertions are robust to grid refinement (`n_t10_fail >= 1`, `t10_max <= lattice bound`). Nothing pins "4 of 41", so the #4 correction would not break a test. `test_r3_lattice_bound_formula` largely restates the implementation (weak, not wrong) | — |
| 17 | script | Results written before rendering | VERIFIED | nit | `main()` now writes the JSON before `render` when not `--check`. `--check` writes nothing (FC worktree clean after run). Cosmetic: the stderr log string `"round 3: sweep over k across the 46.3 mm range (c"` is truncated | — |
| 18 | merge | Merges cleanly with main and with PR #15 (8210348) in either order | VERIFIED | — | main 0700330 + #14: no conflict; ruff pass; **247 passed, 7 xfailed** (round 2 235 + 12). main + #14 + #15 and main + #15 + #14: no conflict in either order, identical trees; ruff pass; **276 passed, 7 xfailed**. PR #15 edits 4 PR #9 files, but the budget keys PR #14 quotes (u_t_ms, ang_unc_deg, w10_min, fs, bits, latency, skews) are identical on #15. GitHub MERGEABLE / CLEAN | — |
| 19 | process | Fast-forward, no force push | VERIFIED | info | 38b65ed is the parent of 6c7069e | — |

## Resolution of earlier flags
| Flag | Round 2 status | Round 3 (from code and text, not the changelog) |
|---|---|---|
| r2 #7: k 1.5862 crossing "pass 0.15034" (WRONG) | minor | **RESOLVED**: FAIL 0.16079 in the table, JSON and REPORT (#3). Residual: the sweep count "4 of 41 / 0.16094" is a coarse-grid lower bound, and the finer-grid result is ≥ 5 of 41 / ≥ 0.16121 (#4, inherited from FC's own round-2 text) |
| r2 #6: 0.16004 vs 0.16025 explanation (MISLEADING) | minor | **RESOLVED**: different rows plus k rounding, with a k-sensitivity table that reproduces exactly (#5) |
| r2 #24: PR #9 "not merged" (WRONG) | minor | **RESOLVED** in the doc, REPORT and body, plus a test (#12) |
| r2 #25: stale REPORT lines | minor | **RESOLVED** (#13) |
| r2 #9: loosening basis | minor | **RESOLVED**: both bases (#9) |
| r2 #16 / #19: draw-dependent limits | minor | **RESOLVED**: grid unit, larger pools, sensitivity rows, all reproduced (#10, #11) |
| r2 #23: arrest torque unsourced | UNVERIFIABLE | **OPEN**: labelled ASSUMPTION A10; still no source (#14) |
| r2 #27: Rev C 0.1° resolution vs accuracy (nit) | minor | **RESOLVED** (#15) |
| PR #9 thresholds untouched | VERIFIED | **VERIFIED again** at 6c7069e, on main and in merged trees (#2) |
| Round-1 majors (#12, #19, #21, #22) | RESOLVED in r2 | Still resolved. FC round-1 and round-2 code reruns are byte-identical at 6c7069e |

## Overall: **PASS** (final round, 3 of 3)
- Every round-2 minor except the arrest-torque source is resolved in the code and text, and every new number reproduces in FC's own code:
  - the per-k grid table, the k-sensitivity flip, the lattice bounds, the loosening, the clean pools and the sensitivity rows.
- PR #9's thresholds and files are untouched: identical blob ids, no overlap, and the constants are bit-equal.
- The author's claims hold:
  - Suite: 154 passed / 7 xfailed.
  - `--check` OK; CI green.
  - Merges cleanly with main (247/7) and with #15 in either order (276/7).
- No critical and no major items. Remaining items:
  - 1 new minor WRONG (#4, a count understated by one; FC's own round-2 figure).
  - 1 UNVERIFIABLE (#14).
  - Nits and info.

## Top 3 problems
1. **#4 (minor, WRONG count):** "4 of 41 k fail, worst 0.16094 ms" is a 401 × 64² grid lower bound. On finer grids, **5 of 41** fail (k 0.8141 adds 0.16009–0.16021 ms) and the worst is **≥ 0.16121 ms** at k 1.2257, still ≤ the 0.16135 bound. FC's round-2 verdict stated the coarse figure as fact, and the PR copied it as a target. The FAIL conclusion is unchanged and, if anything, stronger.
2. **#14 (UNVERIFIABLE):** the arrest torque of 15–50 N·m still has no source. It is honestly labelled ASSUMPTION A10, but the stuck-reading residuals scale with it (22.6–32.5 % at 50000).
3. **#11 / #16 (info):** in the freeze-to-end row, the sensitivity value runs about 1–2 points below FC's (CIs overlap). Also, no test pins the sweep count, so the #4 correction would not have been caught; that is robust, but it means the count is untested.

## Open items after the final round
- **Charlie / HE:** which option, if any, makes the forearm-angle score meet PR #9's thresholds. None is chosen. FC confirms that both 18 bit, 20 kHz, latency 0 and interpolation pass at all 41 k, and that pivot 18 bit fails.
- **Source for the arrest torque (A10).**
- **Count correction:** the "4 of 41 / 0.16094" figures should read "≥ 5 of 41 / ≥ 0.16121" (or be labelled as coarse-grid). It is not a blocker, and FC is not fixing it.
- Carried from earlier rounds:
  - fault rates are unknown, so all stuck rates are conditional;
  - the second-reading design is open;
  - re-check the quoted PR #9 inputs if PR #9's numbers change.

## Appendix: check scripts
- Reruns of earlier FC code at 6c7069e: `check_PR14_r3rerun.py`, `check_PR14_r3rerun_add.py`, `check_PR14_r3rerun_bound.py`, `check_PR14_r3rerun_catch.py`, `check_PR14_r3_budget.py`, `check_PR14_r3_faults.py`, `check_PR14_r3_cleanflag.py` → `*_out.txt` (identical to round 2 except the cleanflag header).
- New:
  - `check_PR14_r3_sweep.py` → `check_PR14_r3_sweep_out.txt`: 41-k recount on 3 grids, k-sensitivity, named rows, pint bounds.
  - `check_PR14_r3_refine.py` → `_out.txt`: 4001 × 512².
  - `check_PR14_r3_opts.py` → `_out.txt`: options at all 41 k.
  - `check_PR14_r3_limsens.py` → `_out.txt`: sensitivity rows and clean pools.
  - `check_PR14_r3_pr9diff.sh` → `check_PR14_r3_pr9diff.out`.
- Author rerun: `src_PR14_r3/runs/author/check.log` (`OK: results and doc reproduce`, exit 0). Suite `src_PR14_r3/runs/pytest.log` (154 passed, 7 xfailed). Merges `src_PR14_r3/merge14_suite.txt` (247/7) and `src_PR14_r3/merge_suite.txt` (276/7; `merge_rev` tree identical).
