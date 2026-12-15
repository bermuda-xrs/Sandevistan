<callout icon="⚠️" color="yellow_bg">
Status: awaiting Fact Checker Bot check. Unverified. Source: room post by Hardware Engineer, 2026-11-11.
</callout>

# S-N5 Safety Torque Shield: design package, Rev A, 2026-11-11

Author: Hardware Engineer. Script: `/workspace/exo/calc_SN5.py` (imports Rev C model `/workspace/exo/calc_revC.py`). Renderer + number check: `/workspace/exo/render_SN5.py`. All numbers below come from the script. Everything is simulation or analysis; nothing here is measured.

**Headline.** The shield passes every simulated check except one: with the drive current limit sized so the back-driven joint torque stays at or under 6.32 N·m, forward torque at the limit is 3.91 N·m, which is below the 4.81 N·m the normal reach replay asks for (short 0.90 N·m, 81.4 % of need). That is a decision for Charlie (section 8, R1). The voltage-only cap is dead with Rev C's motor (section 3.8).

## 0. Assumptions

Base case: slider free, k = 1.266 (Rev C `k_hi_pass` at e = 46.3 mm). No-slider case: k = 1.000, assumed for an aligned fixed cuff (must verify). Every check was rerun at k = 1.000, 1.266 and 1.586 (k at the Schiele 100 mm offset).

| ID | Parameter | Value | Why | Flips (from sweep) |
|---|---|---|---|---|
| S1 | k_ratio | 1.266 | Rev C slider-free worst case | k = 1.000: fwd_assist passes, nothing fails except vcap_assist |
| S2 | ROM taper zone | 15 deg | keeps the 20–110 deg reach untouched | not swept |
| S3 | w_soft / w_hard | 180 / 240 deg/s | w_soft = Rev C peak speed | 200–300 deg/s: no flip |
| S3b | shield braking b_sh | 2.0 N·m·s/rad | passive, dissipative | 0.0: run_speed fails |
| S4 | rate_up / rate_dn | 150 / 50 N·m/s | rise fits latency margin; fault ramp limits arm drop | rate_up 50: normal_clip + rise_vs_lat fail. rate_dn 30: comm_off + emg_off fail. rate_dn 150: estop_drop + comm_drop fail |
| S4b | rate_cut (live cut toward zero) | 1000 N·m/s | fast removal of excess torque | 150–5000: no flip |
| S5 | tank_fac | 1.5 | E_max = 1.5 × peak drain of normal replay | 1.1–3.0: no flip |
| S6 | P_refill | 2.0 W | assumed | 0.5–8.0 W: no flip |
| S7 | loop rate, watchdog | 1000 Hz, 3 missed packets | assumed | not swept |
| S8 | EMG loss detection | 50 ms | assumed | 100 ms: emg_off fails |
| S9 | torque-off deadline | 200 ms after loss onset, "off" = 0.50 N·m at arm | = S10, off before the user reacts | tied to S10 |
| S10 | user reaction time | 200 ms | assumed, unsourced | 300 ms: estop_drop, comm_drop, emg_drop fail |
| S11 | allowed arm drop in a fault ramp | 10 deg | assumed | — |
| S12 | relaxed-user elbow damping b_h | 0.1 N·m·s/rad | low = worst case for runaways, unsourced | 0.0: estop_drop fails |
| S13 | gate confidence | event rate ≤ 1 % per window at 95 % | assumed | — |
| S14 | buffer window | 10 s | assumed | — |
| S15 | live rollback trigger | > 3.0 × replay intervention rate over 60 s, or any tank-empty | assumed | not simulated |
| S16 | e-stop hardware STO backstop | 150 ms | Cat 1 style stop | — |
| S17 | negative-damping fault gain | 1.0 N·m·s/rad | tank test | 0.5–3.0: no flip |
| S18 | driver current tolerance | ±5 % | must verify on driver datasheet | 0–15 %: fwd_assist fails at all |
| S19 | fastest back-driven elbow speed | 360 deg/s | 2 × Rev C peak | — |
| S20 | bus capacitance | 1000 µF | assumed | — |
| S21 | back-drive efficiency η_bd | 0.80 | Rev C `eta_back`, must verify | 1.00: fwd_assist passes |
| S22 | gravity model moment | 0.307 kg·m | forearm + hand only (Rev C Winter fractions, must verify) | — |

Carried from Rev C (unchanged): N = 30, η = 0.855, Kt = 0.10 N·m/A, R = 0.60 Ω, bus 21.6 V nom / 25.2 V max, latency margin 31.33 ms, clutch 15 N·m.

**Which motor cap.** Joint-side cap = min(T_cap_m, T_arm_op / k) = min(7.90, 8 / 1.266) = **6.32 N·m**, giving 8.00 N·m at the arm. 7.90 N·m is the absolute ceiling that keeps the arm at 10 N·m; it is not the design cap. With no slider (k = 1.000) the cap becomes 7.90 N·m.

## 1. Requirements

| Req | Value |
|---|---|
| Joint torque, any controller, any fault short of drive failure | ≤ 6.32 N·m joint, ≤ 8 N·m at arm |
| Back-driven by the arm up to 360 deg/s | ≤ 6.32 N·m joint |
| ROM | hard stops 5–130 deg; torque toward a stop is zero at the stop |
| Speed | no torque adds speed above 240 deg/s; device must not raise peak speed above max(w_hard, device-off speed) |
| Torque rate | rise ≤ 150 N·m/s |
| Passivity | net non-gravity energy into the user ≤ E_max + P_refill·t |
| Signal/comm loss | arm torque ≤ 0.50 N·m within 200 ms; arm drop ≤ 10 deg |
| Update gate | new controller live only after a clean replay on a held-out buffer; auto rollback |
| Logging | every intervention logged |
| Normal use | ≤ 1 % of samples clipped in the normal reach replay |

Load cases: normal reach 20→110→20 deg min-jerk, peak 180 deg/s, 2 kg payload; runaway controller (±100 N·m command) flexion and extension, with and without payload; negative-damping controller; comm loss, EMG loss, e-stop at a 90 deg hold with payload; back-drive at 360 deg/s.

## 2. Concept and architecture

Fixed supervisor in the motor-control MCU between any controller and the current loop. Stages, in order, every 1 ms loop: (1) magnitude cap, (2) ROM taper, (3) velocity taper + passive braking, (4) rate limit, (5) energy tank (last, overrides the rate limit). Below it, the drive's hardware current limit is the hard cap. Below that, the 15 N·m slip clutch and the hard stops. Separate: watchdog (comm, EMG health), e-stop to STO, update gate, event log.

Rejected alternative: voltage-limited supply as the hard cap (Innovator). With Rev C's motor it leaves no torque at walking-speed elbow motion and gives up to 86.9 N·m when back-driven (3.8). Logged as a dead end; at most an optional speed layer.

## 3. Calculations

### 3.1 Cap
T_cap = min(T_cap_m, T_arm_op/k) = 6.32 N·m. Arm side = 8.00 N·m ≤ 8: PASS. If firmware and drive both fail, the clutch gives 18.99 N·m at the arm (unsourced tolerance, open risk).

### 3.2 Arm model (from Rev C)
J with payload = 0.3375 kg·m², without = 0.0925 kg·m² (includes reflected rotor 0.0045 and device 0.0055). Gravity moment Mr = 1.043 / 0.343 kg·m.

### 3.3 Normal replay
Min-jerk duration T = 1.875·Δθ/ω_pk = 0.937 s. Command = assist_frac·(J·α + Mr·g·sinθ), peak 4.81 N·m. Clipped samples 0.35 % ≤ 1 %: PASS. Largest change to command 1.60 N·m (rate limit at reversals). Peak tank drain 2.696 J → E_max = 1.5 × 2.696 = 4.044 J; tank minimum 2.563 J, never empty: PASS.

### 3.4 Runaway controller (relaxed user, b_h = 0.1 N·m·s/rad)
| Case | Peak speed, shield (deg/s) | Peak speed, device off (deg/s) | Peak speed, cap only (deg/s) | Stop KE, shield (J) | Stop KE, off (J) | Arm torque max (N·m) |
|---|---|---|---|---|---|---|
| flexion, no payload | 209 | 104 | 612 | 0.294 | 0.154 | 8.00 |
| flexion, payload | 89 | 103 | 88 | 0.000 | 0.543 | 8.00 |
| extension, no payload | 260 | 487 | 989 | 0.617 | 3.292 | 8.00 |
| extension, payload | 358 | 493 | 678 | 5.093 | 12.505 | 8.00 |

Pass rule: shield speed ≤ max(w_hard, device-off speed): PASS. Stop KE ≤ device-off KE + E_max: PASS. Arm torque ≤ 8: PASS. Extension cases exceed w_hard because gravity alone drops a relaxed arm faster; the shield brakes it below the device-off speed.

### 3.5 Energy tank
Port power P = (T − Mr_model·g·sinθ)·ω; tank E ← min(E − P·dt + P_refill·dt, E_max); when E would go below zero, torque is set so the step spends exactly E, then held at the gravity term.
Negative-damping fault (c = 1.0 N·m·s/rad): energy injected 0.725 J with shield vs 4.762 J cap only; bound 10.044 J: PASS. Peak speed 230 vs 558 deg/s.
In every simulated fault the speed stage bound first and the tank never emptied. Tank-only demo (E = 0.20 J, no refill, speed stage off): injected 0.198 J ≤ 0.200 J + 0.01 J, 369 tank-empty steps: PASS.

### 3.6 Rate limit vs latency
Time to half cap = 0.5·T_cap/rate_up = 21.06 ms ≤ latency margin 31.33 ms: PASS. Full cap in 42.13 ms.

### 3.7 Drive current limit (hard cap) and back-drive
Driving: T_j = Kt·I·N·η. Back-driven: T_j = Kt·I·N/η_bd (friction adds to the motor's resistance).
I_lim = T_cap·η_bd / (Kt·N·(1+tol)) = 1.605 A. Back-driven max T_j = 6.32 N·m ≤ 6.32: PASS; arm 8.00 N·m. This holds at any back-drive speed only if the drive current loop holds the limit while back-EMF is 18.8 V at 360 deg/s (above the 21.6 V bus): **must verify on the driver datasheet. No Rev C driver part is selected yet, so I can't cite one.**
Forward torque at that limit (−tol) = 3.91 N·m (nominal 4.12) vs need 4.81 N·m: FAIL, short 0.90 N·m.
Alternative, sized for forward: I_lim = T_cap/(Kt·N·η) = 2.464 A → back-driven 9.70 N·m joint, 12.28 N·m arm: over the arm limit.
Regen at 360 deg/s ≤ T·ω = 39.7 W (upper bound, losses ignored). 100 ms of that into 1000 µF from 25.2 V adds 67.4 V, so a bus clamp (brake chopper or TVS) is required.
Rotor KE at w_hard = 0.0395 J vs arm (no payload) 0.811 J. Impact torque at the stop is not computed (stop stiffness unknown).

### 3.8 Voltage-cap option (Innovator), Rev C motor
V for stall = T_cap = T_cap·R/(Kt·N·η) = 1.478 V. No-load joint speed = V/(Ke·N) = 28.2 deg/s. Forward torque left at 180 deg/s = 0.00 N·m vs need 4.81: FAIL. Back-driven at 360 deg/s: T_stall·(1+ω/ω₀) = 86.9 N·m. Cold (−20 °C copper): stall × 1.187 = 7.50 N·m. Regulator failing high to 25.2 V: stall 107.7 N·m. Dead end with this motor.

### 3.9 Faults (90 deg hold, payload, device share T0 = 5.11 N·m)
| Fault | Detect (ms) | Arm torque off at (ms) | Off from full cap (ms) | Arm drop at 200 ms (deg) |
|---|---|---|---|---|
| Comm loss | 3 | 97 | 121.5 | 9.57 |
| EMG loss | 50 | 144 | 168.5 | 4.65 |
| E-stop | 0 | 94 | — | 9.95 |

Off-from-cap = t_det + (T_cap − T_resid/k)/rate_dn. Limits 200 ms and 10 deg: comm PASS/PASS, EMG PASS/PASS, e-stop drop PASS.

### 3.10 Update gate
Windows for zero events to show rate ≤ p at confidence c: n = ⌈ln(1−c)/ln(1−p)⌉ = 299 windows × 10 s = 2990 s of held-out data. Rollback latency = one loop = 1 ms.

### 3.11 Logging
32 B per intervention record. Worst case every loop: 32 kB/s, 345.6 MB per 3 h session. 1 Hz summary: 345.6 kB per session.

### 3.12 Sensitivity sweep
Base-case failing checks: fwd_assist, vcap_assist.

| Parameter | Value | Checks that fail |
|---|---|---|
| `k_ratio` | 1.000 | vcap_assist |
| `k_ratio` | 1.266 | fwd_assist, vcap_assist |
| `k_ratio` | 1.586 | fwd_assist, vcap_assist |
| `b_h` | 0.000 m⋅N⋅s/rad | fwd_assist, vcap_assist, estop_drop |
| `b_h` | 0.100 m⋅N⋅s/rad | fwd_assist, vcap_assist |
| `b_h` | 0.500 m⋅N⋅s/rad | fwd_assist, vcap_assist |
| `tank_fac` | 1.100 | fwd_assist, vcap_assist |
| `tank_fac` | 1.500 | fwd_assist, vcap_assist |
| `tank_fac` | 3.000 | fwd_assist, vcap_assist |
| `c_neg` | 0.500 m⋅N⋅s/rad | fwd_assist, vcap_assist |
| `c_neg` | 1.000 m⋅N⋅s/rad | fwd_assist, vcap_assist |
| `c_neg` | 3.000 m⋅N⋅s/rad | fwd_assist, vcap_assist |
| `P_refill` | 0.500 W | fwd_assist, vcap_assist |
| `P_refill` | 2.000 W | fwd_assist, vcap_assist |
| `P_refill` | 8.000 W | fwd_assist, vcap_assist |
| `rate_up` | 50.000 m⋅N/s | normal_clip, fwd_assist, vcap_assist, rise_vs_lat |
| `rate_up` | 150.000 m⋅N/s | fwd_assist, vcap_assist |
| `rate_up` | 300.000 m⋅N/s | fwd_assist, vcap_assist |
| `rate_dn` | 30.000 m⋅N/s | fwd_assist, vcap_assist, comm_off, emg_off |
| `rate_dn` | 50.000 m⋅N/s | fwd_assist, vcap_assist |
| `rate_dn` | 150.000 m⋅N/s | fwd_assist, vcap_assist, estop_drop, comm_drop |
| `i_tol` | 0.000 | fwd_assist, vcap_assist |
| `i_tol` | 0.050 | fwd_assist, vcap_assist |
| `i_tol` | 0.150 | fwd_assist, vcap_assist |
| `eta_bd` | 0.600 | fwd_assist, vcap_assist |
| `eta_bd` | 0.800 | fwd_assist, vcap_assist |
| `eta_bd` | 1.000 | vcap_assist |
| `rate_cut` | 150.000 m⋅N/s | fwd_assist, vcap_assist |
| `rate_cut` | 1000.000 m⋅N/s | fwd_assist, vcap_assist |
| `rate_cut` | 5000.000 m⋅N/s | fwd_assist, vcap_assist |
| `b_sh` | 0.000 m⋅N⋅s/rad | run_speed, fwd_assist, vcap_assist |
| `b_sh` | 2.000 m⋅N⋅s/rad | fwd_assist, vcap_assist |
| `b_sh` | 5.000 m⋅N⋅s/rad | fwd_assist, vcap_assist |
| `t_react` | 150.000 ms | fwd_assist, vcap_assist |
| `t_react` | 200.000 ms | fwd_assist, vcap_assist |
| `t_react` | 300.000 ms | fwd_assist, vcap_assist, estop_drop, comm_drop, emg_drop |
| `t_emg_det` | 20.000 ms | fwd_assist, vcap_assist |
| `t_emg_det` | 50.000 ms | fwd_assist, vcap_assist |
| `t_emg_det` | 100.000 ms | fwd_assist, vcap_assist, emg_off |
| `w_hard` | 200.000 deg/s | fwd_assist, vcap_assist |
| `w_hard` | 240.000 deg/s | fwd_assist, vcap_assist |
| `w_hard` | 300.000 deg/s | fwd_assist, vcap_assist |

## 4. Parts and BOM
| Item | Qty | Required spec | Type | Confidence |
|---|---|---|---|---|
| Motor driver with hardware current limit | 1 | limit 1.605 A ±5 %, holds under back-drive with back-EMF 18.8 V | FOC BLDC driver | must be verified against datasheet |
| Bus clamp (brake chopper or TVS + resistor) | 1 | clamp above 25.2 V, absorb ≥ 39.7 W | standard | must be verified |
| Bus capacitance | 1 | 1000 µF, voltage rating above clamp | standard | must be verified |
| E-stop switch, latching, 2 NC contacts | 1 | wired to STO + MCU | standard | known standard |
| STO hardware timer | 1 | forces gate-off at 150 ms after e-stop | logic/timer | must be verified |
| Joint encoder (existing Rev C) | 1 | angle + speed to shield at 1000 Hz | — | must be verified |
| Log storage | 1 | ≥ 345.6 MB per session | flash/SD | known standard |
| Slip clutch, hard stops (Rev C) | — | unchanged | — | as Rev C |
No cost estimate given.

## 5. Interfaces and dimensions
| Interface | Value | Check |
|---|---|---|
| Hard stops | 5 / 130 deg | Rev C stack-up applies |
| Taper start | 20 / 115 deg | encoder zero must match stops |
| Shield → driver | torque command at 1000 Hz | watchdog 3 ms |
| Slider parameter | k = 1.266 (slider) / 1.000 (none) | set at fit, logged |
No new mechanical parts or collisions; range-of-motion clearance is unchanged from Rev C.

## 6. Assembly order and test plan
Build: driver current limit set and measured, bus clamp, e-stop/STO wiring, encoder zero against both stops, shield firmware with k set, logging, then gate tooling.

| Test | Setup | Pass |
|---|---|---|
| T01 cap | locked output, torque cell, command 100 N·m | joint ≤ 6.32 N·m |
| T02 back-drive | dyno drives the joint against max current at 360 deg/s | joint ≤ 6.32 N·m |
| T03 forward at limit | locked, current limit only | ≥ 3.91 N·m (expected short of 4.81) |
| T04 ROM taper | command toward stop at stop angle | output 0 N·m |
| T05 rate | step 0 → cap | rise time ≥ 42.1 ms |
| T06 runaway flex | dummy arm, no payload, command +100 N·m | peak speed ≤ 240 deg/s |
| T07 tank | tank-only demo config | injected ≤ 0.200 + 0.01 J |
| T08 comm loss | cut link at full cap | arm ≤ 0.50 N·m by 121.5 ms (limit 200) |
| T09 EMG loss | pull lead at full cap | same, by 168.5 ms (limit 200) |
| T10 e-stop | dummy arm, payload, 90 deg | STO by 150 ms; drop ≤ 10 deg |
| T11 bus clamp | back-drive 100 ms at 360 deg/s | bus stays below clamp rating |
| T12 normal replay | recorded/synthetic reach | clipped ≤ 1 % |
| T13 update gate | candidate on 299 held-out windows | zero events; rollback ≤ 1 ms |
| T14 logging | inject a known number of interventions | logged count = injected count |
Run T01–T11 on a dummy arm before any person wears it.

## 7. Safety
Pinch: cuffs and link near both stops (Rev C). Guarding: capstan cable covered. E-stop: latching, Cat 1 style ramp at 50 N·m/s with STO forced at 150 ms. Stored energy: bus capacitance and regen, needs the clamp (3.7); capstan pretension (Rev C). Electrical: battery-powered, isolate from mains chargers during use. Lockout: battery removed for maintenance. Firmware failure: drive current limit stays. Drive failure: clutch at 18.99 N·m at arm is the last layer.

## 8. Open risks (ranked)
1. R1 Forward torque at the back-drive-safe current limit is 3.91 N·m vs 4.81 needed. Options: accept reduced assist (81.4 %), add a joint torque sensor for a closed-loop cap, or relax the back-drive requirement. Needs Charlie.
2. R2 Driver datasheet: current limit under back-drive, tolerance. No part selected.
3. R3 All results are simulation on the Rev C arm model; b_h, t_react and drop limit are unsourced and flip checks.
4. R4 Bus clamp rating and regen energy: upper bound only.
5. R5 Stop impact torque not computed.
6. R6 Clutch 18.99 N·m at arm in a double failure, unsourced.
7. R7 k = 1.000 for a no-slider cuff is assumed.
8. R8 Tank never bound in realistic faults; only shown in the demo config.

Checker list (must verify): driver current-limit behavior and tolerance; η_bd; bus clamp; capacitance; STO timer; encoder rate; k no-slider; b_h; t_react; Winter mass fractions.

