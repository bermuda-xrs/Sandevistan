# Multi-motor vs single-motor elbow comparison — Rev A — 2026-11-26

Text comparison only, no design. n motors share one joint (common output, same 30:1 gearing, same total torque). Every number is from `calc_multimotor_compare.py` (output `multimotor_compare_out.json`); drop numbers are SYNTHETIC (B-A15 model, worst D-4 cell: e-stop +5 %, STO 148 ms). Scaling laws are ASSUMPTIONS: rotor inertia ∝ T^1.67, mass ∝ T^(1/1.0) with 30 % fixed overhead, Km² ∝ T^1.67, friction ∝ T^0.75, per-unit cost fractions {'motor': 0.6, 'gearbox': 0.6, 'drive': 0.7, 'encoders': 1.0}.

| Item | n = 1 (now) | n = 2 | n = 3 | n = 4 |
|---|---|---|---|---|
| Reflected rotor inertia (kg·m²) | 0.0045 | 0.0028 | 0.0022 | 0.0018 |
|   as % of arm inertia | 1.35 | 0.85 | 0.65 | 0.54 |
| Drivetrain friction at joint, uncomp. (N·m) | 0.244 | 0.290 | 0.321 | 0.345 |
| Drivetrain felt torque, with comp (N·m) | 0.200 | 0.194 | 0.198 | 0.204 |
| Added arm-borne mass vs 1 motor (kg) | 0.000 | 0.171 | 0.342 | 0.513 |
| Copper loss at peak torque (W) | 9.2 | 14.7 | 19.2 | 23.3 |
| Motor+gear+drive+encoder cost (est., Rev C units) | 480 | 807 | 1134 | 1461 |
| Drives / phase wires | 1 / 3 | 2 / 6 | 3 / 9 | 4 / 12 |
| Peak torque left after 1 motor lost (N·m dev.) | — | 12.82 | 17.10 | 19.24 |
| Cont. torque left after 1 motor lost (N·m) | — | 4.49 | 5.98 | 6.73 |
| Runaway torque, 1 drive loses its limit (N·m dev.) | 25.65 | 15.98 | 12.75 | 11.14 |

**Mass and inertia.** Reflected inertia falls (0.0045 → 0.0018 kg·m² at n = 4), but it is only 1.35 % of the arm's inertia now, so the arm barely feels it. Arm-borne mass rises 0.171–0.513 kg (n = 4 sweep: 0.351–0.675 kg over overhead, 0.513–0.605 kg over mass exponent).

**Torque and speed.** Unchanged by design: same total torque and the same motor speed. Each motor carries less torque but turns at the same speed, so none of them "moves less". Copper loss rises to 23.3 W at n = 4 (sweep 14.7–37.0 W, against 9.2 W now).

**Backdrivability and transparency.** Net change is about zero and depends on how friction scales: felt torque at n = 4 is 0.153–0.275 N·m against 0.200 N·m now (friction-exponent sweep 0.5–1.0). This is the only sweep that flips better/worse. Not a clear win.

**Redundancy and faults (N5).**
- Losing one drive at fault onset, with the rest ramping down per D-2: the 10° crossing comes at 131.3 / 148.5 / 159.5 ms (n = 2/3/4, relaxed hold), so B9 FAILS. Today the same single-drive loss is a free fall that crosses 10° at 106.3 ms.
- Same loss with the other drives still holding: n = 4 passes (4.28 ms margin); n = 2 and 3 fail (148.3 / 179.2 ms).
- A fail-operational hold (the healthy drives step up to the full 6.304 N·m D-1 clamp) is possible for n ≥ 2 on peak torque. On continuous torque it needs n ≥ 3. Detection and step-up time are not computed.
- STO has to cut every drive. If one drive's STO comes 1 / 5 ms early, the 1.90 ms B-A15 margin drops to 1.76 / 1.16 ms (n = 2).
- The runaway fault is smaller: 25.65 → 11.14 N·m device side. It is still above the clamp.
- A seized motor still locks the shared joint, and there are n times as many parts that can fail.

**Sync and control.** All the motors share one output, so they need torque sharing rather than position sync. Fighting between motors through gear backlash or compliance: not computed. The shield, the watchdog and the D-2 ramps have to be duplicated per drive and cross-checked.

**Wiring, power, cost.** 4 drives and 12 phase wires at n = 4. Drivetrain cost is about 1461 against 480 now (estimate).

**Recommendation.** For transparency, mass, power and cost: no. The inertia gain is negligible, and mass, loss, wiring and cost all go up. For safety it is a partial help only. It shrinks the runaway torque and allows a fail-operational hold, but only with n ≥ 3, fast fault detection and per-drive STO timing. A study is worth it only if Charlie wants single-fault fail-operational hold as a requirement. Otherwise, keep one motor.
