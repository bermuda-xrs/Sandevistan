# S-N5 Safety Torque Shield: design package, Rev B1, 2026-11-11

Author: Hardware Engineer. Script `/workspace/exo/calc_SN5.py` (Rev B), imports Rev C model `/workspace/exo/calc_revC.py`. Renderer and number check: `/workspace/exo/render_SN5.py`. Rev A kept as `calc_SN5_revA.py`. All numbers come from the script. Everything is simulation or analysis. Nothing is measured.

## Change log (Rev B → Rev B1, wording fix plus a gate change; not a checker round)
- FC row 4 (provisional round 2): the 10 N·m arm limit at 100 mm is **not proven** until the capstan back-drive efficiency η_cap,bd is measured. The clutch is set for η_cap,bd = 0.95. If the real value is 0.90, the 100 mm case reaches 10.56 N·m at the arm (6.654 N·m at the joint). At 0.85 it reaches 11.18 N·m. Any real value below 0.95 breaks the limit, because the setting has zero margin. Test T04b decides it.
- FC row B, Seren's decision: vcap_assist is out of the gate and marked n/a, since it tests the voltage-cap option, which is a logged dead end. It still computes FAIL for reference. It does not depend on the current limit.
- Self-found error: the Rev B assumptions row S1 said that at k = 1.000 only vcap_assist fails. The Rev B sweep also showed emg_off failing there. The row now reads from the sweep.
- Everything else is unchanged from Rev B. The script was rerun in full.

## Change log (Rev A → Rev B, Fact Checker round 1 plus room flags)
| FC # | Flag | Rev B fix |
|---|---|---|
| 1 | Back-drive speed 360 deg/s too low | S19 = 700 deg/s (Adamovich 1997 upper), S19b = 1066 deg/s sport case |
| 2 | Current limit is not a hard cap: rectified diode current above back-EMF onset | Hard bound = spring-wrap slip clutch at the planetary output, sized for the back-driven direction (3.5b). Onset speeds computed (3.5a). Blocking diode and d-axis braking left out for now (3.5c) |
| 3 | 18.8 V back-EMF "above the bus" wording | Corrected: onset compared against empty, nominal and full pack (3.5a) |
| 5 | Clipping left out the drive limit | Replay now includes the drive limit: 25.9 % clipped, FAIL (3.3, R1) |
| 6 | Largest command change mislabelled | It is the start-up step at t = 0; after 100 ms it is 0.00 N·m (3.3) |
| 8 | Tank with constant refill is a power limit | Constant refill removed (S6 = 0.0 W). Tank refills only from energy the arm returns. Bound is E_max (3.4) |
| 9 | k fixed at fitting; 100 mm offset gives 10.02 N·m | Clutch bound set to min(T_cap, 10/k_100) = 6.304 N·m joint, so the 100 mm case is 10.00 N·m at the arm, zero margin (3.5b) |
| 12 | Runaway pass rule written to clear | Runaway rows are now reference data, not passes (3.6) |
| 15 | Fault drop margin and step size | 0.1 ms step. Base case now b_h = 0.0 (Researchy S12: FC's bound is the defensible one). rate_dn 50 → 40 N·m/s so e-stop drop is 8.765 deg (3.8). Cost: EMG off from full cap 198.1 ms vs 200 ms |
| 17 | Stop impact torque | Not computed (stop stiffness unknown), UNVERIFIED (R6) |
| 21 | Rollback asserted, not simulated (Critique: replay is open loop) | Closed-loop rollback simulated on the negative-damping fault (3.9) |
| 23 | Device mass double-counted; carriage missing from Mr | J = 0.3331 kg·m², Mr = 1.050 kg·m. Normal peak need is now 4.84 N·m |

Unchanged on purpose: the drive current limit stays at Rev A's 1.605 A until Charlie picks R1 (Seren's instruction). So normal_clip_hw and fwd_assist still FAIL at baseline; they belong to R1. vcap_assist is n/a (Rev B1). Whether that limit covers resisting torque waits for round 2. Left out for now: blocking diode and d-axis braking (need IMU elbow-speed data). Researchy's wrist acceleration figure is not used anywhere.

## 0. Assumptions
| ID | Parameter | Value | Why | Flips (sweep) |
|---|---|---|---|---|
| S1 | k_ratio | 1.266 | Rev C slider-free | 1.000: fails emg_off. 1.586: arm torque 10.00 N·m (R4) |
| S3/S3b | w_soft / w_hard, b_sh | 180 / 240 deg/s, 2.0 N·m·s/rad | Rev C peak speed | b_sh 0.0: run_speed fails |
| S4 | rate_up / rate_dn / rate_cut | 150 / 40 / 1000 N·m/s | latency, fault drop at b_h = 0 | rate_up 50: rise_vs_lat, rollback. rate_dn 30: emg_off. rate_dn 50: estop_drop. rate_dn 150: estop_drop, comm_drop |
| S5 | tank_fac | 1.5 | E_max = 1.5 × normal peak drain | 1.1–3.0: no flip |
| S6 | P_refill | 0.0 W | passivity (FC #8) | — |
| S8 | EMG loss detection | 50 ms | assumed | 100 ms: emg_off |
| S10 | user reaction time | 200 ms | unsourced | 300 ms: estop_drop, comm_drop, emg_drop |
| S12 | relaxed elbow damping b_h | 0.0 N·m·s/rad | lower bound; Researchy S12: no defensible positive constant | 0.1 and 0.5: no extra flip |
| S15 | live rollback trigger | > 3.0 × replay rate over 60 s, or tank empty | assumed | — |
| S18 | drive current tolerance | ±5 % | must verify | no flip |
| S19 / S19b | back-drive speed | 700 / 1066 deg/s | FC #1 sources | — |
| S21 | whole-drive back-drive efficiency η_bd | 0.80 | Rev C, must verify | 1.00: normal_clip_hw and fwd_assist pass |
| S23 | empty cell | 3.0 V | 6S empty = 18.0 V | — |
| S28 | spring-wrap calibration tolerance | ±5 % | SDP-SI "on request" per Researchy; must verify | ±10 %: cl_fwd fails. Required: ≤ ±8.1 % |
| S28b | breakaway after rest / set torque | 1.00 | spring-wrap claim, unverified | 1.10: cl_fwd fails (1.05 passes) |
| S30 | wear-test slips | 1000 | assumed test length | not swept |
| S29 | capstan back-drive efficiency η_cap,bd | 0.95 | = Rev C η_cap; no source for 1/η_cap,bd | 0.85: cl_fwd fails. Flip at 0.893 |

Carried from Rev C: N = 30 (planetary 6 × capstan 5), η = 0.855, η_cap = 0.95, Kt = 0.10 N·m/A, R = 0.60 Ω, bus 21.6 V nom / 25.2 V max.

Clutch bound (joint, back-driven): T_cl = min(T_cap, T_arm_hard/k_100) = min(6.32, 10/1.586) = **6.304 N·m**.

Cap: T_cap = min(T_cap_m, T_arm_op/k) = min(7.90, 8/1.266) = **6.32 N·m** joint, 8.00 N·m arm.

## 1. Requirements
| Req | Value |
|---|---|
| Joint torque, any controller or electronics fault, applied or resisting | ≤ 6.32 N·m joint, ≤ 8 N·m arm at k = 1.266, ≤ 10 N·m arm at the 100 mm offset |
| Back-driven by the arm | up to 700 deg/s, checked to 1066 deg/s |
| ROM, speed, rate | stops 5–130 deg; no added speed above 240 deg/s; rise ≤ 150 N·m/s |
| Passivity | net non-gravity energy into the user ≤ E_max + energy the arm returned |
| Signal/comm loss | ≤ 0.50 N·m at arm within 200 ms; drop ≤ 10 deg |
| Normal use | ≤ 1 % of samples clipped, drive limit and clutch included |

Load cases: normal reach 20–110 deg min-jerk, 2 kg payload, 20 cycles; runaway (±100 N·m command); negative-damping controller; comm, EMG and e-stop at a 90 deg hold; back-drive 700 and 1066 deg/s, STO on.

## 2. Concept and architecture
Stack, top to bottom: shield in firmware (cap, ROM taper, velocity taper plus braking, rate limit, energy tank) → drive current limit → **spring-wrap slip clutch at the planetary output (hard bound)** → capstan → hard stops. Bus clamp (brake chopper) from Rev A stays. Watchdog, e-stop to STO, update gate, log.

Why a spring-wrap clutch, not a dry friction clutch (named alternative): Researchy's sources give the friction type about 2.5× breakaway after rest, about ±20 % stock tolerance and 70–80 % torque decay while slipping. Any of those breaks the tolerance window in 3.5b. The spring-wrap type is quoted with ±5 % calibration on request (SDP-SI family, up to 480 ozf·in ≈ 3.39 N·m). Those are catalogue claims, not checked here.

Why not the blocking diode: it leaves braking energy nowhere to go (FC: 1.48 J headroom against a 5.09 J runaway), it can fail short undetected (Critique Panel), and ODrive pairs a supply diode with a brake resistor (Researchy). It and d-axis braking are parked until IMU elbow-speed data exists.

## 3. Calculations

### 3.1 Arm model (FC #23)
J = J_RevC + J_rot,refl + m_carr·s_mid² = 0.3331 kg·m² (payload), 0.0881 kg·m² (none). Mr = Mr_RevC + m_carr·s_mid = 1.050 / 0.350 kg·m. Gravity model Mr_model = 0.307 kg·m.

### 3.2 Normal need
T = 1.875·Δθ/ω_pk = 0.9375 s. Command = assist_frac·(J·α + Mr·g·sinθ), peak need 4.84 N·m.

### 3.3 Normal replay, clipping (FC #5, #6)
Clipped sample = shield intervened, or |T| above the drive limit (driving: Kt·I·N·η·(1−tol); back-driven: Kt·I·N·(1−tol)/η_bd), or above the clutch.
| Setting | Forward min (N·m) | Clipped | ≤ 1 % |
|---|---|---|---|
| Shield only (Rev A metric) | — | 0.03 % | PASS |
| Rev A limit 1.605 A, worst tolerance | 3.91 | 25.9 % | FAIL |
| Rev A limit, nominal | 4.12 | 21.6 % | FAIL |
| Rev A limit plus spring-wrap clutch | 5.15 clutch / 3.91 drive | 25.9 % | FAIL |
| R1 option: forward-sized limit 2.346 A plus clutch, ±5 % | 5.15 | 0.03 % | PASS |
| Same, clutch at ±10 % | 4.66 | 7.44 % | FAIL |

FC counted |command| > forward limit on every sample: 51.7 %. Rev B uses the back-driven limit when T·ω < 0 (lowering), which is why it reads 25.9 %. Both fail.
Largest command change: 1.61 N·m, the start-up step (shield starts at 0, command 1.76 N·m at t = 0). After 100 ms: 0.00 N·m.

### 3.4 Energy tank, no constant refill (FC #8)
E ← min(E − (T − Mr_model·g·sinθ)·ω·dt, E_max). It refills only when port power is negative (the arm returns energy). Peak drain 2.740 J → E_max = 1.5 × 2.740 = 4.110 J. Over 20 reach cycles the tank minimum is 1.370 J and it never empties: PASS. Bound = E_max = 4.110 J.
Negative-damping fault (c = 1.0 N·m·s/rad): 0.386 J injected with shield vs 5.130 J cap only, ≤ 4.110: PASS. Tank-only demo: 0.198 J ≤ 0.200 + 0.01 J, 290 empty steps: PASS.
Cost: a lift that is never lowered spends one peak drain, so 1.5 one-way lifts in a row empty the tank and assist drops to the gravity term (R7).

### 3.5 Back-drive hard bound (FC #1, #2, #3)
**a. Diode-current onset.** Current exceeds I_lim once e − V_bus > I_lim·R, so ω_on = (V_bus + I_lim·R)/(Ke·N): 362 deg/s at 18.0 V, 431 deg/s at 21.6 V, 500 deg/s at 25.2 V. Back-EMF at 700 deg/s is 36.65 V, above every pack voltage. Rectified-current motor-side torque at 700 deg/s and 18.0 V is 116.6 N·m without a clutch (236.3 N·m at 1066 deg/s; this simulation includes accel 1000 rad/s², R only, no inductance or diode drop).
**b. Spring-wrap clutch at the planetary output.** It sits upstream of the capstan, so only the capstan efficiency acts between it and the joint. With slip torque T_s at the clutch shaft:
- Driving: T_j = T_s·N_cap·η_cap.
- Back-driven: T_j = T_s·N_cap/η_cap,bd.

Size for the back-driven side: T_s,max = T_cl·η_cap,bd/N_cap = 6.304·0.95/5 = 1.198 N·m. T_s,nom = T_s,max/((1+tol)·brk) = 1.141 N·m. T_s,min = T_s,nom·(1−tol) = 1.084 N·m. These sit inside the quoted family range (≤ 3.39 N·m); must verify.
- Back-driven max 6.30 N·m ≤ 6.32: PASS. Arm at k = 1.266: 7.98 N·m ≤ 8: PASS. Arm at k = 1.586: 10.00 N·m ≤ 10: PASS, zero margin.
- Forward min 5.148 N·m vs need 4.838 N·m, margin 6.4 %: PASS.
- Allowed spread: T_cl·η_cap·η_cap,bd/need = 1.176×, so (1+t)/(1−t)·brk ≤ that gives t ≤ ±8.1 %.
- Lowest η_cap,bd that keeps forward min ≥ need: need·(1+t)·brk/((1−t)·T_cl·η_cap) = 0.893.

| Case | T_s,max (N·m) | Forward min (N·m) | vs need | cl_fwd |
|---|---|---|---|---|
| Base, η_cap,bd 0.95, ±5 % | 1.198 | 5.148 | 6.4 % | PASS |
| η_cap,bd 0.90 | 1.135 | 4.877 | 0.8 % | PASS |
| η_cap,bd 0.85 | 1.072 | 4.606 | -4.8 % | FAIL |
| ±10 % tolerance | 1.198 | 4.655 | -3.8 % | FAIL |
| Offset held at 100 mm in use (k = 1.586) | 0.958 | 4.119 | -14.9 % | FAIL |

Capstan efficiency equal in both directions (Innovator's case): forward min = T_cl·η²·(1−t)/((1+t)·brk). Floor η = 0.921.

| η_cap = η_cap,bd | Forward min (N·m) | vs need 4.838 | cl_fwd |
|---|---|---|---|
| 0.85 | 4.121 | -14.8 % | FAIL |
| 0.90 | 4.620 | -4.5 % | FAIL |
| 0.95 | 5.148 | 6.4 % | PASS |
| 0.98 | 5.478 | 13.2 % | PASS |

Every η below the floor fails forward assist. Slip is matched in both rotation directions and sized for back-drive; a direction split can't separate driving from back-driven (FC).

Cost of the 100 mm bound: T_cl drops from 6.32 to 6.304 N·m; the margin above is after that cost. If the offset can sit at 100 mm during use, forward assist fails (last row), and the fix is the slider or marker test (R4), not the clutch.
Unverified, each with a bench test (T01–T03 in section 6): breakaway after rest (S28b), slip spread in each direction, wear drift over repeated slips. Wrap springs can be directional, so slip torque is tested both ways.

This bound holds at any speed and under any electronics fault, because the clutch caps the torque it transmits. It covers applied and resisting torque, including the arm pushing against a stalled joint (Critique). While slipping, motor current is ≤ T_s,max/(N_pl·Kt) = 2.00 A (η = 1 upper bound). Clutch heat at 700 deg/s slip is 77.0 W; thermal rating not computed (R5). Rev C's 15 N·m setting would give 19.94 N·m at the arm, so the new setting is required.
**c. Blocking diode and d-axis braking: left out for now.** Not part of Rev B. Kept for reference: charging torque = C·(Ke·N)²·α/η_bd = 1.125 N·m at 100 µF and 1000 rad/s² (sim 1.11). Revisit with IMU elbow-speed data.

**d. Regen with the chopper kept.** Upper bound at 700 deg/s = T_cap·ω = 77.2 W. The clamp must absorb this; the resistor rating is must-verify.

**e. Why 30:1 is kept for now (re-audit section 6 suggests a QDD at 6:1–10:1).** Rev C: Kt·N = 3.00 N·m/A, diode-current onset 362 / 431 / 500 deg/s, below the 700 deg/s back-drive speed. That low onset is the root cause of the hard-bound problem (Critique Panel). I have no datasheet Kt, R or N for a QDD candidate, so its onset speed and its torque, current and thermal fit are **not computed**. This package has no computed reason to keep 30:1; it stays only because Rev C is the approved drivetrain. Switching is Charlie's call and needs a sourced QDD datasheet first (R11).

### 3.6 Runaway controller, reference data only (FC #12)
| Case | Peak speed, shield (deg/s) | Peak speed, device off | Peak speed, cap only | Stop KE, shield (J) | Stop KE, off (J) |
|---|---|---|---|---|---|
| flexion, no payload | 212 | 120 | 703 | 0.304 | 0.194 |
| flexion, payload | 92 | 107 | 91 | 0.000 | 0.582 |
| extension, no payload | 274 | 585 | 1093 | 0.622 | 4.595 |
| extension, payload | 371 | 521 | 706 | 5.621 | 13.776 |

No pass claimed. Flexion without payload: the shield roughly doubles a relaxed arm's speed (212 vs 120 deg/s). Extension with payload: the arm reaches the stop at 371 deg/s with 5.621 J. Stop impact torque not computed (R6). Peak arm torque in all cases 8.00 N·m.

### 3.7 Rate limit vs latency
0.5·T_cap/rate_up = 21.06 ms ≤ margin 31.33 ms: PASS.

### 3.8 Faults (0.1 ms step, 90 deg hold, payload, device share 5.15 N·m, b_h = 0.0, rate_dn 40 N·m/s)
| Fault | Detect (ms) | Off at (ms) | Off from full cap (ms) | Drop at 200 ms (deg) | Status |
|---|---|---|---|---|---|
| Comm | 3 | 121.9 | 151.1 | 8.399 | PASS, inputs unsourced |
| EMG | 50 | 168.8 | 198.1 | 3.872 | PASS |
| E-stop | 0 | 118.8 | — | 8.765 | PASS, inputs unsourced |

Off from full cap must be ≤ 200 ms: comm PASS, EMG PASS (198.1 ms, thin margin). Rev A setting (b_h 0.1, rate_dn 50) for comparison: e-stop drop 9.999 deg.

### 3.9 Update gate and closed-loop rollback (FC #21, Critique)
n = ⌈ln(1−c)/ln(1−p)⌉ = 299 windows × 10 s = 2990 s. Replay is open loop, so it can't show closed-loop instability. The live layer has to catch that, so it is now simulated: the new policy is the negative-damping controller. Trigger at 62.37 interventions (= 3.0 × replay rate × 60 s × 1000 Hz) or a tank-empty event. It fired at 242 ms and rolled back on the next loop. Energy injected 0.239 J vs 0.386 J with no rollback: PASS. Firmware timing is not shown (R8).

### 3.10 Logging
32 B/record; worst 32 kB/s, 345.6 MB per 3 h; 1 Hz summary 345.6 kB.

### 3.11 Voltage cap (dead end, unchanged method, new w_bd)
Stall voltage 1.478 V. Back-driven at 700 deg/s: 163.0 N·m. Regulator failing high: 107.7 N·m.

### 3.12 Sensitivity sweep
Base-case failing checks: normal_clip_hw, fwd_assist.

| Parameter | Value | Checks that fail |
|---|---|---|
| `k_ratio` | 1.000 | emg_off |
| `k_ratio` | 1.266 | normal_clip_hw, fwd_assist |
| `k_ratio` | 1.586 | normal_clip_hw, cl_fwd, fwd_assist |
| `b_h` | 0.000 m⋅N⋅s/rad | normal_clip_hw, fwd_assist |
| `b_h` | 0.100 m⋅N⋅s/rad | normal_clip_hw, fwd_assist |
| `b_h` | 0.500 m⋅N⋅s/rad | normal_clip_hw, fwd_assist |
| `tank_fac` | 1.100 | normal_clip_hw, fwd_assist |
| `tank_fac` | 1.500 | normal_clip_hw, fwd_assist |
| `tank_fac` | 3.000 | normal_clip_hw, fwd_assist |
| `c_neg` | 0.500 m⋅N⋅s/rad | normal_clip_hw, fwd_assist |
| `c_neg` | 1.000 m⋅N⋅s/rad | normal_clip_hw, fwd_assist |
| `c_neg` | 3.000 m⋅N⋅s/rad | normal_clip_hw, fwd_assist |
| `cl_tol` | 0.030 | normal_clip_hw, fwd_assist |
| `cl_tol` | 0.050 | normal_clip_hw, fwd_assist |
| `cl_tol` | 0.100 | normal_clip_hw, cl_fwd, fwd_assist |
| `cl_tol` | 0.200 | normal_clip_hw, cl_fwd, fwd_assist |
| `cl_brk` | 1.000 | normal_clip_hw, fwd_assist |
| `cl_brk` | 1.050 | normal_clip_hw, fwd_assist |
| `cl_brk` | 1.100 | normal_clip_hw, cl_fwd, fwd_assist |
| `cl_brk` | 2.500 | normal_clip_hw, cl_fwd, fwd_assist |
| `eta_cap_bd` | 0.850 | normal_clip_hw, cl_fwd, fwd_assist |
| `eta_cap_bd` | 0.900 | normal_clip_hw, fwd_assist |
| `eta_cap_bd` | 0.920 | normal_clip_hw, fwd_assist |
| `eta_cap_bd` | 0.950 | normal_clip_hw, fwd_assist |
| `eta_cap_bd` | 0.980 | normal_clip_hw, fwd_assist |
| `rate_up` | 50.000 m⋅N/s | normal_clip_hw, rollback, fwd_assist, rise_vs_lat |
| `rate_up` | 150.000 m⋅N/s | normal_clip_hw, fwd_assist |
| `rate_up` | 300.000 m⋅N/s | normal_clip_hw, fwd_assist |
| `rate_dn` | 30.000 m⋅N/s | normal_clip_hw, fwd_assist, comm_off, emg_off |
| `rate_dn` | 40.000 m⋅N/s | normal_clip_hw, fwd_assist |
| `rate_dn` | 50.000 m⋅N/s | normal_clip_hw, fwd_assist, estop_drop |
| `rate_dn` | 150.000 m⋅N/s | normal_clip_hw, fwd_assist, estop_drop, comm_drop |
| `i_tol` | 0.000 | normal_clip_hw, fwd_assist |
| `i_tol` | 0.050 | normal_clip_hw, fwd_assist |
| `i_tol` | 0.150 | normal_clip_hw, fwd_assist |
| `eta_bd` | 0.600 | normal_clip_hw, fwd_assist |
| `eta_bd` | 0.800 | normal_clip_hw, fwd_assist |
| `eta_bd` | 1.000 | none |
| `rate_cut` | 150.000 m⋅N/s | normal_clip_hw, fwd_assist |
| `rate_cut` | 1000.000 m⋅N/s | normal_clip_hw, fwd_assist |
| `rate_cut` | 5000.000 m⋅N/s | normal_clip_hw, fwd_assist |
| `b_sh` | 0.000 m⋅N⋅s/rad | normal_clip_hw, run_speed, fwd_assist |
| `b_sh` | 2.000 m⋅N⋅s/rad | normal_clip_hw, fwd_assist |
| `b_sh` | 5.000 m⋅N⋅s/rad | normal_clip_hw, fwd_assist |
| `t_react` | 150.000 ms | normal_clip_hw, fwd_assist |
| `t_react` | 200.000 ms | normal_clip_hw, fwd_assist |
| `t_react` | 300.000 ms | normal_clip_hw, fwd_assist, estop_drop, comm_drop, emg_drop |
| `t_emg_det` | 20.000 ms | normal_clip_hw, fwd_assist |
| `t_emg_det` | 50.000 ms | normal_clip_hw, fwd_assist |
| `t_emg_det` | 100.000 ms | normal_clip_hw, fwd_assist, emg_off |
| `w_hard` | 200.000 deg/s | normal_clip_hw, fwd_assist |
| `w_hard` | 240.000 deg/s | normal_clip_hw, fwd_assist |
| `w_hard` | 300.000 deg/s | normal_clip_hw, fwd_assist |

## 4. Parts and BOM
| Item | Qty | Required spec | Type | Confidence |
|---|---|---|---|---|
| Slip clutch at planetary output | 1 | T_s,nom 1.141 N·m at clutch shaft (5.42 N·m joint driving), calibration ≤ ±8.1 % (target ±5 %), same slip both directions, breakaway ≈ set, slip heat 77.0 W | spring-wrap slip clutch, SDP-SI family (no part number picked) | must be verified against datasheet |
| Motor driver | 1 | current limit per R1, ±5 %; freewheels (no phase short) on overvoltage | FOC BLDC | must be verified against datasheet |
| Bus clamp (brake chopper + resistor) | 1 | absorb ≥ 77.2 W | standard | must be verified |
| E-stop, latching, 2 NC | 1 | to STO and MCU | standard | known standard |
| STO timer | 1 | gate-off at 150 ms | logic | must be verified |
| Log storage | 1 | ≥ 345.6 MB/session | flash/SD | known standard |
Blocking diode and d-axis braking left out for now. No cost estimate.

## 5. Interfaces and dimensions
| Interface | Value | Check |
|---|---|---|
| Clutch location and setting | planetary output shaft, 1.141 N·m | shaft bore and keyway to the clutch hub; measured slip both directions |
| Hard stops / taper start | 5 / 130 deg, taper 20 / 115 deg | encoder zero vs stops |
| Slider parameter | k = 1.266 / 1.000 | at 1.586 arm torque is 10.00 N·m, ≤ 10 |
No new collisions; ROM clearance unchanged from Rev C.

## 6. Assembly order and test plan
Build: clutch set and measured, then driver limit, bus clamp, e-stop/STO, encoder zero, shield firmware, logging, gate tooling.
| Test | Setup | Pass |
|---|---|---|
| T01 clutch slip, both rotation directions | clutch alone on a torque bench, each direction | slip within 1.084–1.198 N·m both ways |
| T02 breakaway after rest | rest ≥ overnight, then first slip | first-slip torque ≤ 1.198 N·m |
| T03 repeated-slip wear and heat | 1000× slip at 700 deg/s (77.0 W while slipping), log hub temperature, re-measure | still within 1.084–1.198 N·m; temperature under the catalogue heat rating (must verify) |
| T04b capstan efficiency, both directions | capstan stage alone, each way, torque in and out | η_cap,bd ≥ 0.893; equal-both-ways η ≥ 0.921 |
| T01b in-joint back-driven | locked motor, torque cell, drive joint both ways | slip ≤ 6.30 N·m joint, every run; gives η_cap,bd ≥ 0.893 |
| T02b in-joint driving | locked output, motor at max current | slip ≥ 4.84 N·m joint |
| T03 fast back-drive | dyno 700 and 1066 deg/s, STO on, 18.0 V pack | joint ≤ 6.32 N·m, motor current ≤ 2.00 A |
| T04 overvoltage behavior | force bus over trip | drive freewheels, joint ≤ 6.32 N·m |
| T05 normal replay | recorded reach | clipped ≤ 1 % |
| T06 tank | demo config | ≤ 0.200 + 0.01 J |
| T07 rollback | load negative-damping policy | rollback ≤ 242 ms + 1 loop |
| T08–T10 comm / EMG / e-stop | dummy arm, payload, 90 deg | off by 200 ms; drop ≤ 10 deg |
| T11 logging | inject known interventions | count matches |
T01–T04 on a bench or dummy arm before anyone wears it.

## 7. Safety
Pinch at cuffs and link near both stops (Rev C). E-stop: Cat 1 style ramp 40 N·m/s, STO at 150 ms. Stored energy: bus capacitance, regen through the clamp, capstan pretension. Lockout: remove the battery. Electronics failure of any kind: the clutch bounds the joint at 6.30 N·m (10.00 N·m arm at the 100 mm offset). Clutch failure (seized): no layer below except the hard stops, so the clutch has to be checked every session (R2).

## 8. Open risks (ranked)
1. R1 Forward assist / clipping, Charlie's pick. Rev A limit: 25.9 % clipped. Clutch plus forward-sized limit: 0.03 % at ±5 %, 7.44 % at ±10 %. Whether the limit covers resisting torque waits for round 2. Two-limit without a clutch: stall 11.70 N·m at the arm (over 10). The 7.90 N·m option gives 10.00 N·m at the arm (at the hard limit, zero margin).
2. R2 Spring-wrap clutch: ±5 % is a catalogue claim; ≤ ±8.1 % needed. Breakaway, direction symmetry and wear drift unverified (T01–T03). A seized clutch is a single point; per-session check.
3. R3 Driver not selected: overvoltage behavior (freewheel vs phase short), limit tolerance, STO.
4. R4 k fixed at fitting: the 100 mm case is held to 10.00 N·m with zero margin, and only if η_cap,bd is really 0.95: at 0.90 it is 10.56 N·m. Not proven until T04b. If the offset persists in use, forward assist fails (-14.9 %). Needs the marker test; Charlie is revisiting the slider decision.
5. R5 Clutch slip heat (77.0 W at 700 deg/s) and chopper resistor rating not computed.
6. R6 Stop impact torque not computed; extension with payload hits the stop with 5.621 J.
7. R7 Tank empties after 1.5 one-way lifts.
8. R8 Faults at b_h = 0: e-stop drop 8.765 deg, EMG off from cap 198.1 ms vs 200; S10 unsourced; rollback firmware timing not shown.
9. R9 η_bd and η_cap,bd unmeasured; cl_fwd flips below η_cap,bd = 0.893.
10. R10 Blocking diode and d-axis braking deferred until IMU elbow-speed data.
11. R11 Drivetrain: 30:1 vs QDD not compared with datasheet values (3.5e).

Checker list (must verify): QDD datasheet Kt, N and R; capstan efficiency both ways; spring-wrap family range, ±5 % calibration, breakaway, direction symmetry, wear drift, seize check; driver overvoltage behavior, limit tolerance, STO; chopper rating; η_bd; η_cap,bd; k at fit vs motion; b_h; t_react; Winter fractions.

## 9. Appendix: calc script
`/workspace/exo/calc_SN5.py` (Rev B1):
```python
"""S-N5 safety torque shield, Rev B calc script (Rev A + Fact Checker round-1 fixes). Every package number comes from here.
Imports the Rev C arm/drivetrain model (calc_revC) for inertia, gravity moment, latency and the P+R k ratio."""
import math, copy, warnings
warnings.filterwarnings("ignore")
import numpy as np
import calc_revC as C
u, Q = C.u, C.Q
g = 9.80665  # m/s^2

# ---------------- PARAMETER BLOCK (all inputs + assumptions) ----------------
P = dict(
    # torque limits (carried over, Seren/Charlie decisions)
    T_cap_m=Q(7.90, "N*m"),        # device joint cap at motor side of interface (decision)
    T_arm_hard=Q(10, "N*m"),       # felt-torque limit at the arm (logged assumption)
    T_arm_op=Q(8, "N*m"),          # 8 N*m margin rule at the arm
    k_ratio=1.266,                 # felt/device torque ratio: slider free at e=46.3 mm (Rev C k_hi_pass); 1.0 = no slider (S1)
    # range of motion
    rom_hard_lo=Q(5, "deg"), rom_hard_hi=Q(130, "deg"),   # hard stops (Rev C A7)
    rom_zone=Q(15, "deg"),         # S2 taper zone: torque toward a stop goes 1 -> 0 over this band
    # velocity
    w_soft=Q(180, "deg/s"),        # = Rev C normal peak speed; no clipping below it
    w_hard=Q(240, "deg/s"),        # S3 torque that adds speed is zero at and above this
    # torque rate
    rate_up=Q(150, "N*m/s"),       # S4 max rise rate of |T| at the joint
    rate_dn=Q(40, "N*m/s"),        # S4 (Rev B: 50 -> 40 so e-stop drop passes at b_h = 0) ramp-down rate on signal/comm/e-stop (Cat 1 style)
    rate_cut=Q(1000, "N*m/s"),     # S4b max fall rate of |T| when the shield cuts torque toward zero (live, not fault)
    b_sh=Q(2.0, "N*m*s/rad"),      # S3b shield braking above w_soft (dissipative, passive)
    t_sto=Q(150, "ms"),            # S16 hardware STO backstop after e-stop press
    # energy tank (passivity)
    tank_fac=1.5,                  # S5 E_max = tank_fac x peak drain in the normal reach replay
    P_refill=Q(0.0, "W"),          # S6 Rev B: no constant refill (FC #8). Tank refills only from energy the arm returns to the port
    Mr_model=None,                 # gravity model moment, set below = forearm+hand only (no payload, no device)
    # loop, watchdog, fault detection
    f_loop=Q(1, "kHz"), n_miss=3,  # S7 comm watchdog = n_miss missed packets
    t_emg_det=Q(50, "ms"),         # S8 EMG loss detection (flatline/saturation/lead-off) window
    T_resid=Q(0.5, "N*m"),         # "off" = below Rev C transparency target A12
    t_off_lim=Q(200, "ms"),        # S9 torque "off" by loss onset + this (= t_react: off before user has reacted)
    t_react=Q(200, "ms"),          # S10 user reaction time before taking the load
    drop_lim=Q(10, "deg"),         # S11 allowed arm drop during a fault ramp
    b_h=Q(0.0, "N*m*s/rad"),       # S12 Rev B: 0 = defensible bound (Researchy S12); 0.1 kept in sweep
    # normal-use replay (min-jerk reach, Rev C payload + speed)
    th_a=Q(20, "deg"), th_b=Q(110, "deg"),
    clip_lim=0.01,                 # normal replay: clipped-sample fraction must be <= 1 %
    # update gate
    p_event=0.01, conf=0.95,       # S13 prove per-window event rate <= 1 % at 95 % confidence
    t_window=Q(10, "s"),           # S14 buffer window length
    roll_fac=3.0, t_roll_win=Q(60, "s"),  # S15 live rollback: intervention rate > 3x replay rate over 60 s
    # logging
    rec_bytes=Q(32, "byte"), sum_rate=Q(1, "Hz"), t_session=Q(3, "h"),
    t_sim=Q(3, "s"),
    # drive hard cap (current limit) and back-drive case
    eta_bd=P0_eta_back if False else None,  # set below from Rev C eta_back (whole-drive back-drive efficiency, must verify)
    i_tol=0.05,                    # S18 driver current-sense/limit tolerance (must verify against driver datasheet)
    w_bd=Q(700, "deg/s"),          # S19 fastest expected back-driven elbow speed (Adamovich 1997 upper, per FC #1)
    w_bd_max=Q(1066, "deg/s"),     # S19b sport-level elbow speed (FC #1 source), design point for the bus fix
    V_cell_min=Q(3.0, "V"),        # S23 empty-cell voltage (FC #2), 6S -> 18 V
    a_bd=Q(1000, "rad/s^2"),       # S24 worst joint accel while back-driving (Innovator figure; sweep 200-3000)
    V_ch=Q(60, "V"),               # S25 brake-chopper threshold, above Ke*N*w_bd_max (bus fix)
    V_bridge=Q(80, "V"),
    cl_tol=0.05,                   # S28 spring-wrap clutch calibration (SDP-SI "on request", via Researchy; must measure)
    cl_wear_n=1000,                # S30 bench wear test: number of slips (assumed test length)
    cl_brk=1.0,                    # S28b breakaway-after-rest / set-torque ratio (SDP-SI claim for spring-wrap; must measure)
    eta_cap_bd=0.95,               # S29 capstan efficiency when back-driven (= Rev C eta_cap, assumed symmetric, must verify)           # S26 bridge/caps voltage rating (must verify vs driver datasheet)
    alpha_cu=Q(0.00393, "1/K"), T_cold=Q(-20, "degC"), T_ref=Q(20, "degC"),  # copper R tempco (textbook), cold case
    C_bus=Q(1000, "uF"),           # S20 Rev A bus capacitance (assumed), for regen bus rise
    C_bus_B=Q(100, "uF"),          # S27 Rev B bus capacitance behind the blocking diode (must verify ripple with driver)
    c_neg=Q(1.0, "N*m*s/rad"),
    E_demo=Q(0.2, "J"), E_tol=Q(0.01, "J"),  # tank-only demo: small tank, no refill, speed envelope disabled     # S17 negative-damping fault gain for the tank test
)
R0 = C.R; P0 = C.P
P["eta_bd"] = P0["eta_back"]
P["Mr_model"] = (R0["m_fa"]*P0["com_fa"]*P0["L_fa"] + R0["m_h"]*(P0["L_fa"]+P0["hand_off"])).to("kg*m")

def arm_model(P, payload=True):
    """Total joint inertia (arm + reflected rotor + device) and true gravity moment."""
    # Rev B (FC #23): R0["J"] already holds m_dev*r_dev^2; add only the carriage term, and add carriage to Mr
    J = R0["J"] + R0["Jref"] + P0["m_carr"]*R0["s_mid"]**2
    Mr = R0["Mr"] + P0["m_carr"]*R0["s_mid"]
    if not payload:
        rp = P0["L_fa"]+P0["pay_off"]
        J = J - P0["m_pay"]*rp**2; Mr = Mr - P0["m_pay"]*rp
    return J.m_as("kg*m^2"), Mr.m_as("kg*m")

class Shield:
    """Fixed, non-learning supervisor. Inputs: commanded joint torque, measured angle and speed, link flags."""
    def __init__(s, P, E_max):
        s.P = P; s.dt = 1/P["f_loop"].m_as("Hz")
        s.cap = min(P["T_cap_m"].m_as("N*m"), P["T_arm_op"].m_as("N*m")/P["k_ratio"])
        s.lo, s.hi = P["rom_hard_lo"].m_as("rad"), P["rom_hard_hi"].m_as("rad")
        s.zone = P["rom_zone"].m_as("rad")
        s.ws, s.wh = P["w_soft"].m_as("rad/s"), P["w_hard"].m_as("rad/s")
        s.ru, s.rd = P["rate_up"].m_as("N*m/s"), P["rate_dn"].m_as("N*m/s")
        s.Mrm = P["Mr_model"].m_as("kg*m"); s.Pr = P["P_refill"].m_as("W"); s.bsh = P["b_sh"].m_as("N*m*s/rad"); s.rc = P["rate_cut"].m_as("N*m/s")
        s.E_max = E_max; s.E = E_max; s.T = 0.0; s.n_int = 0; s.n = 0; s.tank_empty = 0
        s.E_min = E_max
    def step(s, Tc, th, w, ok=True):
        s.n += 1; T = Tc; hit = False
        if not ok:   # fail-safe: ramp to zero at rate_dn
            T = math.copysign(max(abs(s.T)-s.rd*s.dt, 0.0), s.T); s.T = T; return T
        Tg = s.Mrm*g*math.sin(th)                       # conservative gravity-model term
        # 1 magnitude cap
        if abs(T) > s.cap: T = math.copysign(s.cap, T); hit = True
        # 2 ROM taper on torque pushing toward a stop
        if T > 0: f = min(max((s.hi-th)/s.zone, 0), 1)
        else:     f = min(max((th-s.lo)/s.zone, 0), 1)
        if f < 1: T *= f; hit = True
        # 3 velocity: torque that adds speed tapers to 0 between w_soft and w_hard
        if abs(w) > s.ws:
            if T*w > 0: T *= min(max((s.wh-abs(w))/(s.wh-s.ws), 0), 1)
            T -= math.copysign(min(s.bsh*(abs(w)-s.ws), s.cap), w)   # passive braking
            T = math.copysign(min(abs(T), s.cap), T); hit = True
        # 4 rate limit
        dT = T - s.T
        cutting = T*s.T >= 0 and abs(T) < abs(s.T)        # same sign, magnitude falling
        r = s.rc if cutting else s.ru
        if abs(dT) > r*s.dt: T = s.T + math.copysign(r*s.dt, dT); hit = True
        # 5 energy tank on non-conservative port power: last stage, overrides the rate limit
        Pn = (T-Tg)*w
        if Pn > 0 and s.E - Pn*s.dt < 0:
            T = Tg + (s.E/s.dt)/w if w != 0 else Tg      # spend exactly what is left, then hold Tg
            T = math.copysign(min(abs(T), s.cap), T); hit = True; s.tank_empty += 1
        Pn = (T-Tg)*w
        s.E = min(s.E - Pn*s.dt + s.Pr*s.dt, s.E_max); s.E = max(s.E, 0.0); s.E_min = min(s.E_min, s.E)
        s.n_int += hit; s.T = T
        return T

def minjerk(P, n_cyc=20):
    a, b = P["th_a"].m_as("rad"), P["th_b"].m_as("rad"); D = b-a
    Tm = 1.875*D/P0["w_pk"].m_as("rad/s")           # duration so peak speed = Rev C w_pk
    dt = 1/P["f_loop"].m_as("Hz"); t = np.arange(0, Tm, dt); x = t/Tm
    s = 10*x**3-15*x**4+6*x**5; sd = (30*x**2-60*x**3+30*x**4)/Tm; sdd = (60*x-180*x**2+120*x**3)/Tm**2
    up = (a+D*s, D*sd, D*sdd); dn = (b-D*s, -D*sd, -D*sdd)
    th = np.concatenate([np.concatenate([up[0], dn[0]])]*n_cyc)
    w = np.concatenate([np.concatenate([up[1], dn[1]])]*n_cyc)
    al = np.concatenate([np.concatenate([up[2], dn[2]])]*n_cyc)
    return th, w, al, Tm

def replay_normal(P, E_max, lims=None):
    J, Mr = arm_model(P, True)
    th, w, al, Tm = minjerk(P)
    Tc = P0["assist_frac"]*(J*al + Mr*g*np.sin(th))
    sh = Shield(P, E_max); hits = []; Ts = []
    for c, a, b in zip(Tc, th, w):
        n0 = sh.n_int; Ts.append(sh.step(c, a, b)); hits.append(sh.n_int > n0)
    Ts = np.array(Ts); hits = np.array(hits)
    i100 = int(0.1*P["f_loop"].m_as("Hz"))
    # unlimited tank drain (to size E_max)
    Tg = P["Mr_model"].m_as("kg*m")*g*np.sin(th); Pn = (Tc-Tg)*w
    E = np.cumsum(-Pn)/P["f_loop"].m_as("Hz"); drain = (np.max(np.maximum.accumulate(E)-E))
    out = dict(Tc_max=np.max(np.abs(Tc)), clip=sh.n_int/sh.n, dev_max=np.max(np.abs(Ts-Tc)),
               dev_t0=abs(Ts[0]-Tc[0]), Tc0=abs(Tc[0]), dev_after100=np.max(np.abs(Ts[i100:]-Tc[i100:])),
               drain=drain, Tm=Tm, Emin=sh.E_min, empty=sh.tank_empty)
    if lims is not None:   # (forward-driving limit, back-driven limit) on joint torque, worst-case tolerance
        lim_f, lim_b = lims
        cut = np.abs(Ts) > np.where(Ts*w >= 0, lim_f, lim_b) + 1e-12
        out["clip_hw"] = float(np.mean(cut | hits)); out["clip_hw_only"] = float(np.mean(cut))
    return out

def bus_backdrive(P, w_pk, C_bus, blocked, V_batt, a_pk):
    """Rev B (FC #2): uncontrolled rectifier current when back-EMF > bus. Arm moves the joint on a
    min-jerk profile with peak speed w_pk and peak accel a_pk (kinematics imposed by the user; STO on,
    drive gives no command). Rectifier: i = (e - V)/R when e > V. Bus: battery-tied (V = V_batt) or behind a
    blocking diode (C dV/dt = i, clamped at V_ch by the chopper). Joint torque T_j = Kt*N*i/eta_bd."""
    Kt = P0["Kt"].m_as("N*m/A"); N = R0["N"]; ebd = P["eta_bd"]; Rw = P0["R_ll"].m_as("ohm")
    Vch = P["V_ch"].m_as("V"); dt = 1e-5
    # min-jerk: w_pk = 1.875 D/T, a_pk = 5.7735 D/T^2 -> T = 5.7735 w_pk/(1.875 a_pk), D = w_pk T/1.875
    T = 5.7735*w_pk/(1.875*a_pk); D = w_pk*T/1.875
    t = np.arange(0, T, dt); x = t/T; w = D*(30*x**2-60*x**3+30*x**4)/T
    V = V_batt; Tmax = 0.0; Vmax = V
    for wi in w:
        e = Kt*N*wi; i = max(e - V, 0.0)/Rw
        if blocked:
            V = V + i*dt/C_bus
            if V > Vch: V = Vch
        Tmax = max(Tmax, Kt*N*i/ebd); Vmax = max(Vmax, V)
    return dict(Tj=Tmax, Vmax=Vmax, D=math.degrees(D), T=T)

def runaway(P, E_max, sign, payload, mode="shield"):
    """Controller fault: commands sign x 100 N*m forever; user relaxed (damping b_h only)."""
    J, Mr = arm_model(P, payload); b = P["b_h"].m_as("N*m*s/rad")
    dt = 1/P["f_loop"].m_as("Hz"); n = int(P["t_sim"].m_as("s")/dt)
    th = (P["th_a"] if sign > 0 else P["th_b"]).m_as("rad"); w = 0.0
    lo, hi = P["rom_hard_lo"].m_as("rad"), P["rom_hard_hi"].m_as("rad")
    sh = Shield(P, E_max); wmax = 0; Tmax = 0; KE_stop = 0.0; hitstop = False
    Ts_raw = min(P["T_cap_m"].m_as("N*m"), P["T_arm_op"].m_as("N*m")/P["k_ratio"])
    for _ in range(n):
        T = {"shield": lambda: sh.step(sign*100.0, th, w), "raw": lambda: sign*Ts_raw, "off": lambda: 0.0}[mode]()
        a = (T - Mr*g*math.sin(th) - b*w)/J
        w += a*dt; th += w*dt
        if th >= hi or th <= lo:
            KE_stop = max(KE_stop, 0.5*J*w*w); hitstop = True
            th = min(max(th, lo), hi); w = 0.0
        wmax = max(wmax, abs(w)); Tmax = max(Tmax, abs(T))
    return dict(wmax=wmax, Tarm=Tmax*P["k_ratio"], KE=KE_stop, hit=hitstop, empty=sh.tank_empty)

def negdamp(P, E_max, shield=True):
    """Controller fault below w_soft: T = Tg_model + c_neg*w (negative damping, oscillation build-up).
    No payload, relaxed user. Envelope (speed, ROM) alone does not see it; the tank must."""
    J, Mr = arm_model(P, False); b = P["b_h"].m_as("N*m*s/rad"); c = P["c_neg"].m_as("N*m*s/rad")
    dt = 1/P["f_loop"].m_as("Hz"); n = int(P["t_sim"].m_as("s")/dt); Mrm = P["Mr_model"].m_as("kg*m")
    th = math.radians(60); w = 0.2; sh = Shield(P, E_max); Ein = 0.0; wmax = 0
    lo, hi = P["rom_hard_lo"].m_as("rad"), P["rom_hard_hi"].m_as("rad")
    for _ in range(n):
        Tc = Mrm*g*math.sin(th) + c*w
        T = sh.step(Tc, th, w) if shield else max(min(Tc, sh.cap), -sh.cap)
        Ein += (T - Mrm*g*math.sin(th))*w*dt
        a = (T - Mr*g*math.sin(th) - b*w)/J; w += a*dt; th += w*dt
        if th >= hi or th <= lo: th = min(max(th, lo), hi); w = 0.0
        wmax = max(wmax, abs(w))
    return dict(Ein=Ein, wmax=wmax, empty=sh.tank_empty, bound=E_max + P["P_refill"].m_as("W")*P["t_sim"].m_as("s"))

def negdamp_rollback(P, E_max, rate_ref):
    """Rev B (Critique / FC #21): closed-loop test of the live rollback. New policy = negative-damping fault.
    Trigger (S15): interventions within t_roll_win > roll_fac x replay rate x window samples, or any tank-empty
    event -> roll back to the previous policy (gravity-model hold, T = Tg_model) next loop."""
    J, Mr = arm_model(P, False); b = P["b_h"].m_as("N*m*s/rad"); c = P["c_neg"].m_as("N*m*s/rad")
    dt = 1/P["f_loop"].m_as("Hz"); n = int(P["t_sim"].m_as("s")/dt); Mrm = P["Mr_model"].m_as("kg*m")
    th = math.radians(60); w = 0.2; sh = Shield(P, E_max); Ein = 0.0; wmax = 0; rolled = None
    lo, hi = P["rom_hard_lo"].m_as("rad"), P["rom_hard_hi"].m_as("rad")
    for k in range(n):
        Tg = Mrm*g*math.sin(th)
        Tc = Tg + (c*w if rolled is None else 0.0)
        e0 = sh.tank_empty; T = sh.step(Tc, th, w)
        n_trig = P["roll_fac"]*rate_ref*P["t_roll_win"].m_as("s")*P["f_loop"].m_as("Hz")
        if rolled is None and (sh.tank_empty > e0 or sh.n_int > n_trig): rolled = k + 1   # switch next loop
        Ein += (T - Tg)*w*dt
        a = (T - Mr*g*math.sin(th) - b*w)/J; w += a*dt; th += w*dt
        if th >= hi or th <= lo: th = min(max(th, lo), hi); w = 0.0
        if rolled is not None and k >= rolled: wmax = max(wmax, abs(w))
    return dict(t_roll=(rolled*dt if rolled else None), Ein=Ein, w_after=wmax, n_trig=n_trig)

def fault(P, kind):
    """Signal/comm loss at the 90 deg hold with payload. Device was giving its assist share."""
    J, Mr = arm_model(P, True); dt = 0.1/P["f_loop"].m_as("Hz")   # Rev B: 0.1 ms step (FC #15)
    T0 = min(P0["assist_frac"]*Mr*g, min(P["T_cap_m"].m_as("N*m"), P["T_arm_op"].m_as("N*m")/P["k_ratio"]))
    Th = Mr*g - T0                                    # user's share, held constant until t_react
    t_det = {"comm": P["n_miss"]/P["f_loop"].m_as("Hz"), "emg": P["t_emg_det"].m_as("s"), "estop": 0.0}[kind]
    th = math.pi/2; w = 0; T = T0; t = 0; t_off = None; b = P["b_h"].m_as("N*m*s/rad")
    tr = P["t_react"].m_as("s"); rd = P["rate_dn"].m_as("N*m/s")
    while t < tr:
        if t >= t_det:
            T = max(T - rd*dt, 0.0)
            if kind == "estop" and t >= P["t_sto"].m_as("s"): T = 0.0
        if t_off is None and T*P["k_ratio"] <= P["T_resid"].m_as("N*m") and t >= t_det: t_off = t
        a = (T + Th - Mr*g*math.sin(th) - b*w)/J; w += a*dt; th += w*dt; t += dt
    return dict(T0=T0, t_det=t_det, t_off=t_off, drop=math.degrees(math.pi/2-th))

def compute(P):
    R = {}
    R["cap"] = min(P["T_cap_m"].m_as("N*m"), P["T_arm_op"].m_as("N*m")/P["k_ratio"])
    R["cap_hard"] = min(P["T_cap_m"].m_as("N*m"), P["T_arm_hard"].m_as("N*m")/P["k_ratio"])
    R["T_arm_cap"] = R["cap"]*P["k_ratio"]; R["T_arm_hardcap"] = P["T_cap_m"].m_as("N*m")*P["k_ratio"]
    R["T_arm_clutch"] = C.P["T_clutch"].m_as("N*m")*P["k_ratio"]
    J1, Mr1 = arm_model(P, True); J0, Mr0 = arm_model(P, False)
    R.update(J1=J1, Mr1=Mr1, J0=J0, Mr0=Mr0, Mrm=P["Mr_model"].m_as("kg*m"))
    n0 = replay_normal(P, 1e9); R["drain"] = n0["drain"]
    R["E_max"] = P["tank_fac"]*n0["drain"]
    nr = replay_normal(P, R["E_max"]); R.update({f"n_{k}": v for k, v in nr.items()})
    for sg, nm in ((1, "flex"), (-1, "ext")):
        for pl in (False, True):
            r = runaway(P, R["E_max"], sg, pl); R.update({f"ra_{nm}{int(pl)}_{k}": v for k, v in r.items()})
            r = runaway(P, R["E_max"], sg, pl, "raw"); R.update({f"ns_{nm}{int(pl)}_{k}": v for k, v in r.items()})
            r = runaway(P, R["E_max"], sg, pl, "off"); R.update({f"off_{nm}{int(pl)}_{k}": v for k, v in r.items()})
    for k, v in negdamp(P, R["E_max"]).items(): R["nd_"+k] = v
    for k, v in negdamp(P, R["E_max"], False).items(): R["ndraw_"+k] = v
    Pd = dict(P); Pd["P_refill"] = Q(0, "W"); Pd["w_soft"] = Q(1000, "deg/s"); Pd["w_hard"] = Q(1100, "deg/s")
    for k, v in negdamp(Pd, P["E_demo"].m_as("J")).items(): R["demo_"+k] = v   # tank alone, envelope speed limits off
    for k, v in negdamp_rollback(P, R["E_max"], R["n_clip"]).items(): R["rb_"+k] = v
    for kd in ("comm", "emg", "estop"):
        f = fault(P, kd); R.update({f"f_{kd}_{k}": v for k, v in f.items()})
    R["t_ramp_full"] = R["cap"]/P["rate_dn"].m_as("N*m/s")
    R["T_resid_dev"] = P["T_resid"].m_as("N*m")/P["k_ratio"]
    for kd in ("comm", "emg"):
        R[f"f_{kd}_t_off_cap"] = R[f"f_{kd}_t_det"] + (R["cap"]-R["T_resid_dev"])/P["rate_dn"].m_as("N*m/s")
    R["t_rise_cap"] = R["cap"]/P["rate_up"].m_as("N*m/s")
    R["t_half"] = 0.5*R["cap"]/P["rate_up"].m_as("N*m/s")
    R["lat_margin"] = R0["lat_margin"].m_as("s")
    # drive current limit as hard cap. Driving: T_j = Kt*I*N*eta. Back-driven: T_j = Kt*I*N/eta_bd.
    Kt = P0["Kt"].m_as("N*m/A"); N = R0["N"]; eta = R0["eta"]; ebd = P["eta_bd"]; Rw = P0["R_ll"].m_as("ohm")
    R["I_lim"] = R["cap"]*ebd/(Kt*N)/(1+P["i_tol"])        # sized so back-driven T_j <= cap at +tol
    R["Tj_bd_max"] = Kt*R["I_lim"]*(1+P["i_tol"])*N/ebd
    R["Tj_fwd_min"] = Kt*R["I_lim"]*(1-P["i_tol"])*N*eta
    R["Tj_fwd_nom"] = Kt*R["I_lim"]*N*eta
    R["As_need"] = R["n_Tc_max"]
    R["I_lim_fwd"] = R["cap"]/(Kt*N*eta)                      # alt: sized so forward T_j = cap
    R["Tj_bd_fwdsized"] = Kt*R["I_lim_fwd"]*(1+P["i_tol"])*N/ebd
    R["Tarm_bd_fwdsized"] = R["Tj_bd_fwdsized"]*P["k_ratio"]
    R["fwd_short"] = R["As_need"] - R["Tj_fwd_min"]
    tl = P["i_tol"]
    def lims(If, Ib): return (Kt*If*(1-tl)*N*eta, Kt*Ib*(1-tl)*N/ebd)
    # R1 options, all through the normal replay with the drive limit included (FC #5)
    R["o1_I"] = R["I_lim"]; r = replay_normal(P, R["E_max"], lims(R["I_lim"], R["I_lim"]))
    R["o1_clip"] = r["clip_hw"]; R["o1_fwd"] = R["Tj_fwd_min"]; R["o1_bd_arm"] = R["Tj_bd_max"]*P["k_ratio"]
    th_, w_, al_, _ = minjerk(P); J_, Mr_ = arm_model(P, True)
    Tc_ = P0["assist_frac"]*(J_*al_ + Mr_*g*np.sin(th_))
    R["o1_clip_fwdonly"] = float(np.mean(np.abs(Tc_) > R["Tj_fwd_min"]))   # FC #5 method: |Tc| vs forward limit only
    R["o1_clip_nom"] = replay_normal(P, R["E_max"], (R["Tj_fwd_nom"], Kt*R["I_lim"]*N/ebd))["clip_hw"]
    R["o2_I"] = R["cap_hard"]*ebd/(Kt*N)/(1+tl)              # Critique: back-drive held to the 10 N*m ceiling
    R["o2_fwd"] = Kt*R["o2_I"]*(1-tl)*N*eta; R["o2_bd_arm"] = Kt*R["o2_I"]*(1+tl)*N/ebd*P["k_ratio"]
    R["o2_fwd_margin"] = R["o2_fwd"]/R["As_need"] - 1
    R["o2_clip"] = replay_normal(P, R["E_max"], lims(R["o2_I"], R["o2_I"]))["clip_hw"]
    R["o3_If"] = R["cap"]/(Kt*N*eta)/(1+tl); R["o3_Ib"] = R["I_lim"]   # Innovator: separate drive / brake limits
    R["o3_fwd_min"] = Kt*R["o3_If"]*(1-tl)*N*eta; R["o3_fwd_max"] = Kt*R["o3_If"]*(1+tl)*N*eta
    R["o3_stall_j"] = Kt*R["o3_If"]*(1+tl)*N/ebd; R["o3_stall_arm"] = R["o3_stall_j"]*P["k_ratio"]
    R["o3_clip"] = replay_normal(P, R["E_max"], lims(R["o3_If"], R["o3_Ib"]))["clip_hw"]
    R["fwd_frac"] = R["Tj_fwd_min"]/R["As_need"]
    R["Tarm_bd_max"] = R["Tj_bd_max"]*P["k_ratio"]
    wbd = P["w_bd"].m_as("rad/s"); wm = wbd*N
    R["V_bemf_bd"] = Kt*wm                                  # Ke = Kt in SI
    R["P_regen"] = R["Tj_bd_max"]*wbd
    R["E_regen_100ms"] = R["P_regen"]*0.1
    Vb = R0["V_bus"].m_as("V"); Vm = R0["V_max"].m_as("V"); Cb = P["C_bus"].m_as("F")
    R["V_rise_100ms"] = math.sqrt(Vm**2 + 2*R["E_regen_100ms"]/Cb) - Vm
    # Rev B (FC #2/#3): diode-current onset and the blocking-diode bus fix
    Vmin = P0["n_cell"]*P["V_cell_min"].m_as("V"); R["V_min"] = Vmin
    for nm, V in (("min", Vmin), ("nom", Vb), ("max", Vm)):
        R[f"w_on_{nm}"] = math.degrees((V + R["I_lim"]*Rw)/(Kt*N))   # e - V > I_lim*R -> current past I_lim
    R["V_bemf_700"] = Kt*N*wbd; R["V_bemf_max"] = Kt*N*P["w_bd_max"].m_as("rad/s")
    R["w_ch"] = math.degrees(P["V_ch"].m_as("V")/(Kt*N))      # chopper-limited onset speed
    ab = P["a_bd"].m_as("rad/s^2"); CB = P["C_bus_B"].m_as("F")
    for nm, wv in (("700", wbd), ("max", P["w_bd_max"].m_as("rad/s"))):
        r = bus_backdrive(P, wv, Cb, False, Vmin, ab); R[f"bdA_{nm}_Tj"] = r["Tj"]     # Rev A bus, empty pack
        r = bus_backdrive(P, wv, CB, True, Vmin, ab); R[f"bdB_{nm}_Tj"] = r["Tj"]; R[f"bdB_{nm}_V"] = r["Vmax"]; R[f"bdB_{nm}_D"] = r["D"]
        r = bus_backdrive(P, wv, Cb, True, Vmin, ab); R[f"bdB1000_{nm}_Tj"] = r["Tj"]
    R["Tcap_charge_formula"] = CB*(Kt*N)**2*ab/ebd            # C (Ke N)^2 alpha / eta_bd, while e > V
    R["E_cap_B"] = 0.5*CB*(R["V_bemf_max"]**2 - Vmin**2)
    # Rev B primary hard bound: joint clutch set to slip at the cap (Critique Panel / Innovator option)
    Ncap = P0["N_cap"]; ec = P0["eta_cap"]; ecb = P["eta_cap_bd"]; tc = P["cl_tol"]; Npl = P0["N_pl"]
    R["T_cl_lim"] = min(R["cap"], P["T_arm_hard"].m_as("N*m")/k100_)   # back-driven joint bound: cap, and 10 N*m arm at 100 mm
    R["Ts_max"] = R["T_cl_lim"]*ecb/Ncap                      # clutch-shaft torque so back-driven T_j <= bound at +tol and breakaway
    R["Ts_nom"] = R["Ts_max"]/((1+tc)*P["cl_brk"]); R["Ts_min"] = R["Ts_nom"]*(1-tc)
    R["cl_nom_j"] = R["Ts_nom"]*Ncap*ec                        # clutch setting quoted at the joint, driving
    R["cl_bd_max_j"] = R["Ts_max"]*Ncap/ecb                   # = cap
    R["cl_fwd_min_j"] = R["Ts_min"]*Ncap*ec; R["cl_fwd_max_j"] = R["Ts_max"]*Ncap*ec
    R["cl_fwd_frac"] = R["cl_fwd_min_j"]/R["As_need"]
    R["cl_bd_max_arm"] = R["cl_bd_max_j"]*P["k_ratio"]; R["cl_bd_max_arm100"] = R["cl_bd_max_j"]*k100_
    r_ = R["T_cl_lim"]*ec*ecb/(R["As_need"]*P["cl_brk"]); R["cl_spread_allow"] = R["T_cl_lim"]*ec*ecb/R["As_need"]
    R["cl_tol_req"] = (r_ - 1)/(r_ + 1)                       # (1+t)/(1-t) = T_cl_lim*ec*ecb/(need*brk)
    R["cl_fwd_margin"] = R["cl_fwd_min_j"]/R["As_need"] - 1
    R["ecs_floor"] = math.sqrt(R["As_need"]*(1+tc)*P["cl_brk"]/((1-tc)*R["T_cl_lim"]))   # eta_cap = eta_cap,bd floor
    for x_ in (0.85, 0.90, 0.95, 0.98):   # capstan efficiency equal both ways (Innovator's case)
        R[f"sym_{int(round(x_*100))}"] = R["T_cl_lim"]*x_**2*(1-tc)/((1+tc)*P["cl_brk"])
    R["KtN"] = P0["Kt"].m_as("N*m/A")*P0["N_cap"]*P0["N_pl"]
    R["ecb_min"] = R["As_need"]*(1+tc)*P["cl_brk"]/((1-tc)*R["T_cl_lim"]*ec)   # lowest eta_cap,bd that keeps forward min >= need
    R["I_slip_max"] = R["Ts_max"]/(Npl*Kt)                    # motor current bound while the clutch slips (eta = 1, upper bound)
    R["P_slip_700"] = R["cl_bd_max_j"]*wbd                    # clutch heat rate at 700 deg/s slip
    R["cl_Tarm_rev_c"] = C.P["T_clutch"].m_as("N*m")*(1+tc)*P["k_ratio"]
    # clipping with the clutch in the path, two current-limit settings
    lf = min(Kt*R["I_lim"]*(1-tl)*N*eta, R["cl_fwd_min_j"]); lb = min(Kt*R["I_lim"]*(1-tl)*N/ebd, R["cl_bd_max_j"])
    R["cl_clip_A"] = replay_normal(P, R["E_max"], (lf, lb))["clip_hw"]             # Rev A current limit kept
    R["oD_I"] = R["o3_If"]                                                         # forward-sized limit, clutch bounds back-drive
    lf = min(R["o3_fwd_min"], R["cl_fwd_min_j"]); lb = R["cl_bd_max_j"]
    R["oD_fwd"] = lf; R["oD_clip"] = replay_normal(P, R["E_max"], (lf, lb))["clip_hw"]
    R["a_bd_fail"] = R["cap"]/(CB*(Kt*N)**2/ebd)              # accel at which cap-charging torque reaches the cap
    R["E_cap_ch"] = 0.5*CB*(P["V_ch"].m_as("V")**2 - Vm**2)    # energy the 100 uF bus takes from V_max to V_ch
    R["t_fill_ch"] = R["E_cap_ch"]/R["P_regen"]                # time to reach V_ch at full back-drive regen
    R["E_lift_frac"] = R["E_max"]/R["drain"]                   # one-way lifts the tank allows with no refill
    # voltage-cap option (Innovator) with Rev C Kt, R, N
    R["V_cap"] = R["cap"]*Rw/(Kt*N*eta)
    R["w0_vcap"] = R["V_cap"]/(Kt*N)
    R["Tfwd_at_wpk"] = max(R["cap"]*(1 - P0["w_pk"].m_as("rad/s")/R["w0_vcap"]), 0.0)
    R["Tbd_vcap"] = R["cap"]*(1 + wbd/R["w0_vcap"])
    fc = 1 + P["alpha_cu"].m_as("1/K")*(P["T_ref"].m_as("degC")-P["T_cold"].m_as("degC"))
    R["cold_fac"] = 1/(1 - P["alpha_cu"].m_as("1/K")*(P["T_ref"].m_as("degC")-P["T_cold"].m_as("degC")))
    R["Tstall_cold"] = R["cap"]*R["cold_fac"]
    R["Tstall_regfail"] = R["cap"]*Vm/R["V_cap"]
    # rotor KE at a hard-stop impact at w_hard
    R["KE_rotor_wh"] = 0.5*R0["Jref"].m_as("kg*m^2")*P["w_hard"].m_as("rad/s")**2
    R["KE_arm0_wh"] = 0.5*R["J0"]*P["w_hard"].m_as("rad/s")**2
    # update gate
    p, c = P["p_event"], P["conf"]
    R["n_win"] = math.ceil(math.log(1-c)/math.log(1-p))
    R["t_buf"] = R["n_win"]*P["t_window"].m_as("s")
    R["t_roll"] = 1/P["f_loop"].m_as("Hz")
    # logging
    fl = P["f_loop"].m_as("Hz"); rb = P["rec_bytes"].m_as("byte"); ts = P["t_session"].m_as("s")
    R["log_peak"] = fl*rb; R["log_sess_worst"] = fl*rb*ts; R["log_sum"] = P["sum_rate"].m_as("Hz")*rb*ts
    # checks
    ra = [k[:-5] for k in R if k.startswith("ra_") and k.endswith("_wmax")]
    R["chk"] = dict(
        cap_ok=R["T_arm_cap"] <= P["T_arm_op"].m_as("N*m")+1e-9,
        normal_clip=R["n_clip"] <= P["clip_lim"],
        normal_clip_hw=R["o1_clip"] <= P["clip_lim"],
        cl_bd=R["cl_bd_max_j"] <= R["cap"]+1e-9,
        cl_arm100=R["cl_bd_max_arm100"] <= P["T_arm_hard"].m_as("N*m")+1e-9,
        cl_arm=R["cl_bd_max_arm"] <= P["T_arm_op"].m_as("N*m")+1e-9,
        cl_fwd=R["cl_fwd_min_j"] >= R["As_need"],
        rollback=R["rb_t_roll"] is not None,
        normal_tank=R["n_empty"] == 0,
        run_speed=all(R[k+"_wmax"] <= max(P["w_hard"].m_as("rad/s"), R["off"+k[2:]+"_wmax"])+1e-9 for k in ra),
        run_arm=all(R[k+"_Tarm"] <= P["T_arm_op"].m_as("N*m")+1e-9 for k in ra),
        run_stopKE=all(R[k+"_KE"] <= R["off"+k[2:]+"_KE"] + R["E_max"] for k in ra),
        tank_bound=R["nd_Ein"] <= R["nd_bound"]+1e-9,
        tank_session=R["n_empty"] == 0,
        tank_demo=R["demo_Ein"] <= R["demo_bound"]+P["E_tol"].m_as("J") and R["demo_empty"] > 0,
        bd_cap=R["Tj_bd_max"] <= R["cap"]+1e-9,
        fwd_assist=R["Tj_fwd_min"] >= R["As_need"],
        rise_vs_lat=R["t_half"] <= R["lat_margin"],
        comm_off=R["f_comm_t_off_cap"] <= P["t_off_lim"].m_as("s"),
        emg_off=R["f_emg_t_off_cap"] <= P["t_off_lim"].m_as("s"),
        estop_drop=R["f_estop_drop"] <= P["drop_lim"].m_as("deg"),
        comm_drop=R["f_comm_drop"] <= P["drop_lim"].m_as("deg"),
        emg_drop=R["f_emg_drop"] <= P["drop_lim"].m_as("deg"),
    )
    R["vcap_assist_na"] = R["Tfwd_at_wpk"] >= R["As_need"]   # Rev B1: out of the gate (voltage-cap option is a dead end), reported n/a
    for x_ in (0.85, 0.90, 0.92):   # Rev B1 (FC row 4): clutch set for eta_cap,bd = P value, real efficiency x_
        R[f"arm100_mis_{int(round(x_*100))}"] = R["Ts_max"]*P0["N_cap"]/x_*k100_
        R[f"j_mis_{int(round(x_*100))}"] = R["Ts_max"]*P0["N_cap"]/x_
    R["ecb_arm100_floor"] = R["Ts_max"]*P0["N_cap"]*k100_/P["T_arm_hard"].m_as("N*m")   # lowest real eta_cap,bd that keeps 100 mm <= 10 N*m
    return R

k100 = C.iface(P0["e_src"].m_as("mm"), R0["L_link"].m_as("mm"), R0["hB"].m_as("mm"))["k_hi"]; k100_ = k100
R = compute(P)

SWEEP = [
    ("k_ratio", [1.0, 1.266, round(k100, 3)]),
    ("b_h", [Q(0, "N*m*s/rad"), Q(0.1, "N*m*s/rad"), Q(0.5, "N*m*s/rad")]),
    ("tank_fac", [1.1, 1.5, 3.0]),
    ("c_neg", [Q(0.5, "N*m*s/rad"), Q(1, "N*m*s/rad"), Q(3, "N*m*s/rad")]),
    ("cl_tol", [0.03, 0.05, 0.10, 0.20]),
    ("cl_brk", [1.0, 1.05, 1.1, 2.5]),
    ("eta_cap_bd", [0.85, 0.90, 0.92, 0.95, 0.98]),
    ("rate_up", [Q(50, "N*m/s"), Q(150, "N*m/s"), Q(300, "N*m/s")]),
    ("rate_dn", [Q(30, "N*m/s"), Q(40, "N*m/s"), Q(50, "N*m/s"), Q(150, "N*m/s")]),
    ("i_tol", [0.0, 0.05, 0.15]),
    ("eta_bd", [0.6, 0.8, 1.0]),
    ("rate_cut", [Q(150, "N*m/s"), Q(1000, "N*m/s"), Q(5000, "N*m/s")]),
    ("b_sh", [Q(0, "N*m*s/rad"), Q(2, "N*m*s/rad"), Q(5, "N*m*s/rad")]),
    ("t_react", [Q(150, "ms"), Q(200, "ms"), Q(300, "ms")]),
    ("t_emg_det", [Q(20, "ms"), Q(50, "ms"), Q(100, "ms")]),
    ("w_hard", [Q(200, "deg/s"), Q(240, "deg/s"), Q(300, "deg/s")]),
]
def sweep():
    out = []
    for name, vals in SWEEP:
        for v in vals:
            Pp = dict(P); Pp[name] = v; r = compute(Pp)
            fails = [k for k, ok in r["chk"].items() if not ok]
            out.append((name, v, fails, r))
    return out
SW = sweep()

if __name__ == "__main__":
    for k, v in R.items():
        if k != "chk": print(k, v)
    print(R["chk"]); print("k100", k100)
    for n, v, f, r in SW: print(n, v, f)

```
Dependency `/workspace/exo/calc_revC.py` (Rev C, unchanged):
```python
"""EMG elbow exoskeleton, Rev C calc script. Every package number comes from here."""
import math, copy, json, warnings
warnings.filterwarnings("ignore")
import numpy as np
import pint
u = pint.UnitRegistry()
Q = u.Quantity
g = Q(9.80665, "m/s^2")

# ---------------- PARAMETER BLOCK (all inputs + assumptions) ----------------
P = dict(
    m_body=Q(80, "kg"),               # A1 user mass (95th-ish adult male assumed)
    f_forearm=0.016, f_hand=0.006,     # A2 segment mass fractions (Winter tables, must verify)
    L_fa=Q(0.27, "m"),                 # A3 elbow-to-wrist length
    com_fa=0.430, rg_fa=0.303,         # A2 forearm COM and radius of gyration, fraction of L_fa
    hand_off=Q(0.06, "m"),             # hand COM beyond wrist
    m_pay=Q(2.0, "kg"), pay_off=Q(0.08, "m"),  # A4 payload in hand, beyond wrist
    assist_frac=0.50,                  # A5 device supplies 50 % of required joint torque
    w_pk=Q(180, "deg/s"), a_pk=Q(1000, "deg/s^2"),  # A6 peak elbow speed / accel
    rom_min=Q(5, "deg"), rom_max=Q(130, "deg"),     # A7 device ROM (flexion)
    T_cap=Q(10, "N*m"), T_clutch=Q(15, "N*m"),      # A8 software cap, slip clutch
    N_pl=6, eta_pl=0.90, N_cap=5, eta_cap=0.95, eta_back=0.80,  # A9 drivetrain
    Kt=Q(0.10, "N*m/A"), R_ll=Q(0.6, "ohm"), J_rot=Q(0.5e-5, "kg*m^2"),  # Rev B: J_rot spec cut for transparency
    Tm_pk=Q(1.0, "N*m"), Tm_cont=Q(0.35, "N*m"), T_fric_m=Q(0.0065, "N*m"),  # Rev C: friction spec tightened  # A10 motor (must verify)
    n_cell=6, V_cell=Q(3.6, "V"), V_cell_max=Q(4.2, "V"),  # 6S Li-ion; bus derived
    m_dev_fa=Q(0.30, "kg"), r_dev_fa=Q(0.12, "m"),  # device mass carried on forearm side
    T_rms_joint=Q(5.0, "N*m"),         # A11 RMS assist torque over a session
    T_transp_lim=Q(0.5, "N*m"),        # A12 transparency target, felt torque
    fric_comp=0.5, grav_comp=0.9, fric_comp_lo=0.4, grav_comp_lo=0.8,  # Rev C: degraded-comp design case       # Rev B: device own-mass gravity feedforward cancels 0.9 (must verify)
                        # A12b fraction of drivetrain friction cancelled by feedforward comp
    r_cuff=Q(0.175, "m"), cuff_w=Q(0.11, "m"), cuff_l=Q(0.15, "m"),
    uc_w=Q(0.11, "m"), uc_l=Q(0.18, "m"),  # Rev B: upper cuff contact, starts at uc_dist
    pl_rating=Q(5.0, "N*m"),           # Rev B: planetary output torque rating spec (must verify)
    p_sus=Q(20, "mmHg"),               # Rev C A13: sustained cuff pressure, Schiele 2009 optimum (per checker)
    p_lim=Q(20, "kPa"),                # Rev C A13b: short fault-peak limit, UNSOURCED placeholder
    e_src=Q(100, "mm"),                # Rev C A14: axis offset during motion, Schiele 2009 lower bound (>±10 cm)
    rail_lo=Q(100, "mm"), rail_hi=Q(250, "mm"),  # Rev C: forearm rail window, distance from elbow along forearm
    rail_h=Q(10, "mm"),                # Rev C: rail + carriage height above cuff shell
    mu_rail=0.01,                      # Rev C: ball-guide friction coefficient (must verify)
    m_carr=Q(0.04, "kg"),              # Rev C: carriage + pivot moving mass (estimate)
    k_tissue=Q(2000, "N/m"),
    P_avg=Q(12, "W"), P_elec=Q(3, "W"), t_use=Q(3, "h"), e_cell=Q(200, "W*h/kg"),
    dod=0.8, pack_over=1.3,            # A15 battery
    cycles_day=2000, days_yr=365, life_yr=3,  # A16 duty / design life
    Sy=Q(276, "MPa"), E=Q(68.9, "GPa"), b=Q(8, "mm"), h=Q(25, "mm"),
    C_brg=Q(4000, "N"), s_brg=Q(20, "mm"), a_brg=Q(30, "mm"),  # A17 bearing (must verify C)
    Sp_bolt=Q(580, "MPa"), As_M4=Q(8.78, "mm^2"), n_bolt=2,
    f_pwm=Q(25, "kHz"), f_emg_hi=Q(450, "Hz"), f_aaf=Q(500, "Hz"), n_aaf=4,
    t_win=Q(100, "ms"), t_proc=Q(5, "ms"), t_comm=Q(2, "ms"), f_bw=Q(30, "Hz"),
    t_lat_lim=Q(100, "ms"),            # A18 end-to-end latency target
    t_ramp=Q(0.3, "s"),
    # clearance sweep geometry (anterior cuff shell edges)
    uc_dist=Q(60, "mm"), r_ua=Q(45, "mm"), r_fa=Q(40, "mm"),
    shell_t=Q(4, "mm"), clr_min=Q(10, "mm"),
    # hard-stop stack-up: (name, nominal mm, +/- tol mm)
    stack=[("stop pin hole true position", 0.0, 0.05), ("pin dia", 0.0, 0.0125),
           ("stop face on link", 0.0, 0.10), ("link bore to axis", 0.0, 0.02)],
    r_stop=Q(20, "mm"), stop_ang_lim=Q(1.0, "deg"),
    d_pin=Q(8, "mm"), L_pin=Q(6, "mm"), t_stop=Q(6, "mm"), Sy_pin=Q(400, "MPa"),  # Rev C: stop pin (steel grade must verify)
    r_drum=Q(50, "mm"), pre_frac=0.5, cable_SF=5, Dd_min=20,  # Rev C: capstan drum, pretension, rope rules (must verify)
    SF_req=1.5,
)

def iface(e_mm, L_mm, hB_mm):
    """P(along forearm)+R forearm interface. Offset e anywhere in a disc of radius e (forearm frame:
    x along forearm, y perpendicular toward B). Pivot B lies on the rail line y=hB at |B-D|=L.
    Returns carriage position sB range, link lever d_par range, link-to-rail angle range, torque ratio range."""
    r = np.linspace(0, e_mm, 41)[:, None]; ph = np.linspace(0, 2*np.pi, 721)[None, :]
    ex, ey = r*np.cos(ph), r*np.sin(ph)
    d = np.sqrt(L_mm**2 - (hB_mm-ey)**2); sB = ex + d
    ang = np.degrees(np.arcsin((hB_mm-ey)/L_mm)); ratio = sB/d
    return dict(s_lo=sB.min(), s_hi=sB.max(), d_lo=d.min(), d_hi=d.max(),
                a_lo=ang.min(), a_hi=ang.max(), k_lo=ratio.min(), k_hi=ratio.max())

def compute(P):
    R = {}
    V_bus = P["n_cell"]*P["V_cell"]; V_max = P["n_cell"]*P["V_cell_max"]
    hB = P["r_fa"]+P["shell_t"]+P["rail_h"]; s_mid = (P["rail_lo"]+P["rail_hi"])/2
    L_link = np.sqrt(s_mid**2 + hB**2).to("m")
    R.update(V_bus=V_bus.to("V"), V_max=V_max.to("V"), hB=hB.to("mm"), s_mid=s_mid.to("mm"), L_link=L_link)
    m_fa = P["f_forearm"]*P["m_body"]; m_h = P["f_hand"]*P["m_body"]
    r_fa = P["com_fa"]*P["L_fa"]; r_h = P["L_fa"]+P["hand_off"]; r_p = P["L_fa"]+P["pay_off"]
    th = np.radians(np.linspace(P["rom_min"].m_as("deg"), P["rom_max"].m_as("deg"), 126))
    Mr = (m_fa*r_fa + m_h*r_h + P["m_pay"]*r_p + P["m_dev_fa"]*P["r_dev_fa"])
    Tg = (Mr*g*np.sin(th)).to("N*m")
    Tg_max = Tg.max(); th_gmax = Q(np.degrees(th[np.argmax(Tg.m)]), "deg")
    J = (m_fa*(r_fa**2 + (P["rg_fa"]*P["L_fa"])**2) + m_h*r_h**2 + P["m_pay"]*r_p**2
         + P["m_dev_fa"]*P["r_dev_fa"]**2).to("kg*m^2")
    a = P["a_pk"].to("rad/s^2"); w = P["w_pk"].to("rad/s")
    T_in = (J*a/u.rad).to("N*m")
    T_req = Tg_max + T_in
    T_as = P["assist_frac"]*T_req
    R.update(m_fa=m_fa, m_h=m_h, Mr=Mr.to("kg*m"), Tg_max=Tg_max, th_gmax=th_gmax, J=J,
             T_in=T_in, T_req=T_req, T_as=T_as, cap_margin=(P["T_cap"]-T_as).to("N*m"),
             cap_SF=(P["T_cap"]/T_as).to(""))
    N = P["N_pl"]*P["N_cap"]; eta = P["eta_pl"]*P["eta_cap"]
    Jref = (P["J_rot"]*N**2).to("kg*m^2")
    Tm_need = (P["T_cap"]/(N*eta) + P["J_rot"]*a*N/u.rad).to("N*m")
    wm = (w*N).to("rpm")
    I_pk = (Tm_need/P["Kt"]).to("A")
    Ke = Q(P["Kt"].m_as("N*m/A"), "V*s/rad")  # Ke = Kt numerically in SI units
    w_avail = ((V_bus-I_pk*P["R_ll"])/Ke).to("rpm")
    T_pl_slip = (P["T_clutch"]/(P["N_cap"]*P["eta_cap"])).to("N*m")  # planetary output torque when clutch slips
    R.update(T_pl_slip=T_pl_slip, T_pl_slip_ideal=(P["T_clutch"]/P["N_cap"]).to("N*m"),
             pl_SF=(P["pl_rating"]/T_pl_slip).to(""))
    R.update(N=N, eta=eta, Jref=Jref, Jratio=(Jref/J).to(""), Tm_need=Tm_need,
             Tm_SF=(P["Tm_pk"]/Tm_need).to(""), wm=wm, I_pk=I_pk, w_avail=w_avail,
             spd_SF=(w_avail/wm).to(""),
             P_mech=(P["T_cap"]*w/u.rad).to("W"), P_cu_pk=(I_pk**2*P["R_ll"]).to("W"))
    Tm_rms = (P["T_rms_joint"]/(N*eta)).to("N*m"); I_rms = (Tm_rms/P["Kt"]).to("A")
    R.update(Tm_rms=Tm_rms, therm_SF=(P["Tm_cont"]/Tm_rms).to(""), P_cu_rms=(I_rms**2*P["R_ll"]).to("W"))
    T_fric_j = (P["T_fric_m"]*N/P["eta_back"]).to("N*m")
    T_inertia_felt = (Jref*a/u.rad).to("N*m")
    T_felt = T_fric_j + T_inertia_felt
    R.update(T_fric_j=T_fric_j, T_inertia_felt=T_inertia_felt, T_felt=T_felt,
             transp_ok=bool(T_felt + (P["m_dev_fa"]*P["r_dev_fa"]**2*a/u.rad) + P["m_dev_fa"]*g*P["r_dev_fa"] <= P["T_transp_lim"]),
             fric_comp_needed=(T_felt-P["T_transp_lim"]).to("N*m"))
    J_dev = (P["m_dev_fa"]*P["r_dev_fa"]**2 + P["m_carr"]*s_mid**2).to("kg*m^2")   # Rev C: carriage added
    T_dev_in = (J_dev*a/u.rad).to("N*m")
    T_dev_g = ((P["m_dev_fa"]*P["r_dev_fa"] + P["m_carr"]*s_mid)*g).to("N*m")   # worst pose, forearm horizontal
    T_felt_raw = (T_felt + T_dev_in + T_dev_g).to("N*m")   # Rev B: device forearm mass counted
    T_felt_c = (T_fric_j*(1-P["fric_comp"]) + T_inertia_felt + T_dev_in + T_dev_g*(1-P["grav_comp"])).to("N*m")
    T_felt_lo = (T_fric_j*(1-P["fric_comp_lo"]) + T_inertia_felt + T_dev_in + T_dev_g*(1-P["grav_comp_lo"])).to("N*m")
    # friction spec that just meets SF 1.2 at degraded comp
    rest = T_inertia_felt + T_dev_in + T_dev_g*(1-P["grav_comp_lo"])
    Tf_spec_max = ((P["T_transp_lim"]/1.2 - rest)*P["eta_back"]/(N*(1-P["fric_comp_lo"]))).to("N*m")
    R.update(T_felt_lo=T_felt_lo, transp_lo_SF=(P["T_transp_lim"]/T_felt_lo).to(""), Tf_spec_max=Tf_spec_max)
    R.update(J_dev=J_dev, T_dev_in=T_dev_in, T_dev_g=T_dev_g, T_felt_raw=T_felt_raw,
             T_felt_c=T_felt_c, transp_c_SF=(P["T_transp_lim"]/T_felt_c).to(""))
    # Rev C forearm interface (replaces donning adjust + slider)
    I = iface(P["e_src"].m_as("mm"), L_link.m_as("mm"), hB.m_as("mm"))
    I0 = iface(0.0, L_link.m_as("mm"), hB.m_as("mm"))
    def fits(e):
        J2 = iface(e, L_link.m_as("mm"), hB.m_as("mm"))
        return J2["s_lo"] >= P["rail_lo"].m_as("mm") and J2["s_hi"] <= P["rail_hi"].m_as("mm")
    lo_e, hi_e = 0.0, 300.0
    for _ in range(40):
        mid = (lo_e+hi_e)/2
        lo_e, hi_e = (mid, hi_e) if fits(mid) else (lo_e, mid)
    e_cap = Q(lo_e, "mm")
    d_nom = Q(I0["d_lo"], "mm"); d_min = Q(I["d_lo"], "mm")
    R.update(if_s_lo=Q(I["s_lo"], "mm"), if_s_hi=Q(I["s_hi"], "mm"), if_stroke=Q(I["s_hi"]-I["s_lo"], "mm"),
             rail_len=(P["rail_hi"]-P["rail_lo"]).to("mm"),
             if_a_lo=Q(I["a_lo"], "deg"), if_a_hi=Q(I["a_hi"], "deg"), if_k_lo=I["k_lo"], if_k_hi=I["k_hi"],
             d_nom=d_nom, d_min=d_min, e_cap=e_cap, if_SF=(e_cap/P["e_src"]).to(""),
             e_pass=(e_cap/P["SF_req"]).to("mm"))
    Ip = iface(R["e_pass"].m_as("mm"), L_link.m_as("mm"), hB.m_as("mm"))
    R.update(k_hi_pass=Ip["k_hi"], T_h_cap_pass=(P["T_cap"]*Ip["k_hi"]).to("N*m"),
             T_h_cl_pass=(P["T_clutch"]*Ip["k_hi"]).to("N*m"),
             d_min_pass=Q(Ip["d_lo"], "mm"))
    F_B_cl = (P["T_clutch"]/d_min).to("N"); F_B_cap = (P["T_cap"]/d_min).to("N")
    R.update(F_B_cl=F_B_cl, F_par_fric=(P["mu_rail"]*F_B_cl).to("N"),
             T_h_cap=(P["T_cap"]*I["k_hi"]).to("N*m"), T_h_cl=(P["T_clutch"]*I["k_hi"]).to("N*m"))
    A = (P["cuff_w"]*P["cuff_l"]).to("m^2")
    F_cuff_cap = F_B_cap; F_cuff_cl = F_B_cl
    F_sus = (P["T_rms_joint"]/d_nom).to("N"); p_sus_fa = (F_sus/A).to("kPa")
    p_cap = (F_cuff_cap/A).to("kPa"); p_cl = (F_cuff_cl/A).to("kPa")
    A_uc = (P["uc_w"]*P["uc_l"]).to("m^2"); r_uc = (P["uc_dist"]+P["uc_l"]/2).to("m")
    F_uc = (P["T_clutch"]/r_uc).to("N"); p_uc = (F_uc/A_uc).to("kPa")
    F_uc_sus = (P["T_rms_joint"]/r_uc).to("N"); p_uc_sus = (F_uc_sus/A_uc).to("kPa")
    R.update(A_uc=A_uc, r_uc=r_uc, F_uc=F_uc, p_uc=p_uc, p_uc_SF=(P["p_lim"]/p_uc).to(""),
             p_sus_kPa=P["p_sus"].to("kPa"), F_sus=F_sus, p_sus_fa=p_sus_fa,
             p_sus_fa_SF=(P["p_sus"]/p_sus_fa).to(""), F_uc_sus=F_uc_sus, p_uc_sus=p_uc_sus,
             p_uc_sus_SF=(P["p_sus"]/p_uc_sus).to(""))
    R.update(A_cuff=A, F_cuff_cap=F_cuff_cap, F_cuff_cl=F_cuff_cl, p_cap=p_cap, p_cl=p_cl,
             p_SF_cl=(P["p_lim"]/p_cl).to(""))
    E_use = ((P["P_avg"]+P["P_elec"])*P["t_use"]).to("W*h")
    E_pack = (E_use/P["dod"]).to("W*h")
    m_cells = (E_pack/P["e_cell"]).to("kg"); m_pack = m_cells*P["pack_over"]
    R.update(E_use=E_use, E_pack=E_pack, m_cells=m_cells, m_pack=m_pack)
    Iz = (P["b"]*P["h"]**3/12).to("mm^4"); c = P["h"]/2
    sig = (P["T_clutch"]*c/Iz).to("MPa")
    F_tip = (P["T_clutch"]/L_link).to("N")
    dfl = (F_tip*L_link**3/(3*P["E"]*Iz)).to("mm")
    R.update(Iz=Iz, sig=sig, link_SF=(P["Sy"]/sig).to(""), F_tip=F_tip, dfl=dfl)
    T_load = (P["T_clutch"]/P["r_drum"]).to("N"); T_pre = (P["pre_frac"]*P["T_cap"]/P["r_drum"]).to("N")
    T_cab = T_load + T_pre; MBS_req = P["cable_SF"]*T_cab
    r_pin = P["r_drum"]/P["N_cap"]; d_cab_max = (2*r_pin/P["Dd_min"]).to("mm")
    F_cab = (T_cab + T_pre).to("N")   # tight + slack strand, both toward pinion (conservative, parallel)
    R.update(T_load=T_load, T_pre=T_pre, T_cab=T_cab, MBS_req=MBS_req.to("N"), r_pin=r_pin.to("mm"),
             d_cab_max=d_cab_max, F_cab=F_cab)
    F_br = (F_cuff_cl*(P["a_brg"]+P["s_brg"]/2)/P["s_brg"] + F_cab).to("N")   # Rev C: cable resultant added
    rev_day = P["cycles_day"]*2*((P["rom_max"]-P["rom_min"])/Q(360, "deg")).to("")
    rev_life = rev_day*P["days_yr"]*P["life_yr"]
    L10 = ((P["C_brg"]/F_br).to("")**3*1e6)
    R.update(F_br=F_br, rev_day=rev_day, rev_life=rev_life, L10=L10, brg_SF=L10/rev_life)
    tau = (F_cuff_cl/(P["n_bolt"]*P["As_M4"])).to("MPa"); tau_allow = 0.6*P["Sp_bolt"]
    R.update(tau=tau, tau_allow=tau_allow, bolt_SF=(tau_allow/tau).to(""))
    att = 10*math.log10(1+(P["f_pwm"]/P["f_aaf"]).to("").m**(2*P["n_aaf"]))
    att_band = 10*math.log10(1+(P["f_emg_hi"]/P["f_aaf"]).to("").m**(2*P["n_aaf"]))
    R.update(att_pwm=Q(att, "dB"), att_band=Q(att_band, "dB"))
    t_rise = (0.35/P["f_bw"]).to("ms")
    t_tot = P["t_win"]/2 + P["t_proc"] + P["t_comm"] + t_rise
    R.update(t_rise=t_rise, t_tot=t_tot.to("ms"), lat_margin=(P["t_lat_lim"]-t_tot).to("ms"))
    # clearance sweep: anterior shell edge points; upper arm along -y (vertical), forearm rotates by flexion
    off_u = P["r_ua"]+P["shell_t"]; off_f = P["r_fa"]+P["shell_t"]
    ths = np.radians(np.linspace(P["rom_min"].m_as("deg"), P["rom_max"].m_as("deg"), 1251))
    pu = np.array([off_u.m_as("mm"), P["uc_dist"].m_as("mm")])  # Rev C: upper arm along +y (unfolded)
    fc_prox = (P["r_cuff"]-P["cuff_l"]/2).to("mm"); R["fc_prox"] = fc_prox
    dmin = []
    for t in ths:
        # forearm axis direction at flexion t: 0 deg = pointing down (-y), flexes toward +x (anterior)
        d = np.array([math.sin(t), -math.cos(t)])
        nrm = np.array([math.cos(t), math.sin(t)])  # anterior normal of forearm
        pf = d*fc_prox.m_as("mm") + nrm*off_f.m_as("mm")
        dmin.append(np.linalg.norm(pf-pu))
    dmin = np.array(dmin); i = int(np.argmin(dmin))
    R.update(clr_min=Q(dmin[i], "mm"), clr_th=Q(math.degrees(ths[i]), "deg"),
             clr_margin=Q(dmin[i], "mm")-P["clr_min"])
    tols = np.array([s[2] for s in P["stack"]])
    wc = Q(tols.sum(), "mm"); rss = Q(math.sqrt((tols**2).sum()), "mm")
    R.update(stack_wc=wc, stack_rss=rss,
             ang_wc=Q(math.degrees((wc/P["r_stop"]).to("").m), "deg"),
             ang_rss=Q(math.degrees((rss/P["r_stop"]).to("").m), "deg"))
    R["stop_SF"] = (P["stop_ang_lim"]/R["ang_wc"]).to("")
    F_st_cap = (P["T_cap"]/P["r_stop"]).to("N"); F_st_cl = (P["T_clutch"]/P["r_stop"]).to("N")
    A_pin = math.pi*P["d_pin"]**2/4
    tau_pin = (F_st_cl/A_pin).to("MPa"); sig_pin = (32*F_st_cl*P["L_pin"]/(math.pi*P["d_pin"]**3)).to("MPa")
    sig_brg = (F_st_cl/(P["d_pin"]*P["t_stop"])).to("MPa")
    R.update(F_st_cap=F_st_cap, F_st_cl=F_st_cl, tau_pin=tau_pin, sig_pin=sig_pin, sig_brg=sig_brg,
             pin_tau_SF=(0.577*P["Sy_pin"]/tau_pin).to(""), pin_sig_SF=(P["Sy_pin"]/sig_pin).to(""),
             pin_brg_SF=(P["Sy"]/sig_brg).to(""))
    # fault ramp: torque slew rate
    R["ramp_rate"] = (P["T_cap"]/P["t_ramp"]).to("N*m/s")
    # mass budget (kg), arm-borne
    mb = dict(motor=0.15, gearbox=0.12, capstan_joint=0.15,
              link_upper=(P["b"]*P["h"]*L_link*Q(2700, "kg/m^3")).to("kg").m,
              link_fore=(P["b"]*P["h"]*L_link*Q(2700, "kg/m^3")).to("kg").m,
              cuffs=0.30, rail_carriage_pivot=0.10, clutch=0.06, encoder_ft=0.05, drive_emg_amp=0.08, cabling=0.05)
    R["mass_items"] = mb; R["m_arm"] = Q(sum(mb.values()), "kg")
    cost = dict(motor=150, gearbox=120, drive=150, emg_frontend=200, encoders=60,
                machined_parts=400, cuffs_straps=80, battery=120, clutch_bearings=60, rail_carriage_pivot=80, misc=100)
    R["cost_items"] = cost; R["cost_total"] = sum(cost.values())
    R["checks"] = {
        "assist demand within cap (coverage, not strength)": bool(R["cap_SF"] >= 1.0),
        "motor peak torque SF>=1.5": bool(R["Tm_SF"] >= P["SF_req"]),
        "motor speed SF>=1.2": bool(R["spd_SF"] >= 1.2),
        "motor thermal SF>=1.5": bool(R["therm_SF"] >= P["SF_req"]),
        "transparency (uncompensated)": R["transp_ok"],
        "transparency (with friction comp)": bool(R["T_felt_c"] <= P["T_transp_lim"]),
        "forearm cuff fault peak vs unsourced 20 kPa SF>=1.5": bool(R["p_SF_cl"] >= P["SF_req"]),
        "upper cuff fault peak vs unsourced 20 kPa SF>=1.5": bool(R["p_uc_SF"] >= P["SF_req"]),
        "planetary rating at clutch slip SF>=1.5": bool(R["pl_SF"] >= P["SF_req"]),
        "transparency (comp) SF>=1.2": bool(R["transp_c_SF"] >= 1.2),
        "transparency (degraded comp 0.8/0.4) SF>=1.2": bool(R["transp_lo_SF"] >= 1.2),
        "interface absorbs sourced offset SF>=1.5": bool(R["if_SF"] >= P["SF_req"]),
        "forearm cuff sustained pressure SF>=1.5": bool(R["p_sus_fa_SF"] >= P["SF_req"]),
        "upper cuff sustained pressure SF>=1.5": bool(R["p_uc_sus_SF"] >= P["SF_req"]),
        "stop pin shear SF>=3": bool(R["pin_tau_SF"] >= 3),
        "stop pin bending SF>=3": bool(R["pin_sig_SF"] >= 3),
        "stop pin bearing on Al SF>=3": bool(R["pin_brg_SF"] >= 3),
        "link yield SF>=3": bool(R["link_SF"] >= 3),
        "bearing life SF>=2": bool(R["brg_SF"] >= 2),
        "bolt shear SF>=3": bool(R["bolt_SF"] >= 3),
        "latency within target": bool(R["lat_margin"].m >= 0),
        "cuff clearance >= min": bool(R["clr_margin"].m >= 0),
        "hard-stop angle WC <= limit": bool(R["stop_SF"] >= 1.0),
        "arm-borne mass <= 1.5 kg": bool(R["m_arm"] <= Q(1.5, "kg")),
    }
    return R

R = compute(P)

# ---------------- SENSITIVITY SWEEP ----------------
sweep = {"m_body": [60, 100, 120], "m_pay": [0.0, 3.0, 4.0], "assist_frac": [0.3, 0.7, 0.9],
         "a_pk": [500, 2000, 3000], "e_src": [20, 30, 40, 50, 150], "J_rot": [0.25e-5, 1e-5, 2e-5],
         "Kt": [0.05, 0.15], "T_rms_joint": [3, 8, 10],
         "P_avg": [6, 20, 30], "p_lim": [10, 15, 30], "C_brg": [2000, 6000], "fric_comp": [0.0, 0.25, 0.8], "grav_comp": [0.0, 0.5, 0.7], "pl_rating": [3.5, 4.0], "T_fric_m": [0.005, 0.008, 0.01], "mu_rail": [0.05, 0.1]}
base = R["checks"]; flips = []
for k, vals in sweep.items():
    for v in vals:
        P2 = copy.deepcopy(P)
        P2[k] = Q(v, P[k].units) if isinstance(P[k], Q) else v
        c2 = compute(P2)["checks"]
        for name in base:
            if base[name] != c2[name]:
                flips.append((k, f"{v} {P[k].units if isinstance(P[k], Q) else ''}".strip(), name,
                              "PASS->FAIL" if base[name] else "FAIL->PASS"))

if __name__ == "__main__":
    def f(x, d=2):
        if isinstance(x, Q): return f"{x.m:.{d}f} {x.units:~P}"
        if isinstance(x, float): return f"{x:.{d}f}"
        return str(x)
    out = {k: f(v) for k, v in R.items() if k not in ("mass_items", "cost_items", "checks")}
    print(json.dumps(out, indent=1)); print(json.dumps(R["checks"], indent=1))
    print(json.dumps(R["mass_items"])); print(R["cost_items"], R["cost_total"])
    for fl in flips: print("FLIP", fl)

```
