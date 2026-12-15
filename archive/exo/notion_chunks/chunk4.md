## Scripts (box copies)

`/workspace/exo/render_SN5.py`:

````python
import re, math, datetime
import calc_SN5 as S
R, P, P0, R0, SW = S.R, S.P, S.P0, S.R0, S.SW
Q = S.Q
REG = set()
def f(x, nd=2):
    x = float(x); t = f"{x:.{nd}f}"; REG.add(t); return t
def d(x, nd=0): return f(math.degrees(x), nd)
def m(q, unit, nd=2): return f(q.m_as(unit), nd)
DATE = "2026-11-11"; REG.update(DATE.split("-")); REG.update(str(x) for x in (R["n_win"], P["n_miss"], R["demo_empty"], R0["N"]))
k = P["k_ratio"]; ok = lambda b: "PASS" if b else "FAIL"; C = R["chk"]

def sweep_table():
    rows = ["| Parameter | Value | Checks that fail |", "|---|---|---|"]
    for n, v, fails, r in SW:
        vv = f(v.magnitude if hasattr(v, "magnitude") else v, 3) + (f" {v.units:~P}" if hasattr(v, "units") else "")
        rows.append(f"| `{n}` | {vv} | {', '.join(fails) if fails else 'none'} |")
    return "\n".join(rows)
base_fails = [n for n, b in C.items() if not b]

ra = lambda c, key: R[f"ra_{c}_{key}"]
md = f"""# S-N5 Safety Torque Shield: design package, Rev A, {DATE}

Author: Hardware Engineer. Script: `/workspace/exo/calc_SN5.py` (imports Rev C model `/workspace/exo/calc_revC.py`). Renderer + number check: `/workspace/exo/render_SN5.py`. All numbers below come from the script. Everything is simulation or analysis; nothing here is measured.

**Headline.** The shield passes every simulated check except one: with the drive current limit sized so the back-driven joint torque stays at or under {f(R['cap'])} N·m, forward torque at the limit is {f(R['Tj_fwd_min'])} N·m, which is below the {f(R['As_need'])} N·m the normal reach replay asks for (short {f(R['fwd_short'])} N·m, {f(R['fwd_frac']*100,1)} % of need). That is a decision for Charlie (section 8, R1). The voltage-only cap is dead with Rev C's motor (section 3.8).

## 0. Assumptions

Base case: slider free, k = {f(k,3)} (Rev C `k_hi_pass` at e = 46.3 mm). No-slider case: k = {f(1.0,3)}, assumed for an aligned fixed cuff (must verify). Every check was rerun at k = {f(1.0,3)}, {f(1.266,3)} and {f(S.k100,3)} (k at the Schiele 100 mm offset).

| ID | Parameter | Value | Why | Flips (from sweep) |
|---|---|---|---|---|
| S1 | k_ratio | {f(k,3)} | Rev C slider-free worst case | k = {f(1.0,3)}: fwd_assist passes, nothing fails except vcap_assist |
| S2 | ROM taper zone | {m(P['rom_zone'],'deg',0)} deg | keeps the {m(P['th_a'],'deg',0)}–{m(P['th_b'],'deg',0)} deg reach untouched | not swept |
| S3 | w_soft / w_hard | {m(P['w_soft'],'deg/s',0)} / {m(P['w_hard'],'deg/s',0)} deg/s | w_soft = Rev C peak speed | {m(Q(200,'deg/s'),'deg/s',0)}–{m(Q(300,'deg/s'),'deg/s',0)} deg/s: no flip |
| S3b | shield braking b_sh | {m(P['b_sh'],'N*m*s/rad',1)} N·m·s/rad | passive, dissipative | {f(0,1)}: run_speed fails |
| S4 | rate_up / rate_dn | {m(P['rate_up'],'N*m/s',0)} / {m(P['rate_dn'],'N*m/s',0)} N·m/s | rise fits latency margin; fault ramp limits arm drop | rate_up {f(50,0)}: normal_clip + rise_vs_lat fail. rate_dn {f(30,0)}: comm_off + emg_off fail. rate_dn {f(150,0)}: estop_drop + comm_drop fail |
| S4b | rate_cut (live cut toward zero) | {m(P['rate_cut'],'N*m/s',0)} N·m/s | fast removal of excess torque | {f(150,0)}–{f(5000,0)}: no flip |
| S5 | tank_fac | {f(P['tank_fac'],1)} | E_max = {f(P['tank_fac'],1)} × peak drain of normal replay | {f(1.1,1)}–{f(3.0,1)}: no flip |
| S6 | P_refill | {m(P['P_refill'],'W',1)} W | assumed | {f(0.5,1)}–{f(8,1)} W: no flip |
| S7 | loop rate, watchdog | {m(P['f_loop'],'Hz',0)} Hz, {P['n_miss']} missed packets | assumed | not swept |
| S8 | EMG loss detection | {m(P['t_emg_det'],'ms',0)} ms | assumed | {f(100,0)} ms: emg_off fails |
| S9 | torque-off deadline | {m(P['t_off_lim'],'ms',0)} ms after loss onset, "off" = {m(P['T_resid'],'N*m',2)} N·m at arm | = S10, off before the user reacts | tied to S10 |
| S10 | user reaction time | {m(P['t_react'],'ms',0)} ms | assumed, unsourced | {f(300,0)} ms: estop_drop, comm_drop, emg_drop fail |
| S11 | allowed arm drop in a fault ramp | {m(P['drop_lim'],'deg',0)} deg | assumed | — |
| S12 | relaxed-user elbow damping b_h | {m(P['b_h'],'N*m*s/rad',1)} N·m·s/rad | low = worst case for runaways, unsourced | {f(0,1)}: estop_drop fails |
| S13 | gate confidence | event rate ≤ {f(P['p_event']*100,0)} % per window at {f(P['conf']*100,0)} % | assumed | — |
| S14 | buffer window | {m(P['t_window'],'s',0)} s | assumed | — |
| S15 | live rollback trigger | > {f(P['roll_fac'],1)} × replay intervention rate over {m(P['t_roll_win'],'s',0)} s, or any tank-empty | assumed | not simulated |
| S16 | e-stop hardware STO backstop | {m(P['t_sto'],'ms',0)} ms | Cat 1 style stop | — |
| S17 | negative-damping fault gain | {m(P['c_neg'],'N*m*s/rad',1)} N·m·s/rad | tank test | {f(0.5,1)}–{f(3,1)}: no flip |
| S18 | driver current tolerance | ±{f(P['i_tol']*100,0)} % | must verify on driver datasheet | {f(0,0)}–{f(15,0)} %: fwd_assist fails at all |
| S19 | fastest back-driven elbow speed | {m(P['w_bd'],'deg/s',0)} deg/s | {f(2,0)} × Rev C peak | — |
| S20 | bus capacitance | {m(P['C_bus'],'uF',0)} µF | assumed | — |
| S21 | back-drive efficiency η_bd | {f(P['eta_bd'],2)} | Rev C `eta_back`, must verify | {f(1.0,2)}: fwd_assist passes |
| S22 | gravity model moment | {f(R['Mrm'],3)} kg·m | forearm + hand only (Rev C Winter fractions, must verify) | — |

Carried from Rev C (unchanged): N = {R0['N']}, η = {f(R0['eta'],3)}, Kt = {m(P0['Kt'],'N*m/A',2)} N·m/A, R = {m(P0['R_ll'],'ohm',2)} Ω, bus {m(R0['V_bus'],'V',1)} V nom / {m(R0['V_max'],'V',1)} V max, latency margin {f(R['lat_margin']*1000,2)} ms, clutch {m(P0['T_clutch'],'N*m',0)} N·m.

**Which motor cap.** Joint-side cap = min(T_cap_m, T_arm_op / k) = min({m(P['T_cap_m'],'N*m',2)}, {m(P['T_arm_op'],'N*m',0)} / {f(k,3)}) = **{f(R['cap'])} N·m**, giving {f(R['T_arm_cap'])} N·m at the arm. {f(R['cap_hard'])} N·m is the absolute ceiling that keeps the arm at {m(P['T_arm_hard'],'N*m',0)} N·m; it is not the design cap. With no slider (k = {f(1.0,3)}) the cap becomes {m(P['T_cap_m'],'N*m',2)} N·m.

## 1. Requirements

| Req | Value |
|---|---|
| Joint torque, any controller, any fault short of drive failure | ≤ {f(R['cap'])} N·m joint, ≤ {m(P['T_arm_op'],'N*m',0)} N·m at arm |
| Back-driven by the arm up to {m(P['w_bd'],'deg/s',0)} deg/s | ≤ {f(R['cap'])} N·m joint |
| ROM | hard stops {m(P['rom_hard_lo'],'deg',0)}–{m(P['rom_hard_hi'],'deg',0)} deg; torque toward a stop is zero at the stop |
| Speed | no torque adds speed above {m(P['w_hard'],'deg/s',0)} deg/s; device must not raise peak speed above max(w_hard, device-off speed) |
| Torque rate | rise ≤ {m(P['rate_up'],'N*m/s',0)} N·m/s |
| Passivity | net non-gravity energy into the user ≤ E_max + P_refill·t |
| Signal/comm loss | arm torque ≤ {m(P['T_resid'],'N*m',2)} N·m within {m(P['t_off_lim'],'ms',0)} ms; arm drop ≤ {m(P['drop_lim'],'deg',0)} deg |
| Update gate | new controller live only after a clean replay on a held-out buffer; auto rollback |
| Logging | every intervention logged |
| Normal use | ≤ {f(P['clip_lim']*100,0)} % of samples clipped in the normal reach replay |

Load cases: normal reach {m(P['th_a'],'deg',0)}→{m(P['th_b'],'deg',0)}→{m(P['th_a'],'deg',0)} deg min-jerk, peak {m(P0['w_pk'],'deg/s',0)} deg/s, {m(P0['m_pay'],'kg',0)} kg payload; runaway controller (±{f(100,0)} N·m command) flexion and extension, with and without payload; negative-damping controller; comm loss, EMG loss, e-stop at a {f(90,0)} deg hold with payload; back-drive at {m(P['w_bd'],'deg/s',0)} deg/s.

## 2. Concept and architecture

Fixed supervisor in the motor-control MCU between any controller and the current loop. Stages, in order, every {f(1000/P['f_loop'].m_as('Hz'),0)} ms loop: (1) magnitude cap, (2) ROM taper, (3) velocity taper + passive braking, (4) rate limit, (5) energy tank (last, overrides the rate limit). Below it, the drive's hardware current limit is the hard cap. Below that, the {m(P0['T_clutch'],'N*m',0)} N·m slip clutch and the hard stops. Separate: watchdog (comm, EMG health), e-stop to STO, update gate, event log.

Rejected alternative: voltage-limited supply as the hard cap (Innovator). With Rev C's motor it leaves no torque at walking-speed elbow motion and gives up to {f(R['Tbd_vcap'],1)} N·m when back-driven (3.8). Logged as a dead end; at most an optional speed layer.

## 3. Calculations

### 3.1 Cap
T_cap = min(T_cap_m, T_arm_op/k) = {f(R['cap'])} N·m. Arm side = {f(R['T_arm_cap'])} N·m ≤ {m(P['T_arm_op'],'N*m',0)}: {ok(C['cap_ok'])}. If firmware and drive both fail, the clutch gives {f(R['T_arm_clutch'])} N·m at the arm (unsourced tolerance, open risk).

### 3.2 Arm model (from Rev C)
J with payload = {f(R['J1'],4)} kg·m², without = {f(R['J0'],4)} kg·m² (includes reflected rotor {m(R0['Jref'],'kg*m^2',4)} and device {m(R0['J_dev'],'kg*m^2',4)}). Gravity moment Mr = {f(R['Mr1'],3)} / {f(R['Mr0'],3)} kg·m.

### 3.3 Normal replay
Min-jerk duration T = 1.875·Δθ/ω_pk = {f(R['n_Tm'],3)} s. Command = assist_frac·(J·α + Mr·g·sinθ), peak {f(R['n_Tc_max'])} N·m. Clipped samples {f(R['n_clip']*100,2)} % ≤ {f(P['clip_lim']*100,0)} %: {ok(C['normal_clip'])}. Largest change to command {f(R['n_dev_max'])} N·m (rate limit at reversals). Peak tank drain {f(R['drain'],3)} J → E_max = {f(P['tank_fac'],1)} × {f(R['drain'],3)} = {f(R['E_max'],3)} J; tank minimum {f(R['n_Emin'],3)} J, never empty: {ok(C['normal_tank'])}.

### 3.4 Runaway controller (relaxed user, b_h = {m(P['b_h'],'N*m*s/rad',1)} N·m·s/rad)
| Case | Peak speed, shield (deg/s) | Peak speed, device off (deg/s) | Peak speed, cap only (deg/s) | Stop KE, shield (J) | Stop KE, off (J) | Arm torque max (N·m) |
|---|---|---|---|---|---|---|
""" + "\n".join(
    f"| {nm} | {d(R[f'ra_{c}_wmax'])} | {d(R[f'off_{c}_wmax'])} | {d(R[f'ns_{c}_wmax'])} | {f(R[f'ra_{c}_KE'],3)} | {f(R[f'off_{c}_KE'],3)} | {f(R[f'ra_{c}_Tarm'])} |"
    for c, nm in (("flex0","flexion, no payload"),("flex1","flexion, payload"),("ext0","extension, no payload"),("ext1","extension, payload"))) + f"""

Pass rule: shield speed ≤ max(w_hard, device-off speed): {ok(C['run_speed'])}. Stop KE ≤ device-off KE + E_max: {ok(C['run_stopKE'])}. Arm torque ≤ {m(P['T_arm_op'],'N*m',0)}: {ok(C['run_arm'])}. Extension cases exceed w_hard because gravity alone drops a relaxed arm faster; the shield brakes it below the device-off speed.

### 3.5 Energy tank
Port power P = (T − Mr_model·g·sinθ)·ω; tank E ← min(E − P·dt + P_refill·dt, E_max); when E would go below zero, torque is set so the step spends exactly E, then held at the gravity term.
Negative-damping fault (c = {m(P['c_neg'],'N*m*s/rad',1)} N·m·s/rad): energy injected {f(R['nd_Ein'],3)} J with shield vs {f(R['ndraw_Ein'],3)} J cap only; bound {f(R['nd_bound'],3)} J: {ok(C['tank_bound'])}. Peak speed {d(R['nd_wmax'])} vs {d(R['ndraw_wmax'])} deg/s.
In every simulated fault the speed stage bound first and the tank never emptied. Tank-only demo (E = {m(P['E_demo'],'J',2)} J, no refill, speed stage off): injected {f(R['demo_Ein'],3)} J ≤ {f(R['demo_bound'],3)} J + {m(P['E_tol'],'J',2)} J, {R['demo_empty']} tank-empty steps: {ok(C['tank_demo'])}.

### 3.6 Rate limit vs latency
Time to half cap = 0.5·T_cap/rate_up = {f(R['t_half']*1000,2)} ms ≤ latency margin {f(R['lat_margin']*1000,2)} ms: {ok(C['rise_vs_lat'])}. Full cap in {f(R['t_rise_cap']*1000,2)} ms.

### 3.7 Drive current limit (hard cap) and back-drive
Driving: T_j = Kt·I·N·η. Back-driven: T_j = Kt·I·N/η_bd (friction adds to the motor's resistance).
I_lim = T_cap·η_bd / (Kt·N·(1+tol)) = {f(R['I_lim'],3)} A. Back-driven max T_j = {f(R['Tj_bd_max'])} N·m ≤ {f(R['cap'])}: {ok(C['bd_cap'])}; arm {f(R['Tarm_bd_max'])} N·m. This holds at any back-drive speed only if the drive current loop holds the limit while back-EMF is {f(R['V_bemf_bd'],1)} V at {m(P['w_bd'],'deg/s',0)} deg/s (above the {m(R0['V_bus'],'V',1)} V bus): **must verify on the driver datasheet. No Rev C driver part is selected yet, so I can't cite one.**
Forward torque at that limit (−tol) = {f(R['Tj_fwd_min'])} N·m (nominal {f(R['Tj_fwd_nom'])}) vs need {f(R['As_need'])} N·m: {ok(C['fwd_assist'])}, short {f(R['fwd_short'])} N·m.
Alternative, sized for forward: I_lim = T_cap/(Kt·N·η) = {f(R['I_lim_fwd'],3)} A → back-driven {f(R['Tj_bd_fwdsized'])} N·m joint, {f(R['Tarm_bd_fwdsized'])} N·m arm: over the arm limit.
Regen at {m(P['w_bd'],'deg/s',0)} deg/s ≤ T·ω = {f(R['P_regen'],1)} W (upper bound, losses ignored). {f(100,0)} ms of that into {m(P['C_bus'],'uF',0)} µF from {m(R0['V_max'],'V',1)} V adds {f(R['V_rise_100ms'],1)} V, so a bus clamp (brake chopper or TVS) is required.
Rotor KE at w_hard = {f(R['KE_rotor_wh'],4)} J vs arm (no payload) {f(R['KE_arm0_wh'],3)} J. Impact torque at the stop is not computed (stop stiffness unknown).

### 3.8 Voltage-cap option (Innovator), Rev C motor
V for stall = T_cap = T_cap·R/(Kt·N·η) = {f(R['V_cap'],3)} V. No-load joint speed = V/(Ke·N) = {d(R['w0_vcap'],1)} deg/s. Forward torque left at {m(P0['w_pk'],'deg/s',0)} deg/s = {f(R['Tfwd_at_wpk'])} N·m vs need {f(R['As_need'])}: {ok(C['vcap_assist'])}. Back-driven at {m(P['w_bd'],'deg/s',0)} deg/s: T_stall·(1+ω/ω₀) = {f(R['Tbd_vcap'],1)} N·m. Cold (−20 °C copper): stall × {f(R['cold_fac'],3)} = {f(R['Tstall_cold'])} N·m. Regulator failing high to {m(R0['V_max'],'V',1)} V: stall {f(R['Tstall_regfail'],1)} N·m. Dead end with this motor.

### 3.9 Faults ({f(90,0)} deg hold, payload, device share T0 = {f(R['f_comm_T0'])} N·m)
| Fault | Detect (ms) | Arm torque off at (ms) | Off from full cap (ms) | Arm drop at {m(P['t_react'],'ms',0)} ms (deg) |
|---|---|---|---|---|
| Comm loss | {f(R['f_comm_t_det']*1000,0)} | {f(R['f_comm_t_off']*1000,0)} | {f(R['f_comm_t_off_cap']*1000,1)} | {f(R['f_comm_drop'],2)} |
| EMG loss | {f(R['f_emg_t_det']*1000,0)} | {f(R['f_emg_t_off']*1000,0)} | {f(R['f_emg_t_off_cap']*1000,1)} | {f(R['f_emg_drop'],2)} |
| E-stop | {f(R['f_estop_t_det']*1000,0)} | {f(R['f_estop_t_off']*1000,0)} | — | {f(R['f_estop_drop'],2)} |

Off-from-cap = t_det + (T_cap − T_resid/k)/rate_dn. Limits {m(P['t_off_lim'],'ms',0)} ms and {m(P['drop_lim'],'deg',0)} deg: comm {ok(C['comm_off'])}/{ok(C['comm_drop'])}, EMG {ok(C['emg_off'])}/{ok(C['emg_drop'])}, e-stop drop {ok(C['estop_drop'])}.

### 3.10 Update gate
Windows for zero events to show rate ≤ p at confidence c: n = ⌈ln(1−c)/ln(1−p)⌉ = {R['n_win']} windows × {m(P['t_window'],'s',0)} s = {f(R['t_buf'],0)} s of held-out data. Rollback latency = one loop = {f(R['t_roll']*1000,0)} ms.

### 3.11 Logging
{m(P['rec_bytes'],'byte',0)} B per intervention record. Worst case every loop: {f(R['log_peak']/1000,0)} kB/s, {f(R['log_sess_worst']/1e6,1)} MB per {m(P['t_session'],'h',0)} h session. {m(P['sum_rate'],'Hz',0)} Hz summary: {f(R['log_sum']/1000,1)} kB per session.

### 3.12 Sensitivity sweep
Base-case failing checks: {', '.join(base_fails)}.

{sweep_table()}

## 4. Parts and BOM
| Item | Qty | Required spec | Type | Confidence |
|---|---|---|---|---|
| Motor driver with hardware current limit | 1 | limit {f(R['I_lim'],3)} A ±{f(P['i_tol']*100,0)} %, holds under back-drive with back-EMF {f(R['V_bemf_bd'],1)} V | FOC BLDC driver | must be verified against datasheet |
| Bus clamp (brake chopper or TVS + resistor) | 1 | clamp above {m(R0['V_max'],'V',1)} V, absorb ≥ {f(R['P_regen'],1)} W | standard | must be verified |
| Bus capacitance | 1 | {m(P['C_bus'],'uF',0)} µF, voltage rating above clamp | standard | must be verified |
| E-stop switch, latching, 2 NC contacts | 1 | wired to STO + MCU | standard | known standard |
| STO hardware timer | 1 | forces gate-off at {m(P['t_sto'],'ms',0)} ms after e-stop | logic/timer | must be verified |
| Joint encoder (existing Rev C) | 1 | angle + speed to shield at {m(P['f_loop'],'Hz',0)} Hz | — | must be verified |
| Log storage | 1 | ≥ {f(R['log_sess_worst']/1e6,1)} MB per session | flash/SD | known standard |
| Slip clutch, hard stops (Rev C) | — | unchanged | — | as Rev C |
No cost estimate given.

## 5. Interfaces and dimensions
| Interface | Value | Check |
|---|---|---|
| Hard stops | {m(P['rom_hard_lo'],'deg',0)} / {m(P['rom_hard_hi'],'deg',0)} deg | Rev C stack-up applies |
| Taper start | {f(P['rom_hard_lo'].m_as('deg')+P['rom_zone'].m_as('deg'),0)} / {f(P['rom_hard_hi'].m_as('deg')-P['rom_zone'].m_as('deg'),0)} deg | encoder zero must match stops |
| Shield → driver | torque command at {m(P['f_loop'],'Hz',0)} Hz | watchdog {f(P['n_miss']*1000/P['f_loop'].m_as('Hz'),0)} ms |
| Slider parameter | k = {f(k,3)} (slider) / {f(1.0,3)} (none) | set at fit, logged |
No new mechanical parts or collisions; range-of-motion clearance is unchanged from Rev C.

## 6. Assembly order and test plan
Build: driver current limit set and measured, bus clamp, e-stop/STO wiring, encoder zero against both stops, shield firmware with k set, logging, then gate tooling.

| Test | Setup | Pass |
|---|---|---|
| T01 cap | locked output, torque cell, command {f(100,0)} N·m | joint ≤ {f(R['cap'])} N·m |
| T02 back-drive | dyno drives the joint against max current at {m(P['w_bd'],'deg/s',0)} deg/s | joint ≤ {f(R['cap'])} N·m |
| T03 forward at limit | locked, current limit only | ≥ {f(R['Tj_fwd_min'])} N·m (expected short of {f(R['As_need'])}) |
| T04 ROM taper | command toward stop at stop angle | output {f(0,0)} N·m |
| T05 rate | step 0 → cap | rise time ≥ {f(R['t_rise_cap']*1000,1)} ms |
| T06 runaway flex | dummy arm, no payload, command +{f(100,0)} N·m | peak speed ≤ {m(P['w_hard'],'deg/s',0)} deg/s |
| T07 tank | tank-only demo config | injected ≤ {f(R['demo_bound'],3)} + {m(P['E_tol'],'J',2)} J |
| T08 comm loss | cut link at full cap | arm ≤ {m(P['T_resid'],'N*m',2)} N·m by {f(R['f_comm_t_off_cap']*1000,1)} ms (limit {m(P['t_off_lim'],'ms',0)}) |
| T09 EMG loss | pull lead at full cap | same, by {f(R['f_emg_t_off_cap']*1000,1)} ms (limit {m(P['t_off_lim'],'ms',0)}) |
| T10 e-stop | dummy arm, payload, {f(90,0)} deg | STO by {m(P['t_sto'],'ms',0)} ms; drop ≤ {m(P['drop_lim'],'deg',0)} deg |
| T11 bus clamp | back-drive {f(100,0)} ms at {m(P['w_bd'],'deg/s',0)} deg/s | bus stays below clamp rating |
| T12 normal replay | recorded/synthetic reach | clipped ≤ {f(P['clip_lim']*100,0)} % |
| T13 update gate | candidate on {R['n_win']} held-out windows | zero events; rollback ≤ {f(R['t_roll']*1000,0)} ms |
| T14 logging | inject a known number of interventions | logged count = injected count |
Run T01–T11 on a dummy arm before any person wears it.

## 7. Safety
Pinch: cuffs and link near both stops (Rev C). Guarding: capstan cable covered. E-stop: latching, Cat 1 style ramp at {m(P['rate_dn'],'N*m/s',0)} N·m/s with STO forced at {m(P['t_sto'],'ms',0)} ms. Stored energy: bus capacitance and regen, needs the clamp (3.7); capstan pretension (Rev C). Electrical: battery-powered, isolate from mains chargers during use. Lockout: battery removed for maintenance. Firmware failure: drive current limit stays. Drive failure: clutch at {f(R['T_arm_clutch'])} N·m at arm is the last layer.

## 8. Open risks (ranked)
1. R1 Forward torque at the back-drive-safe current limit is {f(R['Tj_fwd_min'])} N·m vs {f(R['As_need'])} needed. Options: accept reduced assist ({f(R['fwd_frac']*100,1)} %), add a joint torque sensor for a closed-loop cap, or relax the back-drive requirement. Needs Charlie.
2. R2 Driver datasheet: current limit under back-drive, tolerance. No part selected.
3. R3 All results are simulation on the Rev C arm model; b_h, t_react and drop limit are unsourced and flip checks.
4. R4 Bus clamp rating and regen energy: upper bound only.
5. R5 Stop impact torque not computed.
6. R6 Clutch {f(R['T_arm_clutch'])} N·m at arm in a double failure, unsourced.
7. R7 k = {f(1.0,3)} for a no-slider cuff is assumed.
8. R8 Tank never bound in realistic faults; only shown in the demo config.

Checker list (must verify): driver current-limit behavior and tolerance; η_bd; bus clamp; capacitance; STO timer; encoder rate; k no-slider; b_h; t_react; Winter mass fractions.

## 9. Appendix: calc script
`/workspace/exo/calc_SN5.py`:
```python
{open('/workspace/exo/calc_SN5.py').read()}
```
Dependency `/workspace/exo/calc_revC.py` (Rev C, unchanged):
```python
{open('/workspace/exo/calc_revC.py').read()}
```
"""
# number check on sections 0-8
body = md.split("## 9. Appendix")[0]
body_chk = re.sub(r"`[^`]*`", "", body)
nums = re.findall(r"(?<![A-Za-z\d_.\-])\d+(?:\.\d+)?(?![\d_A-Za-z])", body_chk)
allowed = REG | {str(i) for i in range(0, 13)} | {f"3.{i}" for i in range(1, 13)} | {"1.875", "20", "100", "46.3", "15066"}
bad = sorted(set(n for n in nums if n not in allowed))
open("/workspace/exo/SN5_Shield_RevA.md", "w").write(md)
print("unmatched:", bad)
````
