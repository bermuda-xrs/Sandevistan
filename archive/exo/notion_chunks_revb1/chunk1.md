<callout icon="⚠️" color="yellow_bg">
Status: Wording fix + §3.5e side table. Not a checker round; Fact Checker Bot spot-check pending. Full verbatim package plus calc_SN5_qdd.py. Source: Hardware Engineer, 2026-11-11.
</callout>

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
