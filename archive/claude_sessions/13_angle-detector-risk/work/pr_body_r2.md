**Draft for Fact Checker. Do not merge. All numbers are SYNTHETIC (model and Monte Carlo output); no recorded human or bench data, no trial run.**

Session 13, approved by Charlie 2026-11-26 01:01 KST (via Seren). Constraints: synthetic only, force assist only, no exact parts (requirements only). **This body covers fix round 2 (FC round 1 on `1df8a94` = PARTIAL).** Head `38b65ed`.

## What the "angle detector" is
The joint-angle chain that turns an arm drop into the B-A15 trial score (PR #9 `docs/ba15-testplan.md`, section 3 and "Trial score"): sensor → sampling → zero reference → peak drop / 10° crossing / catch time → timestamps → DROP / NO DROP. It verifies B9. Not the repo's `ImuOnsetDetector` (same name, different role; out of scope). PR #9 is cited at its current head `335d4e5`; every quoted input is identical to `58cce8d` (round 1's citation).

## Files
- `scripts/angle_detector_risk.py`: re-implemented PR #9 drop model, ASSUMPTION catch model, one- and two-channel measurement chains, faults, checks, P+R kinematics. `--check` recomputes (about 5 min) and compares.
- `results/angle_detector_risk.json`: all outputs (round-2 block under `r2`). `docs/angle_detector_risk.md`: rendered from the JSON through `scripts/angle_detector_risk.template.md` (no hand-typed numbers).
- `tests/test_angle_detector_risk.py`: 32 tests (13 new in round 2).

## Fix round 2: what changed (FC items)
1. **Reported as a failing result: the forearm-angle score (joint − pivot) fails PR #9's thresholds when scored with PR #9's chain.** Drop at 200 ms: −0.02630° vs guard 0.02627° at every k tested; crossing: 0.16025 ms vs U_t 0.15999 ms at k 1.2655 (200,000 trials per row; one channel passes: 0.14455 ms, −0.02355°). Options that pass in the same MC are listed with numbers (both channels 18 bits, 20 kHz sampling, latency 0 as a bound case, interpolation); **none is chosen and PR #9's thresholds are not loosened** (Charlie's call). Doc 10.1.
2. **Faults on both channels:** pivot stuck from onset at k 0.7345 reads 7.35° for a true 10.01° and is missed 100 % by the round-1 checks. Added: pivot faults, partial sticking, slip, backlash, drift, common-mode faults; unmodelled faults listed. Doc 10.2.
3. **Stuck-reading framing:** the 98 % / 26 % figures are conditional on a freeze (no fault rate), uniform freeze time, one peak and one arrest torque. Sensitivity range, 95 % intervals and n 4000 (round 1 was n 400, ±4.4 points) in doc 10.4: after-check misses 13.9–35.7 % (50,000 °/s² limit) and 9.3–25.2 % (limit just above the clean maximum).
4. **"Second reading needed" is not established; reworded as an option.** With the deceleration limit just above the clean maximum and a frozen-count check (≤ 10 ms of identical counts), 0 of 4000 stuck readings were missed with 1 count of noise (95 % upper bound 0.09 %); this needs ≥ 0.5 count of noise. Slow faults (backlash, drift, partly common gain) are the case for a second reading; its own coverage, common-cause links and rig fit remain open. Doc 10.2–10.3.
5. **Fixed a wrong number:** joint − pivot peak error is bounded by two counts, ±0.0055° (observed −0.0024° to +0.0031°), not ±0.0031°.
6. **Minors:** exact worst case of the one-channel chain 0.14467 ms, room 0.0153 ms (round 1's 0.140 / 0.020 was a 400-trial maximum); planar, parallel-axis, rigid-cuff model stated; the 15–50 N·m arrest torque is labelled ASSUMPTION (no source); record length and glitch window listed as assumptions; the round-1 test claim replaced by a test of realised noise SD, skew and phase.

## Round-1 findings that still stand (SYNTHETIC)
Score the forearm angle: at the 46.3 mm Rev C offset bound a 10° device-joint reading is a 7.90–13.60° forearm drop (6.31–24.00° at 100 mm). The time rule flags arms that peak at only 4.69–8.39° (15–50 N·m, ASSUMPTION). Catch time at speed zero cannot be read to U_t from the angle. Gain (−0.264 %) and zero (−0.0266°) errors are not in the 0.0263° budget. Rev C's 0.1° joint-encoder requirement and the repo's 150 Hz path fail the budget.

## Not changed
No `src/` change and no protected value changed (68.67 ms gate, 30 ms hold, 6 ms margin, 10 % miss cap, 1.0 s/12-SD baseline, 2000/150 Hz defaults, 16×3 PLANNED_SHAPE untouched). PR #9 is not merged; its model is re-implemented here, not imported.

## Checks run locally
ruff clean; full suite 142 passed, 7 xfailed (Python 3.12); `--check` OK. CI result in `REPORT.md`.

🤖 Generated with [Claude Code](https://claude.com/claude-code)
