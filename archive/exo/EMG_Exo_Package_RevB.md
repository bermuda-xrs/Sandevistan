# EMG Elbow-Flexion Assist Exoskeleton (1-DOF) — Design Package Rev B — 2026-10-29

**Change log (Rev A → Rev B), fixes for Fact Checker Bot round 1 only:**
1. Misalignment: raw offset raised to 100 mm (Schiele 2009). A slider alone would need 266 mm of travel, which is infeasible. Added a 2-axis lockable joint-axis adjustment of ±120 mm at donning. The slider is now sized for a 15 mm residual offset, with travel ±40 mm. Sections 0, 3.7, 4, 5, 6 and 8 updated.
2. Planetary rating: the output sees 3.16 N⋅m before the clutch slips. The rating spec is now ≥ 5.0 N⋅m (SF 1.58 ). Sections 3.3 and 4 updated.
3. Transparency: the device's forearm-side mass is now counted (inertia 0.075 N⋅m plus gravity 0.353 N⋅m). Added gravity feedforward of the device's own mass (0.9 cancelled) and cut the motor rotor J spec to 5.00e-06 kg·m². Sections 0, 3.5, 4 and 6 updated.
4. Upper cuff pressure: the upper cuff is now 0.08 m×0.13 m, giving 11.54 kPa at clutch slip (SF 1.73 ). Sections 3.6 and 4 updated.
Everything else is unchanged. The whole script was rerun, so dependent numbers (motor torque, mass, cost) updated too.

Scope: hardware side of the brief (issues 3, 4, 5, 8, 9 and the hardware half of 6, 7, 10). The EMG decoder and drift adaptation (issues 1, 2) are treated as a software block with a latency and noise budget only. Joint chosen: elbow flexion/extension, one active DOF. Every number below comes from the Appendix script (`calc_revB.py`).

## 0. Assumptions
| # | Value | Why | If wrong (sensitivity sweep) |
|---|---|---|---|
| A1 | User mass 80 kg | Large adult, conservative for limb mass | 60–120 kg: no check flips |
| A2 | Forearm 0.016·m_body, hand 0.006·m_body, forearm COM 0.43·L, r_g 0.303·L | Standard anthropometric tables (Winter). Must be verified | Scales gravity and inertia torque |
| A3 | Forearm length 0.27 m | Adult average-ish | Scales torque linearly |
| A4 | Payload 2.0 kg at 0.08 m past wrist | Daily-living objects | 3 kg or 4 kg: assist demand exceeds the 10 N⋅m cap (FAIL) |
| A5 | Assist fraction 0.5 of required torque | Partial assist for weakness, user stays in loop | 0.7 or 0.9: exceeds cap (FAIL) |
| A6 | Peak speed 180 deg/s, peak accel 1,000 deg/s² | Brisk daily-living motion | 2000 deg/s² or more: exceeds cap and transparency (FAIL) |
| A7 | Device ROM 5 deg to 130 deg flexion | Inside normal anatomical elbow ROM | Hard stops must be set per user |
| A8 | Software torque cap 10 N⋅m, slip clutch 15 N⋅m | Well below healthy elbow strength; clutch above cap | Sets all structural loads |
| A9 | Planetary 6:1 (η 0.9) + capstan cable 5:1 (η 0.95), back-drive η 0.8 | Low ratio for back-drivability | Efficiency must be verified |
| A10 | Motor Kt 0.10 N⋅m/A, R 0.6 Ω, rotor J 5.00e-06 kg·m², peak 1.0 N⋅m, cont. 0.35 N⋅m, friction 0.01 N⋅m | Typical small outrunner/gimbal class. All must be verified against datasheet | J 1e-05 or friction 0.02 N·m: transparency FAIL even with comp |
| A11 | RMS assist torque over session 5.0 N⋅m | Half the cap | 8 N·m or more: motor thermal FAIL |
| A12 | Transparency target: felt torque ≤ 0.5 N⋅m, design SF ≥ 1.2; friction feedforward cancels 0.5, device-mass gravity feedforward cancels 0.9 | Engineering target, not a standard. Comp fractions must be verified (T5) | Friction comp 0.25 or gravity comp 0.7 or less: FAIL |
| A13 | Cuff pressure comfort limit 20 kPa | Placeholder. Must be verified against literature/user testing | 10 or 15 kPa: cuff FAIL at clutch load |
| A14 | Raw axis offset 100 mm (Schiele 2009, per checker); residual after donning adjustment 15 mm; soft-tissue stiffness 2,000 N/m | Residual must be verified by fit check T0 | Residual 20 mm or more: slider travel FAIL |
| A15 | Avg mech+motor power 12 W, electronics 3 W, use 3 h, cells 200 W⋅h/kg, DoD 0.8, pack overhead ×1.3 | Estimate. Must be measured | Scales pack mass only |
| A16 | 2000 motions/day, 3 yr life | Heavy daily use | Bearing life has huge margin |
| A17 | Link Al 6061-T6, Sy 276 MPa, E 68.9 GPa; bearing C 4,000 N | Handbook values; C must be verified | No flip in sweep |
| A18 | End-to-end intent-to-torque latency target 100 ms; EMG window 100 ms | Engineering target. Must be verified against user-felt-lag testing | Window size is the main lever |

## 1. Requirements
| Item | Value |
|---|---|
| Function | Assist elbow flexion/extension from decoded EMG intent; transparent when not assisting |
| Peak assist torque (computed demand) | 7.97 N⋅m ≤ cap 10 N⋅m |
| Speed / accel | 180 deg/s / 1,000 deg/s² |
| ROM | 5 deg to 130 deg |
| Arm-borne mass | ≤ 1.5 kg (computed 1.22 kg) |
| Battery (belt/hip) | 56.2 W⋅h pack, 3 h use |
| Power bus | 21.6 V nominal, 6S Li-ion, battery-only during use |
| Environment | Indoor, worn on skin, sweat exposure |
| Duty / life | 2000 motions/day, 3 yr = 1,520,833  joint revs |
| Budget | Prototype ≈ $1,500 estimate (Sec 4) |

Load cases:
| Case | Joint torque |
|---|---|
| Normal (gravity at worst pose 90 deg) | 10.23 N⋅m human+device total |
| Peak (gravity + peak accel) | 15.94 N⋅m total, device share 7.97 N⋅m |
| Start/stop | Inertial share 5.71 N⋅m |
| Fault / jam | Clutch slip 15 N⋅m; all structure sized here |

## 2. Concept and architecture
- Upper-arm cuff + frame carries motor, planetary, capstan drum and drive. Forearm link on a passive linear slider (self-aligning) to the forearm cuff.
- Chain: battery → motor drive (FOC, current loop) → motor → planetary 6:1 → slip clutch → capstan cable 5:1 → joint → link → slider → cuff.
- Sensing: joint encoder, motor current (torque estimate), 4–8 ch EMG on biceps/triceps with isolated front end, cuff force sensor.
- Control: decoder (software, out of scope) → assist torque command → torque loop 30 Hz bandwidth.
- Feedback to user (issue 7): one vibration motor on upper cuff, intensity ∝ assist torque. Hardware only here; benefit must be tested.
- Why not a harmonic drive at ~100:1: reflected inertia scales with N². At 100:1 the rotor term alone is (100/30)² ≈ 11.1× the Rev A value, and harmonic drives back-drive poorly. Transparency (issue 5) would need full torque sensing and fast force control. Low-ratio quasi-direct drive gets it mostly mechanically.

## 3. Calculations
3.1 Gravity torque, T_g(θ) = g·sin θ·(m_fa·r_fa + m_h·r_h + m_p·r_p + m_dev·r_dev)
- m_fa = 1.28 kg, m_h = 0.48 kg, Σm·r = 1.043 kg⋅m
- Max at θ = 90 deg: T_g = 10.23 N⋅m

3.2 Inertia, J = m_fa(r_fa² + (r_g·L)²) + m_h·r_h² + m_p·r_p² + m_dev·r_dev² = 0.327 kg⋅m²
- T_in = J·α = 5.71 N⋅m; T_req = 15.94 N⋅m; device share T_as = 0.5·T_req = 7.97 N⋅m
- Cap check: 10 N⋅m / 7.97 N⋅m = SF 1.25 , margin 2.03 N⋅m — PASS

3.3 Drivetrain, N = 6·5 = 30, η = 0.855
- Motor torque at cap: T_m = T_cap/(N·η) + J_rot·α·N = 0.392 N⋅m; SF vs peak 1.0 N⋅m = 2.55  — PASS
- Planetary output at clutch slip: T_pl = T_clutch/(N_cap·η_cap) = 3.16 N⋅m (ideal 3.00 N⋅m); rating spec 5.0 N⋅m, SF 1.58  — PASS
- Peak current I = T_m/Kt = 3.92 A; copper loss I²R = 9.24 W
- Motor speed ω_m = ω·N = 900 rpm; available at peak current (V − I·R)/Ke = 1,838 rpm; SF 2.04  — PASS
- Peak mech power T_cap·ω = 31.42 W

3.4 Thermal: T_m,rms = T_rms/(N·η) = 0.195 N⋅m; SF vs continuous 0.35 N⋅m = 1.80  — PASS; RMS copper loss 2.28 W

3.5 Transparency (felt torque when user moves freely)
- Friction: T_f = T_fric,m·N/η_back = 0.375 N⋅m
- Reflected inertia: J_ref = J_rot·N² = 0.0045 kg⋅m² (1.4  % of limb J); at α_pk felt 0.079 N⋅m
- Device forearm-side mass: J_dev = m_dev·r_dev² = 0.00432 kg⋅m²; inertia J_dev·α = 0.075 N⋅m; gravity m_dev·g·r_dev = 0.353 N⋅m (worst pose)
- Uncompensated total 0.882 N⋅m vs 0.5 N⋅m — FAIL
- Compensated: T = T_f·(1−0.5) + J_ref·α + J_dev·α + m_dev·g·r_dev·(1−0.9) = 0.377 N⋅m, SF 1.33  — PASS. Friction and gravity feedforward are required features.

3.6 Cuff interface: A = 0.06 m·0.10 m = 0.0060 m²; F = T/r_cuff
- At cap: F = 50.0 N, p = 8.33 kPa
- At clutch slip: F = 75.0 N, p = 12.50 kPa; SF vs 20 kPa = 1.60  — PASS.
- Upper cuff: A = 0.08 m·0.13 m = 0.0104 m², center r = uc_dist + l/2 = 0.125 m; at clutch F = 120.0 N, p = 11.54 kPa, SF 1.73  — PASS. Uniform-pressure model; real peaks higher (Open risk).

3.7 Misalignment (issue 3): relative slide at cuff s(Δθ) = 2·e·|sin(Δθ/2)|, swept over ROM
- Raw offset 100 mm: s_max = 177.4 mm; slider would need 1.5·s = 266.1 mm, longer than the forearm. INFEASIBLE, so the axis is adjusted at donning.
- Donning adjustment ±120 mm vs raw 100 mm: SF 1.20  — PASS
- Residual 15 mm: s_max = 26.61 mm. Rigid cuff would load tissue F = k·s = 53.2 N.
- Slider travel ±40 mm: SF 1.50 , margin 13.39 mm — PASS

3.8 Link bending at clutch slip: I = b·h³/12 = 10,417 mm⁴; σ = M·c/I = 18.0 MPa; SF vs Sy = 15.3  — PASS
- Tip deflection δ = F·L³/(3·E·I), F = 68.2 N: δ = 0.34 mm

3.9 Joint bearings: near-bearing load F_b = F·(a + s/2)/s = 150 N
- L10 = (C/P)³·10⁶ = 1.90e+10 rev vs life 1.52e+06 rev; SF 1.25e+04 — PASS

3.10 Cuff bracket screws, 2× M4 8.8, single shear: τ = F/(n·A_s) = 4.27 MPa vs 0.6·S_p = 348 MPa; SF 81.5  — PASS

3.11 EMG noise (issue 8): 4th-order Butterworth anti-alias at 500 Hz, attenuation A = 10·log10(1+(f/f_c)^(2n))
- At PWM 25 kHz: 135.9 dB; at band edge 450 Hz: 1.55 dB (in-band loss acceptable)

3.12 Latency: t = t_win/2 + t_proc + t_comm + 0.35/f_bw = 68.67 ms (torque rise 11.67 ms); margin 31.33 ms vs 100 ms — PASS

3.13 Battery: E = (P_avg + P_elec)·t = 45.0 W⋅h; pack E/DoD = 56.25 W⋅h; cells 0.281 kg, pack ≈ 0.366 kg

3.14 Fault ramp: assist to zero in 0.3 s → slew 33.3 N⋅m/s

## 4. Parts and BOM
| Item | Qty | Required spec | Candidate type / family | Material / process | Confidence | Cost (estimate) |
|---|---|---|---|---|---|---|
| BLDC motor | 1 | peak ≥ 0.392 N⋅m×1.5, cont ≥ 0.195 N⋅m×1.5, Kt≈0.10 N⋅m/A, rotor J ≤ 5.00e-06 kg·m², 24 V | Gimbal / outrunner BLDC with hall or encoder | COTS | must be verified against datasheet | $150 |
| Planetary gearhead | 1 | 6:1, η ≥ 0.9, back-drivable, output rated ≥ 5.0 N⋅m (clutch-slip load 3.16 N⋅m) | Low-backlash single-stage planetary | COTS | must be verified against datasheet | $120 |
| Capstan drum + cable | 1 set | 5:1, cable rated ≥ 5× tension at clutch torque (size in Rev B) | Steel wire rope, pinned ends | Al 6061-T6 drum, CNC | must be verified (cable size not computed) | in machined |
| Slip clutch | 1 | Slip at 15 N⋅m at joint (= 3.16 N⋅m at clutch shaft, between planetary and capstan) | Friction/ball-detent torque limiter | COTS | must be verified against datasheet | $30 |
| Joint bearings | 2 | 25×37×7 (6805 size), C ≥ 4,000 N | Thin deep-groove ball bearing, ISO 6805 series | Steel, COTS | 6805 size known standard; C must be verified | $30 |
| Upper frame + forearm link | 2 | 8 mm×25 mm section, L 0.22 m | Plate | Al 6061-T6, CNC | known standard material | $400 |
| Joint-axis adjustment | 1 | 2-axis, ±120 mm each, lockable, holds clutch loads | Lockable dovetail or rail slides with clamp | Al 6061-T6, CNC | must be verified (holding force not computed) | $60 |
| Linear slider | 1 | travel ±40 mm, low friction | Miniature linear guide | COTS | must be verified against datasheet | in misc |
| Cuffs + straps | 2 | forearm 0.06 m×0.10 m, upper 0.08 m×0.13 m min contact, padded | Thermoformed shell + foam + hook-loop | PETG/PP, 4 mm | must be verified (fit) | $80 |
| Motor drive | 1 | FOC, ≥ 5.9 A peak, 24 V, current loop ≥ 1 kHz | Small FOC servo drive | COTS | must be verified against datasheet | $150 |
| Joint encoder | 1 | absolute, ≤ 0.1 deg | Magnetic absolute encoder | COTS | must be verified against datasheet | $60 |
| EMG front end | 1 | 4–8 ch, isolated, AAF 4th order 500 Hz | Biopotential AFE with isolated supply | COTS + PCB | must be verified against datasheet | $200 |
| Battery pack | 1 | 6S, ≥ 56.2 W⋅h, BMS | Li-ion 18650/21700 pack | COTS | must be verified against datasheet | $120 |
| E-stop | 2 | latching, cuts motor power | Mushroom e-stop + wireless/belt button | COTS | known standard type | in misc |
| Vibration motor | 1 | perceptible at upper arm | ERM/LRA | COTS | must be verified | in misc |
| Fasteners | lot | M4 class 8.8, ISO 898-1 | Socket head cap screws | Steel | known standard | in misc |
| **Total** | | | | | | **$1,500 (rough estimate)** |

Mass budget (arm-borne, estimates): motor 0.150 kg, gearbox 0.120 kg, capstan_joint 0.150 kg, link_upper 0.119 kg, link_fore 0.119 kg, cuffs 0.240 kg, axis_adjust 0.080 kg, clutch 0.060 kg, encoder_ft 0.050 kg, drive_emg_amp 0.080 kg, cabling 0.050 kg; total 1.22 kg vs 1.5 kg — PASS. Battery 0.366 kg on belt.

## 5. Interfaces and dimensions
| # | Feature | Value / tolerance | Datum | CAD check |
|---|---|---|---|---|
| D1 | Joint axis | Set coincident with elbow axis at donning via 2-axis adjust ±120 mm; residual ≤ 15 mm | A: upper-cuff shell | Adjustment slides clear arm and torso across full range |
| D2 | Bearing seats | 6805 OD 37 mm in housing, transition fit; shaft 25 mm, light press. Fit class must be verified per bearing maker | A | — |
| D3 | Bearing spacing s | 20 mm; link load offset a = 30 mm | joint axis | Load offset ≤ a |
| D4 | Hard stops | 5 deg and 130 deg at r = 20 mm | joint axis + encoder zero | Angle stack below |
| D5 | Hard-stop stack (4 contributors) | WC 0.1825 mm → 0.52 deg; RSS 0.1143 mm → 0.33 deg; limit 1.0 deg — PASS | — | Re-run if tolerances change |
| D6 | Forearm slider | travel ±40 mm, axis ∥ forearm link | link | Free travel through full ROM |
| D7 | Cuff shell clearance | Min gap 50.3 mm at 19.1 deg (swept 5 deg–130 deg, 0.1 deg steps); limit 10 mm — PASS | arm surface model r_ua 45 mm, r_fa 40 mm | 2D model only. Full 3D check with soft tissue in CAD |
| D8 | Cable / harness | No crossing of joint pinch zone; service loop ≥ ROM arc | — | Check through ROM |
| D9 | Motor/drum envelope | Must not contact upper-arm tissue or torso at any arm pose | — | Static and full ROM, plus shoulder abduction 0–90 deg |
| D10 | EMG electrodes | Not under cuff edges or straps; ≥ 20 mm from cuff shell (target, unverified) | — | Electrode zones in CAD |

## 6. Assembly order and test plan
Build: 1) frame + bearings + shaft; 2) planetary + motor; 3) clutch, set slip torque; 4) capstan + cable, pretension; 5) hard stops; 6) encoder, zero; 7) forearm link + slider; 8) cuffs; 9) drive, battery, e-stop wiring; 10) EMG front end, isolated supply, shielded leads.

| # | Test | Pass/fail |
|---|---|---|
| T0 | Donning fit check | Residual axis offset ≤ 15 mm through the full ROM (measure method must be verified) |
| T1 | Bench power-on, no load, e-stop | Motor power cut in < 50 ms on e-stop (target, unverified) |
| T2 | Clutch slip on bench | Slips at 15 N⋅m ±10 % at joint |
| T3 | Hard stops | Measured stops within ±1.0 deg of 5 deg/130 deg |
| T4 | Back-drive, power off | Breakaway torque ≤ 0.37 N⋅m |
| T5 | Transparency, comp on | Felt torque ≤ 0.377 N⋅m predicted, limit 0.5 N⋅m at 1,000 deg/s²; measure friction and gravity comp fractions ≥ 0.5 / 0.9 |
| T6 | Torque cap | Output never exceeds 10 N⋅m under any command |
| T7 | Torque loop bandwidth | −3 dB ≥ 30 Hz |
| T8 | Speed | Reaches 180 deg/s at cap torque |
| T9 | EMG noise, motor at peak current | In-band noise floor rise ≤ 3 dB vs motor off (target, unverified) |
| T10 | Latency, EMG onset to torque | ≤ 100 ms |
| T11 | Fault: EMG lead off / decoder fault | Torque ramps to 0 within 0.3 s |
| T12 | Cuff pressure, sensor mat, both cuffs | ≤ 20 kPa peak at clutch torque |
| T13 | Thermal, 1 h at 5.0 N⋅m RMS | Winding temp within motor rating (must be verified) |
| T14 | Battery runtime | ≥ 3 h on test profile |
| T15 | Human use vs baseline (issue 10) | Protocol owned by controls/eval team; hardware supplies logs of torque, angle, EMG |

## 7. Safety
- Pinch/crush: elbow fold zone between cuffs (min gap 50.3 mm in 2D), capstan cable and drum, slider ends. Cover drum and cable fully; soft end-stops on slider.
- Torque limits, three layers: software cap 10 N⋅m, drive current limit (3.92 A at cap), mechanical clutch 15 N⋅m. Hard stops inside anatomical ROM.
- E-stop: latching, cuts motor phase power; device then free to back-drive (friction 0.37 N⋅m).
- Fault behavior: EMG loss, encoder fault, watchdog timeout → ramp to zero at 33.3 N⋅m/s, not a step, so a held load returns gradually. Never hold position actively on fault.
- Stored energy: battery (56.2 W⋅h), drive bus capacitors (bleed resistor required), cable pretension. No springs in Rev A.
- Electrical isolation: battery-only operation; charging interlock disables motor and EMG path. EMG front end on isolated supply. Applicability of IEC 60601-1 and ISO 13482 must be verified by the checker.
- Lockout: remove battery + e-stop latched before maintenance; bleed caps; relieve cable tension before drum service.

## 8. Open risks (ranked by impact)
| # | Risk | Impact |
|---|---|---|
| 1 | Motor values (Kt, R, J_rot, friction) not from a datasheet; transparency fails if J_rot ≥ 1e-05 kg·m² or friction ≥ 0.02 N·m. Low-J motor with enough torque may not exist | High |
| 1b | Residual misalignment 15 mm after adjustment is assumed; elbow axis migration during flexion not modeled | High |
| 2 | Cuff pressure limit 20 kPa is a placeholder; real peaks exceed uniform-pressure estimate | High |
| 3 | Assist cap too low for payload > 2 kg, assist > 0.5, or accel ≥ 2000 deg/s² | High |
| 4 | Residual misalignment of 20 mm or more exceeds slider SF; slider is only along the forearm, perpendicular slip not absorbed | Med |
| 4b | Axis-adjust holding force and its added mass not computed | Med |
| 5 | Latency target 100 ms not validated against felt lag | Med |
| 6 | Clearance check is 2D; soft tissue bunching not modeled | Med |
| 7 | Capstan cable size not computed | Med |
| 8 | Motor thermal fails if RMS assist ≥ 8 N·m | Med |
| 9 | Decoder/drift (issues 1, 2) and benefit of vibration feedback (7) out of hardware scope | Med |

Sensitivity flips (from sweep):
| Parameter | Value | Check | Change |
|---|---|---|---|
| m_pay | 3.0 kilogram | assist <= software cap | PASS->FAIL |
| m_pay | 4.0 kilogram | assist <= software cap | PASS->FAIL |
| assist_frac | 0.7 | assist <= software cap | PASS->FAIL |
| assist_frac | 0.9 | assist <= software cap | PASS->FAIL |
| a_pk | 2000 degree / second ** 2 | assist <= software cap | PASS->FAIL |
| a_pk | 2000 degree / second ** 2 | transparency (with friction comp) | PASS->FAIL |
| a_pk | 2000 degree / second ** 2 | transparency (comp) SF>=1.2 | PASS->FAIL |
| a_pk | 3000 degree / second ** 2 | assist <= software cap | PASS->FAIL |
| a_pk | 3000 degree / second ** 2 | transparency (with friction comp) | PASS->FAIL |
| a_pk | 3000 degree / second ** 2 | transparency (comp) SF>=1.2 | PASS->FAIL |
| e_mis | 20 millimeter | slider travel SF>=1.5 | PASS->FAIL |
| e_mis | 25 millimeter | slider travel SF>=1.5 | PASS->FAIL |
| e_mis | 30 millimeter | slider travel SF>=1.5 | PASS->FAIL |
| J_rot | 1e-05 kilogram * meter ** 2 | transparency (comp) SF>=1.2 | PASS->FAIL |
| J_rot | 2e-05 kilogram * meter ** 2 | transparency (with friction comp) | PASS->FAIL |
| J_rot | 2e-05 kilogram * meter ** 2 | transparency (comp) SF>=1.2 | PASS->FAIL |
| T_fric_m | 0.02 meter * newton | transparency (with friction comp) | PASS->FAIL |
| T_fric_m | 0.02 meter * newton | transparency (comp) SF>=1.2 | PASS->FAIL |
| T_rms_joint | 8 meter * newton | motor thermal SF>=1.5 | PASS->FAIL |
| T_rms_joint | 10 meter * newton | motor thermal SF>=1.5 | PASS->FAIL |
| p_lim | 10 kilopascal | cuff pressure at clutch SF>=1.5 | PASS->FAIL |
| p_lim | 10 kilopascal | upper cuff pressure at clutch SF>=1.5 | PASS->FAIL |
| p_lim | 15 kilopascal | cuff pressure at clutch SF>=1.5 | PASS->FAIL |
| p_lim | 15 kilopascal | upper cuff pressure at clutch SF>=1.5 | PASS->FAIL |
| fric_comp | 0.0 | transparency (with friction comp) | PASS->FAIL |
| fric_comp | 0.0 | transparency (comp) SF>=1.2 | PASS->FAIL |
| fric_comp | 0.25 | transparency (comp) SF>=1.2 | PASS->FAIL |
| grav_comp | 0.0 | transparency (with friction comp) | PASS->FAIL |
| grav_comp | 0.0 | transparency (comp) SF>=1.2 | PASS->FAIL |
| grav_comp | 0.5 | transparency (with friction comp) | PASS->FAIL |
| grav_comp | 0.5 | transparency (comp) SF>=1.2 | PASS->FAIL |
| grav_comp | 0.7 | transparency (comp) SF>=1.2 | PASS->FAIL |
| pl_rating | 3.5 meter * newton | planetary rating at clutch slip SF>=1.5 | PASS->FAIL |
| pl_rating | 4.0 meter * newton | planetary rating at clutch slip SF>=1.5 | PASS->FAIL |

Handoff checklist, every "must be verified" item:
1. Anthropometric fractions, COM, radius of gyration (A2).
2. Motor Kt, R, rotor J, peak/continuous torque, friction, thermal rating (A10, T13).
3. Planetary efficiency and back-drivability (A9).
4. Bearing dynamic rating C for 6805 size, and fit classes (A17, D2).
5. 6061-T6 Sy and E; M4 8.8 proof stress per ISO 898-1 and A_s = 8.78 mm².
6. Cuff pressure comfort limit (A13).
7. Slip clutch, linear guide, drive, encoder, EMG AFE, battery datasheets.
8. Capstan cable sizing (not computed).
9. Latency target and electrode-to-cuff distance (A18, D10).
10. E-stop timing and EMG noise targets (T1, T9).
11. IEC 60601-1 / ISO 13482 applicability.
12. 3D clearance in CAD (D7, D9, D1 adjust slides).
13. Residual misalignment after donning (T0) and Schiele 2009 raw offset applicability to the elbow.
14. Planetary output rating ≥ 5 N·m and friction/gravity comp fractions (T5).

## 9. Appendix: calc script
Rerun: `python3 calc_revB.py` (needs pint, numpy).

```python
"""EMG elbow exoskeleton, Rev B calc script. Every package number comes from here."""
import math, copy, json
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
    Tm_pk=Q(1.0, "N*m"), Tm_cont=Q(0.35, "N*m"), T_fric_m=Q(0.01, "N*m"),  # A10 motor (must verify)
    V_bus=Q(21.6, "V"),                # 6S Li-ion nominal (3.6 V/cell)
    m_dev_fa=Q(0.30, "kg"), r_dev_fa=Q(0.12, "m"),  # device mass carried on forearm side
    T_rms_joint=Q(5.0, "N*m"),         # A11 RMS assist torque over a session
    T_transp_lim=Q(0.5, "N*m"),        # A12 transparency target, felt torque
    fric_comp=0.5, grav_comp=0.9,       # Rev B: device own-mass gravity feedforward cancels 0.9 (must verify)
                        # A12b fraction of drivetrain friction cancelled by feedforward comp
    r_cuff=Q(0.20, "m"), cuff_w=Q(0.06, "m"), cuff_l=Q(0.10, "m"),
    uc_w=Q(0.08, "m"), uc_l=Q(0.13, "m"),  # Rev B: upper cuff contact, starts at uc_dist
    pl_rating=Q(5.0, "N*m"),           # Rev B: planetary output torque rating spec (must verify)
    p_lim=Q(20, "kPa"),                # A13 cuff pressure comfort limit (must verify)
    e_mis_raw=Q(100, "mm"),            # Rev B A14: uncorrected offset, Schiele 2009 (>±10 cm measured)
    adj_range=Q(120, "mm"),            # Rev B: 2-axis lockable joint-axis adjustment at donning, ±
    e_mis=Q(15, "mm"),                 # Rev B: residual after adjustment (must verify, test T0)
    k_tissue=Q(2000, "N/m"), slider_travel=Q(40, "mm"),
    P_avg=Q(12, "W"), P_elec=Q(3, "W"), t_use=Q(3, "h"), e_cell=Q(200, "W*h/kg"),
    dod=0.8, pack_over=1.3,            # A15 battery
    cycles_day=2000, days_yr=365, life_yr=3,  # A16 duty / design life
    Sy=Q(276, "MPa"), E=Q(68.9, "GPa"), b=Q(8, "mm"), h=Q(25, "mm"), L_link=Q(0.22, "m"),
    C_brg=Q(4000, "N"), s_brg=Q(20, "mm"), a_brg=Q(30, "mm"),  # A17 bearing (must verify C)
    Sp_bolt=Q(580, "MPa"), As_M4=Q(8.78, "mm^2"), n_bolt=2,
    f_pwm=Q(25, "kHz"), f_emg_hi=Q(450, "Hz"), f_aaf=Q(500, "Hz"), n_aaf=4,
    t_win=Q(100, "ms"), t_proc=Q(5, "ms"), t_comm=Q(2, "ms"), f_bw=Q(30, "Hz"),
    t_lat_lim=Q(100, "ms"),            # A18 end-to-end latency target
    t_ramp=Q(0.3, "s"),
    # clearance sweep geometry (anterior cuff shell edges)
    uc_dist=Q(60, "mm"), fc_prox=Q(120, "mm"), r_ua=Q(45, "mm"), r_fa=Q(40, "mm"),
    shell_t=Q(4, "mm"), clr_min=Q(10, "mm"),
    # hard-stop stack-up: (name, nominal mm, +/- tol mm)
    stack=[("stop pin hole true position", 0.0, 0.05), ("pin dia", 0.0, 0.0125),
           ("stop face on link", 0.0, 0.10), ("link bore to axis", 0.0, 0.02)],
    r_stop=Q(20, "mm"), stop_ang_lim=Q(1.0, "deg"),
    SF_req=1.5,
)

def compute(P):
    R = {}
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
    w_avail = ((P["V_bus"]-I_pk*P["R_ll"])/Ke).to("rpm")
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
    J_dev = (P["m_dev_fa"]*P["r_dev_fa"]**2).to("kg*m^2")
    T_dev_in = (J_dev*a/u.rad).to("N*m")
    T_dev_g = (P["m_dev_fa"]*g*P["r_dev_fa"]).to("N*m")   # worst pose, forearm horizontal
    T_felt_raw = (T_felt + T_dev_in + T_dev_g).to("N*m")   # Rev B: device forearm mass counted
    T_felt_c = (T_fric_j*(1-P["fric_comp"]) + T_inertia_felt + T_dev_in + T_dev_g*(1-P["grav_comp"])).to("N*m")
    R.update(J_dev=J_dev, T_dev_in=T_dev_in, T_dev_g=T_dev_g, T_felt_raw=T_felt_raw,
             T_felt_c=T_felt_c, transp_c_SF=(P["T_transp_lim"]/T_felt_c).to(""))
    A = (P["cuff_w"]*P["cuff_l"]).to("m^2")
    F_cuff_cap = (P["T_cap"]/P["r_cuff"]).to("N"); F_cuff_cl = (P["T_clutch"]/P["r_cuff"]).to("N")
    p_cap = (F_cuff_cap/A).to("kPa"); p_cl = (F_cuff_cl/A).to("kPa")
    A_uc = (P["uc_w"]*P["uc_l"]).to("m^2"); r_uc = (P["uc_dist"]+P["uc_l"]/2).to("m")
    F_uc = (P["T_clutch"]/r_uc).to("N"); p_uc = (F_uc/A_uc).to("kPa")
    R.update(A_uc=A_uc, r_uc=r_uc, F_uc=F_uc, p_uc=p_uc, p_uc_SF=(P["p_lim"]/p_uc).to(""))
    R.update(A_cuff=A, F_cuff_cap=F_cuff_cap, F_cuff_cl=F_cuff_cl, p_cap=p_cap, p_cl=p_cl,
             p_SF_cl=(P["p_lim"]/p_cl).to(""))
    # misalignment: relative slip at cuff = 2 e sin(dtheta/2), sweep full ROM
    dth = th - th[0]
    slip = (2*P["e_mis"]*np.abs(np.sin(dth/2))).to("mm")
    slip_max = slip.max()
    F_par_rigid = (P["k_tissue"]*slip_max).to("N")
    slip_raw = (2*P["e_mis_raw"]*np.abs(np.sin(dth/2))).max().to("mm")
    R.update(slip_raw=slip_raw, travel_need_raw=(1.5*slip_raw).to("mm"),
             adj_SF=(P["adj_range"]/P["e_mis_raw"]).to(""))
    R.update(slip_max=slip_max, F_par_rigid=F_par_rigid,
             slider_margin=(P["slider_travel"]-slip_max).to("mm"),
             slider_SF=(P["slider_travel"]/slip_max).to(""))
    E_use = ((P["P_avg"]+P["P_elec"])*P["t_use"]).to("W*h")
    E_pack = (E_use/P["dod"]).to("W*h")
    m_cells = (E_pack/P["e_cell"]).to("kg"); m_pack = m_cells*P["pack_over"]
    R.update(E_use=E_use, E_pack=E_pack, m_cells=m_cells, m_pack=m_pack)
    Iz = (P["b"]*P["h"]**3/12).to("mm^4"); c = P["h"]/2
    sig = (P["T_clutch"]*c/Iz).to("MPa")
    F_tip = (P["T_clutch"]/P["L_link"]).to("N")
    dfl = (F_tip*P["L_link"]**3/(3*P["E"]*Iz)).to("mm")
    R.update(Iz=Iz, sig=sig, link_SF=(P["Sy"]/sig).to(""), F_tip=F_tip, dfl=dfl)
    F_br = (F_cuff_cl*(P["a_brg"]+P["s_brg"]/2)/P["s_brg"]).to("N")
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
    pu = np.array([off_u.m_as("mm"), -P["uc_dist"].m_as("mm")])  # upper cuff distal anterior edge
    dmin = []
    for t in ths:
        # forearm axis direction at flexion t: 0 deg = pointing down (-y), flexes toward +x (anterior)
        d = np.array([math.sin(t), -math.cos(t)])
        nrm = np.array([math.cos(t), math.sin(t)])  # anterior normal of forearm
        pf = d*P["fc_prox"].m_as("mm") + nrm*off_f.m_as("mm")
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
    # fault ramp: torque slew rate
    R["ramp_rate"] = (P["T_cap"]/P["t_ramp"]).to("N*m/s")
    # mass budget (kg), arm-borne
    mb = dict(motor=0.15, gearbox=0.12, capstan_joint=0.15,
              link_upper=(P["b"]*P["h"]*P["L_link"]*Q(2700, "kg/m^3")).to("kg").m,
              link_fore=(P["b"]*P["h"]*P["L_link"]*Q(2700, "kg/m^3")).to("kg").m,
              cuffs=0.24, axis_adjust=0.08, clutch=0.06, encoder_ft=0.05, drive_emg_amp=0.08, cabling=0.05)
    R["mass_items"] = mb; R["m_arm"] = Q(sum(mb.values()), "kg")
    cost = dict(motor=150, gearbox=120, drive=150, emg_frontend=200, encoders=60,
                machined_parts=400, cuffs_straps=80, battery=120, clutch_bearings=60, axis_adjust=60, misc=100)
    R["cost_items"] = cost; R["cost_total"] = sum(cost.values())
    R["checks"] = {
        "assist <= software cap": bool(R["cap_SF"] >= 1.0),
        "motor peak torque SF>=1.5": bool(R["Tm_SF"] >= P["SF_req"]),
        "motor speed SF>=1.2": bool(R["spd_SF"] >= 1.2),
        "motor thermal SF>=1.5": bool(R["therm_SF"] >= P["SF_req"]),
        "transparency (uncompensated)": R["transp_ok"],
        "transparency (with friction comp)": bool(R["T_felt_c"] <= P["T_transp_lim"]),
        "cuff pressure at clutch SF>=1.5": bool(R["p_SF_cl"] >= P["SF_req"]),
        "upper cuff pressure at clutch SF>=1.5": bool(R["p_uc_SF"] >= P["SF_req"]),
        "planetary rating at clutch slip SF>=1.5": bool(R["pl_SF"] >= P["SF_req"]),
        "transparency (comp) SF>=1.2": bool(R["transp_c_SF"] >= 1.2),
        "slider travel SF>=1.5": bool(R["slider_SF"] >= P["SF_req"]),
        "axis adjustment covers raw offset SF>=1.2": bool(R["adj_SF"] >= 1.2),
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
         "a_pk": [500, 2000, 3000], "e_mis": [10, 20, 25, 30], "J_rot": [0.25e-5, 1e-5, 2e-5],
         "T_fric_m": [0.005, 0.02], "Kt": [0.05, 0.15], "T_rms_joint": [3, 8, 10],
         "P_avg": [6, 20, 30], "p_lim": [10, 15, 30], "C_brg": [2000, 6000], "fric_comp": [0.0, 0.25, 0.8], "grav_comp": [0.0, 0.5, 0.7], "pl_rating": [3.5, 4.0]}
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
