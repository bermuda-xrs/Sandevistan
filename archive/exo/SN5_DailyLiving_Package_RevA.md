# SN5_DailyLiving_RevA — Rev A — 2026-12-02

S-N5 sizing for the daily-living target. Text only, bench only (no human trials). Author: Hardware Engineer. Status: **not verified**; for Fact Checker Bot round 1 of 3. Every number below is rendered from `SN5_DailyLiving_RevA_out.json`, written by `calc_SN5_DailyLiving_RevA.py`. No parts, models or part numbers: required specs only.

**Headline (read this first)**

- The new arm-side need is **8.056 N·m**, not lower than the old 4.838 N·m. It is 1.665× the old value (+3.218 N·m).
- Why: the old 4.838 N·m was not a sports-speed number. It came from the calc_SN5 min-jerk reach at the same 180 deg/s, where peak acceleration was only 591.2 deg/s² (move time 0.9375 s). The 180/1000 target with 2 kg at the worst posture is harsher. (The 1066 deg/s figure in calc_SN5 is the back-drive bus design speed, a separate item.) This reproduces exactly in the script (cross-check assert).
- The 8 N·m felt cap is violated at **every** lever from 1.0 to 1.5862, by 0.056 N·m (0.70 %). Both need and cap are arm side, so the lever does not change this. The 10 N·m peak cap holds (SF 1.241).
- A fixed full-range limiter fails at both caps: span needed 1.5862, span allowed 0.8557 (8 N·m) and 1.0696 (10 N·m).
- The existing limiter (5.148–5.690 N·m) and clamp (6.304 N·m) cannot carry the new need at k = 1.0. They cover it only above k = 1.5649 and k = 1.2778.
- Checks: 12 of 23 pass. The failures are torque-budget conflicts plus the motor speed SF at k_hi (§3.6). Shafts, mass, clearance, lever stack and hard-stop stack pass.

## 0 Assumptions

Tags: G = given (Charlie/Seren), C = carried from Rev C / Rev U / Rev V, A = assumption (unsourced), V = must be verified against a datasheet or standard.

| # | item | value | tag | why | what changes if wrong (from sweep) |
|---|---|---|---|---|---|
| A1 | payload in hand | 2.0 kg at 0.08 m past wrist | G | daily-living target | need ≤ 8 N·m only at payload ≤ 1.980 kg; 10 N·m cap fails at 3.0 kg |
| A2 | assist fraction | 0.50 | G | daily-living target | need ≤ 8 N·m only at assist ≤ 0.4965; 10 N·m cap fails at 0.70 |
| A3 | peak elbow speed | 180 deg/s | G | daily-living target | motor speed SF ≥ 1.2 only at ≤ 153.5 deg/s |
| A4 | peak elbow accel | 1000 deg/s² | G | daily-living target | need ≤ 8 N·m only at ≤ 980.8 deg/s² |
| A5 | worst posture = peak accel at max gravity moment (forearm horizontal) + peak speed | θ = 90.0 deg | A | conservative coincident bound (design basis) | realistic min-jerk profile gives 7.973 N·m (below 8 N·m by 0.027 N·m) |
| A6 | user body mass | 80 kg; segment fractions 0.016 / 0.006 | C/V | Rev C A1/A2 (Winter tables, must verify) | 60 kg: need 7.509 N·m (felt cap passes); 100 kg: 8.602 N·m |
| A7 | relaxed-arm viscous term b_h | 0.0 N·m·s/rad | C | calc_SN5 S12 defensible bound | 0.5 N·m·s/rad: need 8.841 N·m; per-k limiter breaks the 10 N·m cap |
| A8 | device on forearm, carriage, reflected rotor in J | J = 0.33314 kg·m², Mr = 1.050008 kg·m | C | calc_SN5 arm_model (re-implemented, assert-checked) | fixed; rotor term is from the Rev C rotor spec |
| A9 | arm caps at 100 mm device axis | 8 N·m felt / 10 N·m peak | G, UNSOURCED placeholder | Seren parameter block | felt cap 10 N·m turns the felt-cap fails to PASS |
| A10 | fitting rule lever range | k = 1.0 … 1.5862 | G | Charlie 2026-11-28 | k < 1 raises joint need as need/k; see §3.3 lever table |
| A11 | limiter low-slip margin | 1.05 × joint need | A | no source; slip must not fire in normal use | 1.00: per-k back-driven felt passes 10 N·m |
| A12 | limiter band ratio and planetary spread | 1.1053 and 1.2247 | C | Rev U / Rev V limiter | carried; not swept |
| A13 | lossless lever (joint speed = k × elbow speed) | speed factor 1.5862 | A | torque ratio k implies speed ratio 1/k at the arm | if speed is not multiplied: motor speed SF passes |
| A14 | drivetrain | N = 6 × 5 = 30, η = 0.855 | C/V | Rev C A9 | η must verify |
| A15 | motor required specs (not a part) | peak 1.00 N·m, cont. 0.35 N·m, Kt 0.10 N·m/A, R 0.60 Ω, rotor J 5.0×10⁻⁶ kg·m² | C/V | Rev C A10 spec values | speed SF ≥ 1.2 needs Kt ≤ 0.0820 N·m/A |
| A16 | pack minimum voltage | 6 × 3.0 V = 18.0 V | C | calc_SN5 S23 | 3.6 V/cell: speed SF passes |
| A17 | winding limit / rating ambient | 125 °C / 25 °C | A/V | continuous rating derated to 40 °C ambient | derate factor 0.9220 |
| A18 | shaft yield placeholders | steel 250 MPa, aluminium 276 MPa; τ_y = 0.577 Sy | A/V | generic, must be verified | steel 200 MPa → 14 mm |
| A19 | torsional stress concentration | Kts = 2.0 | A | keyway/flat placeholder | Kts 3.0 → steel 15 mm |
| A20 | lever measurement error | s ±3.0 mm, d ±0.5 mm | C (Rev V assumption) | no instrument chosen | drives lever stack, §5 |
| A21 | guard band on lever | Δk 0.0471 | C (FC Rev V minor #21) | lever can read high | true lever 0.9529: joint need 8.454 N·m |
| A22 | ambient | 0–40 °C | G | parameter block | limiter slip drift with temperature: not computed |

## 1 Requirements and load cases

Arm side = torque felt at the forearm cuff at 100 mm device axis. Joint side = torque at the device joint = arm / k.

| case | definition | arm-side torque (N·m) | joint side at k = 1.0 (N·m) | joint side at k_hi (N·m) | speed |
|---|---|---|---|---|---|
| normal (continuous) | hold 2 kg, forearm horizontal, 50 % assist | 5.149 | 5.149 | 3.246 | 0 |
| normal (moving) | min-jerk move hitting 180 deg/s and 1000 deg/s², swept over ROM (72 starts × 2 directions) | 7.973 at θ 79.9 deg | 7.973 | 5.026 | peak 180 deg/s |
| peak (design basis) | gravity max + peak accel + viscous, coincident | 8.056 | 8.056 | 5.079 | 180 deg/s elbow; 285.5 deg/s joint at k_hi |
| start/stop | peak accel term alone (inertia) | 2.907 | 2.907 | 1.833 | 1000 deg/s² |
| fault: user back-drive | arm peak cap imposed by user at k = 1.0 | 10 | 10.000 | 6.304 | — |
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

No architecture meets the 8 N·m felt cap at 50 % assist with 2 kg on the coincident bound, because the need itself (8.056 N·m) is above it. Any limiter with a non-zero band puts the slip-hi felt torque higher still. That needs a decision (§8).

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
| felt cap check | 8 − need | | margin -0.056 N·m, SF 0.9931 → FAIL |
| peak cap check | 10 − need | | margin 1.944 N·m, SF 1.2414 → PASS |
| Rev C cross-check (no rotor, no carriage) | 0.5(Tg + Jα) | Rev C J 0.32741 | 7.971 N·m; rotor term J_ref 0.0045 kg·m² explains the difference |

### 3.2 Realistic-profile check (not the design basis)

Min-jerk move that hits both peaks: move 53.21 deg in 0.5543 s, started at every 1 deg across the ROM, both directions. Peak need 7.973 N·m at θ 79.9 deg; peak positive power 19.15 W. On this profile the felt cap holds with 0.027 N·m to spare. That margin is small and depends on A5; I keep the coincident bound as the design basis.

### 3.3 Joint need over the lever, and the k < 1 picture

| k | joint need (N·m) | existing limiter low slip ≥ need | existing clamp ≥ need | felt at existing slip-hi (N·m) | felt at existing clamp (N·m) | firmware joint cap 8/k (N·m) | joint speed (deg/s) |
|---|---|---|---|---|---|---|---|
| 0.4138 | 19.468 | FAIL | FAIL | 2.354 | 2.609 | 19.333 | 74.5 |
| 0.6000 | 13.426 | FAIL | FAIL | 3.414 | 3.783 | 13.333 | 108.0 |
| 0.8000 | 10.070 | FAIL | FAIL | 4.552 | 5.043 | 10.000 | 144.0 |
| 1.0000 | 8.056 | FAIL | FAIL | 5.690 | 6.304 | 8.000 | 180.0 |
| 1.1000 | 7.323 | FAIL | FAIL | 6.259 | 6.935 | 7.273 | 198.0 |
| 1.2000 | 6.713 | FAIL | FAIL | 6.828 | 7.565 | 6.667 | 216.0 |
| 1.3000 | 6.197 | FAIL | PASS | 7.396 | 8.196 | 6.154 | 234.0 |
| 1.4000 | 5.754 | FAIL | PASS | 7.965 | 8.826 | 5.714 | 252.0 |
| 1.5000 | 5.370 | FAIL | PASS | 8.534 | 9.456 | 5.333 | 270.0 |
| 1.5862 | 5.079 | PASS | PASS | 9.025 | 10.000 | 5.043 | 285.5 |

Below k = 1 the joint need rises as need/k. At k = 0.4138 it is 19.468 N·m, above every limiter, clamp and motor setting in this package (motor peak SF flips to FAIL in the k sweep). The fitting rule k ≥ 1 is load-bearing.

### 3.4 Existing limiter and clamp against the new need

| check | value | limit | margin | result |
|---|---|---|---|---|
| limiter low slip ≥ joint need at k = 1.0 | 8.056 | 5.148 | -2.908 | FAIL |
| limiter low slip ≥ static hold at k = 1.0 | 5.1485 | 5.1477 | -0.0008 | FAIL |
| clamp ≥ joint need at k = 1.0 | 8.056 | 6.304 | -1.751 | FAIL |
| limiter slip-hi × k_hi ≤ 8 | 9.025 | 8 | -1.025 | FAIL (over 8 above k = 1.4061) |
| clamp × k_hi ≤ 10 | 10.000 | 10 | 0.000 | PASS |

Note: even static holding of 2 kg at k = 1.0 slips the existing limiter, by 0.0008 N·m.

### 3.5 Required limiter band for the new need

Rules: low slip ≥ 1.05 × need / k_lo; slip-hi = low × 1.1053; back-driven slip = low × 1.2247; felt = joint × k.

| item | formula | value | limit | result |
|---|---|---|---|---|
| required low slip (joint) | margin × need / k_lo | 8.458 N·m | — | — |
| required slip-hi (joint) | low × ratio | 9.349 N·m | — | — |
| required back-driven slip / clamp (joint) | low × spread | 10.359 N·m | existing clamp 6.304 | above existing clamp |
| fixed: felt slip-hi at k_hi | slip-hi × k_hi | 14.829 N·m | 8 / 10 | FAIL / FAIL |
| fixed: felt back-driven at k_hi | clamp × k_hi | 16.431 N·m | 10 | FAIL |
| fixed: span needed vs allowed | k_hi/k_lo vs cap/(margin·need·ratio) | 1.5862 vs 0.8557 (8) / 1.0696 (10) | — | FAIL / FAIL |
| fixed: largest k_hi with k_lo = 1.0 | k_lo × allowed span | 0.8557 (8) / 1.0696 (10) | — | below 1.0 at 8 N·m: no lever range works |
| fixed: smallest k_lo with k_hi kept | k_hi / allowed span | 1.8537 (8) / 1.4829 (10) | — | — |
| fixed: largest need that fits full range | cap/(margin·ratio·span) | 4.346 (8) / 5.432 (10) N·m | — | — |
| per-k set: felt slip-hi | margin × need × ratio | 9.349 N·m | 8 / 10 | FAIL / PASS |
| per-k set: felt back-driven | margin × need × spread | 10.359 N·m | 10 | FAIL |
| guard band case | true k = 0.9529 | low slip 8.877 N·m; fixed felt slip-hi 15.562 N·m | — | worse than k = 1.0 |

What would make each pass (bisection in the script, other inputs at base):

| target | largest assist | largest payload (kg) |
|---|---|---|
| need ≤ 8 N·m felt | 0.4965 | 1.980 |
| fixed full-range limiter at 8 N·m | 0.2697 | — |
| fixed full-range limiter at 10 N·m (slip-hi and back-driven) | 0.3043 | 0.868 |
| per-k set limiter, slip-hi ≤ 8 N·m | 0.4279 | — |
| per-k set limiter at 10 N·m (slip-hi and back-driven) | 0.4827 | 1.900 |

### 3.6 Drive: gear chain, torque, speed, power

| quantity | formula | value | spec / SF |
|---|---|---|---|
| gear chain | N = N_pl × N_cap, η = η_pl × η_cap | 30, 0.855 | must verify η |
| joint peak torque (drive output) | need / k_lo | 8.056 N·m | spec ≥ 12.084 N·m at SF 1.5 |
| joint continuous torque | hold / k_lo | 5.149 N·m | — |
| firmware joint cap | 8 / k | 8.000 N·m at k = 1.0, 5.043 N·m at k_hi | below need at every k (felt-cap conflict) |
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

Design torque T = max(10 N·m / k_lo, required back-driven slip, existing clamp) = **10.359 N·m**. d = (16·T·SF·Kts / (π·τ_y))^(1/3), τ_y = 0.577·Sy, SF = 3.0, Kts = 2.0. Rounded up to whole mm.

| material (placeholder) | Sy (MPa) | d required (mm) | d spec (mm) | τ at d spec with Kts (MPa) | SF on torsional yield | result |
|---|---|---|---|---|---|---|
| steel | 250 | 12.995 | 13 | 48.03 | 3.004 | PASS |
| aluminium | 276 | 12.573 | 13 | 48.03 | 3.316 | PASS |

Torsion only. Combined bending from link and cable loads, fatigue, and bearing seats: not computed (§8).

### 3.8 Sensitivity sweeps (other inputs at base)

**payload (kg)**

| value | need arm (N·m) | joint need k_lo (N·m) | profile need (N·m) | per-k felt slip-hi (N·m) | fixed felt slip-hi k_hi (N·m) | motor torque SF | motor speed SF | power (W) | steel shaft (mm) | flips vs base |
|---|---|---|---|---|---|---|---|---|---|---|
| 0.00 | 2.485 | 2.485 | 2.458 | 2.884 | 4.575 | 9.896 | 1.147 | 7.81 | 13 | need <= felt cap (any k): FAIL->PASS; existing limiter low slip >= joint need at k_lo: FAIL->PASS; existing clamp >= joint need at k_lo: FAIL->PASS; existing limiter low slip >= static hold at k_lo: FAIL->PASS; fixed limiter, full range, slip-hi x k_hi <= felt cap: FAIL->PASS; fixed limiter, full range, slip-hi x k_hi <= peak cap: FAIL->PASS; fixed limiter, full range, back-driven clamp x k_hi <= peak cap: FAIL->PASS; per-k set limiter, slip-hi felt <= felt cap: FAIL->PASS; per-k set limiter, back-driven felt <= peak cap: FAIL->PASS |
| 0.50 | 3.878 | 3.878 | 3.837 | 4.500 | 7.139 | 6.438 | 1.116 | 12.18 | 13 | need <= felt cap (any k): FAIL->PASS; existing limiter low slip >= joint need at k_lo: FAIL->PASS; existing clamp >= joint need at k_lo: FAIL->PASS; existing limiter low slip >= static hold at k_lo: FAIL->PASS; fixed limiter, full range, slip-hi x k_hi <= felt cap: FAIL->PASS; fixed limiter, full range, slip-hi x k_hi <= peak cap: FAIL->PASS; fixed limiter, full range, back-driven clamp x k_hi <= peak cap: FAIL->PASS; per-k set limiter, slip-hi felt <= felt cap: FAIL->PASS; per-k set limiter, back-driven felt <= peak cap: FAIL->PASS |
| 1.00 | 5.271 | 5.271 | 5.216 | 6.117 | 9.702 | 4.770 | 1.085 | 16.56 | 13 | need <= felt cap (any k): FAIL->PASS; existing clamp >= joint need at k_lo: FAIL->PASS; existing limiter low slip >= static hold at k_lo: FAIL->PASS; fixed limiter, full range, slip-hi x k_hi <= peak cap: FAIL->PASS; per-k set limiter, slip-hi felt <= felt cap: FAIL->PASS; per-k set limiter, back-driven felt <= peak cap: FAIL->PASS |
| 1.50 | 6.663 | 6.663 | 6.594 | 7.733 | 12.266 | 3.789 | 1.054 | 20.93 | 13 | need <= felt cap (any k): FAIL->PASS; existing limiter low slip >= static hold at k_lo: FAIL->PASS; per-k set limiter, slip-hi felt <= felt cap: FAIL->PASS; per-k set limiter, back-driven felt <= peak cap: FAIL->PASS |
| 2.00 | 8.056 | 8.056 | 7.973 | 9.349 | 14.829 | 3.143 | 1.024 | 25.31 | 13 | none |
| 2.50 | 9.448 | 9.448 | 9.352 | 10.965 | 17.393 | 2.685 | 0.993 | 29.68 | 14 | per-k set limiter, slip-hi felt <= peak cap: PASS->FAIL; motor continuous SF >= 1.5 at 40 C (Rev C spec 0.35 N*m): PASS->FAIL |
| 3.00 | 10.841 | 10.841 | 10.731 | 12.581 | 19.957 | 2.343 | 0.962 | 34.06 | 15 | need <= peak cap (any k): PASS->FAIL; per-k set limiter, slip-hi felt <= peak cap: PASS->FAIL; motor continuous SF >= 1.5 at 40 C (Rev C spec 0.35 N*m): PASS->FAIL |

**assist fraction**

| value | need arm (N·m) | joint need k_lo (N·m) | profile need (N·m) | per-k felt slip-hi (N·m) | fixed felt slip-hi k_hi (N·m) | motor torque SF | motor speed SF | power (W) | steel shaft (mm) | flips vs base |
|---|---|---|---|---|---|---|---|---|---|---|
| 0.30 | 4.833 | 4.833 | 4.784 | 5.609 | 8.898 | 5.192 | 1.095 | 15.18 | 13 | need <= felt cap (any k): FAIL->PASS; existing limiter low slip >= joint need at k_lo: FAIL->PASS; existing clamp >= joint need at k_lo: FAIL->PASS; existing limiter low slip >= static hold at k_lo: FAIL->PASS; fixed limiter, full range, slip-hi x k_hi <= peak cap: FAIL->PASS; fixed limiter, full range, back-driven clamp x k_hi <= peak cap: FAIL->PASS; per-k set limiter, slip-hi felt <= felt cap: FAIL->PASS; per-k set limiter, back-driven felt <= peak cap: FAIL->PASS |
| 0.40 | 6.445 | 6.445 | 6.378 | 7.479 | 11.864 | 3.915 | 1.059 | 20.25 | 13 | need <= felt cap (any k): FAIL->PASS; existing limiter low slip >= static hold at k_lo: FAIL->PASS; per-k set limiter, slip-hi felt <= felt cap: FAIL->PASS; per-k set limiter, back-driven felt <= peak cap: FAIL->PASS |
| 0.50 | 8.056 | 8.056 | 7.973 | 9.349 | 14.829 | 3.143 | 1.024 | 25.31 | 13 | none |
| 0.60 | 9.667 | 9.667 | 9.568 | 11.219 | 17.795 | 2.624 | 0.988 | 30.37 | 14 | per-k set limiter, slip-hi felt <= peak cap: PASS->FAIL; motor continuous SF >= 1.5 at 40 C (Rev C spec 0.35 N*m): PASS->FAIL |
| 0.70 | 11.278 | 11.278 | 11.162 | 13.088 | 20.761 | 2.253 | 0.952 | 35.43 | 15 | need <= peak cap (any k): PASS->FAIL; per-k set limiter, slip-hi felt <= peak cap: PASS->FAIL; motor continuous SF >= 1.5 at 40 C (Rev C spec 0.35 N*m): PASS->FAIL |

**lever k_lo**

| value | need arm (N·m) | joint need k_lo (N·m) | profile need (N·m) | per-k felt slip-hi (N·m) | fixed felt slip-hi k_hi (N·m) | motor torque SF | motor speed SF | power (W) | steel shaft (mm) | flips vs base |
|---|---|---|---|---|---|---|---|---|---|---|
| 0.4138 | 8.056 | 19.468 | 7.973 | 9.349 | 35.837 | 1.310 | 0.771 | 25.31 | 18 | motor peak torque SF >= 1.5 (Rev C spec 1.0 N*m): PASS->FAIL; motor continuous SF >= 1.5 at 40 C (Rev C spec 0.35 N*m): PASS->FAIL |
| 0.6000 | 8.056 | 13.426 | 7.973 | 9.349 | 24.716 | 1.895 | 0.905 | 25.31 | 16 | motor continuous SF >= 1.5 at 40 C (Rev C spec 0.35 N*m): PASS->FAIL |
| 0.8000 | 8.056 | 10.070 | 7.973 | 9.349 | 18.537 | 2.521 | 0.979 | 25.31 | 14 | motor continuous SF >= 1.5 at 40 C (Rev C spec 0.35 N*m): PASS->FAIL |
| 0.9529 | 8.056 | 8.454 | 7.973 | 9.349 | 15.562 | 2.996 | 1.015 | 25.31 | 14 | none |
| 1.0000 | 8.056 | 8.056 | 7.973 | 9.349 | 14.829 | 3.143 | 1.024 | 25.31 | 13 | none |
| 1.1000 | 8.056 | 7.323 | 7.973 | 9.349 | 13.481 | 3.452 | 1.040 | 25.31 | 13 | existing limiter low slip >= static hold at k_lo: FAIL->PASS |
| 1.2000 | 8.056 | 6.713 | 7.973 | 9.349 | 12.358 | 3.761 | 1.053 | 25.31 | 13 | existing limiter low slip >= static hold at k_lo: FAIL->PASS |
| 1.3000 | 8.056 | 6.197 | 7.973 | 9.349 | 11.407 | 4.069 | 1.065 | 25.31 | 12 | existing clamp >= joint need at k_lo: FAIL->PASS; existing limiter low slip >= static hold at k_lo: FAIL->PASS |

**peak speed (deg/s)**

| value | need arm (N·m) | joint need k_lo (N·m) | profile need (N·m) | per-k felt slip-hi (N·m) | fixed felt slip-hi k_hi (N·m) | motor torque SF | motor speed SF | power (W) | steel shaft (mm) | flips vs base |
|---|---|---|---|---|---|---|---|---|---|---|
| 120.00 | 8.056 | 8.056 | 8.056 | 9.349 | 14.829 | 3.143 | 1.535 | 16.87 | 13 | motor speed SF >= 1.2 at k_hi, empty pack, hot winding: FAIL->PASS |
| 150.00 | 8.056 | 8.056 | 8.055 | 9.349 | 14.829 | 3.143 | 1.228 | 21.09 | 13 | motor speed SF >= 1.2 at k_hi, empty pack, hot winding: FAIL->PASS |
| 180.00 | 8.056 | 8.056 | 7.973 | 9.349 | 14.829 | 3.143 | 1.024 | 25.31 | 13 | none |
| 210.00 | 8.056 | 8.056 | 7.483 | 9.349 | 14.829 | 3.143 | 0.877 | 29.53 | 13 | none |
| 240.00 | 8.056 | 8.056 | 6.510 | 9.349 | 14.829 | 3.143 | 0.768 | 33.74 | 13 | none |

**peak accel (deg/s²)**

| value | need arm (N·m) | joint need k_lo (N·m) | profile need (N·m) | per-k felt slip-hi (N·m) | fixed felt slip-hi k_hi (N·m) | motor torque SF | motor speed SF | power (W) | steel shaft (mm) | flips vs base |
|---|---|---|---|---|---|---|---|---|---|---|
| 500.00 | 6.602 | 6.602 | 5.089 | 7.662 | 12.154 | 3.854 | 1.057 | 20.74 | 13 | need <= felt cap (any k): FAIL->PASS; per-k set limiter, slip-hi felt <= felt cap: FAIL->PASS; per-k set limiter, back-driven felt <= peak cap: FAIL->PASS |
| 750.00 | 7.329 | 7.329 | 6.840 | 8.505 | 13.491 | 3.462 | 1.040 | 23.02 | 13 | need <= felt cap (any k): FAIL->PASS; per-k set limiter, back-driven felt <= peak cap: FAIL->PASS |
| 1000.00 | 8.056 | 8.056 | 7.973 | 9.349 | 14.829 | 3.143 | 1.024 | 25.31 | 13 | none |
| 1250.00 | 8.782 | 8.782 | 8.782 | 10.192 | 16.167 | 2.877 | 1.007 | 27.59 | 14 | per-k set limiter, slip-hi felt <= peak cap: PASS->FAIL |
| 1500.00 | 9.509 | 9.509 | 9.509 | 11.036 | 17.505 | 2.653 | 0.990 | 29.87 | 14 | per-k set limiter, slip-hi felt <= peak cap: PASS->FAIL |

**felt cap (N·m)**

| value | need arm (N·m) | joint need k_lo (N·m) | profile need (N·m) | per-k felt slip-hi (N·m) | fixed felt slip-hi k_hi (N·m) | motor torque SF | motor speed SF | power (W) | steel shaft (mm) | flips vs base |
|---|---|---|---|---|---|---|---|---|---|---|
| 8.00 | 8.056 | 8.056 | 7.973 | 9.349 | 14.829 | 3.143 | 1.024 | 25.31 | 13 | none |
| 10.00 | 8.056 | 8.056 | 7.973 | 9.349 | 14.829 | 3.143 | 1.024 | 25.31 | 13 | need <= felt cap (any k): FAIL->PASS; existing limiter high slip x k_hi <= felt cap: FAIL->PASS; per-k set limiter, slip-hi felt <= felt cap: FAIL->PASS |

**b_h (N·m·s/rad)**

| value | need arm (N·m) | joint need k_lo (N·m) | profile need (N·m) | per-k felt slip-hi (N·m) | fixed felt slip-hi k_hi (N·m) | motor torque SF | motor speed SF | power (W) | steel shaft (mm) | flips vs base |
|---|---|---|---|---|---|---|---|---|---|---|
| 0.00 | 8.056 | 8.056 | 7.973 | 9.349 | 14.829 | 3.143 | 1.024 | 25.31 | 13 | none |
| 0.10 | 8.213 | 8.213 | 8.047 | 9.531 | 15.119 | 3.083 | 1.020 | 25.80 | 14 | none |
| 0.50 | 8.841 | 8.841 | 8.369 | 10.260 | 16.275 | 2.867 | 1.006 | 27.78 | 14 | per-k set limiter, slip-hi felt <= peak cap: PASS->FAIL |

**body mass (kg)**

| value | need arm (N·m) | joint need k_lo (N·m) | profile need (N·m) | per-k felt slip-hi (N·m) | fixed felt slip-hi k_hi (N·m) | motor torque SF | motor speed SF | power (W) | steel shaft (mm) | flips vs base |
|---|---|---|---|---|---|---|---|---|---|---|
| 60.00 | 7.509 | 7.509 | 7.432 | 8.714 | 13.823 | 3.368 | 1.036 | 23.59 | 13 | need <= felt cap (any k): FAIL->PASS; existing limiter low slip >= static hold at k_lo: FAIL->PASS; per-k set limiter, back-driven felt <= peak cap: FAIL->PASS |
| 80.00 | 8.056 | 8.056 | 7.973 | 9.349 | 14.829 | 3.143 | 1.024 | 25.31 | 13 | none |
| 100.00 | 8.602 | 8.602 | 8.514 | 9.983 | 15.836 | 2.945 | 1.012 | 27.03 | 14 | motor continuous SF >= 1.5 at 40 C (Rev C spec 0.35 N*m): PASS->FAIL |

**limiter margin**

| value | need arm (N·m) | joint need k_lo (N·m) | profile need (N·m) | per-k felt slip-hi (N·m) | fixed felt slip-hi k_hi (N·m) | motor torque SF | motor speed SF | power (W) | steel shaft (mm) | flips vs base |
|---|---|---|---|---|---|---|---|---|---|---|
| 1.00 | 8.056 | 8.056 | 7.973 | 8.904 | 14.123 | 3.143 | 1.024 | 25.31 | 13 | per-k set limiter, back-driven felt <= peak cap: FAIL->PASS |
| 1.05 | 8.056 | 8.056 | 7.973 | 9.349 | 14.829 | 3.143 | 1.024 | 25.31 | 13 | none |
| 1.10 | 8.056 | 8.056 | 7.973 | 9.794 | 15.536 | 3.143 | 1.024 | 25.31 | 14 | none |

**steel Sy (MPa)**

| value | need arm (N·m) | joint need k_lo (N·m) | profile need (N·m) | per-k felt slip-hi (N·m) | fixed felt slip-hi k_hi (N·m) | motor torque SF | motor speed SF | power (W) | steel shaft (mm) | flips vs base |
|---|---|---|---|---|---|---|---|---|---|---|
| 200.00 | 8.056 | 8.056 | 7.973 | 9.349 | 14.829 | 3.143 | 1.024 | 25.31 | 14 | none |
| 250.00 | 8.056 | 8.056 | 7.973 | 9.349 | 14.829 | 3.143 | 1.024 | 25.31 | 13 | none |
| 350.00 | 8.056 | 8.056 | 7.973 | 9.349 | 14.829 | 3.143 | 1.024 | 25.31 | 12 | none |

**motor peak spec (N·m)**

| value | need arm (N·m) | joint need k_lo (N·m) | profile need (N·m) | per-k felt slip-hi (N·m) | fixed felt slip-hi k_hi (N·m) | motor torque SF | motor speed SF | power (W) | steel shaft (mm) | flips vs base |
|---|---|---|---|---|---|---|---|---|---|---|
| 0.80 | 8.056 | 8.056 | 7.973 | 9.349 | 14.829 | 2.514 | 1.024 | 25.31 | 13 | none |
| 1.00 | 8.056 | 8.056 | 7.973 | 9.349 | 14.829 | 3.143 | 1.024 | 25.31 | 13 | none |
| 1.20 | 8.056 | 8.056 | 7.973 | 9.349 | 14.829 | 3.771 | 1.024 | 25.31 | 13 | none |

**Kts**

| value | need arm (N·m) | joint need k_lo (N·m) | profile need (N·m) | per-k felt slip-hi (N·m) | fixed felt slip-hi k_hi (N·m) | motor torque SF | motor speed SF | power (W) | steel shaft (mm) | flips vs base |
|---|---|---|---|---|---|---|---|---|---|---|
| 1.00 | 8.056 | 8.056 | 7.973 | 9.349 | 14.829 | 3.143 | 1.024 | 25.31 | 11 | none |
| 2.00 | 8.056 | 8.056 | 7.973 | 9.349 | 14.829 | 3.143 | 1.024 | 25.31 | 13 | none |
| 3.00 | 8.056 | 8.056 | 7.973 | 9.349 | 14.829 | 3.143 | 1.024 | 25.31 | 15 | none |

**lossless lever (A13)**

| value | need arm (N·m) | joint need k_lo (N·m) | profile need (N·m) | per-k felt slip-hi (N·m) | fixed felt slip-hi k_hi (N·m) | motor torque SF | motor speed SF | power (W) | steel shaft (mm) | flips vs base |
|---|---|---|---|---|---|---|---|---|---|---|
| True | 8.056 | 8.056 | 7.973 | 9.349 | 14.829 | 3.143 | 1.024 | 25.31 | 13 | none |
| False | 8.056 | 8.056 | 7.973 | 9.349 | 14.829 | 3.158 | 1.625 | 25.31 | 13 | motor speed SF >= 1.2 at k_hi, empty pack, hot winding: FAIL->PASS |

**cell min (V)**

| value | need arm (N·m) | joint need k_lo (N·m) | profile need (N·m) | per-k felt slip-hi (N·m) | fixed felt slip-hi k_hi (N·m) | motor torque SF | motor speed SF | power (W) | steel shaft (mm) | flips vs base |
|---|---|---|---|---|---|---|---|---|---|---|
| 3.00 | 8.056 | 8.056 | 7.973 | 9.349 | 14.829 | 3.143 | 1.024 | 25.31 | 13 | none |
| 3.30 | 8.056 | 8.056 | 7.973 | 9.349 | 14.829 | 3.143 | 1.144 | 25.31 | 13 | none |
| 3.60 | 8.056 | 8.056 | 7.973 | 9.349 | 14.829 | 3.143 | 1.264 | 25.31 | 13 | motor speed SF >= 1.2 at k_hi, empty pack, hot winding: FAIL->PASS |

Summary of pass → fail flips: payload ≥ 2.5 kg or assist ≥ 0.60 (per-k slip-hi over 10 N·m, motor continuous SF); payload 3.0 kg or assist 0.70 (need over 10 N·m); accel ≥ 1250 deg/s² and b_h 0.5 (per-k slip-hi over 10 N·m); k_lo ≤ 0.8 (motor continuous SF; motor peak SF at 0.4138); body mass 100 kg (motor continuous SF).

## 4 Parts and BOM (required specs only)

| item | qty | required specs | candidate type / family | material / process | confidence |
|---|---|---|---|---|---|
| motor | 1 | peak ≥ 0.4773 N·m, cont. ≥ 0.3266 N·m rated at 25 °C, speed ≥ 1713.1 rpm at 18.0 V with Kt ≤ 0.0820 N·m/A, rotor J ≤ 5.0×10⁻⁶ kg·m², winding ≥ 125 °C | brushless, low-cogging | — | must be verified against datasheet |
| planetary stage | 1 | ratio 6, η ≥ 0.90, output rating ≥ required slip-hi / (N_cap·η_cap) = 1.968 N·m | planetary gearhead | steel gears | must be verified against datasheet |
| capstan drive | 1 | ratio 5, η ≥ 0.95 | cable capstan | steel rope, Al drum | must be verified against datasheet |
| slip limiter | 1 | low slip 8.458 N·m (k = 1.0) or per-k set, band ratio ≤ 1.1053, back-driven ≤ felt 10 N·m / k | friction or spring-wrap slip clutch | — | must be verified against datasheet |
| joint output shaft | 1 | Ø ≥ 13 mm steel (Sy ≥ 250 MPa) or Ø ≥ 13 mm Al (Sy ≥ 276 MPa), T design 10.359 N·m | solid shaft with flat/key | machined | must be verified against datasheet (material cert) |
| joint encoder + torque sense | 1 | measures joint angle, speed and torque for the firmware cap 8/k | absolute encoder + strain-gauge torque sense | — | must be verified against datasheet |
| motor driver | 1 | peak ≥ 3.182 A, cont. ≥ 2.007 A, bus 18.0 V minimum, STO input | BLDC servo driver | — | must be verified against datasheet |
| forearm interface (P+R rail) | 1 | lever range k 1.0–1.5862, lever measurement s ±3.0 mm, d ±0.5 mm | ball-guide rail + carriage + link | Al link | must be verified against datasheet |
| cuffs and straps | 2 | clearance ≥ 10 mm through ROM | shell cuffs | polymer shell | must be verified against datasheet |
| hard stops | 2 | angle WC ≤ 1.0 deg | steel stop pin | steel pin in Al | known standard (pin), geometry from Rev C |
| e-stop + STO wiring | 1 | removes drive torque in hardware | latching e-stop | — | must be verified against datasheet |

Arm-borne mass (Rev C budget, carried): 1.258 kg vs 1.5 kg limit, margin 0.242 kg → PASS. The shaft change is not yet in the budget. Rough cost (estimate, Rev C items): 1520 USD.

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
| lever measurement at k = 1.0 (s = d = 100 mm) | elbow axis landmark, device axis | s ±3.0, d ±0.5 mm | Δk WC 0.0352 / RSS 0.0304 vs guard 0.0471 | PASS |
| forearm cuff vs upper cuff | upper-arm axis | Rev C geometry | min clearance 31.79 mm at 117.0 deg; static (at 5 deg) 155.83 mm | margin 21.79 mm → PASS |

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
| T7 felt cap | fixture at k = 1.0 and k = 1.5862, force at cuff | felt ≤ 8 N·m in normal use, ≤ 10 N·m at any slip | above either |
| T8 shaft proof | static torque 15.538 N·m (1.5 × design) | no permanent twist | twist |
| T9 clearance | rotate fixture 5–130 deg | ≥ 10 mm everywhere | below |
| T10 jam | locked joint, motor at peak command | limiter slips, joint ≤ 9.349 N·m | joint over it |
| T11 user-catch substitute (replaces 59-person B-A15) | fixture arm with relaxed-arm inertia J 0.33314 kg·m² | pass/fail numbers not computed in this rev | — |

## 7 Safety

| hazard | control | number |
|---|---|---|
| crush at elbow flexion | hard stops + cuff clearance | clearance ≥ 10 mm (min 31.79 mm) |
| over-torque at the arm | firmware cap 8/k + mechanical limiter | felt cap breached by need itself (8.056 N·m); fixed limiter felt up to 14.829 N·m |
| pinch at capstan and rail | guard covers over rope, drum and carriage | guard design not computed |
| e-stop | latching e-stop cuts drive via STO (hardware) | STO timing carried from calc_SN5; not recomputed here |
| stored energy | spring/pretension in capstan, battery pack | pack 18.0 V min; rope pretension not recomputed |
| isolation | bench supply isolated from fixture frame; no person in loop in v1 | — |
| lockout | remove pack / bench supply before changing limiter setting or lever | — |

## 8 Open risks (ranked) and handoff checklist

| rank | risk | owner |
|---|---|---|
| 1 | Need 8.056 N·m is above the 8 N·m felt cap at every k. Choices: accept 10 N·m as the working cap, lower assist to ≤ 0.4965, payload ≤ 1.980 kg, accel ≤ 980.8 deg/s², or use the profile basis (7.973 N·m). | Charlie (decision) |
| 2 | Fixed full-range limiter infeasible at both caps; per-k set limiter back-driven felt 10.359 N·m > 10 N·m. Needs a smaller spread than 1.2247 or margin 1.00. | Charlie / Hardware Engineer |
| 3 | Existing limiter slips at static hold of 2 kg at k = 1.0 (by 0.0008 N·m) and existing clamp blocks need below k = 1.2778. | Hardware Engineer |
| 4 | Motor speed SF 1.0236 < 1.2 at k_hi with lossless-lever assumption A13; passes if A13 is wrong, at ≤ 153.5 deg/s, or Kt ≤ 0.0820. | Hardware Engineer |
| 5 | 8 and 10 N·m caps are unsourced placeholders. | Researchy / Charlie |
| 6 | Not computed: shaft combined bending + fatigue, bearing seats and fits, limiter slip drift over 0–40 °C, guard design, STO/e-stop timing for new torques, fixture pass/fail for the B-A15 substitute, battery for the new duty. | Hardware Engineer |

Handoff checklist (every 'must be verified'):

| # | item | value used |
|---|---|---|
| 1 | segment mass fractions (Winter) | 0.016 / 0.006 |
| 2 | drivetrain efficiency | η_pl 0.90, η_cap 0.95 |
| 3 | motor peak / continuous / Kt / R / rotor J | 1.00 / 0.35 N·m, 0.10 N·m/A, 0.60 Ω, 5.0×10⁻⁶ kg·m² |
| 4 | winding temperature limit | 125 °C |
| 5 | shaft yield, steel / Al | 250 / 276 MPa |
| 6 | stress concentration Kts | 2.0 |
| 7 | limiter band ratio and spread | 1.1053 / 1.2247 |
| 8 | planetary output rating | ≥ 1.968 N·m |
| 9 | driver current | 3.182 A peak |
| 10 | shaft fit limits | ISO 286 table |
| 11 | arm caps 8 / 10 N·m | UNSOURCED placeholder |
| 12 | lever measurement error | ±3.0 / ±0.5 mm |

## 9 Appendix: calc script

Full script `calc_SN5_DailyLiving_RevA.py` (renderer and numcheck are beside it in /workspace/exo/):

```python
"""SN5_DailyLiving_RevA calc script, Rev A, 2026-12-02 (Hardware Engineer).
S-N5 sizing recomputed for the daily-living target (Charlie 2026-12-02 via Seren): 2 kg payload, 50 % assist,
180 deg/s, 1,000 deg/s^2, lever k = 1.0 .. k_hi (fitting rule, Charlie 2026-11-28), arm caps 8 N*m felt / 10 N*m peak
(UNSOURCED placeholder), joint clamp 6.304 N*m, bench-only v1.
Every number in SN5_DailyLiving_Package_RevA.md comes from this file via SN5_DailyLiving_RevA_out.json.

Sources (read-only, never edited):
  calc_revC.py            imported: arm model inputs, drivetrain, interface lever range, clearance, stack, mass/cost (cross-checked)
  benchC_rules_out.json   read: Rev U limiter forward slip hi, k range, planetary spread
  SN5_RevV_out.json       read: old need 4.838 N*m, limiter low slip 5.148 N*m, clamp 6.304 N*m (cross-checked)
  calc_SN5.py             NOT imported (slow; its arm_model and min-jerk replay are re-implemented here and the old
                          4.838 N*m need is reproduced as a cross-check assert)
Frames: arm torque = k x joint torque (Rev U / Rev V basis). Need is computed ARM side; joint need = need / k.
Run: python3 calc_SN5_DailyLiving_RevA.py ; python3 render_SN5_DailyLiving_RevA_md.py ; python3 numcheck_SN5_DailyLiving_RevA.py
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
    T_felt=Q(8.0, "N*m"), T_peak=Q(10.0, "N*m"),        # arm-side caps at 100 mm device axis (UNSOURCED placeholder)
    k_lo=1.0,                                            # fitting rule: lever >= 1 over the whole ROM (Charlie 2026-11-28)
    T_clamp=Q(6.304261267443454, "N*m"),                 # joint clamp = 10 N*m / k_hi (Rev U D-1)
    m_arm_lim=Q(1.5, "kg"), T_amb_lo=Q(0, "degC"), T_amb_hi=Q(40, "degC"), e_axis=Q(100, "mm"),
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
    Sy_steel=Q(250, "MPa"),  # A/V generic low-end steel yield placeholder
    Sy_al=Q(276, "MPa"),     # C (Rev C Sy) / V aluminium yield placeholder
    Kts=2.0,                 # A: torsional stress concentration at a keyway/flat (placeholder, must verify)
    d_step=Q(1, "mm"),       # shaft diameter rounded up to whole mm
    ds=Q(3.0, "mm"), dd=Q(0.5, "mm"),   # C (Rev V ASSUMPTION): lever measurement error bounds s and d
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
    w_pk=[120, 150, 180, 210, 240], a_pk=[500, 750, 1000, 1250, 1500], T_felt=[8.0, 10.0],
    b_h=[0.0, 0.1, 0.5], m_body=[60, 80, 100], lim_margin=[1.00, 1.05, 1.10],
    Sy_steel=[200, 250, 350], Tm_pk=[0.8, 1.0, 1.2], Kts=[1.0, 2.0, 3.0], ideal_link=[True, False],
    V_cell_min=[3.0, 3.3, 3.6],
)
# ==============================================================================

def arm_model(P, payload=True):
    """calc_SN5 arm_model: J = Rev C J (arm + payload + device) + reflected rotor + carriage; Mr adds carriage."""
    m_fa = P["f_forearm"]*P["m_body"]; m_h = P["f_hand"]*P["m_body"]
    r_fa = P["com_fa"]*P["L_fa"]; r_h = P["L_fa"]+P["hand_off"]; r_p = P["L_fa"]+P["pay_off"]
    mp = P["m_pay"] if payload else Q(0, "kg")
    N = P["N_pl"]*P["N_cap"]
    J = (m_fa*(r_fa**2 + (P["rg_fa"]*P["L_fa"])**2) + m_h*r_h**2 + mp*r_p**2 + P["m_dev_fa"]*P["r_dev_fa"]**2
         + P["J_rot"]*N**2 + P["m_carr"]*P["s_mid"]**2).to("kg*m^2")
    Mr = (m_fa*r_fa + m_h*r_h + mp*r_p + P["m_dev_fa"]*P["r_dev_fa"] + P["m_carr"]*P["s_mid"]).to("kg*m")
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
    R = {}; chk = {}
    J, Mr, m_fa, m_h = arm_model(P)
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
             prof_n=int(len(starts)), prof_felt_margin=P["T_felt"].m_as("N*m") - prof_T,
             prof_j_klo=prof_T/P["k_lo"], prof_j_khi=prof_T/P["k_hi"], hold_j_khi=T_hold.m/P["k_hi"],
             start_arm=P["assist"]*T_in.m, start_j_klo=P["assist"]*T_in.m/P["k_lo"], start_j_khi=P["assist"]*T_in.m/P["k_hi"])
    # --- 3.3 lever frame: joint need over k
    k_lo, k_hi = P["k_lo"], P["k_hi"]; nd = need.m
    R.update(nj_klo=nd/k_lo, nj_khi=nd/k_hi, hold_j_klo=T_hold.m/k_lo, need_ratio_old=nd/P["T_need_old"].m_as("N*m"),
             need_delta_old=nd - P["T_need_old"].m_as("N*m"))
    Tf, Tp = P["T_felt"].m_as("N*m"), P["T_peak"].m_as("N*m")
    R.update(felt_margin=Tf - nd, felt_over_pct=100*(nd/Tf - 1), peak_margin=Tp - nd, peak_SF=Tp/nd, felt_SF=Tf/nd)
    chk["need <= felt cap (any k)"] = bool(nd <= Tf)
    chk["need <= peak cap (any k)"] = bool(nd <= Tp)
    # --- 3.4 existing limiter and clamp vs new need
    lo, hi, cl = P["lim_lo"].m_as("N*m"), P["lim_hi"].m_as("N*m"), P["T_clamp"].m_as("N*m")
    r_band = hi/lo
    R.update(r_band=r_band, lim_k_min=nd/lo, clamp_k_min=nd/cl, lim_margin_klo=lo - nd/k_lo, clamp_margin_klo=cl - nd/k_lo,
             lim_hi_felt_khi=hi*k_hi, clamp_felt_khi=cl*k_hi, hold_margin_lim=lo - T_hold.m/k_lo,
             lim_felt_k_over8=Tf/hi)
    chk["existing limiter low slip >= joint need at k_lo"] = bool(lo >= nd/k_lo)
    chk["existing clamp >= joint need at k_lo"] = bool(cl >= nd/k_lo)
    chk["existing limiter low slip >= static hold at k_lo"] = bool(lo >= T_hold.m/k_lo)
    chk["existing limiter high slip x k_hi <= felt cap"] = bool(hi*k_hi <= Tf)
    chk["existing clamp x k_hi <= peak cap"] = bool(cl*k_hi <= Tp + 1e-9)
    # --- 3.5 required limiter for new need (fixed, full range k_lo..k_hi) and per-k set limiter
    lo_req = P["lim_margin"]*nd/k_lo; hi_req = lo_req*r_band; cl_req = lo_req*P["spread"]
    span = k_hi/k_lo; span_allow_felt = Tf/(nd*P["lim_margin"]*r_band); span_allow_peak = Tp/(nd*P["lim_margin"]*r_band)
    R.update(lo_req=lo_req, hi_req=hi_req, cl_req=cl_req, felt_hi_khi=hi_req*k_hi, felt_cl_khi=cl_req*k_hi,
             span=span, span_allow_felt=span_allow_felt, span_allow_peak=span_allow_peak,
             khi_max_felt=k_lo*span_allow_felt, khi_max_peak=k_lo*span_allow_peak,
             klo_min_felt=k_hi/span_allow_felt, klo_min_peak=k_hi/span_allow_peak,
             need_max_fixed_felt=Tf/(P["lim_margin"]*r_band*span), need_max_fixed_peak=Tp/(P["lim_margin"]*r_band*span),
             perk_felt_hi=nd*P["lim_margin"]*r_band, perk_felt_cl=nd*P["lim_margin"]*P["spread"])
    R.update(perk_cl_over=R["perk_felt_cl"] - Tp, lim_hi_felt_margin=Tf - hi*k_hi, clamp_felt_margin=Tp - cl*k_hi,
             pl_rating_req=hi_req/(P["N_cap"]*P["eta_cap"]), T3_lim_j=Tp/k_hi, user_bd_j=Tp/k_lo)
    chk["fixed limiter, full range, slip-hi x k_hi <= felt cap"] = bool(hi_req*k_hi <= Tf)
    chk["fixed limiter, full range, slip-hi x k_hi <= peak cap"] = bool(hi_req*k_hi <= Tp)
    chk["fixed limiter, full range, back-driven clamp x k_hi <= peak cap"] = bool(cl_req*k_hi <= Tp)
    chk["per-k set limiter, slip-hi felt <= felt cap"] = bool(R["perk_felt_hi"] <= Tf)
    chk["per-k set limiter, slip-hi felt <= peak cap"] = bool(R["perk_felt_hi"] <= Tp)
    chk["per-k set limiter, back-driven felt <= peak cap"] = bool(R["perk_felt_cl"] <= Tp)
    # guard band: fitted lever may read high by guard_dk, so true lever can be k_lo - guard
    k_g = k_lo - P["guard_dk"]
    R.update(k_guard=k_g, nj_guard=nd/k_g, lo_req_guard=P["lim_margin"]*nd/k_g,
             felt_hi_khi_guard=P["lim_margin"]*nd/k_g*r_band*k_hi)
    # lever measurement stack at s = d = device axis (k = 1)
    s0 = P["e_axis"].m_as("mm"); d0 = s0
    dk_wc = (s0 + P["ds"].m_as("mm"))/(d0 - P["dd"].m_as("mm")) - s0/d0
    dk_rss = math.hypot(P["ds"].m_as("mm")/d0, s0*P["dd"].m_as("mm")/d0**2)
    R.update(dk_wc=dk_wc, dk_rss=dk_rss)
    chk["lever stack WC <= guard band"] = bool(dk_wc <= P["guard_dk"])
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
             stall_j=P["Tm_pk"].m_as("N*m")*N*eta, firm_cap_j_klo=Tf/k_lo, firm_cap_j_khi=Tf/k_hi)
    chk["motor peak torque SF >= 1.5 (Rev C spec 1.0 N*m)"] = bool(R["Tm_SF"] >= P["SF_motor"])
    chk["motor speed SF >= 1.2 at k_hi, empty pack, hot winding"] = bool(R["spd_SF"] >= P["SF_speed"])
    chk["motor continuous SF >= 1.5 at 40 C (Rev C spec 0.35 N*m)"] = bool(R["therm_SF"] >= P["SF_therm"])
    chk["motor stall at joint > required limiter slip-hi (limiter, not motor, is the ceiling)"] = bool(R["stall_j"] > hi_req)
    # --- 3.7 shaft (joint output shaft, solid, torsion)
    T_sh = max(Tp/k_lo, cl_req, cl)       # user-imposed peak at k_lo, or the back-driven clamp, whichever is higher
    def d_req(Sy):
        tau = 0.577*Sy.m_as("MPa")
        return (16*T_sh*1e3*P["SF_shaft"]*P["Kts"]/(math.pi*tau))**(1/3)
    dst = P["d_step"].m_as("mm")
    shaft = {}
    for nm, Sy in (("steel", P["Sy_steel"]), ("al", P["Sy_al"])):
        dr = d_req(Sy); dc = math.ceil(dr/dst - 1e-9)*dst
        tau_c = 16*T_sh*1e3*P["Kts"]/(math.pi*dc**3)
        shaft[nm] = dict(Sy=Sy.m_as("MPa"), d_req=dr, d_sel=dc, tau=tau_c, SF=0.577*Sy.m_as("MPa")/tau_c)
        chk[f"shaft ({nm}) SF >= 3 on torsional yield"] = bool(shaft[nm]["SF"] >= P["SF_shaft"])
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
    chk["arm-borne mass <= 1.5 kg"] = bool(R["m_arm"] <= P["m_arm_lim"].m_as("kg"))
    R["chk"] = chk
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
assert abs(P["T_clamp"].m - RV["inputs"]["clamp"]) < 1e-9 and abs(P["T_clamp"].m - P["T_peak"].m/P["k_hi"]) < 1e-9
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
        rows.append(dict(v=v, **{k: r[k] for k in KEYS}, shaft_steel=r["shaft"]["steel"]["d_sel"],
                         flips=[(c, "PASS->FAIL" if R["chk"][c] else "FAIL->PASS") for c in fl]))
        for c in fl: flips.append(dict(param=name, v=v, check=c, dir="PASS->FAIL" if R["chk"][c] else "FAIL->PASS"))
    sweeps[name] = rows

def solve(name, check_fn, lo, hi, n=60):
    """largest value of parameter `name` in [lo, hi] where check_fn(compute) holds (monotone assumed, bisection)."""
    for _ in range(n):
        mid = (lo+hi)/2; Pp = copy.deepcopy(P); setp(Pp, name, mid)
        lo, hi = (mid, hi) if check_fn(compute(Pp)) else (lo, mid)
    return lo
F, Pk = P["T_felt"].m, P["T_peak"].m
SOLVE = dict(
    assist_felt=solve("assist", lambda r: r["need"] <= F, 0.0, 1.0),
    pay_felt=solve("m_pay", lambda r: r["need"] <= F, 0.0, 5.0),
    a_felt=solve("a_pk", lambda r: r["need"] <= F, 0.0, 3000.0),
    assist_fixed_felt=solve("assist", lambda r: r["felt_hi_khi"] <= F, 0.0, 1.0),
    assist_fixed_peak=solve("assist", lambda r: r["felt_hi_khi"] <= Pk and r["felt_cl_khi"] <= Pk, 0.0, 1.0),
    assist_perk_felt=solve("assist", lambda r: r["perk_felt_hi"] <= F, 0.0, 1.0),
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
                           felt_lim_hi=P["lim_hi"].m*k, felt_clamp=P["T_clamp"].m*k, firm_cap_j=F/k,
                           felt_perk_hi=R["perk_felt_hi"], wj=P["w_pk"].m*k))

def mag(x):
    if isinstance(x, Q): return dict(v=float(x.m), unit=f"{x.units:~}")
    return x
O = dict(meta=dict(name="SN5_DailyLiving_RevA", rev="A", date="2026-12-02", author="Hardware Engineer"),
         P={k: mag(v) for k, v in P.items()}, R=R, XC=XC, sweeps=sweeps, flips=flips, SOLVE=SOLVE, lever_rows=lever_rows,
         n_chk=len(R["chk"]), n_pass=sum(R["chk"].values()))
(ROOT / "SN5_DailyLiving_RevA_out.json").write_text(json.dumps(O, indent=1, default=float))
if __name__ == "__main__":
    print(json.dumps({k: v for k, v in R.items() if k not in ("clr_tab", "mass")}, indent=1, default=float))
    print("XC", XC); print("SOLVE", SOLVE)
    for f_ in flips: print("FLIP", f_)
```
