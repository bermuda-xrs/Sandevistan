**Draft for Fact Checker. Do not merge. All numbers are SYNTHETIC (model and Monte Carlo output); no recorded human or bench data, no trial run.**

Session 13, approved by Charlie 2026-11-26 01:01 KST (via Seren). Constraints: synthetic only, force assist only, no exact parts (requirements only).

## What the "angle detector" is
The joint-angle chain that turns an arm drop into the B-A15 trial score (PR #9 `docs/ba15-testplan.md` @ `58cce8d`, section 3 and "Trial score"): sensor → sampling → zero reference → peak drop / 10° crossing / catch time → timestamps → DROP / NO DROP. It verifies B9. Not the repo's `ImuOnsetDetector` (same name, different role; out of scope).

## Files
- `scripts/angle_detector_risk.py`: re-implemented PR #9 drop model (10° crossing matches PR #9 to 5.2e-9 ms), ASSUMPTION catch model, measurement-chain model, PR #9 score, P+R kinematics (Rev C §3.7; reproduces k_hi 1.5862286755). `--check` recomputes (~100 s) and compares.
- `results/angle_detector_risk.json`: all outputs. `docs/angle_detector_risk.md`: rendered from the JSON through `scripts/angle_detector_risk.template.md` (no hand-typed numbers).
- `tests/test_angle_detector_risk.py`: 19 fast tests (model vs PR #9, k = dψ/dφ, Rev C k range, chain bounds, seeding, faults, doc renders from the committed JSON).

## Main findings (SYNTHETIC; details and sources in the doc)
1. PR #9's requirement chain meets its own budget, with little room: crossing error ≤ 0.140 ms vs U_t 0.160 ms; drop-at-200 ms error ≤ 0.0236° vs 0.0263°. No missed detection in the grid.
2. Score the forearm angle, not the device joint angle: at the 46.3 mm Rev C offset bound, a 10° device reading is a 7.90–13.60° forearm drop (6.31–24.00° at 100 mm). Joint − pivot angle fixes it (±0.0031°).
3. The time rule (catch = arrest complete) flags arms that never pass 10°: with 15–50 N·m arresting torque (ASSUMPTION), arrest at the 201.90 ms edge means a true peak of only 4.69–8.39°.
4. Catch time at speed zero can't be measured to U_t from the angle (with no noise the argmax time is up to 2.55 ms early and a 15-sample speed-zero rule up to 3.31 ms off; up to 236 ms with 1 count of noise; 22–26 bits needed).
5. Gain and zero errors are not in the 0.0263° budget: −0.264 % gain or −0.0266° zero alone causes a miss.
6. A stuck encoder during the drop misses 97.5 % of real drops; motion + deceleration + sample-counter checks still miss 26.2 %. A second independent angle reading is needed.
7. Rev C's 0.1° joint-encoder requirement and the repo's 150 Hz IMU path both fail the budget.

## Not changed
No `src/` change and no protected value changed (68.67 ms gate, 30 ms hold, 6 ms margin, 10 % miss cap, 1.0 s/12-SD baseline, 2000/150 Hz defaults, 16×3 PLANNED_SHAPE are untouched). PR #9 is not merged; its model is re-implemented here, not imported.

## Checks run locally
ruff clean; full suite 129 passed, 7 xfailed (Python 3.12); `--check` OK.

🤖 Generated with [Claude Code](https://claude.com/claude-code)
