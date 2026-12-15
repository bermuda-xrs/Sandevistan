# SN5_DailyLiving_RevB — Rev B — 2026-12-03

S-N5 sizing for the daily-living target. Text only, bench only (no human trials). Author: Hardware Engineer. Status: **not verified**; for Fact Checker Bot round 2 of 3 (Rev A round 1: PASS WITH UNVERIFIED ITEMS). Every number below is rendered from `SN5_DailyLiving_RevB_out.json`, written by `calc_SN5_DailyLiving_RevB.py`. No parts, models or part numbers: required specs only.

**Change log, Rev A → Rev B (Fact Checker round-1 row # → what changed)**

| FC # | change |
|---|---|
| decision | Charlie (2026-12-03): the v1 cuff torque cap is 10 N·m, governing for every verdict below. It is a decision, not a sourced limit. The 8 N·m figure stays only as a reference comparison and is not in the pass count. |
| 8 | Felt need reported under three assist definitions side by side, no pick (Charlie's call): human-only 7.757, without rotor 8.016, device + rotor 8.056 N·m (§1, §3.1). The 8 N·m reference verdict depends on the definition. |
| 9 | Rotor inertia removed from the felt need (the motor carries it): 8.016 N·m, margin to 8 N·m -0.016. The old 8.056 N·m is kept as a labeled alternative and as the conservative sizing basis. |
| 10 | Anthropometry sensitivity added (§3.1): de Leva, payload offset ± 2 cm, forearm length ± 2 cm. The spread is wider than the 8 N·m margin; the 10 N·m margin is not flipped by it. |
| 15 | Allowed span now also shows the back-driven term: 0.7723 (8) / 0.9654 (10) next to 0.8557 / 1.0696 (§3.5). |
| 17 | Per-k limiter sensitivity to lever error added: allowed Δk 0.0696 at k = 1.0, 0.1105 at k_hi; Δk 0.0706 gives 10.009 N·m (§3.5). Lever accuracy is a must-be-verified requirement (§8). |
| 18 | Firmware joint cap 10/k exceeds the 6.304 N·m joint clamp for every k below 1.5862 (1.2690 for the 8/k variant) (§3.3, §3.6). |
| 22 | Steel yield labeled UNVERIFIED (must be verified against datasheet); SF margin 0.0035 is within rounding of the limit (§3.7). |
| 23 | Aluminium on the 241 MPa minimum-yield basis (the value FC cites for 6061-T6; UNVERIFIED by me): required Ø 13.155 mm, SF 2.895 at the carried Ø 13 mm = FAIL. The 276 MPa typical value is kept as an alternative. Check count is now 12 of 20 (§3.7). |
| 24 | 'Shafts pass' removed from the headline: torsion only; bending and fatigue not computed. |
| 25 | Lever stack relabeled 'not independent' with what it does and does not cover (§5). |
| 28 | Mass check relabeled: the 1.5 kg limit is an unsourced placeholder and the larger limiter and shaft are not in the sum; both added to §8 (§4). |
| 29 | Cuff force shown at the 100 mm placeholder lever arm and at the 141.3 mm rail stop; cuff pressure computed against an area assumption (§3.9). The caps stay unsourced. |
| #26, #31 | Stay not computed / UNVERIFIABLE (clearance carried from Rev C; STO, T11, guarding, drift 0–40 °C, 0 °C pack). Listed in §8 and the handoff checklist. |

**Headline (read this first)**

- Governing cap: **10 N·m** at the 100 mm placeholder axis (Charlie's decision; unsourced placeholder). The arm-side need is **7.757 / 8.016 / 8.056 N·m** (human-only / without rotor / device + rotor; Charlie picks the definition). Against 10 N·m it passes under all three: margin 2.243 / 1.984 / 1.944 N·m, SF 1.289 / 1.247 / 1.241. The anthropometric spread (±2 cm payload offset or forearm length) keeps it under 10 N·m (worst case margin 1.304 N·m at the full definition).
- Reference only, 8 N·m (no pick, not in the pass count): margin 0.243 / -0.016 / -0.056 N·m → PASS / FAIL / FAIL. So the 8 N·m verdict depends on the assist definition. The model cannot resolve it: the anthropometric spread is 1.260 N·m wide against margins of at most 0.243 N·m.
- Old need for comparison: 4.838 N·m; the full-definition need is 1.665× that. The old value was not a sports-speed number: it came from the calc_SN5 min-jerk reach at the same 180 deg/s with peak acceleration only 591.2 deg/s² (move time 0.9375 s). The 1066 deg/s figure in calc_SN5 is the back-drive bus design speed, a separate item. Reproduced exactly in the script (cross-check assert).
- Downstream sizing (limiter, motor, shaft) uses the device + rotor need 8.056 N·m as the conservative basis (the largest of the three). That is a sizing choice, not a pick of the assist definition.
- A fixed full-range limiter fails at 10 N·m: span needed 1.5862, allowed 1.0696 on slip-hi and **0.9654 on the back-driven term** (governing). At 8 N·m reference: 0.8557 / 0.7723.
- Per-k set limiter: slip-hi felt 9.349 N·m ≤ 10 → PASS, but only if the lever is known to better than Δk = 0.0696 at k = 1.0 (Δk 0.0706 gives 10.009 N·m). Lever accuracy is unsourced and must be verified. Back-driven felt 10.359 N·m → FAIL on the device + rotor need (10.308 without rotor, 9.975 human-only).
- The existing limiter (5.148–5.690 N·m) and clamp (6.304 N·m) cannot carry the new need at k = 1.0. They cover it only above k = 1.5649 and k = 1.2778. The firmware cap 10/k is above the clamp for every k below 1.5862.
- Checks against the governing cap: 12 of 20 pass (the 4 checks at 8 N·m are reference only and are not counted; 0 of 4 pass at the sizing basis). The failures are limiter and clamp torque-budget conflicts, the motor speed SF at k_hi (§3.6) and the aluminium shaft at the carried Ø 13 mm on the 241 MPa minimum basis. Shaft checks are torsion only; bending and fatigue are not computed. The steel pass (3.004) rests on an unverified yield. Mass, clearance (carried from Rev C), hard-stop stack and the lever stack pass within their stated limits; the lever stack is not independent (§5) and the mass limit is an unsourced placeholder (§4).
- Unsourced placeholders (must be verified or decided): the 10 N·m cap (Charlie's decision) and the 8 N·m reference, the 1.5 kg arm-borne limit, per-k lever accuracy (s ±3.0 mm, d ±0.5 mm), steel and aluminium yield, the cuff contact-area fraction.

## 0 Assumptions

Tags: G = given (Charlie/Seren), C = carried from Rev C / Rev U / Rev V, A = assumption (unsourced), V = must be verified against a datasheet or standard.

| # | item | value | tag | why | what changes if wrong (from sweep) |
|---|---|---|---|---|---|
| A1 | payload in hand | 2.0 kg at 0.08 m past wrist | G | daily-living target | need ≤ 10 N·m only at payload ≤ 2.698 kg (≤ 8 N·m reference: 1.980 kg); 10 N·m cap fails at 3.0 kg |
| A2 | assist fraction | 0.50 | G | daily-living target | need ≤ 10 N·m only at assist ≤ 0.6207 (reference 8 N·m: 0.4965); cap fails at 0.70 |
| A3 | peak elbow speed | 180 deg/s | G | daily-living target | motor speed SF ≥ 1.2 only at ≤ 153.5 deg/s |
| A4 | peak elbow accel | 1000 deg/s² | G | daily-living target | need ≤ 10 N·m only at ≤ 1668.8 deg/s² (reference 8 N·m: 980.8) |
| A5 | worst posture = peak accel at max gravity moment (forearm horizontal) + peak speed | θ = 90.0 deg | A | conservative coincident bound (design basis) | realistic min-jerk profile gives 7.973 N·m (below 10 N·m by 2.027; below 8 N·m by 0.027) |
| A6 | user body mass | 80 kg; segment fractions 0.016 / 0.006 | C/V | Rev C A1/A2 (Winter tables, must verify) | 60 kg: need 7.509 N·m; 100 kg: 8.602 N·m; anthropometry spread in §3.1 |
| A7 | relaxed-arm viscous term b_h | 0.0 N·m·s/rad | C | calc_SN5 S12 defensible bound | 0.5 N·m·s/rad: need 8.841 N·m; per-k limiter breaks the 10 N·m cap |
| A8 | device on forearm, carriage, reflected rotor in J | J = 0.33314 kg·m², Mr = 1.050008 kg·m | C | calc_SN5 arm_model (re-implemented, assert-checked) | fixed; rotor term is from the Rev C rotor spec |
| A9 | governing arm cap at 100 mm device axis | 10 N·m (decision, Charlie 2026-12-03); reference 8 N·m | G, UNSOURCED placeholder | Charlie decision, not a sourced limit; no source for either number | cap 8 N·m would flip the checks listed in the T_cap sweep, §3.8 |
| A10 | fitting rule lever range | k = 1.0 … 1.5862 | G | Charlie 2026-11-28 | k < 1 raises joint need as need/k; see §3.3 lever table |
| A11 | limiter low-slip margin | 1.05 × joint need | A | no source; slip must not fire in normal use | 1.00: per-k back-driven felt passes 10 N·m |
| A12 | limiter band ratio and planetary spread | 1.1053 and 1.2247 | C | Rev U / Rev V limiter | carried; not swept |
| A13 | lossless lever (joint speed = k × elbow speed) | speed factor 1.5862 | A | torque ratio k implies speed ratio 1/k at the arm | if speed is not multiplied: motor speed SF passes |
| A14 | drivetrain | N = 6 × 5 = 30, η = 0.855 | C/V | Rev C A9 | η must verify |
| A15 | motor required specs (not a part) | peak 1.00 N·m, cont. 0.35 N·m, Kt 0.10 N·m/A, R 0.60 Ω, rotor J 5.0×10⁻⁶ kg·m² | C/V | Rev C A10 spec values | speed SF ≥ 1.2 needs Kt ≤ 0.0820 N·m/A |
| A16 | pack minimum voltage | 6 × 3.0 V = 18.0 V | C | calc_SN5 S23 | 3.6 V/cell: speed SF passes |
| A17 | winding limit / rating ambient | 125 °C / 25 °C | A/V | continuous rating derated to 40 °C ambient | derate factor 0.9220 |
| A18 | shaft yield | steel 250 MPa (UNVERIFIED); aluminium 241 MPa minimum basis (FC cites for 6061-T6, must be verified against datasheet/standard), typical alternative 276 MPa; τ_y = 0.577 Sy | A/V | must be verified against datasheet; steel pass is {f(st['SF_margin'],4)} above the SF limit | steel 200 MPa → 14 mm; Al 276 MPa → 13 mm |
| A19 | torsional stress concentration | Kts = 2.0 | A | keyway/flat placeholder | Kts 3.0 → steel 15 mm |
| A20 | lever measurement error (per-k lever accuracy) | s ±3.0 mm, d ±0.5 mm | C (Rev V assumption), UNSOURCED placeholder | no instrument chosen; accuracy must be verified | per-k slip-hi ≤ 10 N·m only for Δk ≤ 0.0696 at k = 1.0 (§3.5) |
| A21 | guard band on lever | Δk 0.0471 | C (FC Rev V minor #21) | lever can read high | true lever 0.9529: joint need 8.454 N·m |
| A22 | ambient | 0–40 °C | G | parameter block | limiter slip drift with temperature: not computed |
| A23 | arm-borne mass limit | 1.5 kg | A, UNSOURCED placeholder | no published source or threshold; the mass sum excludes the larger limiter and shaft | §4, §8 |
| A24 | assist definition for the felt need | human-only 7.757 / without rotor 8.016 / device + rotor 8.056 N·m | open, Charlie decides | not picked here | 8 N·m reference verdict changes with the definition; 10 N·m verdict does not |
| A25 | anthropometry sweep | payload offset ± 2 cm, forearm length ± 2 cm; de Leva male: forearm 0.0162, COM 0.4574, r_g 0.276, hand 0.0061 | A / V (de Leva values as I recall them; FC to verify) | FC round-1 #10 | §3.1 |
| A26 | cuff contact fraction of the projected cuff area | 0.50 of 120 cm² | A, UNSOURCED | used only for the cuff pressure in §3.9 | 0.25–1.00 swept in §3.9 |

## 1 Requirements and load cases

Arm side = torque felt at the forearm cuff at 100 mm device axis. Joint side = torque at the device joint = arm / k.

| case | definition | arm-side torque (N·m) | joint side at k = 1.0 (N·m) | joint side at k_hi (N·m) | speed |
|---|---|---|---|---|---|
| normal (continuous) | hold 2 kg, forearm horizontal, 50 % assist | 5.149 | 5.149 | 3.246 | 0 |
| normal (moving) | min-jerk move hitting 180 deg/s and 1000 deg/s², swept over ROM (72 starts × 2 directions) | 7.973 at θ 79.9 deg | 7.973 | 5.026 | peak 180 deg/s |
| peak (design basis, device + rotor) | gravity max + peak accel + viscous, coincident | 8.056 | 8.056 | 5.079 | 180 deg/s elbow; 285.5 deg/s joint at k_hi |
| peak, without rotor | same, rotor inertia removed | 8.016 | 8.016 | 5.054 | same |
| peak, human-only | same, device, carriage and rotor removed | 7.757 | 7.757 | 4.890 | same |
| start/stop | peak accel term alone (inertia) | 2.907 | 2.907 | 1.833 | 1000 deg/s² |
| fault: user back-drive | arm cap imposed by user at k = 1.0 | 10 | 10.000 | 6.304 | — |
| fault: jam, motor stall | motor peak spec × N × η into a jammed joint | — | 25.65 (limiter must slip first) | same | 0 |

Peak speed: 3.1416 rad/s at the elbow, 4.9833 rad/s at the joint at k_hi (A13). Peak accel: 17.453 rad/s². Peak mechanical power (coincident bound): 25.31 W; on the realistic profile: 19.15 W.
Other requirements: arm-borne mass ≤ 1.5 kg; ambient 0–40 °C; v1 bench only, the 59-person user-catch test (B-A15) moves to a later version and is replaced by a fixture.

## 2 Concept and architecture

Kept from Rev C / Rev U: motor → planetary → capstan → joint, a mechanical slip limiter between capstan and joint output, a firmware arm cap scaled by the measured lever (joint cap = 8 N·m / k), a joint clamp, and the P+R forearm interface that sets the lever k = s/d.

| option | what it is | result for this target | why chosen / rejected |
|---|---|---|---|
| fixed full-range limiter (named alternative) | one slip setting for k 1.0–1.5862 | felt at slip-hi, k_hi: 14.83 N·m | rejected: fails 8 and 10 N·m caps (§3.5) |
| per-k set limiter (recommended direction, not decided) | limiter set at fitting from the measured k: low slip = 1.05 × need / k | felt at slip-hi 9.349 N·m at any k; back-driven felt 10.359 N·m | passes 10 N·m on slip-hi; fails 8 N·m; back-driven felt over 10 N·m by 0.359 N·m |
| keep existing limiter + clamp | 5.148–5.690 N·m, clamp 6.304 N·m | need covered only for k ≥ 1.5649 | rejected for k = 1.0 fitting rule |

Against the governing 10 N·m cap the need itself (7.757 / 8.016 / 8.056 N·m by definition) fits, but a fixed full-range limiter does not (§3.5) and the per-k limiter's back-driven felt torque is 10.359 N·m on the device + rotor need. Against the 8 N·m reference, no architecture can meet the device + rotor or without-rotor need, because the need itself is above it; the human-only need is below it by 0.243 N·m. Any limiter with a non-zero band puts the slip-hi felt torque higher still. Charlie decides the assist definition (§8).

## 3 Calculations

### 3.1 Arm-side need (design basis)

| quantity | formula | inputs | result |
|---|---|---|---|
| forearm / hand mass | f × m_body | 80 kg | 1.280 / 0.480 kg |
| gravity moment (max over ROM, 1 deg steps) | Mr·g·sin θ | Mr 1.050008 kg·m | 10.2971 N·m at 90.0 deg |
| inertia | J·α | J 0.33314 kg·m², α 17.453 rad/s² | 5.8143 N·m |
| viscous | b_h·ω | b_h 0.0, ω 3.1416 rad/s | 0.0000 N·m |
| total required | sum | | 16.1114 N·m |
| **assist need (arm side)** | assist × total | 0.50 | **8.056 N·m** |
| cap check, 10 N·m governing (sizing basis, device + rotor) | cap − need | | margin 1.944 N·m, SF 1.2414 → PASS |
| reference check, 8 N·m (not counted) | ref − need | | margin -0.056 N·m, SF 0.9931 → FAIL |
| Rev C cross-check (no rotor, no carriage) | 0.5(Tg + Jα) | Rev C J 0.32741 | 7.971 N·m; rotor term J_ref 0.0045 kg·m² explains the difference |

**Need under three assist definitions (side by side; the definition is Charlie's decision, no pick)**

Human-only: human arm + payload, no device, carriage or rotor. Without rotor: adds device and carriage, rotor inertia removed (the motor carries it; FC round-1 #9). Device + rotor: the Rev A definition, kept as the conservative sizing basis.

| definition | J (kg·m²) | Mr (kg·m) | arm-side need (N·m) | margin to 10 | SF to 10 | margin to 8 (reference) | 8 N·m reference | realistic-profile need (N·m) | per-k felt slip-hi (N·m) | per-k felt back-driven (N·m) | 10 N·m verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|
| human-only | 0.32309 | 1.007008 | 7.757 | 2.243 | 1.2891 | 0.243 | PASS | 7.678 | 9.002 | 9.975 | need PASS; slip-hi PASS; back-driven PASS |
| without rotor | 0.32864 | 1.050008 | 8.016 | 1.984 | 1.2474 | -0.016 | FAIL | 7.934 | 9.303 | 10.308 | need PASS; slip-hi PASS; back-driven FAIL |
| device + rotor | 0.33314 | 1.050008 | 8.056 | 1.944 | 1.2414 | -0.056 | FAIL | 7.973 | 9.349 | 10.359 | need PASS; slip-hi PASS; back-driven FAIL |

Verdict dependence: against 10 N·m (governing) the need passes under every definition. Against the 8 N·m reference the result flips with the definition: human-only passes by 0.243 N·m, without rotor misses by 0.016 N·m, device + rotor misses by 0.056 N·m. Charlie decides the definition. The per-k back-driven felt torque also depends on it (human-only PASS, without rotor FAIL, device + rotor FAIL against 10 N·m). The motor and shaft numbers elsewhere use the device + rotor basis.

**Anthropometry sensitivity (FC round-1 #10)**

Cases are run through the same need formula for each definition. de Leva values are male parameters as I recall them (tag V, must be verified); FC reported 8.162 N·m for de Leva on the device + rotor definition, my run gives 8.142 N·m (FC's exact segment inputs are not in the room, so the 0.020 N·m difference is unresolved; both are above 8 N·m).

| case | human-only need | margin to 8 | without rotor need | margin to 8 | device + rotor need | margin to 8 | margin to 10 (device + rotor) |
|---|---|---|---|---|---|---|---|
| base (Winter segment table, A1/A2) | 7.757 | 0.243 | 8.016 | -0.016 | 8.056 | -0.056 | 1.944 |
| de Leva male segment parameters (V) | 7.844 | 0.156 | 8.103 | -0.103 | 8.142 | -0.142 | 1.858 |
| payload offset - 2 cm | 7.324 | 0.676 | 7.583 | 0.417 | 7.622 | 0.378 | 2.378 |
| payload offset + 2 cm | 8.205 | -0.205 | 8.464 | -0.464 | 8.503 | -0.503 | 1.497 |
| forearm length - 2 cm | 7.137 | 0.863 | 7.396 | 0.604 | 7.435 | 0.565 | 2.565 |
| forearm length + 2 cm | 8.397 | -0.397 | 8.657 | -0.657 | 8.696 | -0.696 | 1.304 |

Spread across the cases (min to max, N·m): human-only 7.137–8.397, without rotor 7.396–8.657, device + rotor 7.435–8.696; width 1.260 N·m each. The width is larger than every 8 N·m margin (0.243 / -0.016 / -0.056 N·m), so the pass/fail on the 8 N·m reference is **not resolved by this model**. The 10 N·m margin is not flipped: the worst case is 8.696 N·m, margin 1.304 N·m (device + rotor). The earlier '0.70 % violation' of Rev A was therefore not a firm number.

### 3.2 Realistic-profile check (not the design basis)

Min-jerk move that hits both peaks: move 53.21 deg in 0.5543 s, started at every 1 deg across the ROM, both directions. Peak need 7.973 N·m at θ 79.9 deg; peak positive power 19.15 W. On this profile (device + rotor definition) margin to 10 N·m is 2.027 N·m and to the 8 N·m reference 0.027 N·m. That depends on A5; I keep the coincident bound as the design basis.

### 3.3 Joint need over the lever, and the k < 1 picture

| k | joint need (N·m) | existing limiter low slip ≥ need | existing clamp ≥ need | felt at existing slip-hi (N·m) | felt at existing clamp (N·m) | firmware joint cap 10/k (N·m) | firmware cap above joint clamp 6.304 N·m | reference 8/k (N·m), above clamp | joint speed (deg/s) |
|---|---|---|---|---|---|---|---|---|---|
| 0.4138 | 19.468 | FAIL | FAIL | 2.354 | 2.609 | 24.166 | above clamp | 19.333, above clamp | 74.5 |
| 0.6000 | 13.426 | FAIL | FAIL | 3.414 | 3.783 | 16.667 | above clamp | 13.333, above clamp | 108.0 |
| 0.8000 | 10.070 | FAIL | FAIL | 4.552 | 5.043 | 12.500 | above clamp | 10.000, above clamp | 144.0 |
| 1.0000 | 8.056 | FAIL | FAIL | 5.690 | 6.304 | 10.000 | above clamp | 8.000, above clamp | 180.0 |
| 1.1000 | 7.323 | FAIL | FAIL | 6.259 | 6.935 | 9.091 | above clamp | 7.273, above clamp | 198.0 |
| 1.2000 | 6.713 | FAIL | FAIL | 6.828 | 7.565 | 8.333 | above clamp | 6.667, above clamp | 216.0 |
| 1.3000 | 6.197 | FAIL | PASS | 7.396 | 8.196 | 7.692 | above clamp | 6.154, at or below clamp | 234.0 |
| 1.4000 | 5.754 | FAIL | PASS | 7.965 | 8.826 | 7.143 | above clamp | 5.714, at or below clamp | 252.0 |
| 1.5000 | 5.370 | FAIL | PASS | 8.534 | 9.456 | 6.667 | above clamp | 5.333, at or below clamp | 270.0 |
| 1.5862 | 5.079 | PASS | PASS | 9.025 | 10.000 | 6.304 | at or below clamp | 5.043, at or below clamp | 285.5 |

Firmware cap versus clamp (FC round-1 #18): the firmware joint cap 10/k gives 10.000 N·m at k = 1.0, above the fixed 6.304 N·m joint clamp for every k below 1.5862 (the clamp is 10/k_hi by construction). For the 8/k variant the crossover is k = 1.2690. Below those k the fixed clamp, not the firmware cap, is the binding joint limit, and the clamp is below the joint need at k = 1.0.

Below k = 1 the joint need rises as need/k. At k = 0.4138 it is 19.468 N·m, above every limiter, clamp and motor setting in this package (motor peak SF flips to FAIL in the k sweep). The fitting rule k ≥ 1 is load-bearing.

### 3.4 Existing limiter and clamp against the new need

| check | value | limit | margin | result |
|---|---|---|---|---|
| limiter low slip ≥ joint need at k = 1.0 | 8.056 | 5.148 | -2.908 | FAIL |
| limiter low slip ≥ static hold at k = 1.0 | 5.1485 | 5.1477 | -0.0008 | FAIL |
| clamp ≥ joint need at k = 1.0 | 8.056 | 6.304 | -1.751 | FAIL |
| limiter slip-hi × k_hi ≤ 10 | 9.025 | 10 | 0.975 | PASS (over 10 above k = 1.7576) |
| reference: limiter slip-hi × k_hi ≤ 8 (not counted) | 9.025 | 8 | -1.025 | FAIL (over 8 above k = 1.4061) |
| clamp × k_hi ≤ 10 | 10.000 | 10 | 0.000 | PASS |

Note: even static holding of 2 kg at k = 1.0 slips the existing limiter, by 0.0008 N·m.

### 3.5 Required limiter band for the new need

Rules: low slip ≥ 1.05 × need / k_lo; slip-hi = low × 1.1053; back-driven slip = low × 1.2247; felt = joint × k.

| item | formula | value | limit | result |
|---|---|---|---|---|
| required low slip (joint) | margin × need / k_lo | 8.458 N·m | — | — |
| required slip-hi (joint) | low × ratio | 9.349 N·m | — | — |
| required back-driven slip / clamp (joint) | low × spread | 10.359 N·m | existing clamp 6.304 | above existing clamp |
| fixed: felt slip-hi at k_hi | slip-hi × k_hi | 14.829 N·m | 10 (reference 8: FAIL) | FAIL |
| fixed: felt back-driven at k_hi | clamp × k_hi | 16.431 N·m | 10 | FAIL |
| fixed: span needed | k_hi/k_lo | 1.5862 | — | — |
| fixed: span allowed, slip-hi term | cap/(margin·need·ratio) | 1.0696 (10) / 0.8557 (reference 8) | — | FAIL |
| fixed: span allowed, back-driven term (FC #15) | cap/(margin·need·spread) | 0.9654 (10) / 0.7723 (reference 8) | — | FAIL |
| fixed: governing allowed span at 10 N·m | smaller of the two | 0.9654 | needed 1.5862 | FAIL |
| fixed: largest k_hi with k_lo = 1.0 | k_lo × allowed span | slip-hi 1.0696 / back-driven 0.9654 (10); slip-hi 0.8557 (reference 8) | — | back-driven term is below 1.0 at 10 N·m: no lever range works |
| fixed: smallest k_lo with k_hi kept | k_hi / allowed span | slip-hi 1.4829 / back-driven 1.6431 (10); slip-hi 1.8537 (reference 8) | — | — |
| fixed: largest need that fits full range | cap/(margin·ratio·span) | 5.432 (10) / 4.346 (reference 8) N·m | — | — |
| per-k set: felt slip-hi | margin × need × ratio | 9.349 N·m | 10 (reference 8: FAIL) | PASS |
| per-k set: felt back-driven | margin × need × spread | 10.359 N·m | 10 | FAIL |
| guard band case | true k = 0.9529 | low slip 8.877 N·m; fixed felt slip-hi 15.562 N·m | — | worse than k = 1.0 |

**Per-k limiter: sensitivity to lever accuracy (FC round-1 #17)**

The limiter is set from the measured lever k_m. If the true lever is k_m + Δk, the felt slip-hi is 9.349 × (k_m + Δk)/k_m N·m. Lever accuracy is an unsourced placeholder (s ±3.0 mm, d ±0.5 mm) and is a **must-be-verified requirement**.

| quantity | value |
|---|---|
| allowed relative lever error to stay ≤ 10 N·m | Δk/k ≤ 0.0696 |
| allowed Δk at k = 1.0 / at k_hi | 0.0696 / 0.1105 |
| FC example Δk 0.0706: felt slip-hi at k = 1.0 / at k_hi | 10.009 / 9.765 N·m (over 10 at k = 1.0) |
| against the 8 N·m reference | already over at Δk = 0 (allowed relative error -0.1443) |
| back-driven felt at Δk = 0 | 10.359 N·m, already over 10 (device + rotor definition) |

What would make each pass (bisection in the script, other inputs at base):

| target | largest assist | largest payload (kg) |
|---|---|---|
| need ≤ 10 N·m (governing) | 0.6207 | 2.698 |
| need ≤ 8 N·m (reference) | 0.4965 | 1.980 |
| fixed full-range limiter, slip-hi ≤ 8 N·m (reference) | 0.2697 | — |
| fixed full-range limiter at 10 N·m (slip-hi and back-driven) | 0.3043 | 0.868 |
| per-k set limiter, slip-hi ≤ 8 N·m (reference) | 0.4279 | — |
| per-k set limiter at 10 N·m (slip-hi and back-driven) | 0.4827 | 1.900 |

### 3.6 Drive: gear chain, torque, speed, power

| quantity | formula | value | spec / SF |
|---|---|---|---|
| gear chain | N = N_pl × N_cap, η = η_pl × η_cap | 30, 0.855 | must verify η |
| joint peak torque (drive output) | need / k_lo | 8.056 N·m | spec ≥ 12.084 N·m at SF 1.5 |
| joint continuous torque | hold / k_lo | 5.149 N·m | — |
| firmware joint cap | 10 / k | 10.000 N·m at k = 1.0, 6.304 N·m at k_hi | above the joint clamp 6.304 N·m for every k below 1.5862 (1.2690 for the 8/k variant); the clamp binds below those k |
| joint speed | k_hi × ω | 285.5 deg/s | — |
| capstan input speed | × N_cap | 237.9 rpm | — |
| motor speed | × N | 1427.6 rpm | spec ≥ 1713.1 rpm at SF 1.2 |
| motor peak torque | T_j/(Nη) + J_rot·α_j·N | 0.3182 N·m | spec ≥ 0.4773 N·m; Rev C spec 1.00 gives SF 3.143 → PASS |
| motor continuous torque | T_cont/(Nη) | 0.2007 N·m | spec ≥ 0.3011 N·m at 40 °C (≥ 0.3266 N·m rated at 25 °C); Rev C spec derated 0.3227 → SF 1.608 PASS |
| peak / continuous current | T_m / Kt | 3.182 / 2.007 A | driver must verify |
| speed available, empty pack, hot winding | (V_min − I·R_hot)/Ke | 1461.3 rpm (R_hot 0.8476 Ω, V_min 18.0 V) | SF 1.0236 → FAIL |
| output power, peak | need × ω | 25.31 W | motor mech. spec ≥ 44.40 W (÷η, × SF 1.5) |
| electrical input, peak | P_out/η + I²R_hot | 38.18 W | — |
| jam: motor stall at joint | Tm_pk × N × η | 25.65 N·m | > required slip-hi 9.349 → PASS (the limiter is the ceiling) |

### 3.7 Joint output shaft (solid, torsion)

Design torque T = max(10 N·m / k_lo, required back-driven slip, existing clamp) = **10.359 N·m**. d = (16·T·SF·Kts / (π·τ_y))^(1/3), τ_y = 0.577·Sy, SF = 3.0, Kts = 2.0. Required Ø rounded up to whole mm. Torsion only. Every yield below is UNVERIFIED and must be verified against the datasheet or standard.

| material and yield basis | Sy (MPa) | d required (mm) | d spec (mm) | τ at d spec with Kts (MPa) | SF at d spec | SF at the carried Ø (Rev A) | result at the carried Ø |
|---|---|---|---|---|---|---|---|
| steel, yield UNVERIFIED placeholder | 250 | 12.995 | 13 | 48.03 | 3.004 | 3.004 (Ø 13 mm) | PASS |
| aluminium, minimum-yield basis (FC cites 6061-T6; UNVERIFIED by me) | 241 | 13.155 | 14 | 38.45 | 3.616 | 2.895 (Ø 13 mm) | FAIL |
| aluminium, typical yield (labeled alternative, Rev A basis) | 276 | 12.573 | 13 | 48.03 | 3.316 | 3.316 (Ø 13 mm) | not counted |

Steel (FC #22): SF 3.0035 against the limit 3.0 is a margin of 0.0035, within rounding of the limit. The yield that would just hold Ø 13 mm is 249.70 MPa against the 250 MPa placeholder, so a yield lower by 0.30 MPa would fail. Aluminium (FC #23): on the 241 MPa minimum basis the required Ø is 13.155 mm, above the carried 13 mm, so the carried shaft gives SF 2.895 (FAIL against 3.0); Ø 14 mm gives SF 3.616, but that larger shaft is not yet in the mass budget (§4). FC reported Ø 13.149 mm and SF 2.899; the script gives 13.155 mm and 2.895. The small difference is unresolved (FC's inputs are not in the room); the verdict is the same.


Torsion only for the shaft: combined bending from link and cable loads, fatigue, and bearing seats are not computed (§8).

### 3.8 Sensitivity sweeps (other inputs at base)

**payload (kg)**

| value | need arm (N·m) | joint need k_lo (N·m) | profile need (N·m) | per-k felt slip-hi (N·m) | fixed felt slip-hi k_hi (N·m) | motor torque SF | motor speed SF | power (W) | steel shaft (mm) | Al shaft (mm) | Al SF at carried Ø | flips vs base |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.00 | 2.485 | 2.485 | 2.458 | 2.884 | 4.575 | 9.896 | 1.147 | 7.81 | 13 | 14 | 2.999 | existing limiter low slip >= joint need at k_lo: FAIL->PASS; existing clamp >= joint need at k_lo: FAIL->PASS; existing limiter low slip >= static hold at k_lo: FAIL->PASS; fixed limiter, full range, slip-hi x k_hi <= 10 N*m cap: FAIL->PASS; fixed limiter, full range, back-driven clamp x k_hi <= 10 N*m cap: FAIL->PASS; per-k set limiter, back-driven felt <= 10 N*m cap: FAIL->PASS |
| 0.50 | 3.878 | 3.878 | 3.837 | 4.500 | 7.139 | 6.438 | 1.116 | 12.18 | 13 | 14 | 2.999 | existing limiter low slip >= joint need at k_lo: FAIL->PASS; existing clamp >= joint need at k_lo: FAIL->PASS; existing limiter low slip >= static hold at k_lo: FAIL->PASS; fixed limiter, full range, slip-hi x k_hi <= 10 N*m cap: FAIL->PASS; fixed limiter, full range, back-driven clamp x k_hi <= 10 N*m cap: FAIL->PASS; per-k set limiter, back-driven felt <= 10 N*m cap: FAIL->PASS |
| 1.00 | 5.271 | 5.271 | 5.216 | 6.117 | 9.702 | 4.770 | 1.085 | 16.56 | 13 | 14 | 2.999 | existing clamp >= joint need at k_lo: FAIL->PASS; existing limiter low slip >= static hold at k_lo: FAIL->PASS; fixed limiter, full range, slip-hi x k_hi <= 10 N*m cap: FAIL->PASS; per-k set limiter, back-driven felt <= 10 N*m cap: FAIL->PASS |
| 1.50 | 6.663 | 6.663 | 6.594 | 7.733 | 12.266 | 3.789 | 1.054 | 20.93 | 13 | 14 | 2.999 | existing limiter low slip >= static hold at k_lo: FAIL->PASS; per-k set limiter, back-driven felt <= 10 N*m cap: FAIL->PASS |
| 2.00 | 8.056 | 8.056 | 7.973 | 9.349 | 14.829 | 3.143 | 1.024 | 25.31 | 13 | 14 | 2.895 | none |
| 2.50 | 9.448 | 9.448 | 9.352 | 10.965 | 17.393 | 2.685 | 0.993 | 29.68 | 14 | 14 | 2.469 | per-k set limiter, slip-hi felt <= 10 N*m cap: PASS->FAIL; motor continuous SF >= 1.5 at 40 C (Rev C spec 0.35 N*m): PASS->FAIL |
| 3.00 | 10.841 | 10.841 | 10.731 | 12.581 | 19.957 | 2.343 | 0.962 | 34.06 | 15 | 15 | 2.152 | need <= 10 N*m cap (any k): PASS->FAIL; per-k set limiter, slip-hi felt <= 10 N*m cap: PASS->FAIL; motor continuous SF >= 1.5 at 40 C (Rev C spec 0.35 N*m): PASS->FAIL |

**assist fraction**

| value | need arm (N·m) | joint need k_lo (N·m) | profile need (N·m) | per-k felt slip-hi (N·m) | fixed felt slip-hi k_hi (N·m) | motor torque SF | motor speed SF | power (W) | steel shaft (mm) | Al shaft (mm) | Al SF at carried Ø | flips vs base |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.30 | 4.833 | 4.833 | 4.784 | 5.609 | 8.898 | 5.192 | 1.095 | 15.18 | 13 | 14 | 2.999 | existing limiter low slip >= joint need at k_lo: FAIL->PASS; existing clamp >= joint need at k_lo: FAIL->PASS; existing limiter low slip >= static hold at k_lo: FAIL->PASS; fixed limiter, full range, slip-hi x k_hi <= 10 N*m cap: FAIL->PASS; fixed limiter, full range, back-driven clamp x k_hi <= 10 N*m cap: FAIL->PASS; per-k set limiter, back-driven felt <= 10 N*m cap: FAIL->PASS |
| 0.40 | 6.445 | 6.445 | 6.378 | 7.479 | 11.864 | 3.915 | 1.059 | 20.25 | 13 | 14 | 2.999 | existing limiter low slip >= static hold at k_lo: FAIL->PASS; per-k set limiter, back-driven felt <= 10 N*m cap: FAIL->PASS |
| 0.50 | 8.056 | 8.056 | 7.973 | 9.349 | 14.829 | 3.143 | 1.024 | 25.31 | 13 | 14 | 2.895 | none |
| 0.60 | 9.667 | 9.667 | 9.568 | 11.219 | 17.795 | 2.624 | 0.988 | 30.37 | 14 | 14 | 2.413 | per-k set limiter, slip-hi felt <= 10 N*m cap: PASS->FAIL; motor continuous SF >= 1.5 at 40 C (Rev C spec 0.35 N*m): PASS->FAIL |
| 0.70 | 11.278 | 11.278 | 11.162 | 13.088 | 20.761 | 2.253 | 0.952 | 35.43 | 15 | 15 | 2.068 | need <= 10 N*m cap (any k): PASS->FAIL; per-k set limiter, slip-hi felt <= 10 N*m cap: PASS->FAIL; motor continuous SF >= 1.5 at 40 C (Rev C spec 0.35 N*m): PASS->FAIL |

**lever k_lo**

| value | need arm (N·m) | joint need k_lo (N·m) | profile need (N·m) | per-k felt slip-hi (N·m) | fixed felt slip-hi k_hi (N·m) | motor torque SF | motor speed SF | power (W) | steel shaft (mm) | Al shaft (mm) | Al SF at carried Ø | flips vs base |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.4138 | 8.056 | 19.468 | 7.973 | 9.349 | 35.837 | 1.310 | 0.771 | 25.31 | 18 | 18 | 1.198 | motor peak torque SF >= 1.5 (Rev C spec 1.0 N*m): PASS->FAIL; motor continuous SF >= 1.5 at 40 C (Rev C spec 0.35 N*m): PASS->FAIL |
| 0.6000 | 8.056 | 13.426 | 7.973 | 9.349 | 24.716 | 1.895 | 0.905 | 25.31 | 16 | 16 | 1.737 | motor continuous SF >= 1.5 at 40 C (Rev C spec 0.35 N*m): PASS->FAIL |
| 0.8000 | 8.056 | 10.070 | 7.973 | 9.349 | 18.537 | 2.521 | 0.979 | 25.31 | 14 | 15 | 2.316 | motor continuous SF >= 1.5 at 40 C (Rev C spec 0.35 N*m): PASS->FAIL |
| 0.9529 | 8.056 | 8.454 | 7.973 | 9.349 | 15.562 | 2.996 | 1.015 | 25.31 | 14 | 14 | 2.759 | none |
| 1.0000 | 8.056 | 8.056 | 7.973 | 9.349 | 14.829 | 3.143 | 1.024 | 25.31 | 13 | 14 | 2.895 | none |
| 1.1000 | 8.056 | 7.323 | 7.973 | 9.349 | 13.481 | 3.452 | 1.040 | 25.31 | 13 | 13 | 3.185 | existing limiter low slip >= static hold at k_lo: FAIL->PASS; shaft (Al, 241 MPa min-yield basis, at carried 13 mm) SF >= 3 on torsional yield: FAIL->PASS |
| 1.2000 | 8.056 | 6.713 | 7.973 | 9.349 | 12.358 | 3.761 | 1.053 | 25.31 | 13 | 13 | 3.475 | existing limiter low slip >= static hold at k_lo: FAIL->PASS; shaft (Al, 241 MPa min-yield basis, at carried 13 mm) SF >= 3 on torsional yield: FAIL->PASS |
| 1.3000 | 8.056 | 6.197 | 7.973 | 9.349 | 11.407 | 4.069 | 1.065 | 25.31 | 12 | 13 | 3.764 | existing clamp >= joint need at k_lo: FAIL->PASS; existing limiter low slip >= static hold at k_lo: FAIL->PASS; shaft (Al, 241 MPa min-yield basis, at carried 13 mm) SF >= 3 on torsional yield: FAIL->PASS |

**peak speed (deg/s)**

| value | need arm (N·m) | joint need k_lo (N·m) | profile need (N·m) | per-k felt slip-hi (N·m) | fixed felt slip-hi k_hi (N·m) | motor torque SF | motor speed SF | power (W) | steel shaft (mm) | Al shaft (mm) | Al SF at carried Ø | flips vs base |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 120.00 | 8.056 | 8.056 | 8.056 | 9.349 | 14.829 | 3.143 | 1.535 | 16.87 | 13 | 14 | 2.895 | motor speed SF >= 1.2 at k_hi, empty pack, hot winding: FAIL->PASS |
| 150.00 | 8.056 | 8.056 | 8.055 | 9.349 | 14.829 | 3.143 | 1.228 | 21.09 | 13 | 14 | 2.895 | motor speed SF >= 1.2 at k_hi, empty pack, hot winding: FAIL->PASS |
| 180.00 | 8.056 | 8.056 | 7.973 | 9.349 | 14.829 | 3.143 | 1.024 | 25.31 | 13 | 14 | 2.895 | none |
| 210.00 | 8.056 | 8.056 | 7.483 | 9.349 | 14.829 | 3.143 | 0.877 | 29.53 | 13 | 14 | 2.895 | none |
| 240.00 | 8.056 | 8.056 | 6.510 | 9.349 | 14.829 | 3.143 | 0.768 | 33.74 | 13 | 14 | 2.895 | none |

**peak accel (deg/s²)**

| value | need arm (N·m) | joint need k_lo (N·m) | profile need (N·m) | per-k felt slip-hi (N·m) | fixed felt slip-hi k_hi (N·m) | motor torque SF | motor speed SF | power (W) | steel shaft (mm) | Al shaft (mm) | Al SF at carried Ø | flips vs base |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 500.00 | 6.602 | 6.602 | 5.089 | 7.662 | 12.154 | 3.854 | 1.057 | 20.74 | 13 | 14 | 2.999 | per-k set limiter, back-driven felt <= 10 N*m cap: FAIL->PASS |
| 750.00 | 7.329 | 7.329 | 6.840 | 8.505 | 13.491 | 3.462 | 1.040 | 23.02 | 13 | 14 | 2.999 | per-k set limiter, back-driven felt <= 10 N*m cap: FAIL->PASS |
| 1000.00 | 8.056 | 8.056 | 7.973 | 9.349 | 14.829 | 3.143 | 1.024 | 25.31 | 13 | 14 | 2.895 | none |
| 1250.00 | 8.782 | 8.782 | 8.782 | 10.192 | 16.167 | 2.877 | 1.007 | 27.59 | 14 | 14 | 2.656 | per-k set limiter, slip-hi felt <= 10 N*m cap: PASS->FAIL |
| 1500.00 | 9.509 | 9.509 | 9.509 | 11.036 | 17.505 | 2.653 | 0.990 | 29.87 | 14 | 14 | 2.453 | per-k set limiter, slip-hi felt <= 10 N*m cap: PASS->FAIL |

**governing cap (N·m)**

| value | need arm (N·m) | joint need k_lo (N·m) | profile need (N·m) | per-k felt slip-hi (N·m) | fixed felt slip-hi k_hi (N·m) | motor torque SF | motor speed SF | power (W) | steel shaft (mm) | Al shaft (mm) | Al SF at carried Ø | flips vs base |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 8.00 | 8.056 | 8.056 | 7.973 | 9.349 | 14.829 | 3.143 | 1.024 | 25.31 | 13 | 14 | 2.895 | need <= 10 N*m cap (any k): PASS->FAIL; existing limiter high slip x k_hi <= 10 N*m cap: PASS->FAIL; existing clamp x k_hi <= 10 N*m cap: PASS->FAIL; per-k set limiter, slip-hi felt <= 10 N*m cap: PASS->FAIL |
| 10.00 | 8.056 | 8.056 | 7.973 | 9.349 | 14.829 | 3.143 | 1.024 | 25.31 | 13 | 14 | 2.895 | none |

**b_h (N·m·s/rad)**

| value | need arm (N·m) | joint need k_lo (N·m) | profile need (N·m) | per-k felt slip-hi (N·m) | fixed felt slip-hi k_hi (N·m) | motor torque SF | motor speed SF | power (W) | steel shaft (mm) | Al shaft (mm) | Al SF at carried Ø | flips vs base |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.00 | 8.056 | 8.056 | 7.973 | 9.349 | 14.829 | 3.143 | 1.024 | 25.31 | 13 | 14 | 2.895 | none |
| 0.10 | 8.213 | 8.213 | 8.047 | 9.531 | 15.119 | 3.083 | 1.020 | 25.80 | 14 | 14 | 2.840 | none |
| 0.50 | 8.841 | 8.841 | 8.369 | 10.260 | 16.275 | 2.867 | 1.006 | 27.78 | 14 | 14 | 2.638 | per-k set limiter, slip-hi felt <= 10 N*m cap: PASS->FAIL |

**body mass (kg)**

| value | need arm (N·m) | joint need k_lo (N·m) | profile need (N·m) | per-k felt slip-hi (N·m) | fixed felt slip-hi k_hi (N·m) | motor torque SF | motor speed SF | power (W) | steel shaft (mm) | Al shaft (mm) | Al SF at carried Ø | flips vs base |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 60.00 | 7.509 | 7.509 | 7.432 | 8.714 | 13.823 | 3.368 | 1.036 | 23.59 | 13 | 14 | 2.999 | existing limiter low slip >= static hold at k_lo: FAIL->PASS; per-k set limiter, back-driven felt <= 10 N*m cap: FAIL->PASS |
| 80.00 | 8.056 | 8.056 | 7.973 | 9.349 | 14.829 | 3.143 | 1.024 | 25.31 | 13 | 14 | 2.895 | none |
| 100.00 | 8.602 | 8.602 | 8.514 | 9.983 | 15.836 | 2.945 | 1.012 | 27.03 | 14 | 14 | 2.711 | motor continuous SF >= 1.5 at 40 C (Rev C spec 0.35 N*m): PASS->FAIL |

**limiter margin**

| value | need arm (N·m) | joint need k_lo (N·m) | profile need (N·m) | per-k felt slip-hi (N·m) | fixed felt slip-hi k_hi (N·m) | motor torque SF | motor speed SF | power (W) | steel shaft (mm) | Al shaft (mm) | Al SF at carried Ø | flips vs base |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1.00 | 8.056 | 8.056 | 7.973 | 8.904 | 14.123 | 3.143 | 1.024 | 25.31 | 13 | 14 | 2.999 | per-k set limiter, back-driven felt <= 10 N*m cap: FAIL->PASS |
| 1.05 | 8.056 | 8.056 | 7.973 | 9.349 | 14.829 | 3.143 | 1.024 | 25.31 | 13 | 14 | 2.895 | none |
| 1.10 | 8.056 | 8.056 | 7.973 | 9.794 | 15.536 | 3.143 | 1.024 | 25.31 | 14 | 14 | 2.764 | none |

**steel Sy (MPa)**

| value | need arm (N·m) | joint need k_lo (N·m) | profile need (N·m) | per-k felt slip-hi (N·m) | fixed felt slip-hi k_hi (N·m) | motor torque SF | motor speed SF | power (W) | steel shaft (mm) | Al shaft (mm) | Al SF at carried Ø | flips vs base |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 200.00 | 8.056 | 8.056 | 7.973 | 9.349 | 14.829 | 3.143 | 1.024 | 25.31 | 14 | 14 | 2.895 | none |
| 250.00 | 8.056 | 8.056 | 7.973 | 9.349 | 14.829 | 3.143 | 1.024 | 25.31 | 13 | 14 | 2.895 | none |
| 350.00 | 8.056 | 8.056 | 7.973 | 9.349 | 14.829 | 3.143 | 1.024 | 25.31 | 12 | 14 | 2.895 | none |

**Al Sy (MPa)**

| value | need arm (N·m) | joint need k_lo (N·m) | profile need (N·m) | per-k felt slip-hi (N·m) | fixed felt slip-hi k_hi (N·m) | motor torque SF | motor speed SF | power (W) | steel shaft (mm) | Al shaft (mm) | Al SF at carried Ø | flips vs base |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 241.00 | 8.056 | 8.056 | 7.973 | 9.349 | 14.829 | 3.143 | 1.024 | 25.31 | 13 | 14 | 2.895 | none |
| 276.00 | 8.056 | 8.056 | 7.973 | 9.349 | 14.829 | 3.143 | 1.024 | 25.31 | 13 | 13 | 3.316 | shaft (Al, 241 MPa min-yield basis, at carried 13 mm) SF >= 3 on torsional yield: FAIL->PASS |

**motor peak spec (N·m)**

| value | need arm (N·m) | joint need k_lo (N·m) | profile need (N·m) | per-k felt slip-hi (N·m) | fixed felt slip-hi k_hi (N·m) | motor torque SF | motor speed SF | power (W) | steel shaft (mm) | Al shaft (mm) | Al SF at carried Ø | flips vs base |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.80 | 8.056 | 8.056 | 7.973 | 9.349 | 14.829 | 2.514 | 1.024 | 25.31 | 13 | 14 | 2.895 | none |
| 1.00 | 8.056 | 8.056 | 7.973 | 9.349 | 14.829 | 3.143 | 1.024 | 25.31 | 13 | 14 | 2.895 | none |
| 1.20 | 8.056 | 8.056 | 7.973 | 9.349 | 14.829 | 3.771 | 1.024 | 25.31 | 13 | 14 | 2.895 | none |

**Kts**

| value | need arm (N·m) | joint need k_lo (N·m) | profile need (N·m) | per-k felt slip-hi (N·m) | fixed felt slip-hi k_hi (N·m) | motor torque SF | motor speed SF | power (W) | steel shaft (mm) | Al shaft (mm) | Al SF at carried Ø | flips vs base |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1.00 | 8.056 | 8.056 | 7.973 | 9.349 | 14.829 | 3.143 | 1.024 | 25.31 | 11 | 11 | 5.791 | shaft (Al, 241 MPa min-yield basis, at carried 13 mm) SF >= 3 on torsional yield: FAIL->PASS |
| 2.00 | 8.056 | 8.056 | 7.973 | 9.349 | 14.829 | 3.143 | 1.024 | 25.31 | 13 | 14 | 2.895 | none |
| 3.00 | 8.056 | 8.056 | 7.973 | 9.349 | 14.829 | 3.143 | 1.024 | 25.31 | 15 | 16 | 1.930 | none |

**lossless lever (A13)**

| value | need arm (N·m) | joint need k_lo (N·m) | profile need (N·m) | per-k felt slip-hi (N·m) | fixed felt slip-hi k_hi (N·m) | motor torque SF | motor speed SF | power (W) | steel shaft (mm) | Al shaft (mm) | Al SF at carried Ø | flips vs base |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| True | 8.056 | 8.056 | 7.973 | 9.349 | 14.829 | 3.143 | 1.024 | 25.31 | 13 | 14 | 2.895 | none |
| False | 8.056 | 8.056 | 7.973 | 9.349 | 14.829 | 3.158 | 1.625 | 25.31 | 13 | 14 | 2.895 | motor speed SF >= 1.2 at k_hi, empty pack, hot winding: FAIL->PASS |

**cell min (V)**

| value | need arm (N·m) | joint need k_lo (N·m) | profile need (N·m) | per-k felt slip-hi (N·m) | fixed felt slip-hi k_hi (N·m) | motor torque SF | motor speed SF | power (W) | steel shaft (mm) | Al shaft (mm) | Al SF at carried Ø | flips vs base |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 3.00 | 8.056 | 8.056 | 7.973 | 9.349 | 14.829 | 3.143 | 1.024 | 25.31 | 13 | 14 | 2.895 | none |
| 3.30 | 8.056 | 8.056 | 7.973 | 9.349 | 14.829 | 3.143 | 1.144 | 25.31 | 13 | 14 | 2.895 | none |
| 3.60 | 8.056 | 8.056 | 7.973 | 9.349 | 14.829 | 3.143 | 1.264 | 25.31 | 13 | 14 | 2.895 | motor speed SF >= 1.2 at k_hi, empty pack, hot winding: FAIL->PASS |

Pass → fail flips (generated from the sweep tables above; fail → pass flips are in the 'flips vs base' column):

- payload (kg): 2.5: per-k set limiter, slip-hi felt <= 10 N*m cap; 2.5: motor continuous SF >= 1.5 at 40 C (Rev C spec 0.35 N*m); 3.0: need <= 10 N*m cap (any k); 3.0: per-k set limiter, slip-hi felt <= 10 N*m cap; 3.0: motor continuous SF >= 1.5 at 40 C (Rev C spec 0.35 N*m)
- assist fraction: 0.6: per-k set limiter, slip-hi felt <= 10 N*m cap; 0.6: motor continuous SF >= 1.5 at 40 C (Rev C spec 0.35 N*m); 0.7: need <= 10 N*m cap (any k); 0.7: per-k set limiter, slip-hi felt <= 10 N*m cap; 0.7: motor continuous SF >= 1.5 at 40 C (Rev C spec 0.35 N*m)
- lever k_lo: 0.4138: motor peak torque SF >= 1.5 (Rev C spec 1.0 N*m); 0.4138: motor continuous SF >= 1.5 at 40 C (Rev C spec 0.35 N*m); 0.6: motor continuous SF >= 1.5 at 40 C (Rev C spec 0.35 N*m); 0.8: motor continuous SF >= 1.5 at 40 C (Rev C spec 0.35 N*m)
- peak accel (deg/s²): 1250: per-k set limiter, slip-hi felt <= 10 N*m cap; 1500: per-k set limiter, slip-hi felt <= 10 N*m cap
- governing cap (N·m): 8.0: need <= 10 N*m cap (any k); 8.0: existing limiter high slip x k_hi <= 10 N*m cap; 8.0: existing clamp x k_hi <= 10 N*m cap; 8.0: per-k set limiter, slip-hi felt <= 10 N*m cap
- b_h (N·m·s/rad): 0.5: per-k set limiter, slip-hi felt <= 10 N*m cap
- body mass (kg): 100: motor continuous SF >= 1.5 at 40 C (Rev C spec 0.35 N*m)

In the governing-cap sweep the check names keep their '10 N*m' wording but use the swept cap value.

### 3.9 Cuff force and cuff pressure (FC round-1 #29)

F = T / lever arm. The sources do not define which lever arm applies, so both are shown: the 100 mm placeholder axis (the basis of the 10 / 8 N·m caps) and the 141.3 mm rail stop on s (Rev C/Rev U geometry). The caps have no source and there is no pressure limit in this package, so nothing in this table is a pass/fail.

| torque (N·m) | force at lever arm 100 mm (N) | force at 141.3 mm (N) | pressure at 100 mm (kPa) | pressure at 141.3 mm (kPa) |
|---|---|---|---|---|
| 10 (governing cap) | 100.0 | 70.8 | 16.7 | 11.8 |
| 8 (reference) | 80.0 | 56.6 | 13.3 | 9.4 |
| 8.056 (device + rotor need) | 80.6 | 57.0 | 13.4 | 9.5 |

Pressure = F / A_eff, A_eff = cuff length × 2 × forearm radius × contact fraction = 0.15 m × 2 × 0.040 m × 0.50 = 60 cm². **The contact fraction is an UNSOURCED assumption** (A26). Sweep of the contact fraction at the 10 N·m cap:

| contact fraction | pressure at 100 mm (kPa) | pressure at 141.3 mm (kPa) |
|---|---|---|
| 0.25 | 33.3 | 23.6 |
| 0.50 | 16.7 | 11.8 |
| 1.00 | 8.3 | 5.9 |

Researchy's cuff-pressure sourcing is unverified and queued for FC; it is not used here. Whether these pressures are acceptable is not computed.

## 4 Parts and BOM (required specs only)

| item | qty | required specs | candidate type / family | material / process | confidence |
|---|---|---|---|---|---|
| motor | 1 | peak ≥ 0.4773 N·m, cont. ≥ 0.3266 N·m rated at 25 °C, speed ≥ 1713.1 rpm at 18.0 V with Kt ≤ 0.0820 N·m/A, rotor J ≤ 5.0×10⁻⁶ kg·m², winding ≥ 125 °C | brushless, low-cogging | — | must be verified against datasheet |
| planetary stage | 1 | ratio 6, η ≥ 0.90, output rating ≥ required slip-hi / (N_cap·η_cap) = 1.968 N·m | planetary gearhead | steel gears | must be verified against datasheet |
| capstan drive | 1 | ratio 5, η ≥ 0.95 | cable capstan | steel rope, Al drum | must be verified against datasheet |
| slip limiter | 1 | low slip 8.458 N·m (k = 1.0) or per-k set, band ratio ≤ 1.1053, back-driven ≤ felt 10 N·m / k | friction or spring-wrap slip clutch | — | must be verified against datasheet |
| joint output shaft | 1 | Ø ≥ 13 mm steel (Sy ≥ 250 MPa, UNVERIFIED) or Ø ≥ 14 mm Al (Sy ≥ 241 MPa minimum basis, UNVERIFIED), T design 10.359 N·m, torsion only | solid shaft with flat/key | machined | must be verified against datasheet (material cert) |
| joint encoder + torque sense | 1 | measures joint angle, speed and torque for the firmware cap 10/k | absolute encoder + strain-gauge torque sense | — | must be verified against datasheet |
| motor driver | 1 | peak ≥ 3.182 A, cont. ≥ 2.007 A, bus 18.0 V minimum, STO input | BLDC servo driver | — | must be verified against datasheet |
| forearm interface (P+R rail) | 1 | lever range k 1.0–1.5862, lever measurement s ±3.0 mm, d ±0.5 mm | ball-guide rail + carriage + link | Al link | must be verified against datasheet |
| cuffs and straps | 2 | clearance ≥ 10 mm through ROM | shell cuffs | polymer shell | must be verified against datasheet |
| hard stops | 2 | angle WC ≤ 1.0 deg | steel stop pin | steel pin in Al | known standard (pin), geometry from Rev C |
| e-stop + STO wiring | 1 | removes drive torque in hardware | latching e-stop | — | must be verified against datasheet |

Arm-borne mass (Rev C budget, carried): 1.258 kg vs 1.5 kg limit, margin 0.242 kg → PASS. **The 1.5 kg limit is an unsourced placeholder** (A23). The sum does not include: the larger slip limiter required by §3.5, the larger joint shaft (Ø 14 mm Al or Ø 13 mm steel versus the Rev C shaft), and a planetary stage rated to the §4 output rating if the Rev C stage is smaller. I have not invented masses for these; they are listed in §8. Rough cost (estimate, Rev C items): 1520 USD.

| mass item | kg |
|---|---|
| motor | 0.150 |
| gearbox | 0.120 |
| capstan_joint | 0.150 |
| link_upper | 0.099 |
| link_fore | 0.099 |
| cuffs | 0.300 |
| rail_carriage_pivot | 0.100 |
| clutch | 0.060 |
| encoder_ft | 0.050 |
| drive_emg_amp | 0.080 |
| cabling | 0.050 |

## 5 Interfaces and dimensions

| interface | datum | fit / tolerance | stack-up | result |
|---|---|---|---|---|
| joint shaft in bearings | joint axis A | clearance/transition fit class to be chosen; numeric limits must be verified against the ISO 286 table | — | not computed |
| hard stop | joint axis A, stop face | Rev C tolerances (4 items) | WC 0.1825 mm / RSS 0.1143 mm → 0.5228 / 0.3273 deg at r 20 mm | SF 1.913 → PASS |
| lever measurement at k = 1.0 (s = d = 100 mm), NOT independent | elbow axis landmark, device axis | s ±3.0, d ±0.5 mm (assumed) | Δk WC 0.0352 / RSS 0.0304 vs guard 0.0471 | PASS (circular: assumed error bounds against a guard band from the same assumption) |
| forearm cuff vs upper cuff | upper-arm axis | Rev C geometry | min clearance 31.79 mm at 117.0 deg; static (at 5 deg) 155.83 mm | margin 21.79 mm → PASS |

Lever stack, what it does and does not cover (FC round-1 #25). The check above is not independent: the error bounds s ±3.0 mm and d ±0.5 mm are assumptions, and the guard band 0.0471 comes from the same assumption set. It is valid only at s = d = 100 mm (k = 1.0), which is below the 141.3 mm rail stop, so that point cannot occur on the real rail. The same worst-case formula at other points:

| point | worst-case Δk (absolute) | allowed Δk for per-k slip-hi ≤ cap (§3.5) | within |
|---|---|---|---|
| s = d = 100 mm, k = 1.0 (Rev A case) | 0.0352 | 0.0696 | PASS |
| s = 141.3 mm (stop), k = 1.0 | 0.0249 | 0.0696 | PASS |
| s = 141.3 mm (stop), k = 1.5862 | 0.0428 | 0.1105 | PASS |
| s = 100 mm, k = 1.5862 | 0.0606 | 0.1105 | PASS |

It does not cover: the real instrument and landmark error (no instrument chosen), carriage or rail play, soft-tissue shift, or any measured lever accuracy. These stay assumptions until measured (§8). Clearance below is carried from Rev C (FC round-1 #26), not recomputed for the new loads.

Clearance through ROM (1251 points over 5–130 deg in the script; every 25 deg shown):

| θ (deg) | clearance (mm) |
|---|---|
| 5 | 155.83 |
| 30 | 130.59 |
| 55 | 99.97 |
| 80 | 66.49 |
| 105 | 37.16 |
| 130 | 37.99 |

## 6 Assembly order and bench test plan (fixture only, no people)

Assembly: (1) shaft and bearings into joint housing; (2) capstan drum on shaft; (3) slip limiter set and marked; (4) planetary + motor; (5) capstan rope at pretension; (6) encoder and torque sense; (7) hard stops; (8) link, rail, carriage; (9) cuffs on a rigid fixture arm with adjustable s; (10) driver, e-stop, STO wiring.

| test | setup | pass | fail |
|---|---|---|---|
| T1 limiter low slip | locked output, ramp torque | no slip below 8.458 N·m joint (or per-k setting) | slip below it |
| T2 limiter slip-hi | as T1 | slips at ≤ 9.349 N·m joint | no slip by then |
| T3 back-driven slip | drive output by hand-torque fixture | slips at ≤ 6.304 N·m joint at k_hi setting (≤ 10 N·m felt) | above it |
| T4 drive peak torque | locked output, firmware cap off on bench | ≥ 8.056 N·m joint for 1 s | below it |
| T5 continuous | fixture arm horizontal, 2 kg, 40 °C chamber | holds 5.149 N·m joint without winding over 125 °C | over limit |
| T6 speed | unloaded fixture, empty-pack voltage 18.0 V | joint ≥ 285.5 deg/s | below it (expected FAIL per §3.6) |
| T7 cuff torque cap | fixture at k = 1.0 and k = 1.5862, force at cuff | felt ≤ 10 N·m at any slip and in normal use (reference 8 N·m, not a pass criterion) | above 10 |
| T8 shaft proof | static torque 15.538 N·m (1.5 × design) | no permanent twist | twist |
| T9 clearance | rotate fixture 5–130 deg | ≥ 10 mm everywhere | below |
| T10 jam | locked joint, motor at peak command | limiter slips, joint ≤ 9.349 N·m | joint over it |
| T11 user-catch substitute (replaces 59-person B-A15) | fixture arm with relaxed-arm inertia J 0.33314 kg·m² | pass/fail numbers not computed in this rev | — |

## 7 Safety

| hazard | control | number |
|---|---|---|
| crush at elbow flexion | hard stops + cuff clearance | clearance ≥ 10 mm (min 31.79 mm) |
| over-torque at the arm | firmware cap 10/k + mechanical limiter | need 7.757 / 8.016 / 8.056 N·m (by definition) within the 10 N·m cap; fixed limiter felt up to 14.829 N·m (over); per-k back-driven felt 10.359 N·m (over, device + rotor); cuff force §3.9 |
| pinch at capstan and rail | guard covers over rope, drum and carriage | guard design not computed |
| e-stop | latching e-stop cuts drive via STO (hardware) | STO timing carried from calc_SN5; not recomputed here |
| stored energy | spring/pretension in capstan, battery pack | pack 18.0 V min; rope pretension not recomputed |
| isolation | bench supply isolated from fixture frame; no person in loop in v1 | — |
| lockout | remove pack / bench supply before changing limiter setting or lever | — |

## 8 Open risks (ranked) and handoff checklist

| rank | risk | owner |
|---|---|---|
| 1 | Assist definition and cap. The 10 N·m cap is Charlie's decision and an unsourced placeholder. Need 7.757 / 8.016 / 8.056 N·m (human-only / without rotor / device + rotor) passes it; against the 8 N·m reference the margins are 0.243 / -0.016 / -0.056 N·m and the anthropometric spread (1.260 N·m) is wider than them. Charlie picks the definition. | Charlie (decision) |
| 2 | Fixed full-range limiter infeasible at 10 N·m (needed span 1.5862 vs governing allowed 0.9654); per-k set limiter back-driven felt 10.359 N·m > 10 N·m on the device + rotor need. Needs a smaller spread than 1.2247 or margin 1.00. | Charlie / Hardware Engineer |
| 3 | Existing limiter slips at static hold of 2 kg at k = 1.0 (by 0.0008 N·m); existing clamp blocks need below k = 1.2778; firmware cap 10/k is above the clamp below k = 1.5862. | Hardware Engineer |
| 4 | Motor speed SF 1.0236 < 1.2 at k_hi with lossless-lever assumption A13; passes if A13 is wrong, at ≤ 153.5 deg/s, or Kt ≤ 0.0820. | Hardware Engineer |
| 5 | **Unsourced placeholders:** the 10 N·m cap (decision, no source) and the 8 N·m reference; cuff force 100.0 / 70.8 N and pressure (§3.9) have no limit and an assumed contact area; the 1.5 kg arm-borne limit; per-k lever accuracy (must be verified: allowed Δk 0.0696 at k = 1.0). | Charlie / Researchy / Hardware Engineer |
| 6 | Unverified material data: steel yield 250 MPa (pass by 0.0035); aluminium 241 MPa minimum basis taken from FC, not sourced by me; the carried Ø 13 mm Al shaft fails on it. | FC / Hardware Engineer |
| 7 | Mass sum 1.258 kg excludes the larger limiter, the larger shaft and a planetary stage rated to 1.968 N·m; masses not computed. | Hardware Engineer |
| 8 | Not computed (FC #26, #31): clearance for the new loads (carried from Rev C), shaft combined bending + fatigue, bearing seats and fits, limiter slip drift over 0–40 °C, guard design, STO/e-stop timing for new torques (STO), user-catch substitute pass/fail (T11), 0 °C pack, battery for the new duty. | Hardware Engineer |

Handoff checklist (every 'must be verified'):

| # | item | value used |
|---|---|---|
| 1 | segment mass fractions (Winter) | 0.016 / 0.006 |
| 2 | drivetrain efficiency | η_pl 0.90, η_cap 0.95 |
| 3 | motor peak / continuous / Kt / R / rotor J | 1.00 / 0.35 N·m, 0.10 N·m/A, 0.60 Ω, 5.0×10⁻⁶ kg·m² |
| 4 | winding temperature limit | 125 °C |
| 5 | shaft yield, steel (UNVERIFIED) / Al minimum basis (UNVERIFIED) / Al typical (alternative) | 250 / 241 / 276 MPa |
| 6 | stress concentration Kts | 2.0 |
| 7 | limiter band ratio and spread | 1.1053 / 1.2247 |
| 8 | planetary output rating | ≥ 1.968 N·m |
| 9 | driver current | 3.182 A peak |
| 10 | shaft fit limits | ISO 286 table |
| 11 | arm caps: governing / reference | 10 N·m (decision) / 8 N·m: UNSOURCED placeholders |
| 12 | arm-borne mass limit | 1.5 kg: UNSOURCED placeholder; larger limiter and shaft not in the sum |
| 13 | per-k lever accuracy | allowed Δk 0.0696 at k = 1.0: must be verified |
| 14 | cuff contact-area fraction | 0.50: UNSOURCED assumption |
| 15 | de Leva male segment parameters | as recalled, must be verified against the table |
| 16 | clearance (FC #26) and STO, T11, guarding, drift 0–40 °C, 0 °C pack (FC #31) | not computed for the new torques |
| 17 | lever measurement error | ±3.0 / ±0.5 mm |

## 9 Appendix: calc script

Full script `calc_SN5_DailyLiving_RevB.py` (renderer and numcheck are beside it in /workspace/exo/):

```python
"""SN5_DailyLiving_RevB calc script, Rev B, 2026-12-03 (Hardware Engineer). Fact Checker round-1 fixes on Rev A; this is FC round 2 of 3.
S-N5 sizing recomputed for the daily-living target (Charlie 2026-12-02 via Seren): 2 kg payload, 50 % assist,
180 deg/s, 1,000 deg/s^2, lever k = 1.0 .. k_hi (fitting rule, Charlie 2026-11-28), joint clamp 6.304 N*m, bench-only v1.
GOVERNING cuff torque cap (arm side, 100 mm placeholder axis) = 10 N*m (Charlie decision 2026-12-03 ~01:55 KST; a decision, NOT a sourced
limit). The 8 N*m figure is kept only as a reference comparison (Rev A felt cap), never counted in the pass count.
Felt-torque need is reported under three assist definitions side by side (human-only / without rotor / device + rotor); no pick (Charlie's call).
Every number in SN5_DailyLiving_Package_RevB.md comes from this file via SN5_DailyLiving_RevB_out.json.

Change log Rev A -> Rev B (FC round 1 row # -> change): #8 three assist definitions side by side, verdict conditional (and cap now 10 N*m);
#9 need without rotor computed, full need shown as labeled alternative; #10 anthropometry sensitivity (de Leva, payload offset, forearm length);
#15 back-driven span terms added; #17 lever-error sensitivity and allowable dk; #18 firmware-cap-versus-clamp k flagged; #22 steel yield labeled
unverified, SF margin shown; #23 aluminium on 241 MPa minimum-yield basis (unverified), 276 MPa kept as typical alternative, check count updated;
#24 'shafts pass' removed (torsion only); #25 lever stack relabeled not independent; #28 mass placeholder and not-included items; #29 cuff force
at both lever arms and cuff pressure vs an area assumption; #26 and #31 stay not computed.

Sources (read-only, never edited):
  calc_revC.py            imported: arm model inputs, drivetrain, interface lever range, clearance, stack, mass/cost (cross-checked)
  benchC_rules_out.json   read: Rev U limiter forward slip hi, k range, planetary spread, 141.3 mm rail stop
  SN5_RevV_out.json       read: old need 4.838 N*m, limiter low slip 5.148 N*m, clamp 6.304 N*m (cross-checked)
  calc_SN5.py             NOT imported (slow; its arm_model and min-jerk replay are re-implemented here and the old
                          4.838 N*m need is reproduced as a cross-check assert)
Frames: arm torque = k x joint torque (Rev U / Rev V basis). Need is computed ARM side; joint need = need / k.
Run: python3 calc_SN5_DailyLiving_RevB.py ; python3 render_SN5_DailyLiving_RevB_md.py ; python3 numcheck_SN5_DailyLiving_RevB.py
"""
import json, math, copy
from pathlib import Path
import numpy as np
import pint

u = pint.UnitRegistry(); Q = u.Quantity
ROOT = Path("/workspace/exo")
RU = json.loads((ROOT / "benchC_rules_out.json").read_text())
RV = json.loads((ROOT / "SN5_RevV_out.json").read_text())
g = Q(9.80665, "m/s^2")

# =============================== PARAMETER BLOCK ===============================
# tag: G = given by Charlie/Seren (2026-12-02 parameter block or earlier decision), C = carried from Rev C / Rev U / Rev V,
#      A = ASSUMPTION (unsourced, swept), V = value that must be verified against a datasheet or standard
P = dict(
    # ---- target (G)
    m_pay=Q(2.0, "kg"), assist=0.50, w_pk=Q(180, "deg/s"), a_pk=Q(1000, "deg/s^2"),
    T_cap=Q(10.0, "N*m"),     # GOVERNING arm-side cuff cap at 100 mm device axis: Charlie decision 2026-12-03, UNSOURCED placeholder
    T_ref8=Q(8.0, "N*m"),     # Rev A 'felt' cap, REFERENCE comparison only (not counted in the pass count), UNSOURCED placeholder
    k_lo=1.0,                                            # fitting rule: lever >= 1 over the whole ROM (Charlie 2026-11-28)
    T_clamp=Q(6.304261267443454, "N*m"),                 # joint clamp = 10 N*m / k_hi (Rev U D-1; equals T_cap / k_hi)
    m_arm_lim=Q(1.5, "kg"),   # m_arm_lim: UNSOURCED placeholder (A)
     T_amb_lo=Q(0, "degC"), T_amb_hi=Q(40, "degC"), e_axis=Q(100, "mm"),
    n_people_BA15=59,                                    # user-catch bench test, moved to a later version (G)
    # ---- arm model (C: Rev C A1-A4, calc_SN5 arm_model)
    m_body=Q(80, "kg"), f_forearm=0.016, f_hand=0.006, L_fa=Q(0.27, "m"), com_fa=0.430, rg_fa=0.303,
    hand_off=Q(0.06, "m"), pay_off=Q(0.08, "m"), m_dev_fa=Q(0.30, "kg"), r_dev_fa=Q(0.12, "m"),
    m_carr=Q(0.04, "kg"), s_mid=Q(175, "mm"),
    b_h=Q(0.0, "N*m*s/rad"),                             # C (calc_SN5 S12): relaxed-arm viscous term, 0 = defensible bound
    rom_lo=Q(5, "deg"), rom_hi=Q(130, "deg"), rom_step=Q(1, "deg"),
    # ---- drivetrain (C: Rev C A9/A10, required specs, not parts)
    N_pl=6, eta_pl=0.90, N_cap=5, eta_cap=0.95, J_rot=Q(0.5e-5, "kg*m^2"),
    Kt=Q(0.10, "N*m/A"), R_ll=Q(0.6, "ohm"), Tm_pk=Q(1.0, "N*m"), Tm_cont=Q(0.35, "N*m"),
    n_cell=6, V_cell_min=Q(3.0, "V"), V_cell=Q(3.6, "V"),
    # ---- limiter (C: Rev U / Rev V)
    lim_lo=Q(5.147729527785076, "N*m"), lim_hi=Q(5.689595793867717, "N*m"), spread=1.2246683189969385,
    k_hi=1.5862286754583168, k_lo_iface=0.4137713245416833, guard_dk=0.0471,
    T_need_old=Q(4.838036096752376, "N*m"),
    # ---- assumptions (A)
    lim_margin=1.05,       # A: limiter low slip >= 1.05 x joint need (no source; swept 1.00-1.10)
    ideal_link=True,       # A: lossless lever, so joint speed = k x elbow speed (power conserved)
    T_wmax=Q(125, "degC"), T_rate_amb=Q(25, "degC"), alpha_cu=Q(0.00393, "1/K"),  # A/V winding limit + rating ambient
    SF_motor=1.5, SF_speed=1.2, SF_therm=1.5, SF_shaft=3.0, SF_mass=1.0,
    Sy_steel=Q(250, "MPa"),  # A/V: UNVERIFIED generic steel yield placeholder, must be verified against datasheet (FC #22)
    Sy_al=Q(241, "MPa"),     # V: minimum-guaranteed yield basis FC cites for 6061-T6 (FC #23); UNVERIFIED by me, must be verified against datasheet/standard
    Sy_al_typ=Q(276, "MPa"), # C: Rev A typical-yield value, kept only as a labeled alternative
    d_carried=Q(13, "mm"),   # C: shaft diameter selected in Rev A (typical-yield basis), re-checked against the minimum-yield basis
    Kts=2.0,                 # A: torsional stress concentration at a keyway/flat (placeholder, must verify)
    d_step=Q(1, "mm"),       # shaft diameter rounded up to whole mm
    ds=Q(3.0, "mm"), dd=Q(0.5, "mm"),   # C (Rev V ASSUMPTION): lever measurement error bounds s and d (UNSOURCED, lever accuracy must be verified)
    s_stop=Q(141.32914737433347, "mm"), # C: rail lower stop on s (benchC_rules s_gov_postol_mm), asserted against the json
    dk_FC=0.0706,                       # A: FC round-1 #17 example lever error (true lever above measured lever)
    f_contact=0.5,                      # A: UNSOURCED fraction of the projected cuff area that carries load (swept 0.25-1.0)
    d_off=Q(0.02, "m"),                 # A: anthropometry sweep, +-2 cm on payload offset and on forearm length (FC #10)
    # de Leva (1996) male segment parameters as I recall them, tag V: MUST be verified against the table (FC to check)
    dl_f_forearm=0.0162, dl_com_fa=0.4574, dl_rg_fa=0.276, dl_f_hand=0.0061,
    clr_min=Q(10, "mm"), n_clr=1251, clr_tab_step=Q(25, "deg"),
    w_bd_old=Q(1066, "deg/s"),   # C: calc_SN5 S19b back-drive bus design speed (context only, not used)
    proof_fac=1.5, t_T4=Q(1, "s"),  # A: bench proof-torque factor and peak-torque dwell
    # Rev C clearance and hard-stop geometry (C)
    uc_dist=Q(60, "mm"), r_ua=Q(45, "mm"), r_fa=Q(40, "mm"), shell_t=Q(4, "mm"), r_cuff=Q(0.175, "m"), cuff_l=Q(0.15, "m"),
    stack=[("stop pin hole true position", 0.05), ("pin dia", 0.0125), ("stop face on link", 0.10), ("link bore to axis", 0.02)],
    r_stop=Q(20, "mm"), stop_ang_lim=Q(1.0, "deg"),
    # old min-jerk reach (C, calc_SN5 replay) used only to reproduce the old 4.838 N*m need
    th_a=Q(20, "deg"), th_b=Q(110, "deg"), f_loop=Q(1000, "Hz"),
    # rough cost (estimate only, Rev C cost items, USD)
    cost=dict(motor=150, gearbox=120, drive=150, emg_frontend=200, encoders=60, machined_parts=400, cuffs_straps=80,
              battery=120, clutch_bearings=60, rail_carriage_pivot=80, misc=100),
)
SWEEP = dict(
    m_pay=[0.0, 0.5, 1.0, 1.5, 2.0, 2.5, 3.0], assist=[0.30, 0.40, 0.50, 0.60, 0.70],
    k_lo=[0.4138, 0.6, 0.8, 0.9529, 1.0, 1.1, 1.2, 1.3],
    w_pk=[120, 150, 180, 210, 240], a_pk=[500, 750, 1000, 1250, 1500], T_cap=[8.0, 10.0],
    b_h=[0.0, 0.1, 0.5], m_body=[60, 80, 100], lim_margin=[1.00, 1.05, 1.10],
    Sy_steel=[200, 250, 350], Sy_al=[241, 276], Tm_pk=[0.8, 1.0, 1.2], Kts=[1.0, 2.0, 3.0], ideal_link=[True, False],
    V_cell_min=[3.0, 3.3, 3.6],
)
# ==============================================================================

def arm_model(P, payload=True, dev=True, rot=True):
    """calc_SN5 arm_model: J = Rev C J (arm + payload + device) + reflected rotor + carriage; Mr adds carriage."""
    m_fa = P["f_forearm"]*P["m_body"]; m_h = P["f_hand"]*P["m_body"]
    r_fa = P["com_fa"]*P["L_fa"]; r_h = P["L_fa"]+P["hand_off"]; r_p = P["L_fa"]+P["pay_off"]
    mp = P["m_pay"] if payload else Q(0, "kg")
    N = P["N_pl"]*P["N_cap"]
    md = P["m_dev_fa"] if dev else Q(0, "kg"); mc = P["m_carr"] if dev else Q(0, "kg"); Jr = P["J_rot"] if rot else Q(0, "kg*m^2")
    J = (m_fa*(r_fa**2 + (P["rg_fa"]*P["L_fa"])**2) + m_h*r_h**2 + mp*r_p**2 + md*P["r_dev_fa"]**2
         + Jr*N**2 + mc*P["s_mid"]**2).to("kg*m^2")
    Mr = (m_fa*r_fa + m_h*r_h + mp*r_p + md*P["r_dev_fa"] + mc*P["s_mid"]).to("kg*m")
    return J, Mr, m_fa.to("kg"), m_h.to("kg")

def minjerk(th0, D, Tm, dt):
    t = np.arange(0, Tm, dt); x = t/Tm
    s = 10*x**3-15*x**4+6*x**5; sd = (30*x**2-60*x**3+30*x**4)/Tm; sdd = (60*x-180*x**2+120*x**3)/Tm**2
    return th0 + D*s, D*sd, D*sdd

def old_need(P):
    """Reproduce calc_SN5 replay need: 0.5*(J*al + Mr*g*sin th) on the 20->110->20 deg min-jerk reach at Rev C 180 deg/s."""
    Pc = dict(P); Pc["m_pay"] = Q(2.0, "kg"); Pc["m_body"] = Q(80, "kg"); Pc["J_rot"] = Q(0.5e-5, "kg*m^2")
    J, Mr, _, _ = arm_model(Pc); J = J.m_as("kg*m^2"); Mr = Mr.m_as("kg*m")
    a, b = P["th_a"].m_as("rad"), P["th_b"].m_as("rad"); D = b-a
    Tm = 1.875*D/Q(180, "deg/s").m_as("rad/s"); dt = 1/P["f_loop"].m_as("Hz")
    up = minjerk(a, D, Tm, dt); dn = minjerk(b, -D, Tm, dt)
    th = np.concatenate([up[0], dn[0]]); al = np.concatenate([up[2], dn[2]])
    Tc = 0.5*(J*al + Mr*g.m*np.sin(th))
    return float(np.max(np.abs(Tc))), float(5.7735*D/Tm**2), Tm

def compute(P):
    R = {}; chk = {}; chk8 = {}       # chk = governing 10 N*m checks (counted); chk8 = 8 N*m reference checks (not counted)
    ndef = P.get("need_def", "full")      # 'full' = device + rotor (sizing basis), 'no_rotor', 'human' = human arm + payload only
    J, Mr, m_fa, m_h = arm_model(P, dev=(ndef != "human"), rot=(ndef == "full"))
    w = P["w_pk"].to("rad/s"); a = P["a_pk"].to("rad/s^2")
    th = np.radians(np.arange(P["rom_lo"].m_as("deg"), P["rom_hi"].m_as("deg") + 1e-9, P["rom_step"].m_as("deg")))
    # --- 3.1 coincident worst-case need (design basis): gravity max over ROM + peak accel + viscous at peak speed
    Tg = (Mr*g*np.sin(th)).to("N*m"); i_g = int(np.argmax(Tg.m))
    T_g = Tg[i_g]; T_in = (J*a/u.rad).to("N*m"); T_v = (P["b_h"]*w).to("N*m")
    T_req = T_g + T_in + T_v; need = (P["assist"]*T_req).to("N*m")
    T_hold = (P["assist"]*T_g).to("N*m")                       # static hold, forearm horizontal (continuous case)
    R.update(m_fa=m_fa.m, m_h=m_h.m, J=J.m, Mr=Mr.m, th_gmax=math.degrees(th[i_g]), T_g=T_g.m, T_in=T_in.m, T_v=T_v.m,
             T_req=T_req.m, need=need.m, T_hold=T_hold.m, w_rad=w.m, a_rad=a.m)
    # --- 3.2 profile check: min-jerk moves that hit both w_pk and a_pk, started at every ROM angle, both directions
    Tm = 5.7735*w.m/(1.875*a.m); D = w.m*Tm/1.875
    dt = 1/P["f_loop"].m_as("Hz"); prof_T = 0.0; prof_P = 0.0; prof_th = 0.0
    starts = np.arange(P["rom_lo"].m_as("rad"), P["rom_hi"].m_as("rad") - D + 1e-9, math.radians(1.0))
    for s0 in starts:
        for th0, dD in ((s0, D), (s0 + D, -D)):
            tt, ww, aa = minjerk(th0, dD, Tm, dt)
            Tc = P["assist"]*(J.m*aa + Mr.m*g.m*np.sin(tt) + P["b_h"].m_as("N*m*s/rad")*ww)
            j = int(np.argmax(np.abs(Tc)))
            if abs(Tc[j]) > prof_T: prof_T = float(abs(Tc[j])); prof_th = math.degrees(tt[j])
            prof_P = max(prof_P, float(np.max(Tc*ww)))
    R.update(prof_D=math.degrees(D), prof_Tm=Tm, prof_need=prof_T, prof_th=prof_th, prof_P=prof_P,
             prof_n=int(len(starts)), prof_ref8_margin=P["T_ref8"].m_as("N*m") - prof_T, prof_cap_margin=P["T_cap"].m_as("N*m") - prof_T,
             prof_j_klo=prof_T/P["k_lo"], prof_j_khi=prof_T/P["k_hi"], hold_j_khi=T_hold.m/P["k_hi"],
             start_arm=P["assist"]*T_in.m, start_j_klo=P["assist"]*T_in.m/P["k_lo"], start_j_khi=P["assist"]*T_in.m/P["k_hi"])
    # --- 3.3 lever frame: joint need over k
    k_lo, k_hi = P["k_lo"], P["k_hi"]; nd = need.m
    R.update(nj_klo=nd/k_lo, nj_khi=nd/k_hi, hold_j_klo=T_hold.m/k_lo, need_ratio_old=nd/P["T_need_old"].m_as("N*m"),
             need_delta_old=nd - P["T_need_old"].m_as("N*m"))
    Tf, Tp = P["T_ref8"].m_as("N*m"), P["T_cap"].m_as("N*m")      # Tf = 8 N*m REFERENCE only; Tp = 10 N*m GOVERNING cap
    R.update(ref8_margin=Tf - nd, ref8_over_pct=100*(nd/Tf - 1), peak_margin=Tp - nd, peak_SF=Tp/nd, ref8_SF=Tf/nd)
    chk["need <= 10 N*m cap (any k)"] = bool(nd <= Tp)
    chk8["need <= 8 N*m reference (any k)"] = bool(nd <= Tf)
    # --- 3.4 existing limiter and clamp vs new need
    lo, hi, cl = P["lim_lo"].m_as("N*m"), P["lim_hi"].m_as("N*m"), P["T_clamp"].m_as("N*m")
    r_band = hi/lo
    R.update(r_band=r_band, lim_k_min=nd/lo, clamp_k_min=nd/cl, lim_margin_klo=lo - nd/k_lo, clamp_margin_klo=cl - nd/k_lo,
             lim_hi_felt_khi=hi*k_hi, clamp_felt_khi=cl*k_hi, hold_margin_lim=lo - T_hold.m/k_lo,
             lim_ref8_k_over=Tf/hi, lim_cap_k_over=Tp/hi)
    chk["existing limiter low slip >= joint need at k_lo"] = bool(lo >= nd/k_lo)
    chk["existing clamp >= joint need at k_lo"] = bool(cl >= nd/k_lo)
    chk["existing limiter low slip >= static hold at k_lo"] = bool(lo >= T_hold.m/k_lo)
    chk["existing limiter high slip x k_hi <= 10 N*m cap"] = bool(hi*k_hi <= Tp)
    chk8["existing limiter high slip x k_hi <= 8 N*m reference"] = bool(hi*k_hi <= Tf)
    chk["existing clamp x k_hi <= 10 N*m cap"] = bool(cl*k_hi <= Tp + 1e-9)
    # --- 3.5 required limiter for new need (fixed, full range k_lo..k_hi) and per-k set limiter
    lo_req = P["lim_margin"]*nd/k_lo; hi_req = lo_req*r_band; cl_req = lo_req*P["spread"]
    span = k_hi/k_lo; span_allow_ref8 = Tf/(nd*P["lim_margin"]*r_band); span_allow_peak = Tp/(nd*P["lim_margin"]*r_band)
    span_bd_ref8 = Tf/(nd*P["lim_margin"]*P["spread"]); span_bd_peak = Tp/(nd*P["lim_margin"]*P["spread"])   # back-driven term (FC #15)
    R.update(lo_req=lo_req, hi_req=hi_req, cl_req=cl_req, felt_hi_khi=hi_req*k_hi, felt_cl_khi=cl_req*k_hi,
             span=span, span_allow_ref8=span_allow_ref8, span_allow_peak=span_allow_peak,
             span_bd_ref8=span_bd_ref8, span_bd_peak=span_bd_peak, span_gov_peak=min(span_allow_peak, span_bd_peak),
             khi_max_ref8=k_lo*span_allow_ref8, khi_max_peak=k_lo*span_allow_peak, khi_max_bd_peak=k_lo*span_bd_peak,
             klo_min_ref8=k_hi/span_allow_ref8, klo_min_peak=k_hi/span_allow_peak, klo_min_bd_peak=k_hi/span_bd_peak,
             need_max_fixed_ref8=Tf/(P["lim_margin"]*r_band*span), need_max_fixed_peak=Tp/(P["lim_margin"]*r_band*span),
             perk_felt_hi=nd*P["lim_margin"]*r_band, perk_felt_cl=nd*P["lim_margin"]*P["spread"])
    R.update(perk_cl_over=R["perk_felt_cl"] - Tp, lim_hi_ref8_margin=Tf - hi*k_hi, lim_hi_cap_margin=Tp - hi*k_hi, clamp_felt_margin=Tp - cl*k_hi,
             pl_rating_req=hi_req/(P["N_cap"]*P["eta_cap"]), T3_lim_j=Tp/k_hi, user_bd_j=Tp/k_lo)
    chk8["fixed limiter, full range, slip-hi x k_hi <= 8 N*m reference"] = bool(hi_req*k_hi <= Tf)
    chk["fixed limiter, full range, slip-hi x k_hi <= 10 N*m cap"] = bool(hi_req*k_hi <= Tp)
    chk["fixed limiter, full range, back-driven clamp x k_hi <= 10 N*m cap"] = bool(cl_req*k_hi <= Tp)
    chk8["per-k set limiter, slip-hi felt <= 8 N*m reference"] = bool(R["perk_felt_hi"] <= Tf)
    chk["per-k set limiter, slip-hi felt <= 10 N*m cap"] = bool(R["perk_felt_hi"] <= Tp)
    chk["per-k set limiter, back-driven felt <= 10 N*m cap"] = bool(R["perk_felt_cl"] <= Tp)
    # --- lever-accuracy sensitivity of the per-k limiter (FC #17): measured lever k_m, true lever k_m + dk; felt slip-hi = perk_felt_hi * (k_m + dk)/k_m
    R.update(dk_rel_allow_cap=Tp/R["perk_felt_hi"] - 1, dk_rel_allow_ref8=Tf/R["perk_felt_hi"] - 1,
             dk_allow_klo=k_lo*(Tp/R["perk_felt_hi"] - 1), dk_allow_khi=k_hi*(Tp/R["perk_felt_hi"] - 1),
             felt_dkFC_klo=R["perk_felt_hi"]*(k_lo + P["dk_FC"])/k_lo, felt_dkFC_khi=R["perk_felt_hi"]*(k_hi + P["dk_FC"])/k_hi,
             dk_FC=P["dk_FC"], cl_dk0=R["perk_felt_cl"])
    # --- firmware joint cap T_cap / k versus the fixed joint clamp (FC #18)
    R.update(fw_cap_klo=Tp/k_lo, fw_cap_khi=Tp/k_hi, fw_k_over_clamp=Tp/cl, fw_ref8_klo=Tf/k_lo, fw_ref8_k_over_clamp=Tf/cl)
    # guard band: fitted lever may read high by guard_dk, so true lever can be k_lo - guard
    k_g = k_lo - P["guard_dk"]
    R.update(k_guard=k_g, nj_guard=nd/k_g, lo_req_guard=P["lim_margin"]*nd/k_g,
             felt_hi_khi_guard=P["lim_margin"]*nd/k_g*r_band*k_hi)
    # lever measurement stack at s = d = device axis (k = 1)
    s0 = P["e_axis"].m_as("mm"); d0 = s0
    dk_wc = (s0 + P["ds"].m_as("mm"))/(d0 - P["dd"].m_as("mm")) - s0/d0
    dk_rss = math.hypot(P["ds"].m_as("mm")/d0, s0*P["dd"].m_as("mm")/d0**2)
    R.update(dk_wc=dk_wc, dk_rss=dk_rss)
    st_ = P["s_stop"].m_as("mm"); dsm = P["ds"].m_as("mm"); ddm = P["dd"].m_as("mm")
    def dk_at(s_, k_): d_ = s_/k_; return (s_ + dsm)/(d_ - ddm) - k_
    R.update(dk_stop_klo=dk_at(st_, k_lo), dk_stop_khi=dk_at(st_, k_hi), dk_s100_khi=dk_at(s0, k_hi), s_stop=st_,
             dk_stop_klo_ok=bool(dk_at(st_, k_lo) <= R["dk_rel_allow_cap"]*k_lo), dk_stop_khi_ok=bool(dk_at(st_, k_hi) <= R["dk_rel_allow_cap"]*k_hi),
             dk_wc_ok_allow=bool(dk_wc <= R["dk_allow_klo"]))
    chk["lever stack WC <= guard band (NOT independent, FC #25)"] = bool(dk_wc <= P["guard_dk"])
    # --- 3.6 drive: gear chain, torque, speed, power
    N = P["N_pl"]*P["N_cap"]; eta = P["eta_pl"]*P["eta_cap"]
    kspd = k_hi if P["ideal_link"] else 1.0
    wj = (w*kspd); aj = (a*kspd)
    T_j_pk = nd/k_lo; T_j_cont = T_hold.m/k_lo
    Tm_need = (Q(T_j_pk, "N*m")/(N*eta) + P["J_rot"]*aj*N/u.rad).to("N*m")
    Tm_cont_need = (Q(T_j_cont, "N*m")/(N*eta)).to("N*m")
    w_cap = (wj*P["N_cap"]).to("rpm"); w_m = (wj*N).to("rpm")
    I_pk = (Tm_need/P["Kt"]).to("A"); I_cont = (Tm_cont_need/P["Kt"]).to("A")
    dT_hot = (P["T_wmax"].to("K") - Q(20, "degC").to("K")).m
    R_hot = P["R_ll"]*(1 + P["alpha_cu"].m_as("1/K")*dT_hot)
    Ke = Q(P["Kt"].m_as("N*m/A"), "V*s/rad")
    V_min = P["n_cell"]*P["V_cell_min"]
    w_avail = ((V_min - I_pk*R_hot)/Ke).to("rpm")
    derate = math.sqrt((P["T_wmax"].m_as("degC") - P["T_amb_hi"].m_as("degC"))/(P["T_wmax"].m_as("degC") - P["T_rate_amb"].m_as("degC")))
    Tm_cont_40 = P["Tm_cont"]*derate
    P_out = (Q(nd, "N*m")*w/u.rad).to("W")
    P_in = (P_out/eta + I_pk**2*R_hot).to("W")
    R.update(N=N, eta=eta, kspd=kspd, wj_degs=wj.m_as("deg/s"), wj_rad=wj.m_as("rad/s"), w_cap=w_cap.m, w_m=w_m.m,
             T_j_pk=T_j_pk, T_j_cont=T_j_cont, T_j_pk_spec=T_j_pk*P["SF_motor"],
             Tm_need=Tm_need.m, Tm_cont_need=Tm_cont_need.m, Tm_pk_spec=Tm_need.m*P["SF_motor"],
             Tm_cont_spec_40=Tm_cont_need.m*P["SF_therm"], Tm_cont_spec_25=Tm_cont_need.m*P["SF_therm"]/derate,
             w_m_spec=w_m.m*P["SF_speed"], I_pk=I_pk.m, I_cont=I_cont.m, R_hot=R_hot.m, V_min=V_min.m,
             w_avail=w_avail.m, derate=derate, Tm_cont_40=Tm_cont_40.m,
             Tm_SF=P["Tm_pk"].m_as("N*m")/Tm_need.m, spd_SF=w_avail.m/w_m.m, therm_SF=Tm_cont_40.m/Tm_cont_need.m,
             P_out=P_out.m, P_in=P_in.m, P_m_spec=P_out.m/eta*P["SF_motor"],
             stall_j=P["Tm_pk"].m_as("N*m")*N*eta, firm_cap_j_klo=Tp/k_lo, firm_cap_j_khi=Tp/k_hi)
    chk["motor peak torque SF >= 1.5 (Rev C spec 1.0 N*m)"] = bool(R["Tm_SF"] >= P["SF_motor"])
    chk["motor speed SF >= 1.2 at k_hi, empty pack, hot winding"] = bool(R["spd_SF"] >= P["SF_speed"])
    chk["motor continuous SF >= 1.5 at 40 C (Rev C spec 0.35 N*m)"] = bool(R["therm_SF"] >= P["SF_therm"])
    chk["motor stall at joint > required limiter slip-hi (limiter, not motor, is the ceiling)"] = bool(R["stall_j"] > hi_req)
    # --- 3.7 shaft (joint output shaft, solid, torsion)
    T_sh = max(Tp/k_lo, cl_req, cl)       # user-imposed peak at k_lo, or the back-driven clamp, whichever is higher
    def d_req(Sy):
        tau = 0.577*Sy.m_as("MPa")
        return (16*T_sh*1e3*P["SF_shaft"]*P["Kts"]/(math.pi*tau))**(1/3)
    dst = P["d_step"].m_as("mm"); dcar = P["d_carried"].m_as("mm")
    shaft = {}
    for nm, Sy in (("steel", P["Sy_steel"]), ("al", P["Sy_al"]), ("al_typ", P["Sy_al_typ"])):
        dr = d_req(Sy); dc = math.ceil(dr/dst - 1e-9)*dst
        tau_c = 16*T_sh*1e3*P["Kts"]/(math.pi*dc**3); tau_car = 16*T_sh*1e3*P["Kts"]/(math.pi*dcar**3)
        shaft[nm] = dict(Sy=Sy.m_as("MPa"), d_req=dr, d_sel=dc, tau=tau_c, SF=0.577*Sy.m_as("MPa")/tau_c,
                         tau_car=tau_car, SF_car=0.577*Sy.m_as("MPa")/tau_car, SF_margin=0.577*Sy.m_as("MPa")/tau_c - P["SF_shaft"],
                         Sy_min_for_dsel=P["SF_shaft"]*tau_c/0.577, d_car=dcar)
    chk["shaft (steel, UNVERIFIED yield) SF >= 3 on torsional yield"] = bool(shaft["steel"]["SF"] >= P["SF_shaft"])
    chk["shaft (Al, 241 MPa min-yield basis, at carried 13 mm) SF >= 3 on torsional yield"] = bool(shaft["al"]["SF_car"] >= P["SF_shaft"])
    R.update(T_sh=T_sh, shaft=shaft)
    # --- 5 clearance through ROM (Rev C geometry, 0.1 deg steps) + hard-stop stack
    off_u = (P["r_ua"]+P["shell_t"]).m_as("mm"); off_f = (P["r_fa"]+P["shell_t"]).m_as("mm")
    fc_prox = (P["r_cuff"]-P["cuff_l"]/2).m_as("mm"); pu = np.array([off_u, P["uc_dist"].m_as("mm")])
    ths = np.radians(np.linspace(P["rom_lo"].m_as("deg"), P["rom_hi"].m_as("deg"), P["n_clr"]))
    dmin = np.array([np.linalg.norm(np.array([math.sin(t), -math.cos(t)])*fc_prox + np.array([math.cos(t), math.sin(t)])*off_f - pu) for t in ths])
    ic = int(np.argmin(dmin)); clr_tab = []
    for tdeg in np.arange(P["rom_lo"].m_as("deg"), P["rom_hi"].m_as("deg") + 1e-9, P["clr_tab_step"].m_as("deg")):
        t = math.radians(tdeg)
        clr_tab.append(dict(th=float(tdeg), clr=float(np.linalg.norm(np.array([math.sin(t), -math.cos(t)])*fc_prox + np.array([math.cos(t), math.sin(t)])*off_f - pu))))
    R.update(clr=float(dmin[ic]), clr_th=math.degrees(ths[ic]), clr_margin=float(dmin[ic]) - P["clr_min"].m_as("mm"),
             clr_static=float(dmin[0]), clr_tab=clr_tab, fc_prox=fc_prox)
    chk["cuff clearance >= 10 mm through full ROM"] = bool(R["clr_margin"] >= 0)
    tols = np.array([s[1] for s in P["stack"]]); wc = float(tols.sum()); rss = float(math.sqrt((tols**2).sum()))
    R.update(stack_wc=wc, stack_rss=rss, ang_wc=math.degrees(wc/P["r_stop"].m_as("mm")),
             ang_rss=math.degrees(rss/P["r_stop"].m_as("mm")))
    R["n_stack"] = len(P["stack"]); R["T_proof"] = T_sh*P["proof_fac"]
    R["stop_SF"] = P["stop_ang_lim"].m_as("deg")/R["ang_wc"]
    chk["hard-stop angle WC <= 1 deg"] = bool(R["stop_SF"] >= 1.0)
    # --- 4 mass and cost (Rev C budget; cost = estimate)
    L_link = math.hypot(P["s_mid"].m_as("m"), (P["r_fa"]+P["shell_t"]+Q(10, "mm")).m_as("m"))
    link_m = 0.008*0.025*L_link*2700
    mb = dict(motor=0.15, gearbox=0.12, capstan_joint=0.15, link_upper=link_m, link_fore=link_m, cuffs=0.30,
              rail_carriage_pivot=0.10, clutch=0.06, encoder_ft=0.05, drive_emg_amp=0.08, cabling=0.05)
    R.update(mass=mb, m_arm=sum(mb.values()), m_arm_margin=P["m_arm_lim"].m_as("kg") - sum(mb.values()),
             cost_total=sum(P["cost"].values()), L_link=L_link)
    chk["arm-borne mass <= 1.5 kg (UNSOURCED limit; larger limiter and shaft not in sum)"] = bool(R["m_arm"] <= P["m_arm_lim"].m_as("kg"))
    # --- cuff force and pressure (FC #29): F = T / lever arm; lever-arm basis is undefined in the sources, so both are shown
    La = P["e_axis"].m_as("m"); Ls = P["s_stop"].m_as("m")
    A_proj = P["cuff_l"].m_as("m")*2*P["r_fa"].m_as("m"); A_eff = A_proj*P["f_contact"]
    R.update(cuff_L100=La, cuff_Lstop=Ls, A_proj=A_proj, A_eff=A_eff,
             F_cap_100=Tp/La, F_ref8_100=Tf/La, F_cap_stop=Tp/Ls, F_ref8_stop=Tf/Ls, F_need_100=nd/La, F_need_stop=nd/Ls,
             p_cap_100=Tp/La/A_eff/1e3, p_ref8_100=Tf/La/A_eff/1e3, p_cap_stop=Tp/Ls/A_eff/1e3, p_ref8_stop=Tf/Ls/A_eff/1e3,
             p_need_100=nd/La/A_eff/1e3, p_need_stop=nd/Ls/A_eff/1e3,
             p_sweep=[dict(f=fc_, p_cap_100=Tp/La/(A_proj*fc_)/1e3, p_cap_stop=Tp/Ls/(A_proj*fc_)/1e3) for fc_ in (0.25, 0.5, 1.0)])
    R["chk"] = chk; R["chk8"] = chk8
    return R

R = compute(P)

# ---------------- cross-checks (fail loudly if a carried value drifted) ----------------
import calc_revC as C       # read-only import
old, old_a, old_Tm = old_need(P)
J0, Mr0, _, _ = arm_model(P)
XC = dict(old_need=old, old_apk_degs=math.degrees(old_a), old_Tm=old_Tm)
assert abs(old - P["T_need_old"].m_as("N*m")) < 1e-9, old
assert abs(old - RV["inputs"]["need"]) < 1e-9
assert abs(J0.m - (C.R["J"].m_as("kg*m^2") + C.R["Jref"].m_as("kg*m^2") + C.P["m_carr"].m_as("kg")*C.R["s_mid"].m_as("m")**2)) < 1e-12
assert abs(Mr0.m - (C.R["Mr"].m_as("kg*m") + C.P["m_carr"].m_as("kg")*C.R["s_mid"].m_as("m"))) < 1e-12
assert abs(P["k_hi"] - C.R["if_k_hi"]) < 1e-12 and abs(P["k_lo_iface"] - C.R["if_k_lo"]) < 1e-12
assert abs(P["k_hi"] - RU["revD"]["k_hi"]) < 1e-12 and abs(P["lim_hi"].m - RU["revD"]["prim_fwd_slip_hi"]) < 1e-12
assert abs(P["spread"] - RU["revC"]["spread_planet"]) < 1e-12 and abs(P["lim_hi"].m - RV["inputs"]["slip_hi"]) < 1e-9 and abs(P["k_hi"] - RV["inputs"]["k_hi"]) < 1e-12
assert abs(P["T_clamp"].m - RV["inputs"]["clamp"]) < 1e-9 and abs(P["T_clamp"].m - P["T_cap"].m/P["k_hi"]) < 1e-9
assert abs(P["s_stop"].m - RU["revC"]["s_gov_postol_mm"]) < 1e-9
assert abs(P["lim_lo"].m - RV["inputs"]["slip"]) < 1e-9 and abs(P["lim_lo"].m - P["T_clamp"].m/P["spread"]) < 1e-9
assert abs(R["m_arm"] - C.R["m_arm"].m_as("kg")) < 1e-9 and abs(R["L_link"] - C.R["L_link"].m_as("m")) < 1e-12
assert abs(R["clr"] - C.R["clr_min"].m_as("mm")) < 1e-9 and abs(R["stack_wc"] - C.R["stack_wc"].m_as("mm")) < 1e-12
assert R["cost_total"] == C.R["cost_total"]
assert abs(C.R["T_as"].m_as("N*m") - 0.5*(C.R["Tg_max"].m_as("N*m") + C.R["T_in"].m_as("N*m"))) < 1e-12
XC.update(revC_T_as=C.R["T_as"].m_as("N*m"), revC_J=C.R["J"].m_as("kg*m^2"), Jref=C.R["Jref"].m_as("kg*m^2"))
for kk, vv in (("m_pay", 2.0), ("assist_frac", 0.5)):
    assert abs((C.P[kk].m if hasattr(C.P[kk], "m") else C.P[kk]) - vv) < 1e-12

# ---------------- sensitivity sweeps ----------------
def setp(Pp, name, v):
    if isinstance(P[name], Q): Pp[name] = Q(v, P[name].units)
    else: Pp[name] = v
KEYS = ["need", "nj_klo", "prof_need", "perk_felt_hi", "felt_hi_khi", "Tm_SF", "spd_SF", "P_out"]
sweeps = {}; flips = []
for name, vals in SWEEP.items():
    rows = []
    for v in vals:
        Pp = copy.deepcopy(P); setp(Pp, name, v); r = compute(Pp)
        fl = [c for c in R["chk"] if r["chk"][c] != R["chk"][c]]
        rows.append(dict(v=v, **{k: r[k] for k in KEYS}, shaft_steel=r["shaft"]["steel"]["d_sel"], shaft_al=r["shaft"]["al"]["d_sel"], al_SF_car=r["shaft"]["al"]["SF_car"],
                         flips=[(c, "PASS->FAIL" if R["chk"][c] else "FAIL->PASS") for c in fl]))
        for c in fl: flips.append(dict(param=name, v=v, check=c, dir="PASS->FAIL" if R["chk"][c] else "FAIL->PASS"))
    sweeps[name] = rows

def solve(name, check_fn, lo, hi, n=60):
    """largest value of parameter `name` in [lo, hi] where check_fn(compute) holds (monotone assumed, bisection)."""
    for _ in range(n):
        mid = (lo+hi)/2; Pp = copy.deepcopy(P); setp(Pp, name, mid)
        lo, hi = (mid, hi) if check_fn(compute(Pp)) else (lo, mid)
    return lo
F, Pk = P["T_ref8"].m, P["T_cap"].m      # F = 8 N*m reference, Pk = 10 N*m governing cap
SOLVE = dict(
    assist_cap=solve("assist", lambda r: r["need"] <= Pk, 0.0, 1.0),
    pay_cap=solve("m_pay", lambda r: r["need"] <= Pk, 0.0, 6.0),
    a_cap=solve("a_pk", lambda r: r["need"] <= Pk, 0.0, 3000.0),
    assist_ref8=solve("assist", lambda r: r["need"] <= F, 0.0, 1.0),
    pay_ref8=solve("m_pay", lambda r: r["need"] <= F, 0.0, 5.0),
    a_ref8=solve("a_pk", lambda r: r["need"] <= F, 0.0, 3000.0),
    assist_fixed_ref8=solve("assist", lambda r: r["felt_hi_khi"] <= F, 0.0, 1.0),
    assist_fixed_peak=solve("assist", lambda r: r["felt_hi_khi"] <= Pk and r["felt_cl_khi"] <= Pk, 0.0, 1.0),
    assist_perk_ref8=solve("assist", lambda r: r["perk_felt_hi"] <= F, 0.0, 1.0),
    pay_fixed_peak=solve("m_pay", lambda r: r["felt_hi_khi"] <= Pk and r["felt_cl_khi"] <= Pk, 0.0, 5.0),
    w_speed=solve("w_pk", lambda r: r["spd_SF"] >= P["SF_speed"], 60.0, 400.0),
    Kt_speed=solve("Kt", lambda r: r["spd_SF"] >= P["SF_speed"], 0.03, 0.10),
    pay_perk_peak=solve("m_pay", lambda r: r["perk_felt_hi"] <= Pk and r["perk_felt_cl"] <= Pk, 0.0, 5.0),
    assist_perk_peak=solve("assist", lambda r: r["perk_felt_hi"] <= Pk and r["perk_felt_cl"] <= Pk, 0.0, 1.0),
    pay_therm=solve("m_pay", lambda r: r["therm_SF"] >= P["SF_therm"], 0.0, 5.0),
)
lever_rows = []
for k in (0.4138, 0.6, 0.8, 1.0, 1.1, 1.2, 1.3, 1.4, 1.5, P["k_hi"]):
    nj = R["need"]/k
    lever_rows.append(dict(k=k, nj=nj, lim_ok=bool(P["lim_lo"].m >= nj), clamp_ok=bool(P["T_clamp"].m >= nj),
                           felt_lim_hi=P["lim_hi"].m*k, felt_clamp=P["T_clamp"].m*k, firm_cap_j=Pk/k, firm_ref8_j=F/k,
                           over_clamp=bool(Pk/k > P["T_clamp"].m*(1 + 1e-9)), ref8_over_clamp=bool(F/k > P["T_clamp"].m*(1 + 1e-9)),
                           felt_perk_hi=R["perk_felt_hi"], wj=P["w_pk"].m*k))

# ---------------- three assist definitions side by side (FC #8, #9), each run through the whole compute() ----------------
DEF_LABEL = dict(human="human-only (human arm + payload; no device, carriage or rotor)",
                 no_rotor="without rotor (human + payload + device + carriage; motor carries its rotor)",
                 full="device + rotor (Rev A definition; sizing basis, largest of the three)")
DEFS = {}
for nm in ("human", "no_rotor", "full"):
    Pp = copy.deepcopy(P); Pp["need_def"] = nm; r = compute(Pp)
    DEFS[nm] = dict(label=DEF_LABEL[nm], need=r["need"], J=r["J"], Mr=r["Mr"], ref8_margin=r["ref8_margin"], ref8_pass=bool(r["need"] <= F),
                    cap_margin=r["peak_margin"], cap_SF=r["peak_SF"], cap_pass=bool(r["need"] <= Pk), prof_need=r["prof_need"],
                    prof_ref8_margin=r["prof_ref8_margin"], nj_klo=r["nj_klo"], nj_khi=r["nj_khi"], perk_felt_hi=r["perk_felt_hi"], perk_felt_cl=r["perk_felt_cl"],
                    span_allow_peak=r["span_allow_peak"], span_bd_peak=r["span_bd_peak"], span_allow_ref8=r["span_allow_ref8"],
                    span_bd_ref8=r["span_bd_ref8"], perk_hi_ok=bool(r["perk_felt_hi"] <= Pk), perk_cl_ok=bool(r["perk_felt_cl"] <= Pk))
assert abs(DEFS["full"]["need"] - R["need"]) < 1e-12

# ---------------- anthropometry sensitivity (FC #10) ----------------
def need_quick(Pp, ndef):
    J_, Mr_, _, _ = arm_model(Pp, dev=(ndef != "human"), rot=(ndef == "full"))
    th_ = np.radians(np.arange(Pp["rom_lo"].m_as("deg"), Pp["rom_hi"].m_as("deg") + 1e-9, Pp["rom_step"].m_as("deg")))
    Tg_ = float(np.max((Mr_*g*np.sin(th_)).to("N*m").m)); Tin_ = (J_*Pp["a_pk"]/u.rad).to("N*m").m; Tv_ = (Pp["b_h"]*Pp["w_pk"].to("rad/s")).to("N*m").m
    return Pp["assist"]*(Tg_ + Tin_ + Tv_)
assert abs(need_quick(P, "full") - R["need"]) < 1e-12
cases = []
def case(label, **kw):
    Pp = copy.deepcopy(P); Pp.update(kw); return label, Pp
cases = [case("base (Winter segment table, A1/A2)"),
         case("de Leva male segment parameters (V)", f_forearm=P["dl_f_forearm"], com_fa=P["dl_com_fa"], rg_fa=P["dl_rg_fa"], f_hand=P["dl_f_hand"]),
         case("payload offset - 2 cm", pay_off=P["pay_off"] - P["d_off"]), case("payload offset + 2 cm", pay_off=P["pay_off"] + P["d_off"]),
         case("forearm length - 2 cm", L_fa=P["L_fa"] - P["d_off"]), case("forearm length + 2 cm", L_fa=P["L_fa"] + P["d_off"])]
ANTH = dict(rows=[], spread={}, FC_deleva=8.162)
for lab, Pp in cases:
    row = dict(case=lab)
    for nm in ("human", "no_rotor", "full"):
        nd_ = need_quick(Pp, nm); row[nm] = nd_; row[nm + "_m8"] = F - nd_; row[nm + "_m10"] = Pk - nd_
    ANTH["rows"].append(row)
for nm in ("human", "no_rotor", "full"):
    v_ = [r_[nm] for r_ in ANTH["rows"]]
    ANTH["spread"][nm] = dict(lo=min(v_), hi=max(v_), width=max(v_) - min(v_), base_m8=ANTH["rows"][0][nm + "_m8"],
                              m10_worst=Pk - max(v_), flips8=bool(min(v_) <= F < max(v_)), flips10=bool(min(v_) <= Pk < max(v_)))

def mag(x):
    if isinstance(x, Q): return dict(v=float(x.m), unit=f"{x.units:~}")
    return x
# FC round-1 reported values, kept only for comparison text in the package (not inputs to any calculation)
FCREF = dict(al_d=13.149, al_SF=2.899)
O = dict(meta=dict(name="SN5_DailyLiving_RevB", rev="B", date="2026-12-03", author="Hardware Engineer"),
         P={k: mag(v) for k, v in P.items()}, R=R, XC=XC, sweeps=sweeps, flips=flips, SOLVE=SOLVE, lever_rows=lever_rows, DEFS=DEFS, ANTH=ANTH, FCREF=FCREF,
         n_chk=len(R["chk"]), n_pass=sum(R["chk"].values()), n_chk8=len(R["chk8"]), n_pass8=sum(R["chk8"].values()))
(ROOT / "SN5_DailyLiving_RevB_out.json").write_text(json.dumps(O, indent=1, default=float))
if __name__ == "__main__":
    print(json.dumps({k: v for k, v in R.items() if k not in ("clr_tab", "mass")}, indent=1, default=float))
    print("XC", XC); print("SOLVE", SOLVE)
    for f_ in flips: print("FLIP", f_)
```
