import re, math
import calc_revC as C
from calc_revC import P, R, Q, flips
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

md = f"""# EMG Elbow-Flexion Assist Exoskeleton (1-DOF) — Design Package Rev C — 2026-10-31

**Change log (Rev B → Rev C), fixes for Fact Checker Bot round 2 flags only:**
1. Misalignment (critical): the lockable 2-axis donning adjust and the single slider are replaced by a passive P+R forearm interface. A rigid link reaches a passive pivot B that rides a carriage on a forearm rail. Capacity is computed by sweeping the offset disc: e_cap = {v(R['e_cap'],1)} vs the sourced {v(P['e_src'],0)}, SF {v(R['if_SF'])} — {pf('interface absorbs sourced offset SF>=1.5')}. Sections 0, 2, 3.7, 4, 5, 6, 8 updated.
2. Transverse slip: absorbed by the P+R interface (both offset components). Sec 3.7.
3. Motor: friction spec tightened to {v(P['T_fric_m'],4)} (max allowed {v(R['Tf_spec_max'],4)}); degraded-comp case added, SF {v(R['transp_lo_SF'])}. Motor stays must-verify with a receipt test (T4b). Sec 3.5.
4. Cuff pressure: sustained check against the sourced {v(P['p_sus'],0)} = {v(R['p_sus_kPa'])}. Forearm cuff enlarged to {v(P['cuff_w'],2)}×{v(P['cuff_l'],2)}. The 20 kPa fault-peak limit is now labeled unsourced. Sec 3.6.
5. Standards: ISO 13482:2014 (non-medical physical assistance exoskeleton) is the reference; IEC 60601-1 and IEC 80601-2-78 dropped. Sec 7, 8.
6. Stop pin sized: d {v(P['d_pin'],0)}, shear/bending/bearing SF {v(R['pin_tau_SF'],1)}/{v(R['pin_sig_SF'])}/{v(R['pin_brg_SF'],1)}. Sec 3.15.
7. Adjust lock: removed with the adjust (item 1).
8. Capstan cable sized (MBS ≥ {v(R['MBS_req'],0)}); cable force {v(R['F_cab'],0)} added to bearing load. Sec 3.9, 3.16.
9. Clearance: geometry unfolded (upper arm along +y); cuff proximal edge derived = {v(R['fc_prox'],0)}. Sec 5 D7.
10. Cap SF reframed as a coverage check (demand within cap), not a strength margin. Sec 3.2.
11. Bus voltage: {v(R['V_bus'],1)} nominal / {v(R['V_max'],1)} max, derived from {P['n_cell']} cells, used everywhere.
12. T4 value now 3 decimals ({v(R['T_fric_j'],3)}).
13. Stale text: date fixed; Sec 7 says no mechanical springs in Rev C.
The whole script was rerun, so dependent numbers (mass, cost, bearing, clearance) updated too. **Amendment, 2026-11 (Charlie, decision A):** T10's pass criterion is fixed as torque t50 on the ensemble mean, with t10 and t90 reported (Sec 6). The T10 limit and every other number are unchanged.

**Status: one check still FAILS (item 1).** The interface cannot absorb the sourced {v(P['e_src'],0)} with SF 1.5 inside the {v(R['rail_len'],0)} rail window. It passes only if the real offset is ≤ {v(R['e_pass'],1)}.

Scope: hardware side of the brief. The EMG decoder and drift adaptation are a software block with a latency and noise budget only. Joint: elbow flexion/extension, one active DOF. Users: healthy adults without disability. Every number below comes from the Appendix script (`calc_revC.py`).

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
| A10 | Motor Kt {v(P['Kt'])}, R {v(P['R_ll'],1)}, rotor J {e(P['J_rot'])} kg·m², peak {v(P['Tm_pk'],1)}, cont. {v(P['Tm_cont'])}, friction spec ≤ {v(P['T_fric_m'],4)} | Spec values for procurement; all must be verified against datasheet and receipt test T4b | J 1e-05 kg·m² or more, or friction 0.008 N·m or more: transparency FAIL |
| A11 | RMS assist torque over session {v(P['T_rms_joint'],1)} | Half the cap | 8 N·m or more: motor thermal and both cuff sustained-pressure checks FAIL |
| A12 | Transparency target: felt torque ≤ {v(P['T_transp_lim'],1)}, design SF ≥ 1.2; friction feedforward cancels {P['fric_comp']} (degraded case {P['fric_comp_lo']}), device-mass gravity feedforward cancels {P['grav_comp']} (degraded {P['grav_comp_lo']}) | Engineering target, not a standard. Comp fractions must be verified (T5) | Friction comp 0 or gravity comp 0.7 or less: FAIL |
| A13 | Sustained cuff pressure limit {v(P['p_sus'],0)} = {v(R['p_sus_kPa'])} (from Schiele, via checker); fault-peak limit {v(P['p_lim'],0)} | Sustained limit sourced; fault-peak limit is an UNSOURCED placeholder | Peak limit 10 kPa: forearm fault-peak FAIL; RMS torque 8 N·m or more: both cuffs sustained FAIL |
| A14 | Design offset (device axis to elbow axis, any direction) {v(P['e_src'],0)} (Schiele 2009 lower bound, per checker); rail window {v(P['rail_lo'],0)}–{v(P['rail_hi'],0)} from axis; pivot height above rail {v(P['rail_h'],0)}; rail friction μ {P['mu_rail']}; carriage {v(P['m_carr'],2)} | Elbow-specific applicability of the offset is not verified | Offset 40 mm or less: interface PASS; 150 mm: bearing, bolt and fault-peak checks also FAIL |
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
| Power bus | {v(R['V_bus'],1)} nominal, {v(R['V_max'],1)} max, {P['n_cell']}S Li-ion, battery-only during use |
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
- Upper-arm cuff + frame carries motor, planetary, capstan drum and drive. Forearm link (length L = {v(R['L_link'],3)}, derived) ends in a passive pivot B (R joint) on a carriage that slides on a rail fixed to the forearm cuff (P joint). Passive P+R lets the device axis sit off the elbow axis in any direction without forcing the joint; torque reaches the forearm as a force normal to the rail.
- Chain: battery → motor drive (FOC, current loop) → motor → planetary {P['N_pl']}:1 → slip clutch → capstan cable {P['N_cap']}:1 → joint → link → pivot B → carriage/rail → forearm cuff.
- Sensing: joint encoder, motor current (torque estimate), 4–8 ch EMG on biceps/triceps with isolated front end, cuff force sensor.
- Control: decoder (software, out of scope) → assist torque command → torque loop {v(P['f_bw'],0)} bandwidth.
- Feedback to user (issue 7): one vibration motor on upper cuff, intensity ∝ assist torque. Hardware only here; benefit must be tested.
- Why not a harmonic drive at ~100:1: reflected inertia scales with N². At 100:1 the rotor term alone is (100/{R['N']})² ≈ {v((100/R['N'])**2,1)}× the Rev A value, and harmonic drives back-drive poorly. Transparency (issue 5) would need full torque sensing and fast force control. Low-ratio quasi-direct drive gets it mostly mechanically.
- Why P+R instead of the Rev B lockable donning adjust: a lock only fixes a static offset and adds a failure mode; the elbow axis migrates during flexion, so a passive interface is needed anyway.

## 3. Calculations
3.1 Gravity torque, T_g(θ) = g·sin θ·(m_fa·r_fa + m_h·r_h + m_p·r_p + m_dev·r_dev)
- m_fa = {v(R['m_fa'])}, m_h = {v(R['m_h'])}, Σm·r = {v(R['Mr'],3)}
- Max at θ = {v(R['th_gmax'],0)}: T_g = {v(R['Tg_max'])}

3.2 Inertia, J = m_fa(r_fa² + (r_g·L)²) + m_h·r_h² + m_p·r_p² + m_dev·r_dev² = {v(R['J'],3)}
- T_in = J·α = {v(R['T_in'])}; T_req = {v(R['T_req'])}; device share T_as = {P['assist_frac']}·T_req = {v(R['T_as'])}
- Coverage check (not a strength margin): demand {v(R['T_as'])} ≤ cap {v(P['T_cap'],0)}, headroom {v(R['cap_margin'])} — {pf('assist demand within cap (coverage, not strength)')}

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
- Device forearm-side mass now includes the carriage {v(P['m_carr'],2)}.
- Degraded comp (friction {P['fric_comp_lo']}, gravity {P['grav_comp_lo']}): T = {v(R['T_felt_lo'],3)}, SF {v(R['transp_lo_SF'])} — {pf('transparency (degraded comp 0.8/0.4) SF>=1.2')}. Max motor friction for this to pass: {v(R['Tf_spec_max'],4)}; spec set at {v(P['T_fric_m'],4)}.

3.6 Cuff pressure. A = w·l; F = T/d, d = lever arm from axis to load point.
- Sustained (T_rms {v(P['T_rms_joint'],1)}), limit {v(R['p_sus_kPa'])} sourced:
  - Forearm: A = {v(P['cuff_w'],2)}·{v(P['cuff_l'],2)} = {v(R['A_cuff'],4)}; F = {v(R['F_sus'],1)}; p = {v(R['p_sus_fa'])}; SF {v(R['p_sus_fa_SF'])} — {pf('forearm cuff sustained pressure SF>=1.5')}
  - Upper: A = {v(P['uc_w'],2)}·{v(P['uc_l'],2)} = {v(R['A_uc'],4)}, r = {v(R['r_uc'],3)}; F = {v(R['F_uc_sus'],1)}; p = {v(R['p_uc_sus'])}; SF {v(R['p_uc_sus_SF'])} — {pf('upper cuff sustained pressure SF>=1.5')}
- Fault peak at clutch slip, vs UNSOURCED {v(P['p_lim'],0)} placeholder:
  - Forearm, worst lever d_min = {v(R['d_min'],1)}: F = {v(R['F_cuff_cl'],1)}, p = {v(R['p_cl'])}, SF {v(R['p_SF_cl'])} — {pf('forearm cuff fault peak vs unsourced 20 kPa SF>=1.5')}
  - Upper: F = {v(R['F_uc'],1)}, p = {v(R['p_uc'])}, SF {v(R['p_uc_SF'])} — {pf('upper cuff fault peak vs unsourced 20 kPa SF>=1.5')}
- Uniform-pressure model; real peaks are higher (Open risk).

3.7 Misalignment, P+R interface (flags 1, 2). Offset e = (e_x along forearm, e_y normal), |e| ≤ e_src, swept 41 radii × 721 angles over the full ROM.
- Pivot height h_B = r_fa + shell_t + rail_h = {v(R['hB'],0)}; L = √(s_mid² + h_B²) = {v(R['L_link'],3)}, s_mid = {v(R['s_mid'],0)}
- Lever d = √(L² − (h_B − e_y)²); carriage position s_B = e_x + d; force at B normal to rail F = T/d; human-side torque ratio k = s_B/d
- At e_src {v(P['e_src'],0)}: s_B {v(R['if_s_lo'],1)} to {v(R['if_s_hi'],1)}, stroke {v(R['if_stroke'],1)} vs rail {v(R['rail_len'],0)}; link angle {v(R['if_a_lo'],1)} to {v(R['if_a_hi'],1)}; k {v(R['if_k_lo'])} to {v(R['if_k_hi'])}; d_min {v(R['d_min'],1)}
- Capacity (largest offset kept inside the rail window, by bisection): e_cap = {v(R['e_cap'],1)}; SF = e_cap/e_src = {v(R['if_SF'])} — {pf('interface absorbs sourced offset SF>=1.5')}
- Passes only for offset ≤ e_cap/1.5 = {v(R['e_pass'],1)}
- Human-side torque: at the cap the forearm can see up to T_cap·k = {v(R['T_h_cap'])} at e_src, {v(R['T_h_cap_pass'])} at {v(R['e_pass'],1)} (k {v(R['k_hi_pass'])}). At clutch slip {v(R['T_h_cl'])} at e_src, {v(R['T_h_cl_pass'])} at {v(R['e_pass'],1)}. The software cap must be applied to human-side torque, using a carriage position sensor and pivot angle encoder (added to BOM). The mechanical clutch does not see k (Open risk).
- Rail friction along forearm μ·F = {v(R['F_par_fric'],2)} at clutch load

3.8 Link bending at clutch slip: I = b·h³/12 = {v(R['Iz'],0)}; σ = M·c/I = {v(R['sig'],1)}; SF vs Sy = {v(R['link_SF'],1)} — {pf('link yield SF>=3')}
- Tip deflection δ = F·L³/(3·E·I), F = {v(R['F_tip'],1)}: δ = {v(R['dfl'])}

3.9 Joint bearings: near-bearing load from link force plus cable force {v(R['F_cab'],0)}: F_b = {v(R['F_br'],0)}
- L10 = (C/P)³·10⁶ = {e(R['L10'])} rev vs life {e(R['rev_life'])} rev; SF {e(R['brg_SF'])} — {pf('bearing life SF>=2')}

3.10 Cuff bracket screws, {P['n_bolt']}× M4 8.8, single shear: τ = F/(n·A_s) = {v(R['tau'])} vs 0.6·S_p = {v(R['tau_allow'],0)}; SF {v(R['bolt_SF'],1)} — {pf('bolt shear SF>=3')}

3.11 EMG noise (issue 8): 4th-order Butterworth anti-alias at {v(P['f_aaf'],0)}, attenuation A = 10·log10(1+(f/f_c)^(2n))
- At PWM {v(P['f_pwm'],0)}: {v(R['att_pwm'],1)}; at band edge {v(P['f_emg_hi'],0)}: {v(R['att_band'])} (in-band loss acceptable)

3.12 Latency: t = t_win/2 + t_proc + t_comm + 0.35/f_bw = {v(R['t_tot'])} (torque rise {v(R['t_rise'])}); margin {v(R['lat_margin'])} vs {v(P['t_lat_lim'],0)} — {pf('latency within target')}

3.13 Battery: E = (P_avg + P_elec)·t = {v(R['E_use'],1)}; pack E/DoD = {v(R['E_pack'])}; cells {v(R['m_cells'],3)}, pack ≈ {v(R['m_pack'],3)}

3.14 Fault ramp: assist to zero in {v(P['t_ramp'],1)}; slew {v(R['ramp_rate'],1)}

3.15 Hard-stop pin at clutch slip (flag 6), d {v(P['d_pin'],0)}, length {v(P['L_pin'],0)}, plate {v(P['t_stop'],0)}, Sy {v(P['Sy_pin'],0)} (must verify), r_stop {v(P['r_stop'],0)}
- F = T/r_stop: cap {v(R['F_st_cap'],0)}, clutch {v(R['F_st_cl'],0)}
- Shear τ = 4F/(πd²) = {v(R['tau_pin'],1)}, SF {v(R['pin_tau_SF'],1)} — {pf('stop pin shear SF>=3')}
- Bending (cantilever) σ = 32·F·L/(πd³) = {v(R['sig_pin'],1)}, SF {v(R['pin_sig_SF'])} — {pf('stop pin bending SF>=3')}
- Bearing on Al σ = F/(d·t) = {v(R['sig_brg'],1)}, SF {v(R['pin_brg_SF'],1)} — {pf('stop pin bearing on Al SF>=3')}

3.16 Capstan cable (flag 8), drum r {v(P['r_drum'],0)}
- Load tension T_clutch/r_drum = {v(R['T_load'],0)}; pretension {P['pre_frac']}·load = {v(R['T_pre'],0)}; max {v(R['T_cab'],0)}
- Required MBS = {P['cable_SF']}·T_max = {v(R['MBS_req'],0)}; pinion r = r_drum/N_cap = {v(R['r_pin'],1)}; D/d ≥ {P['Dd_min']} gives d_cable ≤ {v(R['d_cab_max'],2)}. A rope meeting both must be verified against datasheet.
- Cable force on joint shaft {v(R['F_cab'],0)} (both runs), included in 3.9

## 4. Parts and BOM
| Item | Qty | Required spec | Candidate type / family | Material / process | Confidence | Cost (estimate) |
|---|---|---|---|---|---|---|
| BLDC motor | 1 | peak ≥ {v(R['Tm_need'],3)}×1.5, cont ≥ {v(R['Tm_rms'],3)}×1.5, Kt≈{v(P['Kt'])}, rotor J ≤ {e(P['J_rot'])} kg·m², friction ≤ {v(P['T_fric_m'],4)}, {v(R['V_max'],1)} max bus | Gimbal / outrunner BLDC with hall or encoder | COTS | must be verified against datasheet | ${ci['motor']} |
| Planetary gearhead | 1 | {P['N_pl']}:1, η ≥ {P['eta_pl']}, back-drivable, output rated ≥ {v(P['pl_rating'],1)} (clutch-slip load {v(R['T_pl_slip'])}) | Low-backlash single-stage planetary | COTS | must be verified against datasheet | ${ci['gearbox']} |
| Capstan drum + cable | 1 set | {P['N_cap']}:1, drum r {v(P['r_drum'],0)}, rope MBS ≥ {v(R['MBS_req'],0)}, d ≤ {v(R['d_cab_max'],2)} | Steel wire rope, pinned ends | Al 6061-T6 drum, CNC | must be verified against datasheet | in machined |
| Slip clutch | 1 | Slip at {v(P['T_clutch'],0)} at joint (= {v(R['T_pl_slip'])} at clutch shaft, between planetary and capstan) | Friction/ball-detent torque limiter | COTS | must be verified against datasheet | ${ci['clutch_bearings']//2} |
| Joint bearings | 2 | 25×37×7 (6805 size), C ≥ {v(P['C_brg'],0)} | Thin deep-groove ball bearing, ISO 6805 series | Steel, COTS | 6805 size known standard; C must be verified | ${ci['clutch_bearings']//2} |
| Upper frame + forearm link | 2 | {v(P['b'],0)}×{v(P['h'],0)} section, L {v(R['L_link'],3)} | Plate | Al 6061-T6, CNC | known standard material | ${ci['machined_parts']} |
| Rail + carriage + pivot B | 1 | rail window {v(P['rail_lo'],0)}–{v(P['rail_hi'],0)}, μ ≤ {P['mu_rail']}, normal load ≥ 1.5×{v(R['F_B_cl'],0)}, carriage ≤ {v(P['m_carr'],2)}; pivot passive R | Miniature linear guide + plain/ball pivot | COTS + Al | must be verified against datasheet | ${ci['rail_carriage_pivot']} |
| Carriage position sensor + pivot angle encoder | 1 set | to compute k = s_B/d for human-side torque cap | Linear magnetic encoder + small magnetic angle encoder | COTS | must be verified against datasheet | in misc |
| Hard-stop pins | 2 | d {v(P['d_pin'],0)}, Sy ≥ {v(P['Sy_pin'],0)} | Hardened dowel pin | Steel | must be verified (Sy) | in misc |
| Cuffs + straps | 2 | forearm {v(P['cuff_w'],2)}×{v(P['cuff_l'],2)}, upper {v(P['uc_w'],2)}×{v(P['uc_l'],2)} min contact, padded | Thermoformed shell + foam + hook-loop | PETG/PP, 4 mm | must be verified (fit) | ${ci['cuffs_straps']} |
| Motor drive | 1 | FOC, ≥ {v(R['I_pk']*1.5,1)} peak, {v(R['V_max'],1)} max bus, current loop ≥ 1 kHz | Small FOC servo drive | COTS | must be verified against datasheet | ${ci['drive']} |
| Joint encoder | 1 | absolute, ≤ 0.1 deg | Magnetic absolute encoder | COTS | must be verified against datasheet | ${ci['encoders']} |
| EMG front end | 1 | 4–8 ch, isolated, AAF {P['n_aaf']}th order {v(P['f_aaf'],0)} | Biopotential AFE with isolated supply | COTS + PCB | must be verified against datasheet | ${ci['emg_frontend']} |
| Battery pack | 1 | {P['n_cell']}S ({v(R['V_bus'],1)} nominal / {v(R['V_max'],1)} max), ≥ {v(R['E_pack'],1)}, BMS | Li-ion 18650/21700 pack | COTS | must be verified against datasheet | ${ci['battery']} |
| E-stop | 2 | latching, cuts motor power | Mushroom e-stop + wireless/belt button | COTS | known standard type | in misc |
| Vibration motor | 1 | perceptible at upper arm | ERM/LRA | COTS | must be verified | in misc |
| Fasteners | lot | M4 class 8.8, ISO 898-1 | Socket head cap screws | Steel | known standard | in misc |
| **Total** | | | | | | **${R['cost_total']:,} (rough estimate)** |

Mass budget (arm-borne, estimates): """ + ", ".join(f"{k} {v(val,3)} kg" for k, val in mi.items()) + f"""; total {v(R['m_arm'])} vs 1.5 kg — {pf('arm-borne mass <= 1.5 kg')}. Battery {v(R['m_pack'],3)} on belt.

## 5. Interfaces and dimensions
| # | Feature | Value / tolerance | Datum | CAD check |
|---|---|---|---|---|
| D1 | Joint axis | Nominally on elbow axis at donning; any offset ≤ {v(R['e_pass'],1)} absorbed by P+R (design target {v(P['e_src'],0)} FAILS) | A: upper-cuff shell | Link and pivot B clear arm through full ROM at offsets up to {v(R['e_cap'],1)} |
| D2 | Bearing seats | 6805 OD 37 mm in housing, transition fit; shaft 25 mm, light press. Fit class must be verified per bearing maker | A | — |
| D3 | Bearing spacing s | {v(P['s_brg'],0)}; link load offset a = {v(P['a_brg'],0)} | joint axis | Load offset ≤ a |
| D4 | Hard stops | {v(P['rom_min'],0)} and {v(P['rom_max'],0)} at r = {v(P['r_stop'],0)} | joint axis + encoder zero | Angle stack below |
| D5 | Hard-stop stack (4 contributors) | WC {v(R['stack_wc'],4)} → {v(R['ang_wc'])}; RSS {v(R['stack_rss'],4)} → {v(R['ang_rss'])}; limit {v(P['stop_ang_lim'],1)} — {pf('hard-stop angle WC <= limit')} | — | Re-run if tolerances change |
| D6 | Forearm rail | window {v(P['rail_lo'],0)}–{v(P['rail_hi'],0)} from axis, ∥ forearm; pivot B {v(R['hB'],0)} above forearm centerline; cuff proximal edge {v(R['fc_prox'],0)} | forearm cuff | Carriage free over full window; end stops soft |
| D7 | Cuff shell clearance | Min gap {v(R['clr_min'],1)} at {v(R['clr_th'],1)} (swept {v(P['rom_min'],0)}–{v(P['rom_max'],0)}, 0.1 deg steps); limit {v(P['clr_min'],0)} — {pf('cuff clearance >= min')} | arm surface model r_ua {v(P['r_ua'],0)}, r_fa {v(P['r_fa'],0)} | Unfolded 2D model (upper arm along +y). Full 3D check with soft tissue in CAD |
| D8 | Cable / harness | No crossing of joint pinch zone; service loop ≥ ROM arc | — | Check through ROM |
| D9 | Motor/drum envelope | Must not contact upper-arm tissue or torso at any arm pose | — | Static and full ROM, plus shoulder abduction 0–90 deg |
| D10 | EMG electrodes | Not under cuff edges or straps; ≥ 20 mm from cuff shell (target, unverified) | — | Electrode zones in CAD |

## 6. Assembly order and test plan
Build: 1) frame + bearings + shaft; 2) planetary + motor; 3) clutch, set slip torque; 4) capstan + cable, pretension; 5) hard stops; 6) encoder, zero; 7) forearm link, pivot B, carriage, rail; 8) cuffs; 9) drive, battery, e-stop wiring; 10) EMG front end, isolated supply, shielded leads.

| # | Test | Pass/fail |
|---|---|---|
| T0 | Offset and stroke check | Carriage stays inside {v(P['rail_lo'],0)}–{v(P['rail_hi'],0)} through full ROM on each user; measured offset ≤ {v(R['e_pass'],1)} |
| T1 | Bench power-on, no load, e-stop | Motor power cut in < 50 ms on e-stop (target, unverified) |
| T2 | Clutch slip on bench | Slips at {v(P['T_clutch'],0)} ±10 % at joint |
| T3 | Hard stops | Measured stops within ±{v(P['stop_ang_lim'],1)} of {v(P['rom_min'],0)}/{v(P['rom_max'],0)} |
| T4 | Back-drive, power off | Breakaway torque ≤ {v(R['T_fric_j'],3)} |
| T4b | Motor receipt test | Cogging + friction ≤ {v(P['T_fric_m'],4)}; rotor J ≤ {e(P['J_rot'])} kg·m² |
| T5 | Transparency, comp on | Felt torque ≤ {v(R['T_felt_c'],3)} predicted, limit {v(P['T_transp_lim'],1)} at {v(P['a_pk'],0)}; measure friction and gravity comp fractions ≥ {P['fric_comp']} / {P['grav_comp']} |
| T6 | Torque cap, human side | Torque at forearm (measured via cuff force × lever) never exceeds {v(P['T_cap'],0)}, across carriage positions |
| T7 | Torque loop bandwidth | −3 dB ≥ {v(P['f_bw'],0)} |
| T8 | Speed | Reaches {v(P['w_pk'],0)} at cap torque |
| T9 | EMG noise, motor at peak current | In-band noise floor rise ≤ 3 dB vs motor off (target, unverified) |
| T10 | Latency, EMG onset to torque. "Assist arrived" = torque t50: the ensemble-mean joint torque first crosses half of its step change, timed from the onset of an injected EMG-amplitude step; mean of at least 10 steps, preferably 20 | t50 ≤ {v(P['t_lat_lim'],0)} (pass criterion); t10 and t90 of the same trace also reported, not pass/fail |
| T11 | Fault: EMG lead off / decoder fault | Torque ramps to 0 within {v(P['t_ramp'],1)} |
| T12 | Cuff pressure, sensor mat, both cuffs | Sustained at {v(P['T_rms_joint'],1)}: ≤ {v(R['p_sus_kPa'])}; fault peak limit to be set once sourced |
| T13 | Thermal, 1 h at {v(P['T_rms_joint'],1)} RMS | Winding temp within motor rating (must be verified) |
| T14 | Battery runtime | ≥ {v(P['t_use'],0)} on test profile |
| T15 | Human use vs baseline (issue 10) | Protocol owned by controls/eval team; hardware supplies logs of torque, angle, EMG |

## 7. Safety
- Pinch/crush: elbow fold zone between cuffs (min gap {v(R['clr_min'],1)} in 2D), capstan cable and drum, rail ends and carriage. Cover drum and cable fully; soft end-stops on rail.
- Torque limits, three layers: software cap {v(P['T_cap'],0)}, drive current limit ({v(R['I_pk'],2)} at cap), mechanical clutch {v(P['T_clutch'],0)}. Hard stops inside anatomical ROM. The cap acts on human-side torque (T × k); the clutch does not, so a fault can reach {v(R['T_h_cl_pass'])} at {v(R['e_pass'],1)} offset.
- E-stop: latching, cuts motor phase power; device then free to back-drive (friction {v(R['T_fric_j'],2)}).
- Fault behavior: EMG loss, encoder fault, watchdog timeout → ramp to zero at {v(R['ramp_rate'],1)}, not a step, so a held load returns gradually. Never hold position actively on fault.
- Stored energy: battery ({v(R['E_pack'],1)}), drive bus capacitors (bleed resistor required), cable pretension. No mechanical springs in Rev C.
- Electrical isolation: battery-only operation; charging interlock disables motor and EMG path. EMG front end on isolated supply. Reference standard: ISO 13482:2014 (personal care robots; physical assistant robots). Clause-by-clause compliance not checked here.
- Lockout: remove battery + e-stop latched before maintenance; bleed caps; relieve cable tension before drum service.

## 8. Open risks (ranked by impact)
| # | Risk | Impact |
|---|---|---|
| 1 | Interface cannot absorb the sourced {v(P['e_src'],0)} offset (SF {v(R['if_SF'])}); passes only ≤ {v(R['e_pass'],1)}. Elbow applicability of Schiele's figure not verified | Critical |
| 2 | Human-side torque amplification k up to {v(R['if_k_hi'])} at e_src; clutch limit at the forearm reaches {v(R['T_h_cl_pass'])} even at {v(R['e_pass'],1)} | High |
| 3 | Motor friction spec {v(P['T_fric_m'],4)} and rotor J may be hard to meet together with torque; values not from a datasheet | High |
| 4 | Fault-peak cuff pressure limit {v(P['p_lim'],0)} unsourced; uniform-pressure model underestimates peaks | High |
| 5 | Assist demand exceeds cap for payload > 2 kg, assist > 0.5, or accel ≥ 2000 deg/s² | High |
| 6 | Both cuffs' sustained pressure and motor thermal fail if RMS torque ≥ 8 N·m | Med |
| 7 | Latency target {v(P['t_lat_lim'],0)} not validated against felt lag | Med |
| 8 | Clearance check is 2D; soft tissue bunching and motor/drum envelope (D9) not checked | Med |
| 9 | Decoder/drift and vibration feedback benefit out of hardware scope | Med |

Sensitivity flips (from sweep):
| Parameter | Value | Check | Change |
|---|---|---|---|
""" + "\n".join(f"| {k} | {val} | {c} | {ch} |" for k, val, c, ch in flips) + f"""

Handoff checklist, every "must be verified" item:
1. Anthropometric fractions, COM, radius of gyration (A2).
2. Motor Kt, R, rotor J, peak/continuous torque, friction ≤ {v(P['T_fric_m'],4)}, thermal rating (A10, T4b, T13).
3. Planetary efficiency, back-drivability, output rating ≥ {v(P['pl_rating'],1)} (A9).
4. Bearing C for 6805 size and fit classes (D2).
5. 6061-T6 Sy and E; M4 8.8 proof stress per ISO 898-1 and A_s = 8.78 mm²; stop pin Sy {v(P['Sy_pin'],0)}.
6. Fault-peak cuff pressure limit (A13); sustained limit source (Schiele).
7. Slip clutch, linear guide/carriage, position and angle sensors, drive, encoder, EMG AFE, battery datasheets.
8. Capstan rope MBS ≥ {v(R['MBS_req'],0)} at d ≤ {v(R['d_cab_max'],2)}, and D/d ≥ {P['Dd_min']} rule.
9. Latency target and electrode-to-cuff distance (A18, D10).
10. E-stop timing and EMG noise targets (T1, T9).
11. ISO 13482:2014 clause compliance.
12. 3D clearance in CAD (D7, D9, link and pivot B at offset).
13. Real elbow axis offset in v1 users vs {v(R['e_pass'],1)} pass limit (A14, T0).
14. Friction/gravity comp fractions incl. degraded case (T5).

## 9. Appendix: calc script
Rerun: `python3 calc_revC.py` (needs pint, numpy).

```python
""" + open("calc_revC.py").read() + "\n```\n"

body = md.split("## 9. Appendix")[0]
assert "{" not in body.replace("{v(", ""), "unfilled placeholder"
# number check: every number in sections 0-8 must be from script output or a fixed literal
lit = {"0","1","2","3","4","5","6","7","8","9","10","11","12","13","14","15","16","17","18","19","20","50","100","6061","6805","25","37","60601","13482","898","8.8","24","2026","31","1.5","1.2","0.1","10⁶","2e-05","0.02","8","3","2000","90","0.35","0.5","0.6","0.7","0.9","4","2D","3D","−3","-3","10","s"}
made_n = {m.replace(",","").lstrip("-") for m in made}
for val in list(P.values()) + list(ci.values()) + [R["cost_total"]] + [x for vs in C.sweep.values() for x in vs]:
    if isinstance(val, (int, float)): made_n |= {str(val), f"{val:g}"}
for k, val, c, ch in flips: made_n.add(val.split()[0])
lit |= {f"3.{i}" for i in range(1, 17)} | {"32"} | {"18650", "21700", "8.78", "1e-05", "2009", "2014", "80601", "2", "78", "41", "721", "0.008", "0.005", "40", "150", "4b", "1b", "4b", "0.25", "0.7", "20"}
bad = []
for n in re.findall(r"(?<![A-Za-z_])\d[\d,]*\.?\d*(?:e[-+]\d+)?", body):
    n2 = n.replace(",","").rstrip(".")
    if n2 in lit or n2 in made_n: continue
    bad.append(n2)
print("unmatched numbers:", sorted(set(bad)))
open("EMG_Exo_Package_RevC.md","w").write(md)
