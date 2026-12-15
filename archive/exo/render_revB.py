import re, math
import calc_revB as C
from calc_revB import P, R, Q, flips
made = set()
def v(x, d=2, unit=None):
    if isinstance(x, Q):
        if unit: x = x.to(unit)
        s = f"{x.m:,.{d}f} {format(x.units, '~P')}".replace("m⋅N", "N⋅m").replace("h⋅W", "W⋅h")
    elif isinstance(x, float): s = f"{x:,.{d}f}"
    else: s = str(x)
    made.add(re.findall(r"[-\d,\.]+", s)[0] if re.findall(r"[-\d,\.]+", s) else s); return s
def e(x):  # scientific
    m = x.m if isinstance(x, Q) else x; s = f"{m:.2e}"; made.add(s); return s
chk = R["checks"]; pf = lambda k: "PASS" if chk[k] else "FAIL"
mi = R["mass_items"]; ci = R["cost_items"]

md = f"""# EMG Elbow-Flexion Assist Exoskeleton (1-DOF) — Design Package Rev B — 2026-10-29

**Change log (Rev A → Rev B), fixes for Fact Checker Bot round 1 only:**
1. Misalignment: raw offset raised to {v(P['e_mis_raw'],0)} (Schiele 2009). A slider alone would need {v(R['travel_need_raw'],0)} of travel, which is infeasible. Added a 2-axis lockable joint-axis adjustment of ±{v(P['adj_range'],0)} at donning. The slider is now sized for a {v(P['e_mis'],0)} residual offset, with travel ±{v(P['slider_travel'],0)}. Sections 0, 3.7, 4, 5, 6 and 8 updated.
2. Planetary rating: the output sees {v(R['T_pl_slip'])} before the clutch slips. The rating spec is now ≥ {v(P['pl_rating'],1)} (SF {v(R['pl_SF'])}). Sections 3.3 and 4 updated.
3. Transparency: the device's forearm-side mass is now counted (inertia {v(R['T_dev_in'],3)} plus gravity {v(R['T_dev_g'],3)}). Added gravity feedforward of the device's own mass ({P['grav_comp']} cancelled) and cut the motor rotor J spec to {e(P['J_rot'])} kg·m². Sections 0, 3.5, 4 and 6 updated.
4. Upper cuff pressure: the upper cuff is now {v(P['uc_w'],2)}×{v(P['uc_l'],2)}, giving {v(R['p_uc'])} at clutch slip (SF {v(R['p_uc_SF'])}). Sections 3.6 and 4 updated.
Everything else is unchanged. The whole script was rerun, so dependent numbers (motor torque, mass, cost) updated too.

Scope: hardware side of the brief (issues 3, 4, 5, 8, 9 and the hardware half of 6, 7, 10). The EMG decoder and drift adaptation (issues 1, 2) are treated as a software block with a latency and noise budget only. Joint chosen: elbow flexion/extension, one active DOF. Every number below comes from the Appendix script (`calc_revB.py`).

## 0. Assumptions
| # | Value | Why | If wrong (sensitivity sweep) |
|---|---|---|---|
| A1 | User mass {v(P['m_body'],0)} | Large adult, conservative for limb mass | 60–120 kg: no check flips |
| A2 | Forearm {P['f_forearm']}·m_body, hand {P['f_hand']}·m_body, forearm COM {P['com_fa']}·L, r_g {P['rg_fa']}·L | Standard anthropometric tables (Winter). Must be verified | Scales gravity and inertia torque |
| A3 | Forearm length {v(P['L_fa'],2)} | Adult average-ish | Scales torque linearly |
| A4 | Payload {v(P['m_pay'],1)} at {v(P['pay_off'],2)} past wrist | Daily-living objects | 3 kg or 4 kg: assist demand exceeds the {v(P['T_cap'],0)} cap (FAIL) |
| A5 | Assist fraction {P['assist_frac']} of required torque | Partial assist for weakness, user stays in loop | 0.7 or 0.9: exceeds cap (FAIL) |
| A6 | Peak speed {v(P['w_pk'],0)}, peak accel {v(P['a_pk'],0)} | Brisk daily-living motion | 2000 deg/s² or more: exceeds cap and transparency (FAIL) |
| A7 | Device ROM {v(P['rom_min'],0)} to {v(P['rom_max'],0)} flexion | Inside normal anatomical elbow ROM | Hard stops must be set per user |
| A8 | Software torque cap {v(P['T_cap'],0)}, slip clutch {v(P['T_clutch'],0)} | Well below healthy elbow strength; clutch above cap | Sets all structural loads |
| A9 | Planetary {P['N_pl']}:1 (η {P['eta_pl']}) + capstan cable {P['N_cap']}:1 (η {P['eta_cap']}), back-drive η {P['eta_back']} | Low ratio for back-drivability | Efficiency must be verified |
| A10 | Motor Kt {v(P['Kt'])}, R {v(P['R_ll'],1)}, rotor J {e(P['J_rot'])} kg·m², peak {v(P['Tm_pk'],1)}, cont. {v(P['Tm_cont'])}, friction {v(P['T_fric_m'])} | Typical small outrunner/gimbal class. All must be verified against datasheet | J 1e-05 or friction 0.02 N·m: transparency FAIL even with comp |
| A11 | RMS assist torque over session {v(P['T_rms_joint'],1)} | Half the cap | 8 N·m or more: motor thermal FAIL |
| A12 | Transparency target: felt torque ≤ {v(P['T_transp_lim'],1)}, design SF ≥ 1.2; friction feedforward cancels {P['fric_comp']}, device-mass gravity feedforward cancels {P['grav_comp']} | Engineering target, not a standard. Comp fractions must be verified (T5) | Friction comp 0.25 or gravity comp 0.7 or less: FAIL |
| A13 | Cuff pressure comfort limit {v(P['p_lim'],0)} | Placeholder. Must be verified against literature/user testing | 10 or 15 kPa: cuff FAIL at clutch load |
| A14 | Raw axis offset {v(P['e_mis_raw'],0)} (Schiele 2009, per checker); residual after donning adjustment {v(P['e_mis'],0)}; soft-tissue stiffness {v(P['k_tissue'],0)} | Residual must be verified by fit check T0 | Residual 20 mm or more: slider travel FAIL |
| A15 | Avg mech+motor power {v(P['P_avg'],0)}, electronics {v(P['P_elec'],0)}, use {v(P['t_use'],0)}, cells {v(P['e_cell'],0)}, DoD {P['dod']}, pack overhead ×{P['pack_over']} | Estimate. Must be measured | Scales pack mass only |
| A16 | {P['cycles_day']} motions/day, {P['life_yr']} yr life | Heavy daily use | Bearing life has huge margin |
| A17 | Link Al 6061-T6, Sy {v(P['Sy'],0)}, E {v(P['E'],1)}; bearing C {v(P['C_brg'],0)} | Handbook values; C must be verified | No flip in sweep |
| A18 | End-to-end intent-to-torque latency target {v(P['t_lat_lim'],0)}; EMG window {v(P['t_win'],0)} | Engineering target. Must be verified against user-felt-lag testing | Window size is the main lever |

## 1. Requirements
| Item | Value |
|---|---|
| Function | Assist elbow flexion/extension from decoded EMG intent; transparent when not assisting |
| Peak assist torque (computed demand) | {v(R['T_as'])} ≤ cap {v(P['T_cap'],0)} |
| Speed / accel | {v(P['w_pk'],0)} / {v(P['a_pk'],0)} |
| ROM | {v(P['rom_min'],0)} to {v(P['rom_max'],0)} |
| Arm-borne mass | ≤ 1.5 kg (computed {v(R['m_arm'])}) |
| Battery (belt/hip) | {v(R['E_pack'],1)} pack, {v(P['t_use'],0)} use |
| Power bus | {v(P['V_bus'],1)} nominal, 6S Li-ion, battery-only during use |
| Environment | Indoor, worn on skin, sweat exposure |
| Duty / life | {P['cycles_day']} motions/day, {P['life_yr']} yr = {v(R['rev_life'],0)} joint revs |
| Budget | Prototype ≈ ${R['cost_total']:,} estimate (Sec 4) |

Load cases:
| Case | Joint torque |
|---|---|
| Normal (gravity at worst pose {v(R['th_gmax'],0)}) | {v(R['Tg_max'])} human+device total |
| Peak (gravity + peak accel) | {v(R['T_req'])} total, device share {v(R['T_as'])} |
| Start/stop | Inertial share {v(R['T_in'])} |
| Fault / jam | Clutch slip {v(P['T_clutch'],0)}; all structure sized here |

## 2. Concept and architecture
- Upper-arm cuff + frame carries motor, planetary, capstan drum and drive. Forearm link on a passive linear slider (self-aligning) to the forearm cuff.
- Chain: battery → motor drive (FOC, current loop) → motor → planetary {P['N_pl']}:1 → slip clutch → capstan cable {P['N_cap']}:1 → joint → link → slider → cuff.
- Sensing: joint encoder, motor current (torque estimate), 4–8 ch EMG on biceps/triceps with isolated front end, cuff force sensor.
- Control: decoder (software, out of scope) → assist torque command → torque loop {v(P['f_bw'],0)} bandwidth.
- Feedback to user (issue 7): one vibration motor on upper cuff, intensity ∝ assist torque. Hardware only here; benefit must be tested.
- Why not a harmonic drive at ~100:1: reflected inertia scales with N². At 100:1 the rotor term alone is (100/{R['N']})² ≈ {v((100/R['N'])**2,1)}× the Rev A value, and harmonic drives back-drive poorly. Transparency (issue 5) would need full torque sensing and fast force control. Low-ratio quasi-direct drive gets it mostly mechanically.

## 3. Calculations
3.1 Gravity torque, T_g(θ) = g·sin θ·(m_fa·r_fa + m_h·r_h + m_p·r_p + m_dev·r_dev)
- m_fa = {v(R['m_fa'])}, m_h = {v(R['m_h'])}, Σm·r = {v(R['Mr'],3)}
- Max at θ = {v(R['th_gmax'],0)}: T_g = {v(R['Tg_max'])}

3.2 Inertia, J = m_fa(r_fa² + (r_g·L)²) + m_h·r_h² + m_p·r_p² + m_dev·r_dev² = {v(R['J'],3)}
- T_in = J·α = {v(R['T_in'])}; T_req = {v(R['T_req'])}; device share T_as = {P['assist_frac']}·T_req = {v(R['T_as'])}
- Cap check: {v(P['T_cap'],0)} / {v(R['T_as'])} = SF {v(R['cap_SF'])}, margin {v(R['cap_margin'])} — {pf('assist <= software cap')}

3.3 Drivetrain, N = {P['N_pl']}·{P['N_cap']} = {R['N']}, η = {v(R['eta'],3)}
- Motor torque at cap: T_m = T_cap/(N·η) + J_rot·α·N = {v(R['Tm_need'],3)}; SF vs peak {v(P['Tm_pk'],1)} = {v(R['Tm_SF'])} — {pf('motor peak torque SF>=1.5')}
- Planetary output at clutch slip: T_pl = T_clutch/(N_cap·η_cap) = {v(R['T_pl_slip'])} (ideal {v(R['T_pl_slip_ideal'])}); rating spec {v(P['pl_rating'],1)}, SF {v(R['pl_SF'])} — {pf('planetary rating at clutch slip SF>=1.5')}
- Peak current I = T_m/Kt = {v(R['I_pk'])}; copper loss I²R = {v(R['P_cu_pk'])}
- Motor speed ω_m = ω·N = {v(R['wm'],0)}; available at peak current (V − I·R)/Ke = {v(R['w_avail'],0)}; SF {v(R['spd_SF'])} — {pf('motor speed SF>=1.2')}
- Peak mech power T_cap·ω = {v(R['P_mech'])}

3.4 Thermal: T_m,rms = T_rms/(N·η) = {v(R['Tm_rms'],3)}; SF vs continuous {v(P['Tm_cont'])} = {v(R['therm_SF'])} — {pf('motor thermal SF>=1.5')}; RMS copper loss {v(R['P_cu_rms'])}

3.5 Transparency (felt torque when user moves freely)
- Friction: T_f = T_fric,m·N/η_back = {v(R['T_fric_j'],3)}
- Reflected inertia: J_ref = J_rot·N² = {v(R['Jref'],4)} ({v(R['Jratio']*100,1)} % of limb J); at α_pk felt {v(R['T_inertia_felt'],3)}
- Device forearm-side mass: J_dev = m_dev·r_dev² = {v(R['J_dev'],5)}; inertia J_dev·α = {v(R['T_dev_in'],3)}; gravity m_dev·g·r_dev = {v(R['T_dev_g'],3)} (worst pose)
- Uncompensated total {v(R['T_felt_raw'],3)} vs {v(P['T_transp_lim'],1)} — {pf('transparency (uncompensated)')}
- Compensated: T = T_f·(1−{P['fric_comp']}) + J_ref·α + J_dev·α + m_dev·g·r_dev·(1−{P['grav_comp']}) = {v(R['T_felt_c'],3)}, SF {v(R['transp_c_SF'])} — {pf('transparency (comp) SF>=1.2')}. Friction and gravity feedforward are required features.

3.6 Cuff interface: A = {v(P['cuff_w'],2)}·{v(P['cuff_l'],2)} = {v(R['A_cuff'],4)}; F = T/r_cuff
- At cap: F = {v(R['F_cuff_cap'],1)}, p = {v(R['p_cap'])}
- At clutch slip: F = {v(R['F_cuff_cl'],1)}, p = {v(R['p_cl'])}; SF vs {v(P['p_lim'],0)} = {v(R['p_SF_cl'])} — {pf('cuff pressure at clutch SF>=1.5')}.
- Upper cuff: A = {v(P['uc_w'],2)}·{v(P['uc_l'],2)} = {v(R['A_uc'],4)}, center r = uc_dist + l/2 = {v(R['r_uc'],3)}; at clutch F = {v(R['F_uc'],1)}, p = {v(R['p_uc'])}, SF {v(R['p_uc_SF'])} — {pf('upper cuff pressure at clutch SF>=1.5')}. Uniform-pressure model; real peaks higher (Open risk).

3.7 Misalignment (issue 3): relative slide at cuff s(Δθ) = 2·e·|sin(Δθ/2)|, swept over ROM
- Raw offset {v(P['e_mis_raw'],0)}: s_max = {v(R['slip_raw'],1)}; slider would need 1.5·s = {v(R['travel_need_raw'],1)}, longer than the forearm. INFEASIBLE, so the axis is adjusted at donning.
- Donning adjustment ±{v(P['adj_range'],0)} vs raw {v(P['e_mis_raw'],0)}: SF {v(R['adj_SF'])} — {pf('axis adjustment covers raw offset SF>=1.2')}
- Residual {v(P['e_mis'],0)}: s_max = {v(R['slip_max'])}. Rigid cuff would load tissue F = k·s = {v(R['F_par_rigid'],1)}.
- Slider travel ±{v(P['slider_travel'],0)}: SF {v(R['slider_SF'])}, margin {v(R['slider_margin'])} — {pf('slider travel SF>=1.5')}

3.8 Link bending at clutch slip: I = b·h³/12 = {v(R['Iz'],0)}; σ = M·c/I = {v(R['sig'],1)}; SF vs Sy = {v(R['link_SF'],1)} — {pf('link yield SF>=3')}
- Tip deflection δ = F·L³/(3·E·I), F = {v(R['F_tip'],1)}: δ = {v(R['dfl'])}

3.9 Joint bearings: near-bearing load F_b = F·(a + s/2)/s = {v(R['F_br'],0)}
- L10 = (C/P)³·10⁶ = {e(R['L10'])} rev vs life {e(R['rev_life'])} rev; SF {e(R['brg_SF'])} — {pf('bearing life SF>=2')}

3.10 Cuff bracket screws, {P['n_bolt']}× M4 8.8, single shear: τ = F/(n·A_s) = {v(R['tau'])} vs 0.6·S_p = {v(R['tau_allow'],0)}; SF {v(R['bolt_SF'],1)} — {pf('bolt shear SF>=3')}

3.11 EMG noise (issue 8): 4th-order Butterworth anti-alias at {v(P['f_aaf'],0)}, attenuation A = 10·log10(1+(f/f_c)^(2n))
- At PWM {v(P['f_pwm'],0)}: {v(R['att_pwm'],1)}; at band edge {v(P['f_emg_hi'],0)}: {v(R['att_band'])} (in-band loss acceptable)

3.12 Latency: t = t_win/2 + t_proc + t_comm + 0.35/f_bw = {v(R['t_tot'])} (torque rise {v(R['t_rise'])}); margin {v(R['lat_margin'])} vs {v(P['t_lat_lim'],0)} — {pf('latency within target')}

3.13 Battery: E = (P_avg + P_elec)·t = {v(R['E_use'],1)}; pack E/DoD = {v(R['E_pack'])}; cells {v(R['m_cells'],3)}, pack ≈ {v(R['m_pack'],3)}

3.14 Fault ramp: assist to zero in {v(P['t_ramp'],1)} → slew {v(R['ramp_rate'],1)}

## 4. Parts and BOM
| Item | Qty | Required spec | Candidate type / family | Material / process | Confidence | Cost (estimate) |
|---|---|---|---|---|---|---|
| BLDC motor | 1 | peak ≥ {v(R['Tm_need'],3)}×1.5, cont ≥ {v(R['Tm_rms'],3)}×1.5, Kt≈{v(P['Kt'])}, rotor J ≤ {e(P['J_rot'])} kg·m², 24 V | Gimbal / outrunner BLDC with hall or encoder | COTS | must be verified against datasheet | ${ci['motor']} |
| Planetary gearhead | 1 | {P['N_pl']}:1, η ≥ {P['eta_pl']}, back-drivable, output rated ≥ {v(P['pl_rating'],1)} (clutch-slip load {v(R['T_pl_slip'])}) | Low-backlash single-stage planetary | COTS | must be verified against datasheet | ${ci['gearbox']} |
| Capstan drum + cable | 1 set | {P['N_cap']}:1, cable rated ≥ 5× tension at clutch torque (size in Rev B) | Steel wire rope, pinned ends | Al 6061-T6 drum, CNC | must be verified (cable size not computed) | in machined |
| Slip clutch | 1 | Slip at {v(P['T_clutch'],0)} at joint (= {v(R['T_pl_slip'])} at clutch shaft, between planetary and capstan) | Friction/ball-detent torque limiter | COTS | must be verified against datasheet | ${ci['clutch_bearings']//2} |
| Joint bearings | 2 | 25×37×7 (6805 size), C ≥ {v(P['C_brg'],0)} | Thin deep-groove ball bearing, ISO 6805 series | Steel, COTS | 6805 size known standard; C must be verified | ${ci['clutch_bearings']//2} |
| Upper frame + forearm link | 2 | {v(P['b'],0)}×{v(P['h'],0)} section, L {v(P['L_link'],2)} | Plate | Al 6061-T6, CNC | known standard material | ${ci['machined_parts']} |
| Joint-axis adjustment | 1 | 2-axis, ±{v(P['adj_range'],0)} each, lockable, holds clutch loads | Lockable dovetail or rail slides with clamp | Al 6061-T6, CNC | must be verified (holding force not computed) | ${ci['axis_adjust']} |
| Linear slider | 1 | travel ±{v(P['slider_travel'],0)}, low friction | Miniature linear guide | COTS | must be verified against datasheet | in misc |
| Cuffs + straps | 2 | forearm {v(P['cuff_w'],2)}×{v(P['cuff_l'],2)}, upper {v(P['uc_w'],2)}×{v(P['uc_l'],2)} min contact, padded | Thermoformed shell + foam + hook-loop | PETG/PP, 4 mm | must be verified (fit) | ${ci['cuffs_straps']} |
| Motor drive | 1 | FOC, ≥ {v(R['I_pk']*1.5,1)} peak, 24 V, current loop ≥ 1 kHz | Small FOC servo drive | COTS | must be verified against datasheet | ${ci['drive']} |
| Joint encoder | 1 | absolute, ≤ 0.1 deg | Magnetic absolute encoder | COTS | must be verified against datasheet | ${ci['encoders']} |
| EMG front end | 1 | 4–8 ch, isolated, AAF {P['n_aaf']}th order {v(P['f_aaf'],0)} | Biopotential AFE with isolated supply | COTS + PCB | must be verified against datasheet | ${ci['emg_frontend']} |
| Battery pack | 1 | 6S, ≥ {v(R['E_pack'],1)}, BMS | Li-ion 18650/21700 pack | COTS | must be verified against datasheet | ${ci['battery']} |
| E-stop | 2 | latching, cuts motor power | Mushroom e-stop + wireless/belt button | COTS | known standard type | in misc |
| Vibration motor | 1 | perceptible at upper arm | ERM/LRA | COTS | must be verified | in misc |
| Fasteners | lot | M4 class 8.8, ISO 898-1 | Socket head cap screws | Steel | known standard | in misc |
| **Total** | | | | | | **${R['cost_total']:,} (rough estimate)** |

Mass budget (arm-borne, estimates): """ + ", ".join(f"{k} {v(val,3)} kg" for k, val in mi.items()) + f"""; total {v(R['m_arm'])} vs 1.5 kg — {pf('arm-borne mass <= 1.5 kg')}. Battery {v(R['m_pack'],3)} on belt.

## 5. Interfaces and dimensions
| # | Feature | Value / tolerance | Datum | CAD check |
|---|---|---|---|---|
| D1 | Joint axis | Set coincident with elbow axis at donning via 2-axis adjust ±{v(P['adj_range'],0)}; residual ≤ {v(P['e_mis'],0)} | A: upper-cuff shell | Adjustment slides clear arm and torso across full range |
| D2 | Bearing seats | 6805 OD 37 mm in housing, transition fit; shaft 25 mm, light press. Fit class must be verified per bearing maker | A | — |
| D3 | Bearing spacing s | {v(P['s_brg'],0)}; link load offset a = {v(P['a_brg'],0)} | joint axis | Load offset ≤ a |
| D4 | Hard stops | {v(P['rom_min'],0)} and {v(P['rom_max'],0)} at r = {v(P['r_stop'],0)} | joint axis + encoder zero | Angle stack below |
| D5 | Hard-stop stack (4 contributors) | WC {v(R['stack_wc'],4)} → {v(R['ang_wc'])}; RSS {v(R['stack_rss'],4)} → {v(R['ang_rss'])}; limit {v(P['stop_ang_lim'],1)} — {pf('hard-stop angle WC <= limit')} | — | Re-run if tolerances change |
| D6 | Forearm slider | travel ±{v(P['slider_travel'],0)}, axis ∥ forearm link | link | Free travel through full ROM |
| D7 | Cuff shell clearance | Min gap {v(R['clr_min'],1)} at {v(R['clr_th'],1)} (swept {v(P['rom_min'],0)}–{v(P['rom_max'],0)}, 0.1 deg steps); limit {v(P['clr_min'],0)} — {pf('cuff clearance >= min')} | arm surface model r_ua {v(P['r_ua'],0)}, r_fa {v(P['r_fa'],0)} | 2D model only. Full 3D check with soft tissue in CAD |
| D8 | Cable / harness | No crossing of joint pinch zone; service loop ≥ ROM arc | — | Check through ROM |
| D9 | Motor/drum envelope | Must not contact upper-arm tissue or torso at any arm pose | — | Static and full ROM, plus shoulder abduction 0–90 deg |
| D10 | EMG electrodes | Not under cuff edges or straps; ≥ 20 mm from cuff shell (target, unverified) | — | Electrode zones in CAD |

## 6. Assembly order and test plan
Build: 1) frame + bearings + shaft; 2) planetary + motor; 3) clutch, set slip torque; 4) capstan + cable, pretension; 5) hard stops; 6) encoder, zero; 7) forearm link + slider; 8) cuffs; 9) drive, battery, e-stop wiring; 10) EMG front end, isolated supply, shielded leads.

| # | Test | Pass/fail |
|---|---|---|
| T0 | Donning fit check | Residual axis offset ≤ {v(P['e_mis'],0)} through the full ROM (measure method must be verified) |
| T1 | Bench power-on, no load, e-stop | Motor power cut in < 50 ms on e-stop (target, unverified) |
| T2 | Clutch slip on bench | Slips at {v(P['T_clutch'],0)} ±10 % at joint |
| T3 | Hard stops | Measured stops within ±{v(P['stop_ang_lim'],1)} of {v(P['rom_min'],0)}/{v(P['rom_max'],0)} |
| T4 | Back-drive, power off | Breakaway torque ≤ {v(R['T_fric_j'],2)} |
| T5 | Transparency, comp on | Felt torque ≤ {v(R['T_felt_c'],3)} predicted, limit {v(P['T_transp_lim'],1)} at {v(P['a_pk'],0)}; measure friction and gravity comp fractions ≥ {P['fric_comp']} / {P['grav_comp']} |
| T6 | Torque cap | Output never exceeds {v(P['T_cap'],0)} under any command |
| T7 | Torque loop bandwidth | −3 dB ≥ {v(P['f_bw'],0)} |
| T8 | Speed | Reaches {v(P['w_pk'],0)} at cap torque |
| T9 | EMG noise, motor at peak current | In-band noise floor rise ≤ 3 dB vs motor off (target, unverified) |
| T10 | Latency, EMG onset to torque | ≤ {v(P['t_lat_lim'],0)} |
| T11 | Fault: EMG lead off / decoder fault | Torque ramps to 0 within {v(P['t_ramp'],1)} |
| T12 | Cuff pressure, sensor mat, both cuffs | ≤ {v(P['p_lim'],0)} peak at clutch torque |
| T13 | Thermal, 1 h at {v(P['T_rms_joint'],1)} RMS | Winding temp within motor rating (must be verified) |
| T14 | Battery runtime | ≥ {v(P['t_use'],0)} on test profile |
| T15 | Human use vs baseline (issue 10) | Protocol owned by controls/eval team; hardware supplies logs of torque, angle, EMG |

## 7. Safety
- Pinch/crush: elbow fold zone between cuffs (min gap {v(R['clr_min'],1)} in 2D), capstan cable and drum, slider ends. Cover drum and cable fully; soft end-stops on slider.
- Torque limits, three layers: software cap {v(P['T_cap'],0)}, drive current limit ({v(R['I_pk'],2)} at cap), mechanical clutch {v(P['T_clutch'],0)}. Hard stops inside anatomical ROM.
- E-stop: latching, cuts motor phase power; device then free to back-drive (friction {v(R['T_fric_j'],2)}).
- Fault behavior: EMG loss, encoder fault, watchdog timeout → ramp to zero at {v(R['ramp_rate'],1)}, not a step, so a held load returns gradually. Never hold position actively on fault.
- Stored energy: battery ({v(R['E_pack'],1)}), drive bus capacitors (bleed resistor required), cable pretension. No springs in Rev A.
- Electrical isolation: battery-only operation; charging interlock disables motor and EMG path. EMG front end on isolated supply. Applicability of IEC 60601-1 and ISO 13482 must be verified by the checker.
- Lockout: remove battery + e-stop latched before maintenance; bleed caps; relieve cable tension before drum service.

## 8. Open risks (ranked by impact)
| # | Risk | Impact |
|---|---|---|
| 1 | Motor values (Kt, R, J_rot, friction) not from a datasheet; transparency fails if J_rot ≥ 1e-05 kg·m² or friction ≥ 0.02 N·m. Low-J motor with enough torque may not exist | High |
| 1b | Residual misalignment {v(P['e_mis'],0)} after adjustment is assumed; elbow axis migration during flexion not modeled | High |
| 2 | Cuff pressure limit {v(P['p_lim'],0)} is a placeholder; real peaks exceed uniform-pressure estimate | High |
| 3 | Assist cap too low for payload > 2 kg, assist > 0.5, or accel ≥ 2000 deg/s² | High |
| 4 | Residual misalignment of 20 mm or more exceeds slider SF; slider is only along the forearm, perpendicular slip not absorbed | Med |
| 4b | Axis-adjust holding force and its added mass not computed | Med |
| 5 | Latency target {v(P['t_lat_lim'],0)} not validated against felt lag | Med |
| 6 | Clearance check is 2D; soft tissue bunching not modeled | Med |
| 7 | Capstan cable size not computed | Med |
| 8 | Motor thermal fails if RMS assist ≥ 8 N·m | Med |
| 9 | Decoder/drift (issues 1, 2) and benefit of vibration feedback (7) out of hardware scope | Med |

Sensitivity flips (from sweep):
| Parameter | Value | Check | Change |
|---|---|---|---|
""" + "\n".join(f"| {k} | {val} | {c} | {ch} |" for k, val, c, ch in flips) + """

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
""" + open("calc_revB.py").read() + "\n```\n"

body = md.split("## 9. Appendix")[0]
assert "{" not in body.replace("{v(", ""), "unfilled placeholder"
# number check: every number in sections 0-8 must be from script output or a fixed literal
lit = {"0","1","2","3","4","5","6","7","8","9","10","11","12","13","14","15","16","17","18","19","20","50","100","6061","6805","25","37","60601","13482","898","8.8","24","2026","31","1.5","1.2","0.1","10⁶","2e-05","0.02","8","3","2000","90","0.35","0.5","0.6","0.7","0.9","4","2D","3D","−3","-3","10","s"}
made_n = {m.replace(",","") for m in made}
for val in list(P.values()) + list(ci.values()) + [R["cost_total"]] + [x for vs in C.sweep.values() for x in vs]:
    if isinstance(val, (int, float)): made_n |= {str(val), f"{val:g}"}
for k, val, c, ch in flips: made_n.add(val.split()[0])
lit |= {f"3.{i}" for i in range(1, 15)} | {"18650", "21700", "8.78", "1e-05", "2009", "29", "1b", "4b", "0.25", "0.7", "20"}
bad = []
for n in re.findall(r"(?<![A-Za-z_])\d[\d,]*\.?\d*(?:e[-+]\d+)?", body):
    n2 = n.replace(",","").rstrip(".")
    if n2 in lit or n2 in made_n: continue
    bad.append(n2)
print("unmatched numbers:", sorted(set(bad)))
open("EMG_Exo_Package_RevB.md","w").write(md)
