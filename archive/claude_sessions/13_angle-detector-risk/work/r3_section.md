
---

# Fix round 3 (FC round 2 on PR #14 @ 38b65ed = PASS with minors; final round)

- **PR #14 (still draft, not merged):** https://github.com/bermuda-xrs/Sandevistan/pull/14
- **New head:** `HEAD_SHA` (one commit `6c7069e` on top of `38b65ed`; normal fast-forward push; no force-push; no merge).
- **CI on HEAD_SHA:** CI_R3
- **Local:** ruff clean; full suite **154 passed, 7 xfailed** (`work/fullsuite_r3.txt`, Python 3.12, `PYTHONPATH=src`); the angle test file has 44 tests (32 + 12 new); `python scripts/angle_detector_risk.py --check` → `OK: results and doc reproduce` (`work/check_r3.log`, and again on the committed tree: `work/check_final3.log`).
- **All numbers SYNTHETIC.** Source: `scripts/angle_detector_risk.py`, output `results/angle_detector_risk.json` (keys under `r3.`), rendered into `docs/angle_detector_risk.md` section 10. Every earlier block of the JSON is unchanged (compared with the round-2 file: only `r3` is new). No `src/` change; no protected value changed; PR #9's thresholds not loosened.
- FC's figures were the target, not the source: each number below was computed by this script's own brute force (own drop model, own chain code).

## Item-by-item (FC round 2 verdict, all minor)
| # | Item | Status | Where |
|---|---|---|---|
| 1 (#7) | WRONG: k 1.5862 crossing row "pass" | **Fixed**: FAIL, 0.16079 ms; every k-row recomputed | doc 10.1 |
| 2 (#6) | MISLEADING: 0.16004 vs 0.16025 explanation | **Fixed**: different rows and k rounding, with a k-sensitivity table | doc 10.1 |
| 3 (#24) | WRONG: PR #9 "not merged" | **Fixed everywhere** (doc, REPORT, PR body): merged to main at `335d4e5`, 10:49 KST, merge `a7b41e0` (GitHub API) | doc header |
| 4 (#25) | stale REPORT lines | **Fixed**: round-1 and round-2 lines marked or corrected in place | REPORT |
| 5a (#9) | loosening basis | **Fixed**: both bases stated | doc 10.1 |
| 5b (#19/#16) | draw-dependent limits | **Fixed**: grid, larger pools, sensitivity to the limit | doc 10.2, 10.4 |
| 5c (#23) | arrest torque unsourced | **Left labelled ASSUMPTION (A10)**; no source invented | doc 9 |
| 5d (#27) | Rev C "≤ 0.1 deg" | **Stated accurately** (resolution vs accuracy not specified in the BOM; fails either way) | doc short version 8 |

## 1. Every k-row, recomputed (grid brute force, own code; `r3.exact`)
Grid: 2001 sampling phases x 128 joint mounts x 128 pivot mounts. A grid maximum is a lower bound of the true supremum, within the grid spacing.

| Chain | Exact worst crossing (ms) vs U_t 0.15999 | Exact worst drop-at-200 (°) vs 0.02627 | Round-2 MC crossing (ms) |
|---|---|---|---|
| joint − pivot, k_lo = 0.7344681 | 0.15713 pass | -0.02630 **FAIL** | 0.15662 |
| joint − pivot, k 0.7345 rounded | 0.16006 **FAIL** | -0.02630 **FAIL** | 0.15979 |
| joint − pivot, k 1.0001 | 0.15513 pass | -0.02630 **FAIL** | 0.15519 |
| joint − pivot, k_hi = 1.2655319 | 0.16036 **FAIL** | -0.02630 **FAIL** | 0.16025 |
| joint − pivot, k 1.2655 rounded | 0.14873 pass | -0.02630 **FAIL** | 0.14871 |
| joint − pivot, k 1.5862 (100 mm) | 0.16079 **FAIL** | -0.02630 **FAIL** | 0.15034 |
| one channel | 0.14457 pass | -0.02355 pass | 0.14455 |

- Over 41 k values across the 46.3 mm range (grid 401 phases x 64 x 64 mounts): worst crossing **0.16094 ms at k 1.2257**; **4 of 41 k fail** (k = 0.7743, 1.0398, 1.2257, 1.2655); best 0.14432 ms. Drop-at-200 error -0.02630° at every k ≠ 1 (one channel -0.02355°).
- Lattice-aware bound, two 17-bit channels: **0.16135 ms** (one channel 0.14471 ms). The crossing failure is not specific to k_hi.
- FC's targets (0.16079, 0.15713, 0.16006, 0.16036, 0.16094 at k 1.2257, 4 of 41, 0.16135) all reproduce from this script.

## 2. Why 0.16004 and 0.16025 differ (and why the rows differ)
The two MC numbers are on **different rows**: FC's 0.16004 is at k 0.7345 (the low end); this PR's 0.16025 is at k_hi = 1.2655319. At the low end FC's run used the rounded k 0.7345, this PR the exact k_lo = 0.7344681. The crossing supremum depends on where k·d and (k−1)·d fall on the count grid, so a change of k of 3.2·10⁻⁵ flips the row (`r3.k_sens`, same grid):
| k | Exact worst crossing (ms) | Result |
|---|---|---|
| k_lo +0.0e+00 = 0.7344681 | 0.15713 | pass |
| k_lo +1.0e-06 = 0.7344691 | 0.15736 | pass |
| k_lo +1.0e-05 = 0.7344781 | 0.15939 | pass |
| k_lo +3.2e-05 = 0.7345000 | 0.16006 | **FAIL** |
| k_lo +1.0e-04 = 0.7345681 | 0.15443 | pass |

My own MC at 0.7345 (200,000 trials) reads 0.15979 ms against the grid supremum 0.16006 ms; every MC value here is a lower bound.

## 3. PR #9 merge status
GitHub API (`/pulls/9`): `merged: true`, `merged_at` 2026-11-26T01:49:42Z (10:49 KST), `merge_commit_sha` `a7b41e0f78fd3b38d46621d91d79e29bdbc7154f`, head `335d4e586dd51cf818e0153672a31d0e37d90ea0`. The budget on current main (`0700330`) has the same `w10_min`, `u_t_ms` and `ang_unc_deg` as before. Round 2's "current head, not merged" was wrong; the quoted inputs are identical either way (`work/pr9_inputs_check.txt`, 12 of 12 equal).

## 4. Minor items
- **Loosening (not proposed; Charlie's call):** one pivot count added to each budget gives U_t 0.1771 ms on PR #9's `w10_min` basis (160.373 °/s) and 0.1766 ms at the governing cell's 165.046 °/s; guard 0.0290°.
- **Draw-dependent limits.** The measured deceleration lies on a grid of 2746.58 °/s² (q·fs²/W² with W = 15 samples). Two-channel limit 58,000 °/s² = 21.12 units: a pool of 24000 clean trials reached 57678.2 °/s² (21 units), 0 over the limit (95 % upper bound 0.015%). One-channel limit 38,500 °/s² = 14.02 units: a pool of 16000 clean trials reached 41198.7 °/s² (15 units, as FC's draws had), 2 over the limit (95 % upper bound 0.045%). So the round-2 value 38,452 was a draw-dependent maximum, and the false-INVALID rate at 38,500 is about 0.01 %, not zero.
- **Effect on the stuck-reading residual** (one channel, 1 count of noise, n 4000 per row, four rows): after-check misses 7.5%–21.2% at 38,500; 9.1%–23.8% at 41,500 (one unit above the larger pool's maximum); 12.4%–32.4% at 50,000. The frozen-count check still missed none. The conclusion is unchanged; the residual number depends on the limit.
- **Rev C "absolute, ≤ 0.1 deg":** the BOM does not say whether this is resolution or accuracy. The model treats it as the quantization step (ASSUMPTION). If it is an accuracy bound, a 0.1° error is 3.8 times the 0.0263° guard, so the requirement fails either way.
- **Arrest torque 15–50 N·m** is still unsourced and stays labelled ASSUMPTION (A10). Not a blocker.

## Open items (unchanged except where stated)
1. Charlie / HE: which option, if any, makes the forearm-angle score meet PR #9's thresholds. None chosen. Round 3 shows the crossing threshold fails at several k, not only at one, so an option has to be checked across the k-range (exact columns for each option are in doc 10.1).
2. Fault rates are unknown; every stuck-reading rate is conditional on a freeze.
3. The arrest torque, freeze-time distribution and check thresholds are ASSUMPTIONS.
4. The second reading's coverage, tolerance, disagreement rule, common-cause links and rig fit.
5. PR #9 is merged; re-check the quoted inputs if its numbers change (`work/pr9_inputs_check.txt`).

## Process notes (round 3)
- Failures log read first; nothing listed there was retried. At most 2 processes at a time (a long recompute in the background plus tests in the foreground).
- Slips: (a) a first full recompute (39 min, under CPU contention from other sessions) crashed at the render step on a template key and lost its results; `main()` now writes the JSON before rendering, and a tiny-grid dry run now validates the render before a long run. (b) My first lattice bound for mixed-resolution options used the coarser step; found in review, corrected (finer lattice with slack q_j+q_p) before the final run. (c) A `pkill -f` pattern matched my own shell and ended that call; no run was harmed.
- Fast-forward push only, no force-push, no merge, token never printed, no figshare.
