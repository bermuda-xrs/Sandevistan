# EMG Elbow-Flexion Assist Exoskeleton (1-DOF) — Design Package Rev C — 2026-10-31

**Change log (Rev B → Rev C), fixes for Fact Checker Bot round 2 flags only:**
1. Misalignment (critical): the lockable 2-axis donning adjust and the single slider are replaced by a passive P+R forearm interface. A rigid link reaches a passive pivot B that rides a carriage on a forearm rail. Capacity is computed by sweeping the offset disc: e_cap = 69.5 mm vs the sourced 100 mm, SF 0.69  — FAIL. Sections 0, 2, 3.7, 4, 5, 6, 8 updated.
2. Transverse slip: absorbed by the P+R interface (both offset components). Sec 3.7.
3. Motor: friction spec tightened to 0.0065 N⋅m (max allowed 0.0070 N⋅m); degraded-comp case added, SF 1.23 . Motor stays must-verify with a receipt test (T4b). Sec 3.5.
4. Cuff pressure: sustained check against the sourced 20 mmHg = 2.67 kPa. Forearm cuff enlarged to 0.11 m×0.15 m. The 20 kPa fault-peak limit is now labeled unsourced. Sec 3.6.
5. Standards: ISO 13482:2014 (non-medical physical assistance exoskeleton) is the reference; IEC 60601-1 and IEC 80601-2-78 dropped. Sec 7, 8.
6. Stop pin sized: d 8 mm, shear/bending/bearing SF 15.5 /4.47 /17.7 . Sec 3.15.
7. Adjust lock: removed with the adjust (item 1).
8. Capstan cable sized (MBS ≥ 2,000 N); cable force 500 N added to bearing load. Sec 3.9, 3.16.
9. Clearance: geometry unfolded (upper arm along +y); cuff proximal edge derived = 100 mm. Sec 5 D7.
10. Cap SF reframed as a coverage check (demand within cap), not a strength margin. Sec 3.2.
11. Bus voltage: 21.6 V nominal / 25.2 V max, derived from 6 cells, used everywhere.
12. T4 value now 3 decimals (0.244 N⋅m).
13. Stale text: date fixed; Sec 7 says no mechanical springs in Rev C.
The whole script was rerun, so dependent numbers (mass, cost, bearing, clearance) updated too. **Amendment, 2026-11 (Charlie, decision A):** T10's pass criterion is fixed as torque t50 on the ensemble mean, with t10 and t90 reported (Sec 6). The T10 limit and every other number are unchanged.

**Status: one check still FAILS (item 1).** The interface cannot absorb the sourced 100 mm with SF 1.5 inside the 150 mm rail window. It passes only if the real offset is ≤ 46.3 mm.

Scope: hardware side of the brief. The EMG decoder and drift adaptation are a software block with a latency and noise budget only. Joint: elbow flexion/extension, one active DOF. Users: healthy adults without disability. Every number below comes from the Appendix script (`calc_revC.py`).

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
| A10 | Motor Kt 0.10 N⋅m/A, R 0.6 Ω, rotor J 5.00e-06 kg·m², peak 1.0 N⋅m, cont. 0.35 N⋅m, friction spec ≤ 0.0065 N⋅m | Spec values for procurement; all must be verified against datasheet and receipt test T4b | J 1e-05 kg·m² or more, or friction 0.008 N·m or more: transparency FAIL |
| A11 | RMS assist torque over session 5.0 N⋅m | Half the cap | 8 N·m or more: motor thermal and both cuff sustained-pressure checks FAIL |
| A12 | Transparency target: felt torque ≤ 0.5 N⋅m, design SF ≥ 1.2; friction feedforward cancels 0.5 (degraded case 0.4), device-mass gravity feedforward cancels 0.9 (degraded 0.8) | Engineering target, not a standard. Comp fractions must be verified (T5) | Friction comp 0 or gravity comp 0.7 or less: FAIL |
| A13 | Sustained cuff pressure limit 20 mmHg = 2.67 kPa (from Schiele, via checker); fault-peak limit 20 kPa | Sustained limit sourced; fault-peak limit is an UNSOURCED placeholder | Peak limit 10 kPa: forearm fault-peak FAIL; RMS torque 8 N·m or more: both cuffs sustained FAIL |
| A14 | Design offset (device axis to elbow axis, any direction) 100 mm (Schiele 2009 lower bound, per checker); rail window 100 mm–250 mm from axis; pivot height above rail 10 mm; rail friction μ 0.01; carriage 0.04 kg | Elbow-specific applicability of the offset is not verified | Offset 40 mm or less: interface PASS; 150 mm: bearing, bolt and fault-peak checks also FAIL |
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
| Arm-borne mass | ≤ 1.5 kg (computed 1.26 kg) |
| Battery (belt/hip) | 56.2 W⋅h pack, 3 h use |
| Power bus | 21.6 V nominal, 25.2 V max, 6S Li-ion, battery-only during use |
| Environment | Indoor, worn on skin, sweat exposure |
| Duty / life | 2000 motions/day, 3 yr = 1,520,833  joint revs |
| Budget | Prototype ≈ $1,520 estimate (Sec 4) |

Load cases:
| Case | Joint torque |
|---|---|
| Normal (gravity at worst pose 90 deg) | 10.23 N⋅m human+device total |
| Peak (gravity + peak accel) | 15.94 N⋅m total, device share 7.97 N⋅m |
| Start/stop | Inertial share 5.71 N⋅m |
| Fault / jam | Clutch slip 15 N⋅m; all structure sized here |

## 2. Concept and architecture
- Upper-arm cuff + frame carries motor, planetary, capstan drum and drive. Forearm link (length L = 0.183 m, derived) ends in a passive pivot B (R joint) on a carriage that slides on a rail fixed to the forearm cuff (P joint). Passive P+R lets the device axis sit off the elbow axis in any direction without forcing the joint; torque reaches the forearm as a force normal to the rail.
- Chain: battery → motor drive (FOC, current loop) → motor → planetary 6:1 → slip clutch → capstan cable 5:1 → joint → link → pivot B → carriage/rail → forearm cuff.
- Sensing: joint encoder, motor current (torque estimate), 4–8 ch EMG on biceps/triceps with isolated front end, cuff force sensor.
- Control: decoder (software, out of scope) → assist torque command → torque loop 30 Hz bandwidth.
- Feedback to user (issue 7): one vibration motor on upper cuff, intensity ∝ assist torque. Hardware only here; benefit must be tested.
- Why not a harmonic drive at ~100:1: reflected inertia scales with N². At 100:1 the rotor term alone is (100/30)² ≈ 11.1× the Rev A value, and harmonic drives back-drive poorly. Transparency (issue 5) would need full torque sensing and fast force control. Low-ratio quasi-direct drive gets it mostly mechanically.
- Why P+R instead of the Rev B lockable donning adjust: a lock only fixes a static offset and adds a failure mode; the elbow axis migrates during flexion, so a passive interface is needed anyway.

## 3. Calculations
3.1 Gravity torque, T_g(θ) = g·sin θ·(m_fa·r_fa + m_h·r_h + m_p·r_p + m_dev·r_dev)
- m_fa = 1.28 kg, m_h = 0.48 kg, Σm·r = 1.043 kg⋅m
- Max at θ = 90 deg: T_g = 10.23 N⋅m

3.2 Inertia, J = m_fa(r_fa² + (r_g·L)²) + m_h·r_h² + m_p·r_p² + m_dev·r_dev² = 0.327 kg⋅m²
- T_in = J·α = 5.71 N⋅m; T_req = 15.94 N⋅m; device share T_as = 0.5·T_req = 7.97 N⋅m
- Coverage check (not a strength margin): demand 7.97 N⋅m ≤ cap 10 N⋅m, headroom 2.03 N⋅m — PASS

3.3 Drivetrain, N = 6·5 = 30, η = 0.855
- Motor torque at cap: T_m = T_cap/(N·η) + J_rot·α·N = 0.392 N⋅m; SF vs peak 1.0 N⋅m = 2.55  — PASS
- Planetary output at clutch slip: T_pl = T_clutch/(N_cap·η_cap) = 3.16 N⋅m (ideal 3.00 N⋅m); rating spec 5.0 N⋅m, SF 1.58  — PASS
- Peak current I = T_m/Kt = 3.92 A; copper loss I²R = 9.24 W
- Motor speed ω_m = ω·N = 900 rpm; available at peak current (V − I·R)/Ke = 1,838 rpm; SF 2.04  — PASS
- Peak mech power T_cap·ω = 31.42 W

3.4 Thermal: T_m,rms = T_rms/(N·η) = 0.195 N⋅m; SF vs continuous 0.35 N⋅m = 1.80  — PASS; RMS copper loss 2.28 W

3.5 Transparency (felt torque when user moves freely)
- Friction: T_f = T_fric,m·N/η_back = 0.244 N⋅m
- Reflected inertia: J_ref = J_rot·N² = 0.0045 kg⋅m² (1.4  % of limb J); at α_pk felt 0.079 N⋅m
- Device forearm-side mass: J_dev = m_dev·r_dev² = 0.00554 kg⋅m²; inertia J_dev·α = 0.097 N⋅m; gravity m_dev·g·r_dev = 0.422 N⋅m (worst pose)
- Uncompensated total 0.841 N⋅m vs 0.5 N⋅m — FAIL
- Compensated: T = T_f·(1−0.5) + J_ref·α + J_dev·α + m_dev·g·r_dev·(1−0.9) = 0.339 N⋅m, SF 1.47  — PASS. Friction and gravity feedforward are required features.
- Device forearm-side mass now includes the carriage 0.04 kg.
- Degraded comp (friction 0.4, gravity 0.8): T = 0.406 N⋅m, SF 1.23  — PASS. Max motor friction for this to pass: 0.0070 N⋅m; spec set at 0.0065 N⋅m.

3.6 Cuff pressure. A = w·l; F = T/d, d = lever arm from axis to load point.
- Sustained (T_rms 5.0 N⋅m), limit 2.67 kPa sourced:
  - Forearm: A = 0.11 m·0.15 m = 0.0165 m²; F = 28.6 N; p = 1.73 kPa; SF 1.54  — PASS
  - Upper: A = 0.11 m·0.18 m = 0.0198 m², r = 0.150 m; F = 33.3 N; p = 1.68 kPa; SF 1.58  — PASS
- Fault peak at clutch slip, vs UNSOURCED 20 kPa placeholder:
  - Forearm, worst lever d_min = 99.1 mm: F = 151.3 N, p = 9.17 kPa, SF 2.18  — PASS
  - Upper: F = 100.0 N, p = 5.05 kPa, SF 3.96  — PASS
- Uniform-pressure model; real peaks are higher (Open risk).

3.7 Misalignment, P+R interface (flags 1, 2). Offset e = (e_x along forearm, e_y normal), |e| ≤ e_src, swept 41 radii × 721 angles over the full ROM.
- Pivot height h_B = r_fa + shell_t + rail_h = 54 mm; L = √(s_mid² + h_B²) = 0.183 m, s_mid = 175 mm
- Lever d = √(L² − (h_B − e_y)²); carriage position s_B = e_x + d; force at B normal to rail F = T/d; human-side torque ratio k = s_B/d
- At e_src 100 mm: s_B 63.2 mm to 277.9 mm, stroke 214.7 mm vs rail 150 mm; link angle -14.5 deg to 57.2 deg; k 0.41 to 1.59; d_min 99.1 mm
- Capacity (largest offset kept inside the rail window, by bisection): e_cap = 69.5 mm; SF = e_cap/e_src = 0.69  — FAIL
- Passes only for offset ≤ e_cap/1.5 = 46.3 mm
- Human-side torque: at the cap the forearm can see up to T_cap·k = 15.86 N⋅m at e_src, 12.66 N⋅m at 46.3 mm (k 1.27). At clutch slip 23.79 N⋅m at e_src, 18.99 N⋅m at 46.3 mm. The software cap must be applied to human-side torque, using a carriage position sensor and pivot angle encoder (added to BOM). The mechanical clutch does not see k (Open risk).
- Rail friction along forearm μ·F = 1.51 N at clutch load

3.8 Link bending at clutch slip: I = b·h³/12 = 10,417 mm⁴; σ = M·c/I = 18.0 MPa; SF vs Sy = 15.3  — PASS
- Tip deflection δ = F·L³/(3·E·I), F = 81.9 N: δ = 0.23 mm

3.9 Joint bearings: near-bearing load from link force plus cable force 500 N: F_b = 803 N
- L10 = (C/P)³·10⁶ = 1.24e+08 rev vs life 1.52e+06 rev; SF 8.14e+01 — PASS

3.10 Cuff bracket screws, 2× M4 8.8, single shear: τ = F/(n·A_s) = 8.62 MPa vs 0.6·S_p = 348 MPa; SF 40.4  — PASS

3.11 EMG noise (issue 8): 4th-order Butterworth anti-alias at 500 Hz, attenuation A = 10·log10(1+(f/f_c)^(2n))
- At PWM 25 kHz: 135.9 dB; at band edge 450 Hz: 1.55 dB (in-band loss acceptable)

3.12 Latency: t = t_win/2 + t_proc + t_comm + 0.35/f_bw = 68.67 ms (torque rise 11.67 ms); margin 31.33 ms vs 100 ms — PASS

3.13 Battery: E = (P_avg + P_elec)·t = 45.0 W⋅h; pack E/DoD = 56.25 W⋅h; cells 0.281 kg, pack ≈ 0.366 kg

3.14 Fault ramp: assist to zero in 0.3 s; slew 33.3 N⋅m/s

3.15 Hard-stop pin at clutch slip (flag 6), d 8 mm, length 6 mm, plate 6 mm, Sy 400 MPa (must verify), r_stop 20 mm
- F = T/r_stop: cap 500 N, clutch 750 N
- Shear τ = 4F/(πd²) = 14.9 MPa, SF 15.5  — PASS
- Bending (cantilever) σ = 32·F·L/(πd³) = 89.5 MPa, SF 4.47  — PASS
- Bearing on Al σ = F/(d·t) = 15.6 MPa, SF 17.7  — PASS

3.16 Capstan cable (flag 8), drum r 50 mm
- Load tension T_clutch/r_drum = 300 N; pretension 0.5·load = 100 N; max 400 N
- Required MBS = 5·T_max = 2,000 N; pinion r = r_drum/N_cap = 10.0 mm; D/d ≥ 20 gives d_cable ≤ 1.00 mm. A rope meeting both must be verified against datasheet.
- Cable force on joint shaft 500 N (both runs), included in 3.9

## 4. Parts and BOM
| Item | Qty | Required spec | Candidate type / family | Material / process | Confidence | Cost (estimate) |
|---|---|---|---|---|---|---|
| BLDC motor | 1 | peak ≥ 0.392 N⋅m×1.5, cont ≥ 0.195 N⋅m×1.5, Kt≈0.10 N⋅m/A, rotor J ≤ 5.00e-06 kg·m², friction ≤ 0.0065 N⋅m, 25.2 V max bus | Gimbal / outrunner BLDC with hall or encoder | COTS | must be verified against datasheet | $150 |
| Planetary gearhead | 1 | 6:1, η ≥ 0.9, back-drivable, output rated ≥ 5.0 N⋅m (clutch-slip load 3.16 N⋅m) | Low-backlash single-stage planetary | COTS | must be verified against datasheet | $120 |
| Capstan drum + cable | 1 set | 5:1, drum r 50 mm, rope MBS ≥ 2,000 N, d ≤ 1.00 mm | Steel wire rope, pinned ends | Al 6061-T6 drum, CNC | must be verified against datasheet | in machined |
| Slip clutch | 1 | Slip at 15 N⋅m at joint (= 3.16 N⋅m at clutch shaft, between planetary and capstan) | Friction/ball-detent torque limiter | COTS | must be verified against datasheet | $30 |
| Joint bearings | 2 | 25×37×7 (6805 size), C ≥ 4,000 N | Thin deep-groove ball bearing, ISO 6805 series | Steel, COTS | 6805 size known standard; C must be verified | $30 |
| Upper frame + forearm link | 2 | 8 mm×25 mm section, L 0.183 m | Plate | Al 6061-T6, CNC | known standard material | $400 |
| Rail + carriage + pivot B | 1 | rail window 100 mm–250 mm, μ ≤ 0.01, normal load ≥ 1.5×151 N, carriage ≤ 0.04 kg; pivot passive R | Miniature linear guide + plain/ball pivot | COTS + Al | must be verified against datasheet | $80 |
| Carriage position sensor + pivot angle encoder | 1 set | to compute k = s_B/d for human-side torque cap | Linear magnetic encoder + small magnetic angle encoder | COTS | must be verified against datasheet | in misc |
| Hard-stop pins | 2 | d 8 mm, Sy ≥ 400 MPa | Hardened dowel pin | Steel | must be verified (Sy) | in misc |
| Cuffs + straps | 2 | forearm 0.11 m×0.15 m, upper 0.11 m×0.18 m min contact, padded | Thermoformed shell + foam + hook-loop | PETG/PP, 4 mm | must be verified (fit) | $80 |
| Motor drive | 1 | FOC, ≥ 5.9 A peak, 25.2 V max bus, current loop ≥ 1 kHz | Small FOC servo drive | COTS | must be verified against datasheet | $150 |
| Joint encoder | 1 | absolute, ≤ 0.1 deg | Magnetic absolute encoder | COTS | must be verified against datasheet | $60 |
| EMG front end | 1 | 4–8 ch, isolated, AAF 4th order 500 Hz | Biopotential AFE with isolated supply | COTS + PCB | must be verified against datasheet | $200 |
| Battery pack | 1 | 6S (21.6 V nominal / 25.2 V max), ≥ 56.2 W⋅h, BMS | Li-ion 18650/21700 pack | COTS | must be verified against datasheet | $120 |
| E-stop | 2 | latching, cuts motor power | Mushroom e-stop + wireless/belt button | COTS | known standard type | in misc |
| Vibration motor | 1 | perceptible at upper arm | ERM/LRA | COTS | must be verified | in misc |
| Fasteners | lot | M4 class 8.8, ISO 898-1 | Socket head cap screws | Steel | known standard | in misc |
| **Total** | | | | | | **$1,520 (rough estimate)** |

Mass budget (arm-borne, estimates): motor 0.150 kg, gearbox 0.120 kg, capstan_joint 0.150 kg, link_upper 0.099 kg, link_fore 0.099 kg, cuffs 0.300 kg, rail_carriage_pivot 0.100 kg, clutch 0.060 kg, encoder_ft 0.050 kg, drive_emg_amp 0.080 kg, cabling 0.050 kg; total 1.26 kg vs 1.5 kg — PASS. Battery 0.366 kg on belt.

## 5. Interfaces and dimensions
| # | Feature | Value / tolerance | Datum | CAD check |
|---|---|---|---|---|
| D1 | Joint axis | Nominally on elbow axis at donning; any offset ≤ 46.3 mm absorbed by P+R (design target 100 mm FAILS) | A: upper-cuff shell | Link and pivot B clear arm through full ROM at offsets up to 69.5 mm |
| D2 | Bearing seats | 6805 OD 37 mm in housing, transition fit; shaft 25 mm, light press. Fit class must be verified per bearing maker | A | — |
| D3 | Bearing spacing s | 20 mm; link load offset a = 30 mm | joint axis | Load offset ≤ a |
| D4 | Hard stops | 5 deg and 130 deg at r = 20 mm | joint axis + encoder zero | Angle stack below |
| D5 | Hard-stop stack (4 contributors) | WC 0.1825 mm → 0.52 deg; RSS 0.1143 mm → 0.33 deg; limit 1.0 deg — PASS | — | Re-run if tolerances change |
| D6 | Forearm rail | window 100 mm–250 mm from axis, ∥ forearm; pivot B 54 mm above forearm centerline; cuff proximal edge 100 mm | forearm cuff | Carriage free over full window; end stops soft |
| D7 | Cuff shell clearance | Min gap 31.8 mm at 117.0 deg (swept 5 deg–130 deg, 0.1 deg steps); limit 10 mm — PASS | arm surface model r_ua 45 mm, r_fa 40 mm | Unfolded 2D model (upper arm along +y). Full 3D check with soft tissue in CAD |
| D8 | Cable / harness | No crossing of joint pinch zone; service loop ≥ ROM arc | — | Check through ROM |
| D9 | Motor/drum envelope | Must not contact upper-arm tissue or torso at any arm pose | — | Static and full ROM, plus shoulder abduction 0–90 deg |
| D10 | EMG electrodes | Not under cuff edges or straps; ≥ 20 mm from cuff shell (target, unverified) | — | Electrode zones in CAD |

## 6. Assembly order and test plan
Build: 1) frame + bearings + shaft; 2) planetary + motor; 3) clutch, set slip torque; 4) capstan + cable, pretension; 5) hard stops; 6) encoder, zero; 7) forearm link, pivot B, carriage, rail; 8) cuffs; 9) drive, battery, e-stop wiring; 10) EMG front end, isolated supply, shielded leads.

| # | Test | Pass/fail |
|---|---|---|
| T0 | Offset and stroke check | Carriage stays inside 100 mm–250 mm through full ROM on each user; measured offset ≤ 46.3 mm |
| T1 | Bench power-on, no load, e-stop | Motor power cut in < 50 ms on e-stop (target, unverified) |
| T2 | Clutch slip on bench | Slips at 15 N⋅m ±10 % at joint |
| T3 | Hard stops | Measured stops within ±1.0 deg of 5 deg/130 deg |
| T4 | Back-drive, power off | Breakaway torque ≤ 0.244 N⋅m |
| T4b | Motor receipt test | Cogging + friction ≤ 0.0065 N⋅m; rotor J ≤ 5.00e-06 kg·m² |
| T5 | Transparency, comp on | Felt torque ≤ 0.339 N⋅m predicted, limit 0.5 N⋅m at 1,000 deg/s²; measure friction and gravity comp fractions ≥ 0.5 / 0.9 |
| T6 | Torque cap, human side | Torque at forearm (measured via cuff force × lever) never exceeds 10 N⋅m, across carriage positions |
| T7 | Torque loop bandwidth | −3 dB ≥ 30 Hz |
| T8 | Speed | Reaches 180 deg/s at cap torque |
| T9 | EMG noise, motor at peak current | In-band noise floor rise ≤ 3 dB vs motor off (target, unverified) |
| T10 | Latency, EMG onset to torque. "Assist arrived" = torque t50: the ensemble-mean joint torque first crosses half of its step change, timed from the onset of an injected EMG-amplitude step; mean of at least 10 steps, preferably 20 | t50 ≤ 100 ms (pass criterion); t10 and t90 of the same trace also reported, not pass/fail |
| T11 | Fault: EMG lead off / decoder fault | Torque ramps to 0 within 0.3 s |
| T12 | Cuff pressure, sensor mat, both cuffs | Sustained at 5.0 N⋅m: ≤ 2.67 kPa; fault peak limit to be set once sourced |
| T13 | Thermal, 1 h at 5.0 N⋅m RMS | Winding temp within motor rating (must be verified) |
| T14 | Battery runtime | ≥ 3 h on test profile |
| T15 | Human use vs baseline (issue 10) | Protocol owned by controls/eval team; hardware supplies logs of torque, angle, EMG |

## 7. Safety
- Pinch/crush: elbow fold zone between cuffs (min gap 31.8 mm in 2D), capstan cable and drum, rail ends and carriage. Cover drum and cable fully; soft end-stops on rail.
- Torque limits, three layers: software cap 10 N⋅m, drive current limit (3.92 A at cap), mechanical clutch 15 N⋅m. Hard stops inside anatomical ROM. The cap acts on human-side torque (T × k); the clutch does not, so a fault can reach 18.99 N⋅m at 46.3 mm offset.
- E-stop: latching, cuts motor phase power; device then free to back-drive (friction 0.24 N⋅m).
- Fault behavior: EMG loss, encoder fault, watchdog timeout → ramp to zero at 33.3 N⋅m/s, not a step, so a held load returns gradually. Never hold position actively on fault.
- Stored energy: battery (56.2 W⋅h), drive bus capacitors (bleed resistor required), cable pretension. No mechanical springs in Rev C.
- Electrical isolation: battery-only operation; charging interlock disables motor and EMG path. EMG front end on isolated supply. Reference standard: ISO 13482:2014 (personal care robots; physical assistant robots). Clause-by-clause compliance not checked here.
- Lockout: remove battery + e-stop latched before maintenance; bleed caps; relieve cable tension before drum service.

## 8. Open risks (ranked by impact)
| # | Risk | Impact |
|---|---|---|
| 1 | Interface cannot absorb the sourced 100 mm offset (SF 0.69 ); passes only ≤ 46.3 mm. Elbow applicability of Schiele's figure not verified | Critical |
| 2 | Human-side torque amplification k up to 1.59 at e_src; clutch limit at the forearm reaches 18.99 N⋅m even at 46.3 mm | High |
| 3 | Motor friction spec 0.0065 N⋅m and rotor J may be hard to meet together with torque; values not from a datasheet | High |
| 4 | Fault-peak cuff pressure limit 20 kPa unsourced; uniform-pressure model underestimates peaks | High |
| 5 | Assist demand exceeds cap for payload > 2 kg, assist > 0.5, or accel ≥ 2000 deg/s² | High |
| 6 | Both cuffs' sustained pressure and motor thermal fail if RMS torque ≥ 8 N·m | Med |
| 7 | Latency target 100 ms not validated against felt lag | Med |
| 8 | Clearance check is 2D; soft tissue bunching and motor/drum envelope (D9) not checked | Med |
| 9 | Decoder/drift and vibration feedback benefit out of hardware scope | Med |

Sensitivity flips (from sweep):
| Parameter | Value | Check | Change |
|---|---|---|---|
| m_pay | 3.0 kilogram | assist demand within cap (coverage, not strength) | PASS->FAIL |
| m_pay | 4.0 kilogram | assist demand within cap (coverage, not strength) | PASS->FAIL |
| assist_frac | 0.7 | assist demand within cap (coverage, not strength) | PASS->FAIL |
| assist_frac | 0.9 | assist demand within cap (coverage, not strength) | PASS->FAIL |
| a_pk | 2000 degree / second ** 2 | assist demand within cap (coverage, not strength) | PASS->FAIL |
| a_pk | 2000 degree / second ** 2 | transparency (with friction comp) | PASS->FAIL |
| a_pk | 2000 degree / second ** 2 | transparency (comp) SF>=1.2 | PASS->FAIL |
| a_pk | 2000 degree / second ** 2 | transparency (degraded comp 0.8/0.4) SF>=1.2 | PASS->FAIL |
| a_pk | 3000 degree / second ** 2 | assist demand within cap (coverage, not strength) | PASS->FAIL |
| a_pk | 3000 degree / second ** 2 | transparency (with friction comp) | PASS->FAIL |
| a_pk | 3000 degree / second ** 2 | transparency (comp) SF>=1.2 | PASS->FAIL |
| a_pk | 3000 degree / second ** 2 | transparency (degraded comp 0.8/0.4) SF>=1.2 | PASS->FAIL |
| e_src | 20 millimeter | interface absorbs sourced offset SF>=1.5 | FAIL->PASS |
| e_src | 30 millimeter | interface absorbs sourced offset SF>=1.5 | FAIL->PASS |
| e_src | 40 millimeter | interface absorbs sourced offset SF>=1.5 | FAIL->PASS |
| e_src | 150 millimeter | forearm cuff fault peak vs unsourced 20 kPa SF>=1.5 | PASS->FAIL |
| e_src | 150 millimeter | bearing life SF>=2 | PASS->FAIL |
| e_src | 150 millimeter | bolt shear SF>=3 | PASS->FAIL |
| J_rot | 1e-05 kilogram * meter ** 2 | transparency (comp) SF>=1.2 | PASS->FAIL |
| J_rot | 1e-05 kilogram * meter ** 2 | transparency (degraded comp 0.8/0.4) SF>=1.2 | PASS->FAIL |
| J_rot | 2e-05 kilogram * meter ** 2 | transparency (with friction comp) | PASS->FAIL |
| J_rot | 2e-05 kilogram * meter ** 2 | transparency (comp) SF>=1.2 | PASS->FAIL |
| J_rot | 2e-05 kilogram * meter ** 2 | transparency (degraded comp 0.8/0.4) SF>=1.2 | PASS->FAIL |
| T_rms_joint | 8 meter * newton | motor thermal SF>=1.5 | PASS->FAIL |
| T_rms_joint | 8 meter * newton | forearm cuff sustained pressure SF>=1.5 | PASS->FAIL |
| T_rms_joint | 8 meter * newton | upper cuff sustained pressure SF>=1.5 | PASS->FAIL |
| T_rms_joint | 10 meter * newton | motor thermal SF>=1.5 | PASS->FAIL |
| T_rms_joint | 10 meter * newton | forearm cuff sustained pressure SF>=1.5 | PASS->FAIL |
| T_rms_joint | 10 meter * newton | upper cuff sustained pressure SF>=1.5 | PASS->FAIL |
| p_lim | 10 kilopascal | forearm cuff fault peak vs unsourced 20 kPa SF>=1.5 | PASS->FAIL |
| fric_comp | 0.0 | transparency (comp) SF>=1.2 | PASS->FAIL |
| grav_comp | 0.0 | transparency (with friction comp) | PASS->FAIL |
| grav_comp | 0.0 | transparency (comp) SF>=1.2 | PASS->FAIL |
| grav_comp | 0.5 | transparency (with friction comp) | PASS->FAIL |
| grav_comp | 0.5 | transparency (comp) SF>=1.2 | PASS->FAIL |
| grav_comp | 0.7 | transparency (comp) SF>=1.2 | PASS->FAIL |
| pl_rating | 3.5 meter * newton | planetary rating at clutch slip SF>=1.5 | PASS->FAIL |
| pl_rating | 4.0 meter * newton | planetary rating at clutch slip SF>=1.5 | PASS->FAIL |
| T_fric_m | 0.008 meter * newton | transparency (degraded comp 0.8/0.4) SF>=1.2 | PASS->FAIL |
| T_fric_m | 0.01 meter * newton | transparency (degraded comp 0.8/0.4) SF>=1.2 | PASS->FAIL |

Handoff checklist, every "must be verified" item:
1. Anthropometric fractions, COM, radius of gyration (A2).
2. Motor Kt, R, rotor J, peak/continuous torque, friction ≤ 0.0065 N⋅m, thermal rating (A10, T4b, T13).
3. Planetary efficiency, back-drivability, output rating ≥ 5.0 N⋅m (A9).
4. Bearing C for 6805 size and fit classes (D2).
5. 6061-T6 Sy and E; M4 8.8 proof stress per ISO 898-1 and A_s = 8.78 mm²; stop pin Sy 400 MPa.
6. Fault-peak cuff pressure limit (A13); sustained limit source (Schiele).
7. Slip clutch, linear guide/carriage, position and angle sensors, drive, encoder, EMG AFE, battery datasheets.
8. Capstan rope MBS ≥ 2,000 N at d ≤ 1.00 mm, and D/d ≥ 20 rule.
9. Latency target and electrode-to-cuff distance (A18, D10).
10. E-stop timing and EMG noise targets (T1, T9).
11. ISO 13482:2014 clause compliance.
12. 3D clearance in CAD (D7, D9, link and pivot B at offset).
13. Real elbow axis offset in v1 users vs 46.3 mm pass limit (A14, T0).
14. Friction/gravity comp fractions incl. degraded case (T5).

## 9. Appendix: calc script
Rerun: `python3 calc_revC.py` (needs pint, numpy).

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
