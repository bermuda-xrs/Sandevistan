# Session 13: angle-detector risk. REPORT (2026-11-26)

**Rounds:** round 1 (head `1df8a94`, FC verdict PARTIAL) is below and was corrected in place where FC found it wrong or misleading (marked **[round 2]**). The **Fix round 2** section at the end has the new work, head, CI and numbers.

- **PR (draft, not merged):** https://github.com/bermuda-xrs/Sandevistan/pull/14
- **Branch / head:** `research/angle-detector-risk` / `1df8a947c7c8c85bb03c90cd70353f8d0a627110`, one commit on `origin/main` `afafe8b`. Clone at `/workspace/sv-angle`.
- **Scope:** `SCOPE.md` (this folder). The "angle detector" is the joint-angle chain that decides "drop past 10°" in the B-A15 / B9 arm-drop test (PR #9 `docs/ba15-testplan.md` @ `58cce8d`). The scope was clear enough and did not conflict with Charlie's constraints, so there was no PAUSE. The repo's `ImuOnsetDetector` shares the name but not the role, and is out of scope.
- **Constraints kept:** synthetic only (no recorded or human data, no trial run); force assist only (no control mode added or proposed); no parts (requirements are numbers only).

## CI on 1df8a94
| Check | Event | Result |
|---|---|---|
| test (3.11) | push, run 45679604134 | success |
| test (3.12) | push, run 45679604134 | success |
| test (3.11) | pull request, run 45679668305 | success |
| test (3.12) | pull request, run 45679668305 | success |

PR #14 state rechecked 2026-11-26 08:56 KST: open, draft, not merged, head `1df8a94`, base `afafe8b`.

Local: ruff clean. Full suite **129 passed, 7 xfailed** on Python 3.12 (`PYTHONPATH=src`, because the shared venv has no editable install and I did not install my clone into it). Of these, 19 are the new tests in `tests/test_angle_detector_risk.py`. `python scripts/angle_detector_risk.py --check` gives `OK: results and doc reproduce` (`work/check.log`). After that check I changed one sentence of the template; the test `test_committed_results_render_to_committed_doc` confirms that the doc matches the committed JSON.

## Numbers and sources
All numbers are **SYNTHETIC**. They come from `scripts/angle_detector_risk.py`, output `results/angle_detector_risk.json` (key given), and are rendered into `docs/angle_detector_risk.md`.

| Number | Value | Key |
|---|---|---|
| Drop model vs PR #9: 10° crossing | 201.904848 ms, diff −5.2e-09 ms | `model.t10_ms`, `model.d_t10_ms` |
| Drop at 200 ms / speed at 10° | 9.688777° / 165.046 °/s (PR #9 same) | `model.drop200_deg`, `model.w10_dps` |
| Requirement chain: worst crossing error vs U_t 0.160 ms | **[round 2]** 0.14467 ms exact worst case, room 0.0153 ms (round 1 quoted 0.140 / 0.020, a 400-trial maximum) | `r2.exact.t10_abs_max_ms`, `r2.exact.u_t_room_ms` |
| Requirement chain: worst drop-at-200 ms error vs 0.0263° | 0.0236° (room 0.0027°) | `crossing.worst_d200_abs_max_deg`, `crossing.guard_room_deg` |
| Peak-drop error, requirement chain | −0.0027° to +0.0026°; no miss at any δ > 0 | `peak_oc.req.err_min/err_max/max_missed` |
| Forearm drop when the device joint reads 10°, offset ≤ 46.3 mm | 7.90–13.60° (k 0.734–1.266) | `pr.e_cap.*` |
| Same, offset ≤ 100 mm | 6.31–24.00° (k 0.4138–1.5862; k_max reproduces Rev C k_hi 1.5862286755) | `pr.e_src.*` |
| Joint minus pivot angle, peak error | **[round 2]** bound ±0.0055° (two counts); observed −0.0024° to +0.0031° over 4000 trials (round 1 wrongly said ±0.0031°) | `r2.budget.two_count_bound_deg`, `r2.jp_peak_err` |
| True peak when the arrest completes at the 201.90 ms edge, T_h 15 / 20 / 30 / 50 N·m | 4.69 / 6.02 / 7.34 / 8.39° | `catch_time.<T_h>.peak_at_time_edge_deg` |
| Arrest complete for a true 10° peak | 213.3 ms (50 N·m) to 273.7 ms (15 N·m) | `catch_time.<T_h>.t_c_true_ms` |
| Catch-time error, 17 bits, no noise | argmax up to 2.55 ms; 15-sample speed-zero up to 3.31 ms | `catch_time.worst_arg_ms`, `worst_v15_ms` |
| Catch-time error, 1 count of noise | up to 236 ms | `catch_time.worst_noise_ms` |
| Bits needed for catch time within U_t | 22–26 | `catch_time.<T_h>.bits_for_u_t` |
| Gain error that alone causes a miss (true 10.002°) | −0.264 % | `miss_limits.gain` |
| Zero error that alone causes a miss | −0.0266° | `miss_limits.zero` |
| Resolution: misses seen up to / bits for step < guard | 12 bits / 14 bits | `miss_limits.q_bits_last_miss`, `q_bits_guard` |
| Noise: all DROP from (1 / 4 counts) | 0.03° / 0.05° below 10° | `peak_oc.noise_*.trip_all_delta` |
| Stuck during drop: missed / missed after checks | **[round 2]** conditional on a freeze at uniform time, δ 0.01°, T_h 30; round 1 n 400: 97.5 % / 26.2 % (±4.4 points); n 4000: 98.0 % / 26.4 %; see Fix round 2 | `faults.stuck_during_drop`, `r2.stuck_sens.base` |
| Stuck from onset: flagged by motion check | 100 % | `faults.stuck_from_onset.flagged` |
| −0.5 % gain: missed (not flagged) | 100 % | `faults.gain_minus_0p5pct` |
| 0.1° glitch false trip, raw / median-3 | 29.5 % / 0.0 % | `faults.glitch_0p1*` |
| Rev C 0.1° joint encoder: crossing / drop-at-200 errors | 0.609 ms / 0.089° | `crossing.revc_joint` |
| Repo 150 Hz default: crossing / drop-at-200 errors | 6.66 ms / 1.045° (margin 1.905 ms) | `crossing.imu150` |
| Largest per-trial false-trip rate for ≤ 5 % chance of any false DROP | 8.69e-04 (59 trials), 1.55e-04 (330) | `plan.p_for_5pct` |

Quoted inputs (not re-derived): PR #9 (round 1 cited `58cce8d`; round 2 re-checked at its current head `335d4e5`, all quoted inputs identical) `scripts/ba15_numcheck.py` (arm, k_hi, T0, governing cell) and `docs/ba15_numbers.json` `syn.hw.budget` (15 kHz, 17 bits, latency, skews, U_t 0.160 ms, guard 0.0263°); Rev C `exo/EMG_Exo_Package_RevC.md` §3.7 (h_B 54 mm, s_mid 175 mm, rail 100–250 mm, e 100 / 46.3 mm) and BOM (joint encoder ≤ 0.1°). No external literature is cited.

## Requirements proposed (in the doc, section 8; for FC / HE / Charlie)
1. Score the forearm angle (joint combined with pivot), never the device joint alone. **[round 2] With PR #9's chain this fails PR #9's thresholds (see Fix round 2, item 1).**
2. Add gain/linearity and zero-reference error to the 0.0263° angle budget, and calibrate the scale.
3. Angle noise ≤ 1 count RMS, or a stated filter with its bias included.
4. Do not score catch time from speed zero of the angle. Drop the time rule or redefine it (PR #9 A9 is already open).
5. **[round 2, reworded as an option]** Plausibility checks on every channel: a frozen-count check plus a tight deceleration limit stopped every stuck reading in the model when the reading has ≥ 0.5 count of noise. A second, independent forearm reading is an option, not shown to be needed.
6. Do not score with the Rev C 0.1° encoder requirement or the repo's 150 Hz path.

## Assumptions (doc section 9, A1–A8 as of round 1; **[round 3] superseded: the doc now lists A1–A13, including A9–A13 added in round 2**)
PR #9 model and governing cell as truth; catch model with a constant 15–50 N·m arrest torque, then held (no source); truth = true forearm peak > 10°; white Gaussian noise and single faults; release skew acts as a timing offset (±0.0571 ms total); constant k in the chain test; plausibility thresholds are illustrations; independent trials.

## Open items
1. FC: check the re-implemented model, the catch model, and finding 3 (time rule vs 10°). That finding bears on PR #9 A9 and the feasibility section.
2. HE / Charlie: does Phase B score the forearm angle (joint + pivot)? Which angle does PR #9's "elbow angle" mean?
3. HE: gain/linearity and noise of the angle chain must be stated as requirements, and a second angle reading added to the rig.
4. The catch model (T_h 15–50 N·m) has no human source. The finding's direction does not depend on it (any finite arrest gives a peak below 10° at the edge), but the size does.
5. ~~PR #9 is not merged.~~ **[round 3] Wrong: PR #9 was merged to main at `335d4e5` on 2026-11-26 10:49 KST (merge commit `a7b41e0`, GitHub API `merged_at` 2026-11-26T01:49:42Z), before the round-2 commit.** The quoted inputs are identical either way; re-check them if PR #9's numbers change.

## Process notes
- Failures log read first; nothing listed there was retried. Seeds come from `SeedSequence.spawn` (no seed lists). ~~One test checks realised phase and noise against the design.~~ **[round 3] Round 1 only: that test checked just the mean sampling phase (FC round 1, item 26). Round 2 replaced it with `test_r2_realised_components`, which checks the realised noise SD, skew spread, sampling-phase mean and SD, and mount-phase mean.**
- No `src/` change and no protected value changed. No figshare. No merge, no force-push. The token was never printed.
- The first `git push` returned "remote rejected (failed)" with no branch created (checked with ls-remote and the API: 404). One plain retry succeeded. No force.
- At most 2 processes at a time: the `--check` run in the background plus the test suite in the foreground.
- There were two usage-limit stops: one before the commit and one after CI. On each resume I checked the git state (files intact, tree clean after the commit) and TASK.md (no addenda).

---

# Fix round 2 (FC round 1 on PR #14 @ 1df8a94 = PARTIAL; addendum 2026-11-26 09:52 KST)

- **PR #14 (still draft, not merged):** https://github.com/bermuda-xrs/Sandevistan/pull/14
- **New head:** `38b65ed0d0ab6b4cb12e99f551fab4f7bb4df31e` (two commits on top of `1df8a94`, normal fast-forward push; no force-push). Commits: `04c5baa` (round-2 code, tests, results, doc) and `38b65ed` (comment-only: PR #9 cited at its current head).
- **Handoff:** the first attempt hit a usage limit and its work was saved as WIP commit `125e3d1` on `wip/angle-r2-handoff`. I replaced it with the two commits above (local soft reset to the pushed tip `1df8a94`; the pushed research branch was never rewritten). The `38b65ed` tree differs from `125e3d1` only in 3 comment lines of the script (`git diff 125e3d1 38b65ed`, 8 lines). The WIP branch `wip/angle-r2-handoff` was deleted from the remote after the push and CI (confirmed with `ls-remote`).
- **CI on 38b65ed:**

| Check | Event | Result |
|---|---|---|
| test (3.11) | push, run 45758912546 | success |
| test (3.12) | push, run 45758912546 | success |
| test (3.11) | pull request, run 45758918091 | success |
| test (3.12) | pull request, run 45758918091 | success |

PR #14 rechecked after the push: open, draft, not merged, head `38b65ed`.
- **Local:** ruff clean; full suite **142 passed, 7 xfailed** (Python 3.12, `PYTHONPATH=src`; `work/fullsuite_final.txt`); the angle test file has 32 tests (19 + 13 new). `python scripts/angle_detector_risk.py --check` → `OK: results and doc reproduce` (`work/check_final.log`; about 5 min).
- **All numbers SYNTHETIC.** Source: `scripts/angle_detector_risk.py`, output `results/angle_detector_risk.json` (keys under `r2.`), rendered into `docs/angle_detector_risk.md` section 10. No `src/` change; no protected value changed; PR #9's thresholds not loosened.

## Item-by-item
| # | Addendum item | Status | Where |
|---|---|---|---|
| 1 | MAJOR joint − pivot fails PR #9's thresholds | **Done, reported as a failing result.** Options listed, none chosen | doc 10.1 |
| 2 | MAJOR faults only on the joint encoder | **Done** (pivot, partial sticking, slip, backlash, drift, common-mode; unmodelled faults listed) | doc 10.2 |
| 3 | MAJOR 97.5 % / 26.2 % framing | **Done** (assumptions, sensitivity range, intervals, n 4000) | doc 10.4, short version 7 |
| 4 | MAJOR "second reading is needed" | **Done**: re-run with tight limit and frozen-count check; reworded as an option; its open items listed | doc 10.2, 10.3, 8 item 5 |
| 5 | WRONG ±0.0031° | **Fixed** everywhere (doc, report, PR body): ±0.0055° bound | doc short version 2, section 6 |
| 6 | Minors | **Done**: exact worst case; planar model stated; arrest torque labelled ASSUMPTION (A10); PR #9 cited at `335d4e5` | doc 3, 6, 9 |

## 1. Joint − pivot against PR #9's thresholds: FAILS (SYNTHETIC)
Two independent 17-bit channels, PR #9's chain otherwise unchanged, 200,000 trials per row, skew at the edge that reads late (`r2.budget`):

| Chain | Worst crossing error (ms) vs U_t 0.15999 | Worst drop-at-200 error (°) vs 0.02627 |
|---|---|---|
| joint − pivot, k 0.7345 | 0.15662 pass | −0.02630 **FAIL** |
| joint − pivot, k 1.0001 | 0.15519 pass | −0.02630 **FAIL** |
| joint − pivot, k 1.2655 | 0.16025 **FAIL** | −0.02630 **FAIL** |
| joint − pivot, k 1.5862 | 0.15034 pass **[round 3: wrong; this was an MC maximum. The grid brute force gives a FAIL, see Fix round 3]** | −0.02630 **FAIL** |
| one channel (round 1 chain) | 0.14455 pass | −0.02355 pass |

Overrun: 3.1e-05° and 2.6e-04 ms. FC's own run found the same −0.02630° (and 0.16004 ms at k 0.7345; my MC sees 0.16025 ms at k 1.2655). **[round 3] Round 2 called this "a random-draw difference"; that was incomplete. The two runs used different k (0.7345 rounded vs the exact 0.7344681) and the crossing supremum depends on where k·d and (k−1)·d fall on the count grid; see Fix round 3, item 2.** An MC maximum is a lower bound on the worst case, so each FAIL is a found counterexample.
**Options that pass in the same MC (none chosen; Charlie / HE decide):** both channels at 18 bits (0.15135 ms, −0.02493°); sampling at 20 kHz (0.14366 ms, −0.02355°); angle-path latency 0 (0.14101 ms, −0.02355°; bound case only); linear interpolation of the crossing and the 200 ms drop (0.10728 ms, −0.01742°; changes PR #9's scoring rule). **Does not pass:** pivot channel alone at 18 bits (0.16012 ms, −0.02630°). **Loosening** is Charlie's call and is not proposed: adding one pivot count gives U_t 0.1766 ms and guard 0.0290°.

## 2. Faults on both channels (k 0.7345, true peak 10.01°, T_h 30, 2000 trials per row; `r2.faults`)
Misses without checks → after motion + deceleration (58,000 °/s², just above the clean two-channel maximum 57,678) → after a frozen-count check (10 ms) → after a cross-check with a second reading (0.05°):
- **Pivot stuck from onset:** 100 % → 100 % → 0 % → 0 %. This is FC's finding: it reads 7.35° for a true 10.01° and passes the round-1 checks every time. At k 1.2655 it over-reads: 100 % false DROP on a true 9.95° arm.
- Pivot stuck during the drop: 95.2 % → 95.2 % → 0 % → 0 %. Common acquisition freeze: 98.2 % → 27.0 % → 0 % → 0 % (also when the second reading shares the freeze, which is a modelling choice).
- Partial sticking (5 ms holds, 20 per s): no miss, flagged 97.7 % (joint) and 89.3 % (pivot).
- Slip of 0.05° (joint): 46.7 % → 0.9 %. Slip 0.2°: 97.8 % → 0 % (deceleration check sees it).
- **Backlash 0.2°:** 75.8 % → 75.8 % → 75.8 % → 1.8 %. **Drift 0.2 °/s:** 96.2 % → 96.2 % → 96.2 % → 57.9 %. **Common gain −0.5 %:** 49.9 % → 49.9 % → 49.9 % → 48.5 %. Only the cross-check sees the slow faults, and not the common gain.
- Clean trials flagged: 0.0 % at every level (12,000 trials). Frozen-count check against noise (`r2.run_sep`): with 0 count of noise it flags every clean trial too (a held clean arm is constant); from 0.25 count the clean longest run is 15.3 ms and the stuck shortest is 176.7 ms; from 0.5 count 2.13 vs 176.4 ms.
- Not modelled (listed in doc 10.2): nonlinearity beyond a scale error, electromagnetic bursts, counter roll-over or wrong sign, clock drift between channels, partial supply loss, motor-side encoder placement, out-of-plane misalignment, the second reading's own accuracy on a person and its common-cause links.

## 3 and 4. Stuck-reading framing and the second-reading claim (one channel; n 4000 per row; `r2.stuck_sens`)
- Assumptions (all ASSUMPTION): the freeze always happens (no fault rate known); freeze time uniform on [0, t_c]; one true peak (10.01°) and one arrest torque (30 N·m) in the base row.
- Base row: missed 98.0 % (95 % CP 97.5–98.4 %); after motion + decel 50,000: 26.4 % (25.0–27.8 %); after motion + decel 38,500 (just above the clean one-channel maximum 38,452): 18.1 % (17.0–19.4 %). Round 1's n 400 gave ±4.4 points.
- Sensitivity over ten rows (δ 0.01–3°, T_h 15–50, freeze window, noise): missed 54.3–99.2 %; after the 50,000 limit 13.9–35.7 %; after the 38,500 limit 9.3–25.2 %. FC's 14.5–35.7 % range is reproduced in spirit (FC's low end used the end-of-record window). Most after-check misses are gross under-reads (< 5° in 47–100 % of them).
- **Frozen-count check** (≤ 10 ms of identical counts, 1 count of noise): 0 of 4000 missed (95 % upper bound 0.09 %), 0 of 4000 clean flagged. This agrees with FC's probe (longest clean run ≤ 0.87 ms vs ≥ 176.9 ms stuck; mine 0.8 vs 176.7 ms). It does not work with no noise.
- **Conclusion:** "an independent second angle reading is needed" is **not established** and is reworded as an option. What the runs support: three illustrative checks leave 9–36 % residual; a frozen-count check closes the stuck faults in this model when there is noise; slow faults (backlash, drift, partly gain) need a second reading or a reference calibration. The second reading's own coverage, tolerance, disagreement rule, common-cause links and rig fit are open (no part named).

## 5 and 6. Corrections
- Joint − pivot peak error: bound ±0.0055° (two counts); observed −0.00244° to +0.00305° over 4000 trials (`r2.jp_peak_err`). The test `test_r2_joint_minus_pivot_within_two_counts` asserts the bound.
- Exact worst case of the one-channel chain over 2001 phases × 1001 mounts × both skew edges (`r2.exact`): 0.14467 ms, room 0.0153 ms; drop at 200 ms 0.02355°, room 0.0027°. Lattice-free bound 0.1595 ms (room 0.0005 ms), which is PR #9's linear budget by design. Round 1's 0.140 / 0.020 was a 400-trial maximum.
- Model scope stated: planar, parallel axes, rigid cuffs, fixed offset (doc section 6).
- A9 (record length 0.40 s, glitch window 0.3 s), A10 (arrest torque 15–50 N·m: ASSUMPTION, no source), A11–A13 added to the assumptions.
- Round-1 test claim fixed: the old test checked only the mean sampling phase; the new `test_r2_realised_components` checks the realised noise SD, skew spread, sampling-phase mean and SD, and mount-phase mean.
- PR #9 head `335d4e586dd51cf818e0153672a31d0e37d90ea0` (**[round 3] merged to main at that commit, 10:49 KST; round 2 wrote "current head"**): every quoted input compared and identical (`work/pr9_inputs_check.txt`: 12 of 12 equal). PR #9's score rule, catch definition and A9 text did not change.

## Open items
1. Charlie / HE: which option (if any) makes the forearm-angle score meet PR #9's thresholds. None chosen here.
2. Fault rates are unknown, so none of the stuck-reading rates is a probability of failure of a real unit.
3. The arrest torque 15–50 N·m, the freeze-time distribution and the check thresholds (decel, 10 ms frozen count, 0.05° cross-check) are ASSUMPTIONS.
4. The second reading: coverage, tolerance, disagreement rule, common-cause links and rig fit.
5. **[round 3] PR #9 is merged** (see item 5 above); re-check the quoted inputs if its numbers change (compare script: `work/pr9_inputs_check.txt`).

## Process notes (round 2)
- Failures log read first; nothing listed there was retried. Seeds by `SeedSequence.spawn`; round-2 draws are appended after the round-1 draws, so every round-1 number is unchanged (checked: the only differences between the round-1 and round-2 JSON are the new `r2` block).
- At most 2 processes at a time. One full run of the script takes about 19 min (the `--check` rerun about 5 min).
- A first attempt to start the full run failed because `/usr/bin/time` is not installed; it was relaunched without it.
- Usage-limit stop mid round: handled through the WIP branch described above. No force-push, no merge, token never printed, no figshare.

---

# Fix round 3 (FC round 2 on PR #14 @ 38b65ed = PASS with minors; final round)

- **PR #14 (still draft, not merged):** https://github.com/bermuda-xrs/Sandevistan/pull/14
- **New head:** `6c7069e2b683b83521ec4427657d0db3350b70b5` (one commit `6c7069e` on top of `38b65ed`; normal fast-forward push; no force-push; no merge).
- **CI on 6c7069e:**

| Check | Event | Result |
|---|---|---|
| test (3.11) | push, run 45791995572 | success |
| test (3.12) | push, run 45791995572 | success |
| test (3.11) | pull request, run 45792004900 | success |
| test (3.12) | pull request, run 45792004900 | success |

PR #14 rechecked after the push and the body update: open, draft, not merged, head `6c7069e`.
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
