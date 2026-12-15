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

## 9. Appendix: calc script
`/workspace/exo/calc_SN5.py`:
```python
"""S-N5 safety torque shield, Rev A calc script. Every package number comes from here.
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
    rate_dn=Q(50, "N*m/s"),        # S4 ramp-down rate on signal/comm/e-stop (Cat 1 style)
    rate_cut=Q(1000, "N*m/s"),     # S4b max fall rate of |T| when the shield cuts torque toward zero (live, not fault)
    b_sh=Q(2.0, "N*m*s/rad"),      # S3b shield braking above w_soft (dissipative, passive)
    t_sto=Q(150, "ms"),            # S16 hardware STO backstop after e-stop press
    # energy tank (passivity)
    tank_fac=1.5,                  # S5 E_max = tank_fac x peak drain in the normal reach replay
    P_refill=Q(2.0, "W"),          # S6 tank refill power
    Mr_model=None,                 # gravity model moment, set below = forearm+hand only (no payload, no device)
    # loop, watchdog, fault detection
    f_loop=Q(1, "kHz"), n_miss=3,  # S7 comm watchdog = n_miss missed packets
    t_emg_det=Q(50, "ms"),         # S8 EMG loss detection (flatline/saturation/lead-off) window
    T_resid=Q(0.5, "N*m"),         # "off" = below Rev C transparency target A12
    t_off_lim=Q(200, "ms"),        # S9 torque "off" by loss onset + this (= t_react: off before user has reacted)
    t_react=Q(200, "ms"),          # S10 user reaction time before taking the load
    drop_lim=Q(10, "deg"),         # S11 allowed arm drop during a fault ramp
    b_h=Q(0.1, "N*m*s/rad"),       # S12 passive elbow damping of a relaxed user (low = worst case)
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
    w_bd=Q(360, "deg/s"),          # S19 fastest expected back-driven elbow speed (2 x Rev C w_pk, user/spasm)
    alpha_cu=Q(0.00393, "1/K"), T_cold=Q(-20, "degC"), T_ref=Q(20, "degC"),  # copper R tempco (textbook), cold case
    C_bus=Q(1000, "uF"),           # S20 bus capacitance (assumed), for regen bus rise
    c_neg=Q(1.0, "N*m*s/rad"),
    E_demo=Q(0.2, "J"), E_tol=Q(0.01, "J"),  # tank-only demo: small tank, no refill, speed envelope disabled     # S17 negative-damping fault gain for the tank test
)
R0 = C.R; P0 = C.P
P["eta_bd"] = P0["eta_back"]
P["Mr_model"] = (R0["m_fa"]*P0["com_fa"]*P0["L_fa"] + R0["m_h"]*(P0["L_fa"]+P0["hand_off"])).to("kg*m")

def arm_model(P, payload=True):
    """Total joint inertia (arm + reflected rotor + device) and true gravity moment."""
    J = R0["J"] + R0["Jref"] + R0["J_dev"]
    Mr = R0["Mr"]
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

def minjerk(P, n_cyc=2):
    a, b = P["th_a"].m_as("rad"), P["th_b"].m_as("rad"); D = b-a
    Tm = 1.875*D/P0["w_pk"].m_as("rad/s")           # duration so peak speed = Rev C w_pk
    dt = 1/P["f_loop"].m_as("Hz"); t = np.arange(0, Tm, dt); x = t/Tm
    s = 10*x**3-15*x**4+6*x**5; sd = (30*x**2-60*x**3+30*x**4)/Tm; sdd = (60*x-180*x**2+120*x**3)/Tm**2
    up = (a+D*s, D*sd, D*sdd); dn = (b-D*s, -D*sd, -D*sdd)
    th = np.concatenate([np.concatenate([up[0], dn[0]])]*n_cyc)
    w = np.concatenate([np.concatenate([up[1], dn[1]])]*n_cyc)
    al = np.concatenate([np.concatenate([up[2], dn[2]])]*n_cyc)
    return th, w, al, Tm

def replay_normal(P, E_max):
    J, Mr = arm_model(P, True)
    th, w, al, Tm = minjerk(P)
    Tc = P0["assist_frac"]*(J*al + Mr*g*np.sin(th))
    sh = Shield(P, E_max); Ts = np.array([sh.step(c, a, b) for c, a, b in zip(Tc, th, w)])
    # unlimited tank drain (to size E_max)
    Tg = P["Mr_model"].m_as("kg*m")*g*np.sin(th); Pn = (Tc-Tg)*w
    E = np.cumsum(-Pn)/P["f_loop"].m_as("Hz"); drain = (np.max(np.maximum.accumulate(E)-E))
    return dict(Tc_max=np.max(np.abs(Tc)), clip=sh.n_int/sh.n, dev_max=np.max(np.abs(Ts-Tc)),
                drain=drain, Tm=Tm, Emin=sh.E_min, empty=sh.tank_empty)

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

def fault(P, kind):
    """Signal/comm loss at the 90 deg hold with payload. Device was giving its assist share."""
    J, Mr = arm_model(P, True); dt = 1/P["f_loop"].m_as("Hz")
    T0 = min(P0["assist_frac"]*Mr*g, min(P["T_cap_m"].m_as("N*m"), P["T_arm_op"].m_as("N*m")/P["k_ratio"]))
    Th = Mr*g - T0                                    # user's share, held constant until t_react
    t_det = {"comm": P["n_miss"]*dt, "emg": P["t_emg_det"].m_as("s"), "estop": 0.0}[kind]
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
    R["fwd_frac"] = R["Tj_fwd_min"]/R["As_need"]
    R["Tarm_bd_max"] = R["Tj_bd_max"]*P["k_ratio"]
    wbd = P["w_bd"].m_as("rad/s"); wm = wbd*N
    R["V_bemf_bd"] = Kt*wm                                  # Ke = Kt in SI
    R["P_regen"] = R["Tj_bd_max"]*wbd
    R["E_regen_100ms"] = R["P_regen"]*0.1
    Vb = R0["V_bus"].m_as("V"); Vm = R0["V_max"].m_as("V"); Cb = P["C_bus"].m_as("F")
    R["V_rise_100ms"] = math.sqrt(Vm**2 + 2*R["E_regen_100ms"]/Cb) - Vm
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
        normal_tank=R["n_empty"] == 0,
        run_speed=all(R[k+"_wmax"] <= max(P["w_hard"].m_as("rad/s"), R["off"+k[2:]+"_wmax"])+1e-9 for k in ra),
        run_arm=all(R[k+"_Tarm"] <= P["T_arm_op"].m_as("N*m")+1e-9 for k in ra),
        run_stopKE=all(R[k+"_KE"] <= R["off"+k[2:]+"_KE"] + R["E_max"] for k in ra),
        tank_bound=R["nd_Ein"] <= R["nd_bound"]+1e-9,
        tank_demo=R["demo_Ein"] <= R["demo_bound"]+P["E_tol"].m_as("J") and R["demo_empty"] > 0,
        bd_cap=R["Tj_bd_max"] <= R["cap"]+1e-9,
        fwd_assist=R["Tj_fwd_min"] >= R["As_need"],
        vcap_assist=R["Tfwd_at_wpk"] >= R["As_need"],
        rise_vs_lat=R["t_half"] <= R["lat_margin"],
        comm_off=R["f_comm_t_off_cap"] <= P["t_off_lim"].m_as("s"),
        emg_off=R["f_emg_t_off_cap"] <= P["t_off_lim"].m_as("s"),
        estop_drop=R["f_estop_drop"] <= P["drop_lim"].m_as("deg"),
        comm_drop=R["f_comm_drop"] <= P["drop_lim"].m_as("deg"),
        emg_drop=R["f_emg_drop"] <= P["drop_lim"].m_as("deg"),
    )
    return R

R = compute(P)
k100 = C.iface(P0["e_src"].m_as("mm"), R0["L_link"].m_as("mm"), R0["hB"].m_as("mm"))["k_hi"]

SWEEP = [
    ("k_ratio", [1.0, 1.266, round(k100, 3)]),
    ("b_h", [Q(0, "N*m*s/rad"), Q(0.1, "N*m*s/rad"), Q(0.5, "N*m*s/rad")]),
    ("tank_fac", [1.1, 1.5, 3.0]),
    ("c_neg", [Q(0.5, "N*m*s/rad"), Q(1, "N*m*s/rad"), Q(3, "N*m*s/rad")]),
    ("P_refill", [Q(0.5, "W"), Q(2, "W"), Q(8, "W")]),
    ("rate_up", [Q(50, "N*m/s"), Q(150, "N*m/s"), Q(300, "N*m/s")]),
    ("rate_dn", [Q(30, "N*m/s"), Q(50, "N*m/s"), Q(150, "N*m/s")]),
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
