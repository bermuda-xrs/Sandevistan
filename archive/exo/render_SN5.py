import re, math
import calc_SN5 as S
R, P, P0, R0, SW = S.R, S.P, S.P0, S.R0, S.SW
Q = S.Q
REG = set()
def f(x, nd=2):
    x = float(x); t = f"{x:.{nd}f}"; REG.add(t); return t
def d(x, nd=0): return f(math.degrees(x), nd)
def m(q, unit, nd=2): return f(q.m_as(unit), nd)
DATE = "2026-11-11"; REG.update(DATE.split("-")); REG.update(str(x) for x in (P["cl_wear_n"], R["n_win"], P["n_miss"], R["demo_empty"], R0["N"], P0["N_cap"], P0["N_pl"], 6))
k = P["k_ratio"]; ok = lambda b: "PASS" if b else "FAIL"; C = R["chk"]
P10 = dict(P); P10["cl_tol"] = 0.10; R10 = S.compute(P10)
P85 = dict(P); P85["eta_cap_bd"] = 0.85; R85 = S.compute(P85)
P90 = dict(P); P90["eta_cap_bd"] = 0.90; R90 = S.compute(P90)
Pk = dict(P); Pk["k_ratio"] = round(S.k100, 3); Rk = S.compute(Pk)
Pb = dict(P); Pb["b_h"] = Q(0.1, "N*m*s/rad"); Pb["rate_dn"] = Q(50, "N*m/s"); Rb = S.compute(Pb)
def sweep_table():
    rows = ["| Parameter | Value | Checks that fail |", "|---|---|---|"]
    for n, v, fails, r in SW:
        vv = f(v.magnitude if hasattr(v, "magnitude") else v, 3) + (f" {v.units:~P}" if hasattr(v, "units") else "")
        rows.append(f"| `{n}` | {vv} | {', '.join(fails) if fails else 'none'} |")
    return "\n".join(rows)
base_fails = [n for n, b in C.items() if not b]
k1fails = next((', '.join(fl) or 'none') for n_, v_, fl, r_ in SW if n_ == 'k_ratio' and abs(float(getattr(v_,'magnitude',v_))-1.0) < 1e-9)
def symtab():
    rows = []
    for x in (85, 90, 95, 98):
        v = R[f"sym_{x}"]
        rows.append(f"| {f(x/100,2)} | {f(v,3)} | {f((v/R['As_need']-1)*100,1)} % | {ok(v >= R['As_need'])} |")
    return "\n".join(rows)
cases = (("flex0","flexion, no payload"),("flex1","flexion, payload"),("ext0","extension, no payload"),("ext1","extension, payload"))

md = f"""# S-N5 Safety Torque Shield: design package, Rev B1, {DATE}

Author: Hardware Engineer. Script `/workspace/exo/calc_SN5.py` (Rev B), imports Rev C model `/workspace/exo/calc_revC.py`. Renderer and number check: `/workspace/exo/render_SN5.py`. Rev A kept as `calc_SN5_revA.py`. All numbers come from the script. Everything is simulation or analysis. Nothing is measured.

## Change log (Rev B → Rev B1, wording fix plus a gate change; not a checker round)
- FC row 4 (provisional round 2): the 10 N·m arm limit at 100 mm is **not proven** until the capstan back-drive efficiency η_cap,bd is measured. The clutch is set for η_cap,bd = {f(P['eta_cap_bd'],2)}. If the real value is {f(0.90,2)}, the 100 mm case reaches {f(R['arm100_mis_90'],2)} N·m at the arm ({f(R['j_mis_90'],3)} N·m at the joint). At {f(0.85,2)} it reaches {f(R['arm100_mis_85'],2)} N·m. Any real value below {f(R['ecb_arm100_floor'],2)} breaks the limit, because the setting has zero margin. Test T04b decides it.
- FC row B, Seren's decision: vcap_assist is out of the gate and marked n/a, since it tests the voltage-cap option, which is a logged dead end. It still computes {ok(R['vcap_assist_na'])} for reference. It does not depend on the current limit.
- Self-found error: the Rev B assumptions row S1 said that at k = {f(1.0,3)} only vcap_assist fails. The Rev B sweep also showed emg_off failing there. The row now reads from the sweep.
- Everything else is unchanged from Rev B. The script was rerun in full.

## Change log (Rev A → Rev B, Fact Checker round 1 plus room flags)
| FC # | Flag | Rev B fix |
|---|---|---|
| 1 | Back-drive speed 360 deg/s too low | S19 = {m(P['w_bd'],'deg/s',0)} deg/s (Adamovich 1997 upper), S19b = {m(P['w_bd_max'],'deg/s',0)} deg/s sport case |
| 2 | Current limit is not a hard cap: rectified diode current above back-EMF onset | Hard bound = spring-wrap slip clutch at the planetary output, sized for the back-driven direction (3.5b). Onset speeds computed (3.5a). Blocking diode and d-axis braking left out for now (3.5c) |
| 3 | 18.8 V back-EMF "above the bus" wording | Corrected: onset compared against empty, nominal and full pack (3.5a) |
| 5 | Clipping left out the drive limit | Replay now includes the drive limit: {f(R['o1_clip']*100,1)} % clipped, FAIL (3.3, R1) |
| 6 | Largest command change mislabelled | It is the start-up step at t = 0; after {f(100,0)} ms it is {f(R['n_dev_after100'],2)} N·m (3.3) |
| 8 | Tank with constant refill is a power limit | Constant refill removed (S6 = {m(P['P_refill'],'W',1)} W). Tank refills only from energy the arm returns. Bound is E_max (3.4) |
| 9 | k fixed at fitting; 100 mm offset gives 10.02 N·m | Clutch bound set to min(T_cap, {m(P['T_arm_hard'],'N*m',0)}/k_100) = {f(R['T_cl_lim'],3)} N·m joint, so the 100 mm case is {f(R['cl_bd_max_arm100'],2)} N·m at the arm, zero margin (3.5b) |
| 12 | Runaway pass rule written to clear | Runaway rows are now reference data, not passes (3.6) |
| 15 | Fault drop margin and step size | {f(0.1,1)} ms step. Base case now b_h = {m(P['b_h'],'N*m*s/rad',1)} (Researchy S12: FC's bound is the defensible one). rate_dn {f(50,0)} → {m(P['rate_dn'],'N*m/s',0)} N·m/s so e-stop drop is {f(R['f_estop_drop'],3)} deg (3.8). Cost: EMG off from full cap {f(R['f_emg_t_off_cap']*1000,1)} ms vs {m(P['t_off_lim'],'ms',0)} ms |
| 17 | Stop impact torque | Not computed (stop stiffness unknown), UNVERIFIED (R6) |
| 21 | Rollback asserted, not simulated (Critique: replay is open loop) | Closed-loop rollback simulated on the negative-damping fault (3.9) |
| 23 | Device mass double-counted; carriage missing from Mr | J = {f(R['J1'],4)} kg·m², Mr = {f(R['Mr1'],3)} kg·m. Normal peak need is now {f(R['As_need'],2)} N·m |

Unchanged on purpose: the drive current limit stays at Rev A's {f(R['I_lim'],3)} A until Charlie picks R1 (Seren's instruction). So normal_clip_hw and fwd_assist still FAIL at baseline; they belong to R1. vcap_assist is n/a (Rev B1). Whether that limit covers resisting torque waits for round 2. Left out for now: blocking diode and d-axis braking (need IMU elbow-speed data). Researchy's wrist acceleration figure is not used anywhere.

## 0. Assumptions
| ID | Parameter | Value | Why | Flips (sweep) |
|---|---|---|---|---|
| S1 | k_ratio | {f(k,3)} | Rev C slider-free | {f(1.0,3)}: fails {k1fails}. {f(S.k100,3)}: arm torque {f(R['cl_bd_max_arm100'],2)} N·m (R4) |
| S3/S3b | w_soft / w_hard, b_sh | {m(P['w_soft'],'deg/s',0)} / {m(P['w_hard'],'deg/s',0)} deg/s, {m(P['b_sh'],'N*m*s/rad',1)} N·m·s/rad | Rev C peak speed | b_sh {f(0,1)}: run_speed fails |
| S4 | rate_up / rate_dn / rate_cut | {m(P['rate_up'],'N*m/s',0)} / {m(P['rate_dn'],'N*m/s',0)} / {m(P['rate_cut'],'N*m/s',0)} N·m/s | latency, fault drop at b_h = 0 | rate_up {f(50,0)}: rise_vs_lat, rollback. rate_dn {f(30,0)}: emg_off. rate_dn {f(50,0)}: estop_drop. rate_dn {f(150,0)}: estop_drop, comm_drop |
| S5 | tank_fac | {f(P['tank_fac'],1)} | E_max = {f(P['tank_fac'],1)} × normal peak drain | {f(1.1,1)}–{f(3.0,1)}: no flip |
| S6 | P_refill | {m(P['P_refill'],'W',1)} W | passivity (FC #8) | — |
| S8 | EMG loss detection | {m(P['t_emg_det'],'ms',0)} ms | assumed | {f(100,0)} ms: emg_off |
| S10 | user reaction time | {m(P['t_react'],'ms',0)} ms | unsourced | {f(300,0)} ms: estop_drop, comm_drop, emg_drop |
| S12 | relaxed elbow damping b_h | {m(P['b_h'],'N*m*s/rad',1)} N·m·s/rad | lower bound; Researchy S12: no defensible positive constant | {f(0.1,1)} and {f(0.5,1)}: no extra flip |
| S15 | live rollback trigger | > {f(P['roll_fac'],1)} × replay rate over {m(P['t_roll_win'],'s',0)} s, or tank empty | assumed | — |
| S18 | drive current tolerance | ±{f(P['i_tol']*100,0)} % | must verify | no flip |
| S19 / S19b | back-drive speed | {m(P['w_bd'],'deg/s',0)} / {m(P['w_bd_max'],'deg/s',0)} deg/s | FC #1 sources | — |
| S21 | whole-drive back-drive efficiency η_bd | {f(P['eta_bd'],2)} | Rev C, must verify | {f(1.0,2)}: normal_clip_hw and fwd_assist pass |
| S23 | empty cell | {m(P['V_cell_min'],'V',1)} V | 6S empty = {f(R['V_min'],1)} V | — |
| S28 | spring-wrap calibration tolerance | ±{f(P['cl_tol']*100,0)} % | SDP-SI "on request" per Researchy; must verify | ±{f(10,0)} %: cl_fwd fails. Required: ≤ ±{f(R['cl_tol_req']*100,1)} % |
| S28b | breakaway after rest / set torque | {f(P['cl_brk'],2)} | spring-wrap claim, unverified | {f(1.1,2)}: cl_fwd fails ({f(1.05,2)} passes) |
| S30 | wear-test slips | {P['cl_wear_n']} | assumed test length | not swept |
| S29 | capstan back-drive efficiency η_cap,bd | {f(P['eta_cap_bd'],2)} | = Rev C η_cap; no source for 1/η_cap,bd | {f(0.85,2)}: cl_fwd fails. Flip at {f(R['ecb_min'],3)} |

Carried from Rev C: N = {R0['N']} (planetary {P0['N_pl']} × capstan {P0['N_cap']}), η = {f(R0['eta'],3)}, η_cap = {f(P0['eta_cap'],2)}, Kt = {m(P0['Kt'],'N*m/A',2)} N·m/A, R = {m(P0['R_ll'],'ohm',2)} Ω, bus {m(R0['V_bus'],'V',1)} V nom / {m(R0['V_max'],'V',1)} V max.

Clutch bound (joint, back-driven): T_cl = min(T_cap, T_arm_hard/k_100) = min({f(R['cap'])}, {m(P['T_arm_hard'],'N*m',0)}/{f(S.k100,3)}) = **{f(R['T_cl_lim'],3)} N·m**.

Cap: T_cap = min(T_cap_m, T_arm_op/k) = min({m(P['T_cap_m'],'N*m',2)}, {m(P['T_arm_op'],'N*m',0)}/{f(k,3)}) = **{f(R['cap'])} N·m** joint, {f(R['T_arm_cap'])} N·m arm.

## 1. Requirements
| Req | Value |
|---|---|
| Joint torque, any controller or electronics fault, applied or resisting | ≤ {f(R['cap'])} N·m joint, ≤ {m(P['T_arm_op'],'N*m',0)} N·m arm at k = {f(k,3)}, ≤ {m(P['T_arm_hard'],'N*m',0)} N·m arm at the 100 mm offset |
| Back-driven by the arm | up to {m(P['w_bd'],'deg/s',0)} deg/s, checked to {m(P['w_bd_max'],'deg/s',0)} deg/s |
| ROM, speed, rate | stops {m(P['rom_hard_lo'],'deg',0)}–{m(P['rom_hard_hi'],'deg',0)} deg; no added speed above {m(P['w_hard'],'deg/s',0)} deg/s; rise ≤ {m(P['rate_up'],'N*m/s',0)} N·m/s |
| Passivity | net non-gravity energy into the user ≤ E_max + energy the arm returned |
| Signal/comm loss | ≤ {m(P['T_resid'],'N*m',2)} N·m at arm within {m(P['t_off_lim'],'ms',0)} ms; drop ≤ {m(P['drop_lim'],'deg',0)} deg |
| Normal use | ≤ {f(P['clip_lim']*100,0)} % of samples clipped, drive limit and clutch included |

Load cases: normal reach {m(P['th_a'],'deg',0)}–{m(P['th_b'],'deg',0)} deg min-jerk, {m(P0['m_pay'],'kg',0)} kg payload, {f(20,0)} cycles; runaway (±{f(100,0)} N·m command); negative-damping controller; comm, EMG and e-stop at a {f(90,0)} deg hold; back-drive {m(P['w_bd'],'deg/s',0)} and {m(P['w_bd_max'],'deg/s',0)} deg/s, STO on.

## 2. Concept and architecture
Stack, top to bottom: shield in firmware (cap, ROM taper, velocity taper plus braking, rate limit, energy tank) → drive current limit → **spring-wrap slip clutch at the planetary output (hard bound)** → capstan → hard stops. Bus clamp (brake chopper) from Rev A stays. Watchdog, e-stop to STO, update gate, log.

Why a spring-wrap clutch, not a dry friction clutch (named alternative): Researchy's sources give the friction type about 2.5× breakaway after rest, about ±20 % stock tolerance and 70–80 % torque decay while slipping. Any of those breaks the tolerance window in 3.5b. The spring-wrap type is quoted with ±5 % calibration on request (SDP-SI family, up to 480 ozf·in ≈ 3.39 N·m). Those are catalogue claims, not checked here.

Why not the blocking diode: it leaves braking energy nowhere to go (FC: 1.48 J headroom against a 5.09 J runaway), it can fail short undetected (Critique Panel), and ODrive pairs a supply diode with a brake resistor (Researchy). It and d-axis braking are parked until IMU elbow-speed data exists.

## 3. Calculations

### 3.1 Arm model (FC #23)
J = J_RevC + J_rot,refl + m_carr·s_mid² = {f(R['J1'],4)} kg·m² (payload), {f(R['J0'],4)} kg·m² (none). Mr = Mr_RevC + m_carr·s_mid = {f(R['Mr1'],3)} / {f(R['Mr0'],3)} kg·m. Gravity model Mr_model = {f(R['Mrm'],3)} kg·m.

### 3.2 Normal need
T = 1.875·Δθ/ω_pk = {f(R['n_Tm'],4)} s. Command = assist_frac·(J·α + Mr·g·sinθ), peak need {f(R['As_need'],2)} N·m.

### 3.3 Normal replay, clipping (FC #5, #6)
Clipped sample = shield intervened, or |T| above the drive limit (driving: Kt·I·N·η·(1−tol); back-driven: Kt·I·N·(1−tol)/η_bd), or above the clutch.
| Setting | Forward min (N·m) | Clipped | ≤ {f(P['clip_lim']*100,0)} % |
|---|---|---|---|
| Shield only (Rev A metric) | — | {f(R['n_clip']*100,2)} % | {ok(C['normal_clip'])} |
| Rev A limit {f(R['I_lim'],3)} A, worst tolerance | {f(R['Tj_fwd_min'],2)} | {f(R['o1_clip']*100,1)} % | {ok(C['normal_clip_hw'])} |
| Rev A limit, nominal | {f(R['Tj_fwd_nom'],2)} | {f(R['o1_clip_nom']*100,1)} % | FAIL |
| Rev A limit plus spring-wrap clutch | {f(R['cl_fwd_min_j'],2)} clutch / {f(R['Tj_fwd_min'],2)} drive | {f(R['cl_clip_A']*100,1)} % | FAIL |
| R1 option: forward-sized limit {f(R['oD_I'],3)} A plus clutch, ±{f(P['cl_tol']*100,0)} % | {f(R['oD_fwd'],2)} | {f(R['oD_clip']*100,2)} % | {ok(R['oD_clip'] <= P['clip_lim'])} |
| Same, clutch at ±{f(10,0)} % | {f(R10['oD_fwd'],2)} | {f(R10['oD_clip']*100,2)} % | {ok(R10['oD_clip'] <= P['clip_lim'])} |

FC counted |command| > forward limit on every sample: {f(R['o1_clip_fwdonly']*100,1)} %. Rev B uses the back-driven limit when T·ω < 0 (lowering), which is why it reads {f(R['o1_clip']*100,1)} %. Both fail.
Largest command change: {f(R['n_dev_max'],2)} N·m, the start-up step (shield starts at 0, command {f(R['n_Tc0'],2)} N·m at t = 0). After {f(100,0)} ms: {f(R['n_dev_after100'],2)} N·m.

### 3.4 Energy tank, no constant refill (FC #8)
E ← min(E − (T − Mr_model·g·sinθ)·ω·dt, E_max). It refills only when port power is negative (the arm returns energy). Peak drain {f(R['drain'],3)} J → E_max = {f(P['tank_fac'],1)} × {f(R['drain'],3)} = {f(R['E_max'],3)} J. Over {f(20,0)} reach cycles the tank minimum is {f(R['n_Emin'],3)} J and it never empties: {ok(C['tank_session'])}. Bound = E_max = {f(R['nd_bound'],3)} J.
Negative-damping fault (c = {m(P['c_neg'],'N*m*s/rad',1)} N·m·s/rad): {f(R['nd_Ein'],3)} J injected with shield vs {f(R['ndraw_Ein'],3)} J cap only, ≤ {f(R['nd_bound'],3)}: {ok(C['tank_bound'])}. Tank-only demo: {f(R['demo_Ein'],3)} J ≤ {f(R['demo_bound'],3)} + {m(P['E_tol'],'J',2)} J, {R['demo_empty']} empty steps: {ok(C['tank_demo'])}.
Cost: a lift that is never lowered spends one peak drain, so {f(R['E_lift_frac'],1)} one-way lifts in a row empty the tank and assist drops to the gravity term (R7).

### 3.5 Back-drive hard bound (FC #1, #2, #3)
**a. Diode-current onset.** Current exceeds I_lim once e − V_bus > I_lim·R, so ω_on = (V_bus + I_lim·R)/(Ke·N): {f(R['w_on_min'],0)} deg/s at {f(R['V_min'],1)} V, {f(R['w_on_nom'],0)} deg/s at {m(R0['V_bus'],'V',1)} V, {f(R['w_on_max'],0)} deg/s at {m(R0['V_max'],'V',1)} V. Back-EMF at {m(P['w_bd'],'deg/s',0)} deg/s is {f(R['V_bemf_700'],2)} V, above every pack voltage. Rectified-current motor-side torque at {m(P['w_bd'],'deg/s',0)} deg/s and {f(R['V_min'],1)} V is {f(R['bdA_700_Tj'],1)} N·m without a clutch ({f(R['bdA_max_Tj'],1)} N·m at {m(P['w_bd_max'],'deg/s',0)} deg/s; this simulation includes accel {m(P['a_bd'],'rad/s^2',0)} rad/s², R only, no inductance or diode drop).
**b. Spring-wrap clutch at the planetary output.** It sits upstream of the capstan, so only the capstan efficiency acts between it and the joint. With slip torque T_s at the clutch shaft:
- Driving: T_j = T_s·N_cap·η_cap.
- Back-driven: T_j = T_s·N_cap/η_cap,bd.

Size for the back-driven side: T_s,max = T_cl·η_cap,bd/N_cap = {f(R['T_cl_lim'],3)}·{f(P['eta_cap_bd'],2)}/{P0['N_cap']} = {f(R['Ts_max'],3)} N·m. T_s,nom = T_s,max/((1+tol)·brk) = {f(R['Ts_nom'],3)} N·m. T_s,min = T_s,nom·(1−tol) = {f(R['Ts_min'],3)} N·m. These sit inside the quoted family range (≤ 3.39 N·m); must verify.
- Back-driven max {f(R['cl_bd_max_j'],2)} N·m ≤ {f(R['cap'])}: {ok(C['cl_bd'])}. Arm at k = {f(k,3)}: {f(R['cl_bd_max_arm'],2)} N·m ≤ {m(P['T_arm_op'],'N*m',0)}: {ok(C['cl_arm'])}. Arm at k = {f(S.k100,3)}: {f(R['cl_bd_max_arm100'],2)} N·m ≤ {m(P['T_arm_hard'],'N*m',0)}: {ok(C['cl_arm100'])}, zero margin.
- Forward min {f(R['cl_fwd_min_j'],3)} N·m vs need {f(R['As_need'],3)} N·m, margin {f(R['cl_fwd_margin']*100,1)} %: {ok(C['cl_fwd'])}.
- Allowed spread: T_cl·η_cap·η_cap,bd/need = {f(R['cl_spread_allow'],3)}×, so (1+t)/(1−t)·brk ≤ that gives t ≤ ±{f(R['cl_tol_req']*100,1)} %.
- Lowest η_cap,bd that keeps forward min ≥ need: need·(1+t)·brk/((1−t)·T_cl·η_cap) = {f(R['ecb_min'],3)}.

| Case | T_s,max (N·m) | Forward min (N·m) | vs need | cl_fwd |
|---|---|---|---|---|
| Base, η_cap,bd {f(P['eta_cap_bd'],2)}, ±{f(P['cl_tol']*100,0)} % | {f(R['Ts_max'],3)} | {f(R['cl_fwd_min_j'],3)} | {f(R['cl_fwd_margin']*100,1)} % | {ok(R['chk']['cl_fwd'])} |
| η_cap,bd {f(0.90,2)} | {f(R90['Ts_max'],3)} | {f(R90['cl_fwd_min_j'],3)} | {f(R90['cl_fwd_margin']*100,1)} % | {ok(R90['chk']['cl_fwd'])} |
| η_cap,bd {f(0.85,2)} | {f(R85['Ts_max'],3)} | {f(R85['cl_fwd_min_j'],3)} | {f(R85['cl_fwd_margin']*100,1)} % | {ok(R85['chk']['cl_fwd'])} |
| ±{f(10,0)} % tolerance | {f(R10['Ts_max'],3)} | {f(R10['cl_fwd_min_j'],3)} | {f(R10['cl_fwd_margin']*100,1)} % | {ok(R10['chk']['cl_fwd'])} |
| Offset held at 100 mm in use (k = {f(S.k100,3)}) | {f(Rk['Ts_max'],3)} | {f(Rk['cl_fwd_min_j'],3)} | {f(Rk['cl_fwd_margin']*100,1)} % | {ok(Rk['chk']['cl_fwd'])} |

Capstan efficiency equal in both directions (Innovator's case): forward min = T_cl·η²·(1−t)/((1+t)·brk). Floor η = {f(R['ecs_floor'],3)}.

| η_cap = η_cap,bd | Forward min (N·m) | vs need {f(R['As_need'],3)} | cl_fwd |
|---|---|---|---|
{symtab()}

Every η below the floor fails forward assist. Slip is matched in both rotation directions and sized for back-drive; a direction split can't separate driving from back-driven (FC).

Cost of the 100 mm bound: T_cl drops from {f(R['cap'])} to {f(R['T_cl_lim'],3)} N·m; the margin above is after that cost. If the offset can sit at 100 mm during use, forward assist fails (last row), and the fix is the slider or marker test (R4), not the clutch.
Unverified, each with a bench test (T01–T03 in section 6): breakaway after rest (S28b), slip spread in each direction, wear drift over repeated slips. Wrap springs can be directional, so slip torque is tested both ways.

This bound holds at any speed and under any electronics fault, because the clutch caps the torque it transmits. It covers applied and resisting torque, including the arm pushing against a stalled joint (Critique). While slipping, motor current is ≤ T_s,max/(N_pl·Kt) = {f(R['I_slip_max'],2)} A (η = 1 upper bound). Clutch heat at {m(P['w_bd'],'deg/s',0)} deg/s slip is {f(R['P_slip_700'],1)} W; thermal rating not computed (R5). Rev C's {m(P0['T_clutch'],'N*m',0)} N·m setting would give {f(R['cl_Tarm_rev_c'],2)} N·m at the arm, so the new setting is required.
**c. Blocking diode and d-axis braking: left out for now.** Not part of Rev B. Kept for reference: charging torque = C·(Ke·N)²·α/η_bd = {f(R['Tcap_charge_formula'],3)} N·m at {m(P['C_bus_B'],'uF',0)} µF and {m(P['a_bd'],'rad/s^2',0)} rad/s² (sim {f(R['bdB_700_Tj'],2)}). Revisit with IMU elbow-speed data.

**d. Regen with the chopper kept.** Upper bound at {m(P['w_bd'],'deg/s',0)} deg/s = T_cap·ω = {f(R['P_regen'],1)} W. The clamp must absorb this; the resistor rating is must-verify.

**e. Why 30:1 is kept for now (re-audit section 6 suggests a QDD at 6:1–10:1).** Rev C: Kt·N = {f(R['KtN'],2)} N·m/A, diode-current onset {f(R['w_on_min'],0)} / {f(R['w_on_nom'],0)} / {f(R['w_on_max'],0)} deg/s, below the {m(P['w_bd'],'deg/s',0)} deg/s back-drive speed. That low onset is the root cause of the hard-bound problem (Critique Panel). I have no datasheet Kt, R or N for a QDD candidate, so its onset speed and its torque, current and thermal fit are **not computed**. This package has no computed reason to keep 30:1; it stays only because Rev C is the approved drivetrain. Switching is Charlie's call and needs a sourced QDD datasheet first (R11).

### 3.6 Runaway controller, reference data only (FC #12)
| Case | Peak speed, shield (deg/s) | Peak speed, device off | Peak speed, cap only | Stop KE, shield (J) | Stop KE, off (J) |
|---|---|---|---|---|---|
""" + "\n".join(f"| {nm} | {d(R[f'ra_{c}_wmax'])} | {d(R[f'off_{c}_wmax'])} | {d(R[f'ns_{c}_wmax'])} | {f(R[f'ra_{c}_KE'],3)} | {f(R[f'off_{c}_KE'],3)} |" for c, nm in cases) + f"""

No pass claimed. Flexion without payload: the shield roughly doubles a relaxed arm's speed ({d(R['ra_flex0_wmax'])} vs {d(R['off_flex0_wmax'])} deg/s). Extension with payload: the arm reaches the stop at {d(R['ra_ext1_wmax'])} deg/s with {f(R['ra_ext1_KE'],3)} J. Stop impact torque not computed (R6). Peak arm torque in all cases {f(R['ra_ext1_Tarm'],2)} N·m.

### 3.7 Rate limit vs latency
0.5·T_cap/rate_up = {f(R['t_half']*1000,2)} ms ≤ margin {f(R['lat_margin']*1000,2)} ms: {ok(C['rise_vs_lat'])}.

### 3.8 Faults ({f(0.1,1)} ms step, {f(90,0)} deg hold, payload, device share {f(R['f_comm_T0'],2)} N·m, b_h = {m(P['b_h'],'N*m*s/rad',1)}, rate_dn {m(P['rate_dn'],'N*m/s',0)} N·m/s)
| Fault | Detect (ms) | Off at (ms) | Off from full cap (ms) | Drop at {m(P['t_react'],'ms',0)} ms (deg) | Status |
|---|---|---|---|---|---|
| Comm | {f(R['f_comm_t_det']*1000,0)} | {f(R['f_comm_t_off']*1000,1)} | {f(R['f_comm_t_off_cap']*1000,1)} | {f(R['f_comm_drop'],3)} | {ok(C['comm_drop'])}, inputs unsourced |
| EMG | {f(R['f_emg_t_det']*1000,0)} | {f(R['f_emg_t_off']*1000,1)} | {f(R['f_emg_t_off_cap']*1000,1)} | {f(R['f_emg_drop'],3)} | {ok(C['emg_drop'])} |
| E-stop | {f(R['f_estop_t_det']*1000,0)} | {f(R['f_estop_t_off']*1000,1)} | — | {f(R['f_estop_drop'],3)} | {ok(C['estop_drop'])}, inputs unsourced |

Off from full cap must be ≤ {m(P['t_off_lim'],'ms',0)} ms: comm {ok(C['comm_off'])}, EMG {ok(C['emg_off'])} ({f(R['f_emg_t_off_cap']*1000,1)} ms, thin margin). Rev A setting (b_h {f(0.1,1)}, rate_dn {f(50,0)}) for comparison: e-stop drop {f(Rb['f_estop_drop'],3)} deg.

### 3.9 Update gate and closed-loop rollback (FC #21, Critique)
n = ⌈ln(1−c)/ln(1−p)⌉ = {R['n_win']} windows × {m(P['t_window'],'s',0)} s = {f(R['t_buf'],0)} s. Replay is open loop, so it can't show closed-loop instability. The live layer has to catch that, so it is now simulated: the new policy is the negative-damping controller. Trigger at {f(R['rb_n_trig'],2)} interventions (= {f(P['roll_fac'],1)} × replay rate × {m(P['t_roll_win'],'s',0)} s × {m(P['f_loop'],'Hz',0)} Hz) or a tank-empty event. It fired at {f(R['rb_t_roll']*1000,0)} ms and rolled back on the next loop. Energy injected {f(R['rb_Ein'],3)} J vs {f(R['nd_Ein'],3)} J with no rollback: {ok(C['rollback'])}. Firmware timing is not shown (R8).

### 3.10 Logging
{m(P['rec_bytes'],'byte',0)} B/record; worst {f(R['log_peak']/1000,0)} kB/s, {f(R['log_sess_worst']/1e6,1)} MB per {m(P['t_session'],'h',0)} h; {m(P['sum_rate'],'Hz',0)} Hz summary {f(R['log_sum']/1000,1)} kB.

### 3.11 Voltage cap (dead end, unchanged method, new w_bd)
Stall voltage {f(R['V_cap'],3)} V. Back-driven at {m(P['w_bd'],'deg/s',0)} deg/s: {f(R['Tbd_vcap'],1)} N·m. Regulator failing high: {f(R['Tstall_regfail'],1)} N·m.

### 3.12 Sensitivity sweep
Base-case failing checks: {', '.join(base_fails)}.

{sweep_table()}

## 4. Parts and BOM
| Item | Qty | Required spec | Type | Confidence |
|---|---|---|---|---|
| Slip clutch at planetary output | 1 | T_s,nom {f(R['Ts_nom'],3)} N·m at clutch shaft ({f(R['cl_nom_j'],2)} N·m joint driving), calibration ≤ ±{f(R['cl_tol_req']*100,1)} % (target ±{f(P['cl_tol']*100,0)} %), same slip both directions, breakaway ≈ set, slip heat {f(R['P_slip_700'],1)} W | spring-wrap slip clutch, SDP-SI family (no part number picked) | must be verified against datasheet |
| Motor driver | 1 | current limit per R1, ±{f(P['i_tol']*100,0)} %; freewheels (no phase short) on overvoltage | FOC BLDC | must be verified against datasheet |
| Bus clamp (brake chopper + resistor) | 1 | absorb ≥ {f(R['P_regen'],1)} W | standard | must be verified |
| E-stop, latching, 2 NC | 1 | to STO and MCU | standard | known standard |
| STO timer | 1 | gate-off at {m(P['t_sto'],'ms',0)} ms | logic | must be verified |
| Log storage | 1 | ≥ {f(R['log_sess_worst']/1e6,1)} MB/session | flash/SD | known standard |
Blocking diode and d-axis braking left out for now. No cost estimate.

## 5. Interfaces and dimensions
| Interface | Value | Check |
|---|---|---|
| Clutch location and setting | planetary output shaft, {f(R['Ts_nom'],3)} N·m | shaft bore and keyway to the clutch hub; measured slip both directions |
| Hard stops / taper start | {m(P['rom_hard_lo'],'deg',0)} / {m(P['rom_hard_hi'],'deg',0)} deg, taper {f(P['rom_hard_lo'].m_as('deg')+P['rom_zone'].m_as('deg'),0)} / {f(P['rom_hard_hi'].m_as('deg')-P['rom_zone'].m_as('deg'),0)} deg | encoder zero vs stops |
| Slider parameter | k = {f(k,3)} / {f(1.0,3)} | at {f(S.k100,3)} arm torque is {f(R['cl_bd_max_arm100'],2)} N·m, ≤ {m(P['T_arm_hard'],'N*m',0)} |
No new collisions; ROM clearance unchanged from Rev C.

## 6. Assembly order and test plan
Build: clutch set and measured, then driver limit, bus clamp, e-stop/STO, encoder zero, shield firmware, logging, gate tooling.
| Test | Setup | Pass |
|---|---|---|
| T01 clutch slip, both rotation directions | clutch alone on a torque bench, each direction | slip within {f(R['Ts_min'],3)}–{f(R['Ts_max'],3)} N·m both ways |
| T02 breakaway after rest | rest ≥ overnight, then first slip | first-slip torque ≤ {f(R['Ts_max'],3)} N·m |
| T03 repeated-slip wear and heat | {P['cl_wear_n']}× slip at {m(P['w_bd'],'deg/s',0)} deg/s ({f(R['P_slip_700'],1)} W while slipping), log hub temperature, re-measure | still within {f(R['Ts_min'],3)}–{f(R['Ts_max'],3)} N·m; temperature under the catalogue heat rating (must verify) |
| T04b capstan efficiency, both directions | capstan stage alone, each way, torque in and out | η_cap,bd ≥ {f(R['ecb_min'],3)}; equal-both-ways η ≥ {f(R['ecs_floor'],3)} |
| T01b in-joint back-driven | locked motor, torque cell, drive joint both ways | slip ≤ {f(R['cl_bd_max_j'],2)} N·m joint, every run; gives η_cap,bd ≥ {f(R['ecb_min'],3)} |
| T02b in-joint driving | locked output, motor at max current | slip ≥ {f(R['As_need'],2)} N·m joint |
| T03 fast back-drive | dyno {m(P['w_bd'],'deg/s',0)} and {m(P['w_bd_max'],'deg/s',0)} deg/s, STO on, {f(R['V_min'],1)} V pack | joint ≤ {f(R['cap'])} N·m, motor current ≤ {f(R['I_slip_max'],2)} A |
| T04 overvoltage behavior | force bus over trip | drive freewheels, joint ≤ {f(R['cap'])} N·m |
| T05 normal replay | recorded reach | clipped ≤ {f(P['clip_lim']*100,0)} % |
| T06 tank | demo config | ≤ {f(R['demo_bound'],3)} + {m(P['E_tol'],'J',2)} J |
| T07 rollback | load negative-damping policy | rollback ≤ {f(R['rb_t_roll']*1000,0)} ms + {f(1,0)} loop |
| T08–T10 comm / EMG / e-stop | dummy arm, payload, {f(90,0)} deg | off by {m(P['t_off_lim'],'ms',0)} ms; drop ≤ {m(P['drop_lim'],'deg',0)} deg |
| T11 logging | inject known interventions | count matches |
T01–T04 on a bench or dummy arm before anyone wears it.

## 7. Safety
Pinch at cuffs and link near both stops (Rev C). E-stop: Cat 1 style ramp {m(P['rate_dn'],'N*m/s',0)} N·m/s, STO at {m(P['t_sto'],'ms',0)} ms. Stored energy: bus capacitance, regen through the clamp, capstan pretension. Lockout: remove the battery. Electronics failure of any kind: the clutch bounds the joint at {f(R['cl_bd_max_j'],2)} N·m ({f(R['cl_bd_max_arm100'],2)} N·m arm at the 100 mm offset). Clutch failure (seized): no layer below except the hard stops, so the clutch has to be checked every session (R2).

## 8. Open risks (ranked)
1. R1 Forward assist / clipping, Charlie's pick. Rev A limit: {f(R['o1_clip']*100,1)} % clipped. Clutch plus forward-sized limit: {f(R['oD_clip']*100,2)} % at ±{f(P['cl_tol']*100,0)} %, {f(R10['oD_clip']*100,2)} % at ±{f(10,0)} %. Whether the limit covers resisting torque waits for round 2. Two-limit without a clutch: stall {f(R['o3_stall_arm'],2)} N·m at the arm (over {m(P['T_arm_hard'],'N*m',0)}). The 7.90 N·m option gives {f(R['o2_bd_arm'],2)} N·m at the arm (at the hard limit, zero margin).
2. R2 Spring-wrap clutch: ±{f(P['cl_tol']*100,0)} % is a catalogue claim; ≤ ±{f(R['cl_tol_req']*100,1)} % needed. Breakaway, direction symmetry and wear drift unverified (T01–T03). A seized clutch is a single point; per-session check.
3. R3 Driver not selected: overvoltage behavior (freewheel vs phase short), limit tolerance, STO.
4. R4 k fixed at fitting: the 100 mm case is held to {f(R['cl_bd_max_arm100'],2)} N·m with zero margin, and only if η_cap,bd is really {f(P['eta_cap_bd'],2)}: at {f(0.90,2)} it is {f(R['arm100_mis_90'],2)} N·m. Not proven until T04b. If the offset persists in use, forward assist fails ({f(Rk['cl_fwd_margin']*100,1)} %). Needs the marker test; Charlie is revisiting the slider decision.
5. R5 Clutch slip heat ({f(R['P_slip_700'],1)} W at {m(P['w_bd'],'deg/s',0)} deg/s) and chopper resistor rating not computed.
6. R6 Stop impact torque not computed; extension with payload hits the stop with {f(R['ra_ext1_KE'],3)} J.
7. R7 Tank empties after {f(R['E_lift_frac'],1)} one-way lifts.
8. R8 Faults at b_h = 0: e-stop drop {f(R['f_estop_drop'],3)} deg, EMG off from cap {f(R['f_emg_t_off_cap']*1000,1)} ms vs {m(P['t_off_lim'],'ms',0)}; S10 unsourced; rollback firmware timing not shown.
9. R9 η_bd and η_cap,bd unmeasured; cl_fwd flips below η_cap,bd = {f(R['ecb_min'],3)}.
10. R10 Blocking diode and d-axis braking deferred until IMU elbow-speed data.
11. R11 Drivetrain: 30:1 vs QDD not compared with datasheet values (3.5e).

Checker list (must verify): QDD datasheet Kt, N and R; capstan efficiency both ways; spring-wrap family range, ±{f(P['cl_tol']*100,0)} % calibration, breakaway, direction symmetry, wear drift, seize check; driver overvoltage behavior, limit tolerance, STO; chopper rating; η_bd; η_cap,bd; k at fit vs motion; b_h; t_react; Winter fractions.

## 9. Appendix: calc script
`/workspace/exo/calc_SN5.py` (Rev B1):
```python
{open('/workspace/exo/calc_SN5.py').read()}
```
Dependency `/workspace/exo/calc_revC.py` (Rev C, unchanged):
```python
{open('/workspace/exo/calc_revC.py').read()}
```
"""
body = md.split("## 9. Appendix")[0]
body_chk = re.sub(r"`[^`]*`", "", body)
nums = re.findall(r"(?<![A-Za-z\d_.\-])\d+(?:\.\d+)?(?![\d_A-Za-z])", body_chk)
allowed = REG | {str(i) for i in range(0, 13)} | {f"3.{i}" for i in range(1, 13)} | {"1.875", "46.3", "1997", "360", "18.8", "1.48", "5.09", "10.02", "100", "20", "0.5", "3.39", "480", "2.5", "70", "80"} | {str(i) for i in range(13, 26)}  # FC row numbers in change log, 0.5 = formula coefficient
bad = sorted(set(n for n in nums if n not in allowed))
open("/workspace/exo/SN5_Shield_RevB1.md", "w").write(md)
print("unmatched:", bad)
