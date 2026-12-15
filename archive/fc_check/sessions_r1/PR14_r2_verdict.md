# FC verdict: PR #14 round 2 "Synthetic angle-detector risk for the B-A15 / B9 drop-past-10° score" (research/angle-detector-risk), 2026-11-26 15:10 KST

**Under check:** https://github.com/bermuda-xrs/Sandevistan/pull/14 (draft, OPEN, MERGEABLE/CLEAN). Head 38b65ed (`38b65ed0d0ab6b4cb12e99f551fab4f7bb4df31e`) = 1df8a94 + 04c5baa (fix round) + 38b65ed (comments only). Base afafe8b. Author: session 13 (Claude Code). Report `/workspace/claude_sessions/13_angle-detector-risk/REPORT.md` (updated 14:06 KST, "Fix round 2" section) and DONE.txt. **Round 2 of 3.** ALL SYNTHETIC. Read-only: scratch clone `src_PR14_r2/repo`, author rerun `src_PR14_r2/runs/author/`, merge worktree `src_PR14_r2/merge/`. No comments, pushes or edits.

**Method:**
- Reran all round-1 FC scripts against the new head (`check_PR14_r2rerun*.py`). Outputs are byte-identical to round 1, and the section A constants are still equal.
- New FC code:
  - `check_PR14_r2_budget.py`: exact brute force over phase × joint mount × pivot mount, per k and across 41 k; options; lattice-free bounds.
  - `check_PR14_r2_faults.py`: own two-channel chain with per-channel and common faults, frozen-count and cross-check, one-channel stuck sensitivity, frozen check against noise.
  - `check_PR14_r2_cleanflag.py`: clean false-INVALID rate at the "just above clean max" limits.
- Then the author's `--check`, pytest and ruff, CI through gh, PR #9 inputs at 335d4e58, and a merge with current main.

## Claim table
| # | Section | Claim | Status | Severity | Evidence | Correct value |
|---|---|---|---|---|---|---|
| 1 | REPORT FR2, DONE | CI 4/4 green; ruff clean; 142 passed / 7 xfailed; 32 angle tests; `--check` OK; round-1 JSON unchanged (only `r2` added) | VERIFIED | — | gh: test 3.11/3.12 SUCCESS on push run 45758912546 and PR run 45758918091, finished 14:03–14:04 KST. Rerun: `OK: results and doc reproduce` (3 min 44 s); results/doc sha256 equal to committed (dc2f3f18…, f1f7a4ba…); 142 passed, 7 xfailed; 32 passed; `ruff check` pass. JSON: top keys added `['r2']`, every round-1 block identical | — |
| 2 | doc l.8, script comments | PR #9 inputs at 335d4e5 identical to 58cce8d | VERIFIED | — | `syn.hw.budget` at 335d4e58: budget 0.19048 ms, U_t 0.1599868 ms, guard 0.0262708°, 15 kHz, 17 bit. The only change is an added `bw_enc_khz` 18.37. ARM dict and K_HI/T0 lines identical. 38b65ed changes comment lines only (verified diff) | — |
| 3 | doc 10.1, REPORT | PR #9's thresholds not loosened | VERIFIED | — | The diff touches only PR #14's 5 own files, and no PR #9 file. U_t/guard constants are bit-equal to PR #9. Loosening is listed as "Charlie's call, not proposed" | — |
| 4 | **Item 1** doc headline, 10.1 | Joint − pivot drop-at-200 error −0.02630° vs guard 0.02627° at every k → FAIL | VERIFIED | — | FC exact brute force: −0.02630 at k 0.7344681, 1.0001, 1.2655319 and 1.5862287, and at all 40 k ≠ 1 in the 41-k sweep. Lattice argument: dm is a multiple of q with dm > d − 2q, at the sample d(200 − 0.14286 ms) = 9.665691°. So the minimum is −0.02630 for any k, independent of k (one channel −0.02355) | — |
| 5 | **Item 1** headline, 10.1, PR body | Crossing 0.16025 ms vs U_t 0.15999 at k 1.2655 → FAIL | VERIFIED | — | FC exact at k 1.2655319: **0.16036 ms** (the MC 0.16025 is a lower bound, consistent) | — |
| 6 | REPORT FR2 §1 | 0.16004 (FC r1) vs 0.16025: "a random-draw difference, both over the line" | MISLEADING | minor | Not random draws alone: the k value differs. FC r1 used rounded k 0.7345, where the exact sup is 0.16006 ms (FAIL). PR r2 uses exact k_lo 0.7344681, where the exact sup is 0.15713 (pass). The crossing sup depends on where k·d and (k−1)·d fall on the count grid; a change of 3e-5 in k flips it | "k rounding (0.7345 vs 0.7344681) and lattice; both MC values are lower bounds" |
| 7 | doc 10.1 table | Crossing "pass" at k 0.7345 (0.15662), 1.0001 (0.15519), **1.5862 (0.15034)** | WRONG (k 1.5862 row) | minor | FC exact: 0.15713 / 0.15513 / **0.16079 (FAIL)**. 41-k sweep over 0.7345–1.2655: max **0.16094** at k 1.2257, 4 of 41 k fail. Lattice-aware bound for two 17-bit channels: 0.14286 + (3642q − 10)/w10 = **0.16135 ms**. A13 does say an MC pass is not proof, and the FAIL headline stands, but the crossing failure is not specific to k_hi | k 1.5862: 0.16079 FAIL; crossing sup over k up to 0.16135 ms |
| 8 | doc 10.1 options | Pivot 18 bit fails (0.16012); both 18 bit 0.15135/−0.02493, 20 kHz 0.14366/−0.02355, latency 0 0.14101/−0.02355, interpolation 0.10728/−0.01742 pass; none chosen | VERIFIED | — | FC exact (k_lo/1.0001/k_hi): pivot 18 bit 0.16029/−0.02630 fails; both 18 bit 0.15136/−0.02493; 20 kHz 0.14366/−0.02355; latency 0 0.14124/−0.02355; interpolation 0.10750/−0.01741. Simple lattice-free bounds hold at every k for the 3 hardware options: 0.15950/0.02585, 0.15948/0.02590, 0.15709/0.02552, all ≤ U_t/guard. Room is only 0.0005 ms at 18 bit and 20 kHz | — |
| 9 | doc 10.1 | Loosening: U_t 0.1766 ms, guard 0.0290° (not proposed) | VERIFIED (arithmetic) | minor | U_t + q/w10 at the governing 165.046 °/s = 0.17663. PR #9's own angle term uses w10_min 160.373, giving **0.17711**. Guard + q = 0.02902 | 0.1771 ms on PR #9's basis |
| 10 | **Item 6**: short v. 2, §6, PR body | Joint − pivot bound ±0.0055° (two counts); observed −0.0024..+0.0031 (4000) | VERIFIED | — | 2q = 0.00549°. FC 2000 trials at a 10.01° peak: −0.0042..+0.0013, inside the bound. The test asserts < 2q. "±0.0031" survives only as the observed range and the PR #9 step requirement | — |
| 11 | **Item 6**: short v. 1, §3 | One channel exact worst 0.14467 ms (room 0.0153), 0.02355° (room 0.0027); lattice-free 0.1595 (room 0.0005) | VERIFIED | — | FC exact (2001 × 1001 × ±edge): 0.14467 / 0.01532 ms; 0.02355 / 0.00272°. 0.14286 + q/w10 = 0.15950 | — |
| 12 | **Item 6**: §6 | Planar, parallel-axis, rigid-cuff, fixed-offset model stated as ASSUMPTION; Rev C 100 mm source flagged | VERIFIED | — | doc §6 first bullet | — |
| 13 | **Item 2**: doc 10.2 | Faults on both channels plus common faults, k_lo, 10.01°, T_h 30, 1 count/channel, n 2000 (17 rows) | VERIFIED (within CIs) | — | FC own chain, at the PR's 58000 limit: joint stuck 97.5/42.6/0/0 (PR 97.6/40.6/0/0); pivot stuck onset 100/100/0/0; pivot stuck during 95.4/95.4/0/0 (95.2); slip 0.05 46.8→0.9 (46.7→0.9); slip 0.2 98.4→0; backlash 0.05 0.8 (1.3); backlash 0.2 75.9→xchk 2.3 (75.8→1.8); joint drift 96.8→58.2 (96.2→57.9); pivot drift 96.2→59.6 (95.5→57.3); common freeze 98.0/28.2/0/0 (98.2/27.0); incl. reference 97.5/28.3/0/0; common gain 50.9→49.9 (49.9→48.5); partial stick 0 missed, flagged 97.0/92.0 % (97.7/89.3; FC's episode model differs). All CIs overlap | — |
| 14 | doc 10.2 | Pivot frozen from onset at k 1.2655: 100 % false DROP on a true 9.95°; frozen check flags 100 % | VERIFIED | — | FC: 100.0 % / 100.0 % | — |
| 15 | **Item 2**: doc 10.2 | Not-modelled list (nonlinearity, EM bursts, roll-over/sign, inter-channel clock drift, supply loss, motor-side placement, out-of-plane); second-reading open items | VERIFIED | — | Present. Partial stick, slip, backlash, drift and common faults are modelled; the rest are listed | — |
| 16 | doc 10.2 | Clean two-channel max decel 57678 → limit 58000; clean flagged 0 % (12000) | VERIFIED | minor | 57678.22 is exactly 21 units of the 1-ms second-difference grid (q·fs²/W² = 2746.58 °/s²). FC 12000: max 54932 (20 units); FC 24000: 0 flagged at 58000 (CP ≤ 0.015 %) | — |
| 17 | **Item 4**: doc 10.3 | Frozen-count check against noise: 0 count not separable (clean 177.6 ms); 0.25 count 15.33 vs 176.7 ms, 0.9 % clean flagged; 0.5 count 2.13 vs 176.4; 1 count 0.80 vs 176.7 | VERIFIED | — | FC: 177.60/177.5, 100 % flagged; 16.40/177.1, 1.3 %; 2.07/176.4, 0 %; 0.87/176.4, 0 %. The "needs ≥ 0.5 count" wording holds; at 0.25 count about 1 % of clean trials would be INVALID | — |
| 18 | **Item 3**: short v. 7, 10.4 | Stuck rates conditional (freeze assumed, no fault rate), n 4000, CP CIs, 10-row sweep; after 50k 13.9–35.7 %, base 26.4 % (25.0–27.8); round 1 ±4.4 pts | VERIFIED | — | FC n 4000: base 98.0 % (97.5–98.4), after 50k 25.0 % (23.7–26.4), CIs overlap. 10 rows after 50k 14.4–35.4 %; missed 55.0–98.8 %; < 5° share 49–100 %. CP(105/400) = 22.0–30.9 % (±4.4). 0/4000 upper 0.092 % | — |
| 19 | **Item 4**: short v. 7, 10.4 | Tight limit 38500 "just above the clean one-channel maximum 38452 (4000 trials)"; after tight 9.3–25.2 % | VERIFIED (as MC) | minor | 38452.148 is exactly 14 grid units, and equal to round 1's value. FC's own 4000 clean draws once hit 41199 (15 units), so the "max" is draw-dependent. A further 16000 clean: 0 > 38500 (CP ≤ 0.023 %). With FC's 41500 limit: after tight 11.4–27.8 % (looser limit, same direction) | — |
| 20 | **Item 4**: short v. 7, req. 5 | With frozen-count + tight decel: 0 of 4000 missed with 1 count of noise (upper 0.09 %); catches every stuck reading with ≥ 0.5 count | VERIFIED | — | FC: 0.0 % (CP 0–0.1 %) in every one-channel row with noise (0.5 and 1 count), and in two-channel stuck/freeze rows at 1 count. The no-noise 0.0 % is not usable (clean also 100 % flagged); doc footnote ¹ says so | — |
| 21 | **Item 5**: req. 5, REPORT, PR body | "Second reading needed" not established; reworded as an option; only check that sees slow faults (backlash, drift, partly gain); its coverage, tolerance, disagreement rule, common cause and rig fit open | VERIFIED | — | Wording changed in all three places. FC numbers support "only check for slow faults": backlash 0.2 75.9→2.3 %, drift →58.2 %, common gain 50.9→49.9 % ("partly" is generous) | — |
| 22 | doc §9 A9–A13 | Record length, glitch window, arrest torque, fault sizes, check thresholds, MC-pass caveat listed as ASSUMPTION | VERIFIED | — | A9–A13 present | — |
| 23 | A10 | Arrest torque 15–50 N·m | UNVERIFIABLE | minor | Still no source (now an explicit ASSUMPTION). Stuck after-check rate T_h 15 35.4 % vs T_h 50 24.0 % (FC) | — |
| 24 | doc l.8, REPORT open item 5 | PR #9 "current head 335d4e5, **not merged**" | WRONG | minor | PR #9 was merged at 335d4e58 on 2026-11-26 10:49 KST (gh merged_at 01:49:42Z, merge a7b41e0), before the fix-round commit. Inputs are identical either way | "merged to main at 335d4e5" |
| 25 | REPORT round-1 text | Round-1 lines left unmarked: "Assumptions (doc section 9, A1–A8)", "One test checks realised phase and noise against the design", "PR #9 is not merged" | MISLEADING (stale) | minor | REPORT l.62, l.73, l.70. The doc itself is updated | — |
| 26 | test `test_r2_realised_components` | Checks realised noise SD, skew spread, phase mean/SD, mount mean | VERIFIED | — | Test body asserts all 5 | — |
| 27 | doc §3/§8 (r1 row 24 nit) | Rev C "≤ 0.1 deg" modelled as step | VERIFIED (nit carried) | minor | Not addressed. Fail result holds whether it is resolution or accuracy | — |
| 28 | merge | Merges cleanly with #8–#13 at e8c52e22, 335d4e58, 90493dc6, 126e56dc, 38cc50a8, 88e46e36; suite passes merged | VERIFIED | — | All six are already merged into main 0700330 at exactly those heads (10:47–10:51 KST). PR #14 merges onto main with no conflict (adds only its 5 files). Merged suite: **235 passed, 7 xfailed**; ruff pass. GitHub MERGEABLE / CLEAN | — |
| 29 | REPORT process | Fast-forward push, no force; WIP branch deleted | VERIFIED | info | 1df8a94 is an ancestor of 38b65ed; `ls-remote` shows no wip branch | — |

## Round-1 flag resolution
| r1 # | Flag | Round 2 |
|---|---|---|
| 7 | Room 0.020 ms was a 400-trial maximum | **RESOLVED**: 0.14467 ms exact, room 0.0153; lattice-free 0.1595 / 0.0005 (#11) |
| 10 | Planar model unstated | **RESOLVED** (#12) |
| 11 | ±0.0031° WRONG | **RESOLVED**: ±0.0055° everywhere (#10) |
| 12 | MAJOR joint − pivot breaks PR #9's budget | **RESOLVED**: reported as a plain FAIL, options listed, none chosen, thresholds untouched (#3–#5, #8). Residual minors: the 0.16004→0.16025 explanation (#6) and the per-k crossing "pass" cells, with k 1.5862 actually failing (#7) |
| 17 | T_END / glitch window unlisted | **RESOLVED** (A9, #22) |
| 19 | MAJOR 97.5 % / 26.2 % framing | **RESOLVED**: conditional, n 4000, CIs, 10-row sweep, no fault rate (#18) |
| 20 | Decel sweep skipped 38.5k–50k | **RESOLVED**: tight-limit column (#19) |
| 21 | MAJOR "second reading needed" | **RESOLVED**: reworded as an option; frozen check rerun with noise dependence (#17, #20, #21) |
| 22 | MAJOR faults only on joint | **RESOLVED**: pivot, partial stick, slip, backlash, drift, common freeze and common gain modelled, plus a not-modelled list (#13–#15) |
| 26 | Test overclaim | **RESOLVED** (#26). The REPORT's round-1 process note still carries the old sentence (#25) |
| 28 | PR #9 currency (UNVERIFIABLE) | **RESOLVED** for inputs (identical at 335d4e58). New minor: "not merged" is now wrong (#24) |
| 29 | Arrest torque (UNVERIFIABLE) | Labelled A10; still UNVERIFIABLE (#23) |
| 24 (nit) | Rev C 0.1° resolution vs accuracy | Not addressed; does not change the result (#27) |

## Overall: **PASS**
- All six round-1 items are addressed, and every new number reproduces in FC's own code:
  - exact two-channel worst cases;
  - fault rows within CIs;
  - stuck sensitivity;
  - frozen check against noise;
  - options, which also hold under lattice-free bounds.
- The requirement-1 hair-miss is reported as a plain FAIL, with options listed and none chosen. PR #9's thresholds are untouched and equal 335d4e58.
- Merges cleanly onto current main, which already contains #8–#13; merged suite green.
- No critical and no major items remain. The remaining items are 4 minor WRONG/MISLEADING (2 + 2) and 1 UNVERIFIABLE.

## Top 3 problems
1. **#7 / #6 (minor):** the crossing failure is not specific to k_hi. The exact sup at k 1.5862 is 0.16079 ms (the table says 0.15034, pass). Across the 46.3 mm k-range it reaches 0.16094 (4 of 41 k fail), and the lattice-aware bound is 0.16135 ms. The 0.16004→0.16025 change comes from k rounding (0.7345 vs 0.7344681) plus the count grid, not only random draws.
2. **#24 / #25 (minor):** PR #9 is described as "not merged", but it was merged at 335d4e5 at 10:49 KST. The REPORT also keeps round-1 lines unmarked (A1–A8, the old test sentence, "PR #9 is not merged").
3. **#19 / #16 / #9 (minor):** the "just above clean max" limits (38500, 58000) are draw-dependent maxima on a 2746.58 °/s² grid. FC's draws hit 41199 once; the false-INVALID rate is ≤ 0.02 %. The loosening figure uses w10 = 165.0 rather than PR #9's w10_min basis (0.1766 vs 0.1771 ms). Arrest torque remains unsourced (#23).

## Appendix: check scripts
- Reruns of round-1 FC code at the new head: `check_PR14_r2rerun.py`, `check_PR14_r2rerun_bound.py`, `check_PR14_r2rerun_add.py`, `check_PR14_r2rerun_catch.py` → `*_out.txt` (main/bound/add identical to round 1).
- `check_PR14_r2_budget.py` → `check_PR14_r2_budget_out.txt` (exact two-channel worst case per k and 41-k sweep, options, lattice-free bounds, k-rounding explanation).
- `check_PR14_r2_faults.py` → `check_PR14_r2_faults_out.txt` (two-channel faults and checks, frozen check against noise, stuck sensitivity).
- `check_PR14_r2_cleanflag.py` → `check_PR14_r2_cleanflag_out.txt` (clean false-INVALID rate, decel grid).
- Author rerun: `src_PR14_r2/runs/author/check.log` (`OK`, exit 0); pytest 142 passed / 7 xfailed; ruff pass.
- Merge: `src_PR14_r2/merge/` (main 0700330 + PR #14), `src_PR14_r2/merge_suite.txt` (235 passed, 7 xfailed; ruff pass).
