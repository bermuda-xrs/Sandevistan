**Draft for Fact Checker. Do not merge. All numbers are SYNTHETIC (model and Monte Carlo output); no recorded human or bench data, no trial run.**

Session 13, approved by Charlie 2026-11-26 01:01 KST (via Seren). Constraints: synthetic only, force assist only, no exact parts (requirements only). **This body covers fix round 3 (final; FC round 2 = PASS with minors).** Head `6c7069e`.

## What the "angle detector" is
The joint-angle chain that turns an arm drop into the B-A15 trial score (PR #9 `docs/ba15-testplan.md`, section 3 and "Trial score"): sensor → sampling → zero reference → peak drop / 10° crossing / catch time → timestamps → DROP / NO DROP. It verifies B9. Not the repo's `ImuOnsetDetector` (same name, different role; out of scope). **PR #9 is merged to main** at `335d4e5` (2026-11-26 10:49 KST, merge commit `a7b41e0`); every quoted input is identical to `58cce8d`, which round 1 cited.

## Files
- `scripts/angle_detector_risk.py`: re-implemented PR #9 drop model, ASSUMPTION catch model, one- and two-channel chains, faults, checks, P+R kinematics, grid brute force of the worst case. `--check` recomputes (about 5 min) and compares.
- `results/angle_detector_risk.json`: all outputs (round 2 under `r2`, round 3 under `r3`). `docs/angle_detector_risk.md`: rendered from the JSON through `scripts/angle_detector_risk.template.md` (no hand-typed numbers).
- `tests/test_angle_detector_risk.py`: 44 tests (12 new in round 3).

## Fix round 3: what changed (FC round 2 minors)
1. **WRONG fixed: the k 1.5862 crossing row is a FAIL.** Round 2 said "pass, 0.15034 ms" (an MC maximum). Grid brute force: 0.16079 ms vs U_t 0.15999 ms. The crossing failure is not specific to one k: 4 of 41 k across the 46.3 mm range fail, worst 0.16094 ms at k 1.2257; lattice-aware bound for two 17-bit channels 0.16135 ms. Every row and every option now has a grid-brute-force column next to the MC maximum. Drop-at-200 error is -0.02630° at every k ≠ 1 (guard 0.02627°).
2. **0.16004 vs 0.16025 explained.** They are different rows (FC at the low end, k 0.7345; this PR's 0.16025 at k_hi). At the low end the k differs: the rounded 0.7345 has a supremum of 0.16006 ms (FAIL), the exact k_lo 0.7344681 has 0.15713 ms (pass). The supremum depends on where k·d and (k−1)·d fall on the count grid, so a 3.2·10⁻⁵ change in k flips the row (table in doc 10.1). All MC values are lower bounds.
3. **PR #9 status fixed:** merged, not "not merged", in the doc, REPORT and this body.
4. **Stale REPORT lines** from rounds 1 and 2 are marked or corrected.
5. **Minors:** loosening figure on both bases (PR #9 `w10_min`: U_t 0.1771 ms; governing cell: 0.1766 ms; guard 0.0290°); the 38,500 and 58,000 °/s² limits are draw-dependent maxima on a 2746.58 °/s² grid (larger clean pools: 2 of 16000 one-channel trials and 0 of 24000 two-channel trials over the limits), with the stuck-miss sensitivity to the limit; the Rev C "≤ 0.1 deg" is stated as resolution-or-accuracy unknown (a 0.1° accuracy error would be 3.8× the guard, so it fails either way); the 15–50 N·m arrest torque stays labelled ASSUMPTION (no source).

## Still standing (SYNTHETIC)
The forearm-angle score (joint − pivot) fails PR #9's thresholds when scored with PR #9's chain; options that pass are listed with numbers and none is chosen; PR #9's thresholds are not loosened. Faults on both channels, the conditional framing of the stuck-reading rates, and the "second reading is an option, not shown to be needed" wording are as in round 2.

## Not changed
No `src/` change and no protected value changed (68.67 ms gate, 30 ms hold, 6 ms margin, 10 % miss cap, 1.0 s/12-SD baseline, 2000/150 Hz defaults, 16×3 PLANNED_SHAPE untouched). PR #9's model is re-implemented here, not imported.

## Checks run locally
ruff clean; full suite 154 passed, 7 xfailed (Python 3.12); `--check` OK. CI result in `REPORT.md`.

🤖 Generated with [Claude Code](https://claude.com/claude-code)
