"""Render SN5_DailyLiving_Package_RevB.md from SN5_DailyLiving_RevB_out.json only (no numbers typed by hand)."""
import json
from pathlib import Path
ROOT = Path("/workspace/exo")

def build():
    O = json.loads((ROOT / "SN5_DailyLiving_RevB_out.json").read_text())
    R, P, XC, S, M = O["R"], O["P"], O["XC"], O["SOLVE"], O["meta"]
    C = R["chk"]; SW = O["sweeps"]
    def v(k): x = P[k]; return x["v"] if isinstance(x, dict) else x
    def f(x, d=3): return f"{x:.{d}f}"
    def pf(b): return "PASS" if b else "FAIL"
    st, al, alt = R["shaft"]["steel"], R["shaft"]["al"], R["shaft"]["al_typ"]
    L = []; A = L.append
    A(f"# {M['name']} — Rev {M['rev']} — {M['date']}")
    A("")
    D = O["DEFS"]; AN = O["ANTH"]; Dh, Dn, Df = D["human"], D["no_rotor"], D["full"]; C8 = R["chk8"]
    A(f"S-N5 sizing for the daily-living target. Text only, bench only (no human trials). Author: {M['author']}. Status: **not verified**; for Fact Checker Bot round 2 of 3 (Rev A round 1: PASS WITH UNVERIFIED ITEMS). "
      f"Every number below is rendered from `SN5_DailyLiving_RevB_out.json`, written by `calc_SN5_DailyLiving_RevB.py`. No parts, models or part numbers: required specs only.")
    A("")
    A("**Change log, Rev A → Rev B (Fact Checker round-1 row # → what changed)**")
    A("")
    A("| FC # | change |")
    A("|---|---|")
    A(f"| decision | Charlie (2026-12-03): the v1 cuff torque cap is {f(v('T_cap'),0)} N·m, governing for every verdict below. It is a decision, not a sourced limit. The {f(v('T_ref8'),0)} N·m figure stays only as a reference comparison and is not in the pass count. |")
    A(f"| 8 | Felt need reported under three assist definitions side by side, no pick (Charlie's call): human-only {f(Dh['need'])}, without rotor {f(Dn['need'])}, device + rotor {f(Df['need'])} N·m (§1, §3.1). The {f(v('T_ref8'),0)} N·m reference verdict depends on the definition. |")
    A(f"| 9 | Rotor inertia removed from the felt need (the motor carries it): {f(Dn['need'])} N·m, margin to {f(v('T_ref8'),0)} N·m {f(Dn['ref8_margin'])}. The old {f(Df['need'])} N·m is kept as a labeled alternative and as the conservative sizing basis. |")
    A(f"| 10 | Anthropometry sensitivity added (§3.1): de Leva, payload offset ± {f(v('d_off')*100,0)} cm, forearm length ± {f(v('d_off')*100,0)} cm. The spread is wider than the {f(v('T_ref8'),0)} N·m margin; the {f(v('T_cap'),0)} N·m margin is not flipped by it. |")
    A(f"| 15 | Allowed span now also shows the back-driven term: {f(R['span_bd_ref8'],4)} ({f(v('T_ref8'),0)}) / {f(R['span_bd_peak'],4)} ({f(v('T_cap'),0)}) next to {f(R['span_allow_ref8'],4)} / {f(R['span_allow_peak'],4)} (§3.5). |")
    A(f"| 17 | Per-k limiter sensitivity to lever error added: allowed Δk {f(R['dk_allow_klo'],4)} at k = {f(v('k_lo'),1)}, {f(R['dk_allow_khi'],4)} at k_hi; Δk {f(R['dk_FC'],4)} gives {f(R['felt_dkFC_klo'],3)} N·m (§3.5). Lever accuracy is a must-be-verified requirement (§8). |")
    A(f"| 18 | Firmware joint cap {f(v('T_cap'),0)}/k exceeds the {f(v('T_clamp'))} N·m joint clamp for every k below {f(R['fw_k_over_clamp'],4)} ({f(R['fw_ref8_k_over_clamp'],4)} for the {f(v('T_ref8'),0)}/k variant) (§3.3, §3.6). |")
    A(f"| 22 | Steel yield labeled UNVERIFIED (must be verified against datasheet); SF margin {f(st['SF_margin'],4)} is within rounding of the limit (§3.7). |")
    A(f"| 23 | Aluminium on the {f(v('Sy_al'),0)} MPa minimum-yield basis (the value FC cites for 6061-T6; UNVERIFIED by me): required Ø {f(al['d_req'],3)} mm, SF {f(al['SF_car'],3)} at the carried Ø {f(al['d_car'],0)} mm = FAIL. The {f(v('Sy_al_typ'),0)} MPa typical value is kept as an alternative. Check count is now {O['n_pass']} of {O['n_chk']} (§3.7). |")
    A("| 24 | 'Shafts pass' removed from the headline: torsion only; bending and fatigue not computed. |")
    A("| 25 | Lever stack relabeled 'not independent' with what it does and does not cover (§5). |")
    A(f"| 28 | Mass check relabeled: the {f(v('m_arm_lim'),1)} kg limit is an unsourced placeholder and the larger limiter and shaft are not in the sum; both added to §8 (§4). |")
    A(f"| 29 | Cuff force shown at the {f(v('e_axis'),0)} mm placeholder lever arm and at the {f(R['s_stop'],1)} mm rail stop; cuff pressure computed against an area assumption (§3.9). The caps stay unsourced. |")
    A("| #26, #31 | Stay not computed / UNVERIFIABLE (clearance carried from Rev C; STO, T11, guarding, drift 0–40 °C, 0 °C pack). Listed in §8 and the handoff checklist. |")
    A("")
    A("**Headline (read this first)**")
    A("")
    A(f"- Governing cap: **{f(v('T_cap'),0)} N·m** at the {f(v('e_axis'),0)} mm placeholder axis (Charlie's decision; unsourced placeholder). The arm-side need is **{f(Dh['need'])} / {f(Dn['need'])} / {f(Df['need'])} N·m** (human-only / without rotor / device + rotor; Charlie picks the definition). Against {f(v('T_cap'),0)} N·m it passes under all three: margin {f(Dh['cap_margin'])} / {f(Dn['cap_margin'])} / {f(Df['cap_margin'])} N·m, SF {f(Dh['cap_SF'])} / {f(Dn['cap_SF'])} / {f(Df['cap_SF'])}. The anthropometric spread (±{f(v('d_off')*100,0)} cm payload offset or forearm length) keeps it under {f(v('T_cap'),0)} N·m (worst case margin {f(AN['spread']['full']['m10_worst'])} N·m at the full definition).")
    A(f"- Reference only, {f(v('T_ref8'),0)} N·m (no pick, not in the pass count): margin {f(Dh['ref8_margin'])} / {f(Dn['ref8_margin'])} / {f(Df['ref8_margin'])} N·m → {pf(Dh['ref8_pass'])} / {pf(Dn['ref8_pass'])} / {pf(Df['ref8_pass'])}. So the {f(v('T_ref8'),0)} N·m verdict depends on the assist definition. The model cannot resolve it: the anthropometric spread is {f(AN['spread']['full']['width'])} N·m wide against margins of at most {f(Dh['ref8_margin'])} N·m.")
    A(f"- Old need for comparison: {f(XC['old_need'])} N·m; the full-definition need is {f(R['need_ratio_old'])}× that. The old value was not a sports-speed number: it came from the calc_SN5 min-jerk reach at the same {f(v('w_pk'),0)} deg/s with peak acceleration only {f(XC['old_apk_degs'],1)} deg/s² (move time {f(XC['old_Tm'],4)} s). The {f(v('w_bd_old'),0)} deg/s figure in calc_SN5 is the back-drive bus design speed, a separate item. Reproduced exactly in the script (cross-check assert).")
    A(f"- Downstream sizing (limiter, motor, shaft) uses the device + rotor need {f(R['need'])} N·m as the conservative basis (the largest of the three). That is a sizing choice, not a pick of the assist definition.")
    A(f"- A fixed full-range limiter fails at {f(v('T_cap'),0)} N·m: span needed {f(R['span'],4)}, allowed {f(R['span_allow_peak'],4)} on slip-hi and **{f(R['span_bd_peak'],4)} on the back-driven term** (governing). At {f(v('T_ref8'),0)} N·m reference: {f(R['span_allow_ref8'],4)} / {f(R['span_bd_ref8'],4)}.")
    A(f"- Per-k set limiter: slip-hi felt {f(R['perk_felt_hi'],3)} N·m ≤ {f(v('T_cap'),0)} → {pf(C['per-k set limiter, slip-hi felt <= 10 N*m cap'])}, but only if the lever is known to better than Δk = {f(R['dk_allow_klo'],4)} at k = {f(v('k_lo'),1)} (Δk {f(R['dk_FC'],4)} gives {f(R['felt_dkFC_klo'],3)} N·m). Lever accuracy is unsourced and must be verified. Back-driven felt {f(R['perk_felt_cl'],3)} N·m → {pf(C['per-k set limiter, back-driven felt <= 10 N*m cap'])} on the device + rotor need ({f(Dn['perk_felt_cl'],3)} without rotor, {f(Dh['perk_felt_cl'],3)} human-only).")
    A(f"- The existing limiter ({f(v('lim_lo'))}–{f(v('lim_hi'))} N·m) and clamp ({f(v('T_clamp'))} N·m) cannot carry the new need at k = {f(v('k_lo'),1)}. They cover it only above k = {f(R['lim_k_min'],4)} and k = {f(R['clamp_k_min'],4)}. The firmware cap {f(v('T_cap'),0)}/k is above the clamp for every k below {f(R['fw_k_over_clamp'],4)}.")
    A(f"- Checks against the governing cap: {O['n_pass']} of {O['n_chk']} pass (the {O["n_chk8"]} checks at {f(v("T_ref8"),0)} N·m are reference only and are not counted; {O["n_pass8"]} of {O["n_chk8"]} pass at the sizing basis). The failures are limiter and clamp torque-budget conflicts, the motor speed SF at k_hi (§3.6) and the aluminium shaft at the carried Ø {f(al['d_car'],0)} mm on the {f(v('Sy_al'),0)} MPa minimum basis. Shaft checks are torsion only; bending and fatigue are not computed. The steel pass ({f(st['SF'],3)}) rests on an unverified yield. Mass, clearance (carried from Rev C), hard-stop stack and the lever stack pass within their stated limits; the lever stack is not independent (§5) and the mass limit is an unsourced placeholder (§4).")
    A(f"- Unsourced placeholders (must be verified or decided): the {f(v('T_cap'),0)} N·m cap (Charlie's decision) and the {f(v('T_ref8'),0)} N·m reference, the {f(v('m_arm_lim'),1)} kg arm-borne limit, per-k lever accuracy (s ±{f(v('ds'),1)} mm, d ±{f(v('dd'),1)} mm), steel and aluminium yield, the cuff contact-area fraction.")
    A("")
    # ---------------- 0
    A("## 0 Assumptions")
    A("")
    A("Tags: G = given (Charlie/Seren), C = carried from Rev C / Rev U / Rev V, A = assumption (unsourced), V = must be verified against a datasheet or standard.")
    A("")
    A("| # | item | value | tag | why | what changes if wrong (from sweep) |")
    A("|---|---|---|---|---|---|")
    rows = [
        ("A1", "payload in hand", f"{f(v('m_pay'),1)} kg at {f(v('pay_off'),2)} m past wrist", "G", "daily-living target", f"need ≤ {f(v('T_cap'),0)} N·m only at payload ≤ {f(S['pay_cap'],3)} kg (≤ {f(v('T_ref8'),0)} N·m reference: {f(S['pay_ref8'],3)} kg); {f(v('T_cap'),0)} N·m cap fails at {f(SW['m_pay'][-1]['v'],1)} kg"),
        ("A2", "assist fraction", f"{f(v('assist'),2)}", "G", "daily-living target", f"need ≤ {f(v('T_cap'),0)} N·m only at assist ≤ {f(S['assist_cap'],4)} (reference {f(v('T_ref8'),0)} N·m: {f(S['assist_ref8'],4)}); cap fails at {f(SW['assist'][-1]['v'],2)}"),
        ("A3", "peak elbow speed", f"{f(v('w_pk'),0)} deg/s", "G", "daily-living target", f"motor speed SF ≥ {f(v('SF_speed'),1)} only at ≤ {f(S['w_speed'],1)} deg/s"),
        ("A4", "peak elbow accel", f"{f(v('a_pk'),0)} deg/s²", "G", "daily-living target", f"need ≤ {f(v('T_cap'),0)} N·m only at ≤ {f(S['a_cap'],1)} deg/s² (reference {f(v('T_ref8'),0)} N·m: {f(S['a_ref8'],1)})"),
        ("A5", "worst posture = peak accel at max gravity moment (forearm horizontal) + peak speed", f"θ = {f(R['th_gmax'],1)} deg", "A", "conservative coincident bound (design basis)", f"realistic min-jerk profile gives {f(R['prof_need'])} N·m (below {f(v('T_cap'),0)} N·m by {f(R['prof_cap_margin'])}; below {f(v('T_ref8'),0)} N·m by {f(R['prof_ref8_margin'])})"),
        ("A6", "user body mass", f"{f(v('m_body'),0)} kg; segment fractions {f(v('f_forearm'),3)} / {f(v('f_hand'),3)}", "C/V", "Rev C A1/A2 (Winter tables, must verify)", f"{f(SW['m_body'][0]['v'],0)} kg: need {f(SW['m_body'][0]['need'])} N·m; {f(SW['m_body'][-1]['v'],0)} kg: {f(SW['m_body'][-1]['need'])} N·m; anthropometry spread in §3.1"),
        ("A7", "relaxed-arm viscous term b_h", f"{f(v('b_h'),1)} N·m·s/rad", "C", "calc_SN5 S12 defensible bound", f"{f(SW['b_h'][-1]['v'],1)} N·m·s/rad: need {f(SW['b_h'][-1]['need'])} N·m; per-k limiter breaks the 10 N·m cap"),
        ("A8", "device on forearm, carriage, reflected rotor in J", f"J = {f(R['J'],5)} kg·m², Mr = {f(R['Mr'],6)} kg·m", "C", "calc_SN5 arm_model (re-implemented, assert-checked)", "fixed; rotor term is from the Rev C rotor spec"),
        ("A9", "governing arm cap at 100 mm device axis", f"{f(v('T_cap'),0)} N·m (decision, Charlie 2026-12-03); reference {f(v('T_ref8'),0)} N·m", "G, UNSOURCED placeholder", "Charlie decision, not a sourced limit; no source for either number", f"cap {f(SW['T_cap'][0]['v'],0)} N·m would flip the checks listed in the T_cap sweep, §3.8"),
        ("A10", "fitting rule lever range", f"k = {f(v('k_lo'),1)} … {f(v('k_hi'),4)}", "G", "Charlie 2026-11-28", "k < 1 raises joint need as need/k; see §3.3 lever table"),
        ("A11", "limiter low-slip margin", f"{f(v('lim_margin'),2)} × joint need", "A", "no source; slip must not fire in normal use", f"{f(SW['lim_margin'][0]['v'],2)}: per-k back-driven felt passes 10 N·m"),
        ("A12", "limiter band ratio and planetary spread", f"{f(R['r_band'],4)} and {f(v('spread'),4)}", "C", "Rev U / Rev V limiter", "carried; not swept"),
        ("A13", "lossless lever (joint speed = k × elbow speed)", f"speed factor {f(R['kspd'],4)}", "A", "torque ratio k implies speed ratio 1/k at the arm", f"if speed is not multiplied: motor speed SF passes"),
        ("A14", "drivetrain", f"N = {v('N_pl')} × {v('N_cap')} = {R['N']}, η = {f(R['eta'],3)}", "C/V", "Rev C A9", "η must verify"),
        ("A15", "motor required specs (not a part)", f"peak {f(v('Tm_pk'),2)} N·m, cont. {f(v('Tm_cont'),2)} N·m, Kt {f(v('Kt'),2)} N·m/A, R {f(v('R_ll'),2)} Ω, rotor J {f(v('J_rot')*1e6,1)}×10⁻⁶ kg·m²", "C/V", "Rev C A10 spec values", f"speed SF ≥ {f(v('SF_speed'),1)} needs Kt ≤ {f(S['Kt_speed'],4)} N·m/A"),
        ("A16", "pack minimum voltage", f"{v('n_cell')} × {f(v('V_cell_min'),1)} V = {f(R['V_min'],1)} V", "C", "calc_SN5 S23", f"{f(SW['V_cell_min'][-1]['v'],1)} V/cell: speed SF passes"),
        ("A17", "winding limit / rating ambient", f"{f(v('T_wmax'),0)} °C / {f(v('T_rate_amb'),0)} °C", "A/V", "continuous rating derated to 40 °C ambient", f"derate factor {f(R['derate'],4)}"),
        ("A18", "shaft yield", f"steel {f(v('Sy_steel'),0)} MPa (UNVERIFIED); aluminium {f(v('Sy_al'),0)} MPa minimum basis (FC cites for 6061-T6, must be verified against datasheet/standard), typical alternative {f(v('Sy_al_typ'),0)} MPa; τ_y = 0.577 Sy", "A/V", "must be verified against datasheet; steel pass is {f(st['SF_margin'],4)} above the SF limit", f"steel {f(SW['Sy_steel'][0]['v'],0)} MPa → {f(SW['Sy_steel'][0]['shaft_steel'],0)} mm; Al {f(SW['Sy_al'][1]['v'],0)} MPa → {f(SW['Sy_al'][1]['shaft_al'],0)} mm"),
        ("A19", "torsional stress concentration", f"Kts = {f(v('Kts'),1)}", "A", "keyway/flat placeholder", f"Kts {f(SW['Kts'][-1]['v'],1)} → steel {f(SW['Kts'][-1]['shaft_steel'],0)} mm"),
        ("A20", "lever measurement error (per-k lever accuracy)", f"s ±{f(v('ds'),1)} mm, d ±{f(v('dd'),1)} mm", "C (Rev V assumption), UNSOURCED placeholder", "no instrument chosen; accuracy must be verified", f"per-k slip-hi ≤ {f(v('T_cap'),0)} N·m only for Δk ≤ {f(R['dk_allow_klo'],4)} at k = {f(v('k_lo'),1)} (§3.5)"),
        ("A21", "guard band on lever", f"Δk {f(v('guard_dk'),4)}", "C (FC Rev V minor #21)", "lever can read high", f"true lever {f(R['k_guard'],4)}: joint need {f(R['nj_guard'])} N·m"),
        ("A22", "ambient", f"{f(v('T_amb_lo'),0)}–{f(v('T_amb_hi'),0)} °C", "G", "parameter block", "limiter slip drift with temperature: not computed"),
        ("A23", "arm-borne mass limit", f"{f(v('m_arm_lim'),1)} kg", "A, UNSOURCED placeholder", "no published source or threshold; the mass sum excludes the larger limiter and shaft", "§4, §8"),
        ("A24", "assist definition for the felt need", f"human-only {f(Dh['need'])} / without rotor {f(Dn['need'])} / device + rotor {f(Df['need'])} N·m", "open, Charlie decides", "not picked here", f"{f(v('T_ref8'),0)} N·m reference verdict changes with the definition; {f(v('T_cap'),0)} N·m verdict does not"),
        ("A25", "anthropometry sweep", f"payload offset ± {f(v('d_off')*100,0)} cm, forearm length ± {f(v('d_off')*100,0)} cm; de Leva male: forearm {f(v('dl_f_forearm'),4)}, COM {f(v('dl_com_fa'),4)}, r_g {f(v('dl_rg_fa'),3)}, hand {f(v('dl_f_hand'),4)}", "A / V (de Leva values as I recall them; FC to verify)", "FC round-1 #10", "§3.1"),
        ("A26", "cuff contact fraction of the projected cuff area", f"{f(v('f_contact'),2)} of {f(R['A_proj']*1e4,0)} cm²", "A, UNSOURCED", "used only for the cuff pressure in §3.9", f"{f(R['p_sweep'][0]['f'],2)}–{f(R['p_sweep'][2]['f'],2)} swept in §3.9"),
    ]
    for r in rows: A("| " + " | ".join(r) + " |")
    A("")
    # ---------------- 1
    A("## 1 Requirements and load cases")
    A("")
    A("Arm side = torque felt at the forearm cuff at 100 mm device axis. Joint side = torque at the device joint = arm / k.")
    A("")
    A("| case | definition | arm-side torque (N·m) | joint side at k = 1.0 (N·m) | joint side at k_hi (N·m) | speed |")
    A("|---|---|---|---|---|---|")
    A(f"| normal (continuous) | hold 2 kg, forearm horizontal, 50 % assist | {f(R['T_hold'])} | {f(R['hold_j_klo'])} | {f(R['hold_j_khi'])} | 0 |")
    A(f"| normal (moving) | min-jerk move hitting {f(v('w_pk'),0)} deg/s and {f(v('a_pk'),0)} deg/s², swept over ROM ({R['prof_n']} starts × 2 directions) | {f(R['prof_need'])} at θ {f(R['prof_th'],1)} deg | {f(R['prof_j_klo'])} | {f(R['prof_j_khi'])} | peak {f(v('w_pk'),0)} deg/s |")
    A(f"| peak (design basis, device + rotor) | gravity max + peak accel + viscous, coincident | {f(R['need'])} | {f(R['nj_klo'])} | {f(R['nj_khi'])} | {f(v('w_pk'),0)} deg/s elbow; {f(R['wj_degs'],1)} deg/s joint at k_hi |")
    A(f"| peak, without rotor | same, rotor inertia removed | {f(Dn['need'])} | {f(Dn['nj_klo'])} | {f(Dn['nj_khi'])} | same |")
    A(f"| peak, human-only | same, device, carriage and rotor removed | {f(Dh['need'])} | {f(Dh['nj_klo'])} | {f(Dh['nj_khi'])} | same |")
    A(f"| start/stop | peak accel term alone (inertia) | {f(R['start_arm'])} | {f(R['start_j_klo'])} | {f(R['start_j_khi'])} | {f(v('a_pk'),0)} deg/s² |")
    A(f"| fault: user back-drive | arm cap imposed by user at k = 1.0 | {f(v('T_cap'),0)} | {f(R['user_bd_j'])} | {f(v('T_clamp'))} | — |")
    A(f"| fault: jam, motor stall | motor peak spec × N × η into a jammed joint | — | {f(R['stall_j'],2)} (limiter must slip first) | same | 0 |")
    A("")
    A(f"Peak speed: {f(R['w_rad'],4)} rad/s at the elbow, {f(R['wj_rad'],4)} rad/s at the joint at k_hi (A13). Peak accel: {f(R['a_rad'],3)} rad/s². "
      f"Peak mechanical power (coincident bound): {f(R['P_out'],2)} W; on the realistic profile: {f(R['prof_P'],2)} W.")
    A(f"Other requirements: arm-borne mass ≤ {f(v('m_arm_lim'),1)} kg; ambient {f(v('T_amb_lo'),0)}–{f(v('T_amb_hi'),0)} °C; v1 bench only, the {v('n_people_BA15')}-person user-catch test (B-A15) moves to a later version and is replaced by a fixture.")
    A("")
    # ---------------- 2
    A("## 2 Concept and architecture")
    A("")
    A("Kept from Rev C / Rev U: motor → planetary → capstan → joint, a mechanical slip limiter between capstan and joint output, a firmware arm cap scaled by the measured lever (joint cap = 8 N·m / k), a joint clamp, and the P+R forearm interface that sets the lever k = s/d.")
    A("")
    A("| option | what it is | result for this target | why chosen / rejected |")
    A("|---|---|---|---|")
    A(f"| fixed full-range limiter (named alternative) | one slip setting for k {f(v('k_lo'),1)}–{f(v('k_hi'),4)} | felt at slip-hi, k_hi: {f(R['felt_hi_khi'],2)} N·m | rejected: fails 8 and 10 N·m caps (§3.5) |")
    A(f"| per-k set limiter (recommended direction, not decided) | limiter set at fitting from the measured k: low slip = {f(v('lim_margin'),2)} × need / k | felt at slip-hi {f(R['perk_felt_hi'],3)} N·m at any k; back-driven felt {f(R['perk_felt_cl'],3)} N·m | passes 10 N·m on slip-hi; fails 8 N·m; back-driven felt over 10 N·m by {f(R['perk_cl_over'],3)} N·m |")
    A(f"| keep existing limiter + clamp | {f(v('lim_lo'))}–{f(v('lim_hi'))} N·m, clamp {f(v('T_clamp'))} N·m | need covered only for k ≥ {f(R['lim_k_min'],4)} | rejected for k = 1.0 fitting rule |")
    A("")
    A(f"Against the governing {f(v('T_cap'),0)} N·m cap the need itself ({f(Dh['need'])} / {f(Dn['need'])} / {f(Df['need'])} N·m by definition) fits, but a fixed full-range limiter does not (§3.5) and the per-k limiter's back-driven felt torque is {f(R['perk_felt_cl'],3)} N·m on the device + rotor need. Against the {f(v('T_ref8'),0)} N·m reference, no architecture can meet the device + rotor or without-rotor need, because the need itself is above it; the human-only need is below it by {f(Dh['ref8_margin'])} N·m. Any limiter with a non-zero band puts the slip-hi felt torque higher still. Charlie decides the assist definition (§8).")
    A("")
    # ---------------- 3
    A("## 3 Calculations")
    A("")
    A("### 3.1 Arm-side need (design basis)")
    A("")
    A("| quantity | formula | inputs | result |")
    A("|---|---|---|---|")
    A(f"| forearm / hand mass | f × m_body | {f(v('m_body'),0)} kg | {f(R['m_fa'],3)} / {f(R['m_h'],3)} kg |")
    A(f"| gravity moment (max over ROM, 1 deg steps) | Mr·g·sin θ | Mr {f(R['Mr'],6)} kg·m | {f(R['T_g'],4)} N·m at {f(R['th_gmax'],1)} deg |")
    A(f"| inertia | J·α | J {f(R['J'],5)} kg·m², α {f(R['a_rad'],3)} rad/s² | {f(R['T_in'],4)} N·m |")
    A(f"| viscous | b_h·ω | b_h {f(v('b_h'),1)}, ω {f(R['w_rad'],4)} rad/s | {f(R['T_v'],4)} N·m |")
    A(f"| total required | sum | | {f(R['T_req'],4)} N·m |")
    A(f"| **assist need (arm side)** | assist × total | {f(v('assist'),2)} | **{f(R['need'])} N·m** |")
    A(f"| cap check, {f(v('T_cap'),0)} N·m governing (sizing basis, device + rotor) | cap − need | | margin {f(R['peak_margin'])} N·m, SF {f(R['peak_SF'],4)} → {pf(C['need <= 10 N*m cap (any k)'])} |")
    A(f"| reference check, {f(v('T_ref8'),0)} N·m (not counted) | ref − need | | margin {f(R['ref8_margin'])} N·m, SF {f(R['ref8_SF'],4)} → {pf(C8['need <= 8 N*m reference (any k)'])} |")
    A(f"| Rev C cross-check (no rotor, no carriage) | 0.5(Tg + Jα) | Rev C J {f(XC['revC_J'],5)} | {f(XC['revC_T_as'])} N·m; rotor term J_ref {f(XC['Jref'],4)} kg·m² explains the difference |")
    A("")
    A("**Need under three assist definitions (side by side; the definition is Charlie's decision, no pick)**")
    A("")
    A(f"Human-only: human arm + payload, no device, carriage or rotor. Without rotor: adds device and carriage, rotor inertia removed (the motor carries it; FC round-1 #9). Device + rotor: the Rev A definition, kept as the conservative sizing basis.")
    A("")
    A("| definition | J (kg·m²) | Mr (kg·m) | arm-side need (N·m) | margin to 10 | SF to 10 | margin to 8 (reference) | 8 N·m reference | realistic-profile need (N·m) | per-k felt slip-hi (N·m) | per-k felt back-driven (N·m) | 10 N·m verdict |")
    A("|---|---|---|---|---|---|---|---|---|---|---|---|")
    for k_, lab_ in (("human", "human-only"), ("no_rotor", "without rotor"), ("full", "device + rotor")):
        d_ = D[k_]
        A(f"| {lab_} | {f(d_['J'],5)} | {f(d_['Mr'],6)} | {f(d_['need'])} | {f(d_['cap_margin'])} | {f(d_['cap_SF'],4)} | {f(d_['ref8_margin'])} | {pf(d_['ref8_pass'])} | {f(d_['prof_need'])} | {f(d_['perk_felt_hi'],3)} | {f(d_['perk_felt_cl'],3)} | need {pf(d_['cap_pass'])}; slip-hi {pf(d_['perk_hi_ok'])}; back-driven {pf(d_['perk_cl_ok'])} |")
    A("")
    A(f"Verdict dependence: against {f(v('T_cap'),0)} N·m (governing) the need passes under every definition. Against the {f(v('T_ref8'),0)} N·m reference the result flips with the definition: human-only passes by {f(Dh['ref8_margin'])} N·m, without rotor misses by {f(-Dn['ref8_margin'])} N·m, device + rotor misses by {f(-Df['ref8_margin'])} N·m. Charlie decides the definition. The per-k back-driven felt torque also depends on it (human-only {pf(Dh['perk_cl_ok'])}, without rotor {pf(Dn['perk_cl_ok'])}, device + rotor {pf(Df['perk_cl_ok'])} against {f(v('T_cap'),0)} N·m). The motor and shaft numbers elsewhere use the device + rotor basis.")
    A("")
    A("**Anthropometry sensitivity (FC round-1 #10)**")
    A("")
    A(f"Cases are run through the same need formula for each definition. de Leva values are male parameters as I recall them (tag V, must be verified); FC reported {f(AN['FC_deleva'],3)} N·m for de Leva on the device + rotor definition, my run gives {f(AN['rows'][1]['full'],3)} N·m (FC's exact segment inputs are not in the room, so the {f(AN['FC_deleva']-AN['rows'][1]['full'],3)} N·m difference is unresolved; both are above {f(v('T_ref8'),0)} N·m).")
    A("")
    A("| case | human-only need | margin to 8 | without rotor need | margin to 8 | device + rotor need | margin to 8 | margin to 10 (device + rotor) |")
    A("|---|---|---|---|---|---|---|---|")
    for r_ in AN["rows"]:
        A(f"| {r_['case']} | {f(r_['human'])} | {f(r_['human_m8'])} | {f(r_['no_rotor'])} | {f(r_['no_rotor_m8'])} | {f(r_['full'])} | {f(r_['full_m8'])} | {f(r_['full_m10'])} |")
    A("")
    A(f"Spread across the cases (min to max, N·m): human-only {f(AN['spread']['human']['lo'])}–{f(AN['spread']['human']['hi'])}, without rotor {f(AN['spread']['no_rotor']['lo'])}–{f(AN['spread']['no_rotor']['hi'])}, device + rotor {f(AN['spread']['full']['lo'])}–{f(AN['spread']['full']['hi'])}; width {f(AN['spread']['full']['width'])} N·m each. The width is larger than every {f(v('T_ref8'),0)} N·m margin ({f(Dh['ref8_margin'])} / {f(Dn['ref8_margin'])} / {f(Df['ref8_margin'])} N·m), so the pass/fail on the {f(v('T_ref8'),0)} N·m reference is **not resolved by this model**. The {f(v('T_cap'),0)} N·m margin is not flipped: the worst case is {f(AN['spread']['full']['hi'])} N·m, margin {f(AN['spread']['full']['m10_worst'])} N·m (device + rotor). The earlier '{f(R['ref8_over_pct'],2)} % violation' of Rev A was therefore not a firm number.")
    A("")
    A(f"### 3.2 Realistic-profile check (not the design basis)")
    A("")
    A(f"Min-jerk move that hits both peaks: move {f(R['prof_D'],2)} deg in {f(R['prof_Tm'],4)} s, started at every 1 deg across the ROM, both directions. Peak need {f(R['prof_need'])} N·m at θ {f(R['prof_th'],1)} deg; peak positive power {f(R['prof_P'],2)} W. "
      f"On this profile (device + rotor definition) margin to {f(v('T_cap'),0)} N·m is {f(R['prof_cap_margin'])} N·m and to the {f(v('T_ref8'),0)} N·m reference {f(R['prof_ref8_margin'])} N·m. That depends on A5; I keep the coincident bound as the design basis.")
    A("")
    A("### 3.3 Joint need over the lever, and the k < 1 picture")
    A("")
    A(f"| k | joint need (N·m) | existing limiter low slip ≥ need | existing clamp ≥ need | felt at existing slip-hi (N·m) | felt at existing clamp (N·m) | firmware joint cap {f(v('T_cap'),0)}/k (N·m) | firmware cap above joint clamp {f(v('T_clamp'))} N·m | reference {f(v('T_ref8'),0)}/k (N·m), above clamp | joint speed (deg/s) |")
    A("|---|---|---|---|---|---|---|---|---|---|")
    for r in O["lever_rows"]:
        A(f"| {f(r['k'],4)} | {f(r['nj'])} | {pf(r['lim_ok'])} | {pf(r['clamp_ok'])} | {f(r['felt_lim_hi'],3)} | {f(r['felt_clamp'],3)} | {f(r['firm_cap_j'],3)} | {'above clamp' if r['over_clamp'] else 'at or below clamp'} | {f(r['firm_ref8_j'],3)}, {'above clamp' if r['ref8_over_clamp'] else 'at or below clamp'} | {f(r['wj'],1)} |")
    A("")
    A(f"Firmware cap versus clamp (FC round-1 #18): the firmware joint cap {f(v('T_cap'),0)}/k gives {f(R['fw_cap_klo'])} N·m at k = {f(v('k_lo'),1)}, above the fixed {f(v('T_clamp'))} N·m joint clamp for every k below {f(R['fw_k_over_clamp'],4)} (the clamp is {f(v('T_cap'),0)}/k_hi by construction). For the {f(v('T_ref8'),0)}/k variant the crossover is k = {f(R['fw_ref8_k_over_clamp'],4)}. Below those k the fixed clamp, not the firmware cap, is the binding joint limit, and the clamp is below the joint need at k = {f(v('k_lo'),1)}.")
    A("")

    A(f"Below k = 1 the joint need rises as need/k. At k = {f(O['lever_rows'][0]['k'],4)} it is {f(O['lever_rows'][0]['nj'])} N·m, above every limiter, clamp and motor setting in this package (motor peak SF flips to FAIL in the k sweep). The fitting rule k ≥ 1 is load-bearing.")
    A("")
    A("### 3.4 Existing limiter and clamp against the new need")
    A("")
    A("| check | value | limit | margin | result |")
    A("|---|---|---|---|---|")
    A(f"| limiter low slip ≥ joint need at k = 1.0 | {f(R['nj_klo'])} | {f(v('lim_lo'))} | {f(R['lim_margin_klo'])} | {pf(C['existing limiter low slip >= joint need at k_lo'])} |")
    A(f"| limiter low slip ≥ static hold at k = 1.0 | {f(R['hold_j_klo'],4)} | {f(v('lim_lo'),4)} | {f(R['hold_margin_lim'],4)} | {pf(C['existing limiter low slip >= static hold at k_lo'])} |")
    A(f"| clamp ≥ joint need at k = 1.0 | {f(R['nj_klo'])} | {f(v('T_clamp'))} | {f(R['clamp_margin_klo'])} | {pf(C['existing clamp >= joint need at k_lo'])} |")
    A(f"| limiter slip-hi × k_hi ≤ {f(v('T_cap'),0)} | {f(R['lim_hi_felt_khi'],3)} | {f(v('T_cap'),0)} | {f(R['lim_hi_cap_margin'],3)} | {pf(C['existing limiter high slip x k_hi <= 10 N*m cap'])} (over {f(v('T_cap'),0)} above k = {f(R['lim_cap_k_over'],4)}) |")
    A(f"| reference: limiter slip-hi × k_hi ≤ {f(v('T_ref8'),0)} (not counted) | {f(R['lim_hi_felt_khi'],3)} | {f(v('T_ref8'),0)} | {f(R['lim_hi_ref8_margin'],3)} | {pf(C8['existing limiter high slip x k_hi <= 8 N*m reference'])} (over {f(v('T_ref8'),0)} above k = {f(R['lim_ref8_k_over'],4)}) |")
    A(f"| clamp × k_hi ≤ {f(v('T_cap'),0)} | {f(R['clamp_felt_khi'],3)} | {f(v('T_cap'),0)} | {f(R['clamp_felt_margin'],3)} | {pf(C['existing clamp x k_hi <= 10 N*m cap'])} |")
    A("")
    A(f"Note: even static holding of 2 kg at k = 1.0 slips the existing limiter, by {f(-R['hold_margin_lim'],4)} N·m.")
    A("")
    A("### 3.5 Required limiter band for the new need")
    A("")
    A(f"Rules: low slip ≥ {f(v('lim_margin'),2)} × need / k_lo; slip-hi = low × {f(R['r_band'],4)}; back-driven slip = low × {f(v('spread'),4)}; felt = joint × k.")
    A("")
    A("| item | formula | value | limit | result |")
    A("|---|---|---|---|---|")
    A(f"| required low slip (joint) | margin × need / k_lo | {f(R['lo_req'])} N·m | — | — |")
    A(f"| required slip-hi (joint) | low × ratio | {f(R['hi_req'])} N·m | — | — |")
    A(f"| required back-driven slip / clamp (joint) | low × spread | {f(R['cl_req'])} N·m | existing clamp {f(v('T_clamp'))} | above existing clamp |")
    A(f"| fixed: felt slip-hi at k_hi | slip-hi × k_hi | {f(R['felt_hi_khi'],3)} N·m | {f(v('T_cap'),0)} (reference {f(v('T_ref8'),0)}: {pf(C8['fixed limiter, full range, slip-hi x k_hi <= 8 N*m reference'])}) | {pf(C['fixed limiter, full range, slip-hi x k_hi <= 10 N*m cap'])} |")
    A(f"| fixed: felt back-driven at k_hi | clamp × k_hi | {f(R['felt_cl_khi'],3)} N·m | {f(v('T_cap'),0)} | {pf(C['fixed limiter, full range, back-driven clamp x k_hi <= 10 N*m cap'])} |")
    A(f"| fixed: span needed | k_hi/k_lo | {f(R['span'],4)} | — | — |")
    A(f"| fixed: span allowed, slip-hi term | cap/(margin·need·ratio) | {f(R['span_allow_peak'],4)} ({f(v('T_cap'),0)}) / {f(R['span_allow_ref8'],4)} (reference {f(v('T_ref8'),0)}) | — | FAIL |")
    A(f"| fixed: span allowed, back-driven term (FC #15) | cap/(margin·need·spread) | {f(R['span_bd_peak'],4)} ({f(v('T_cap'),0)}) / {f(R['span_bd_ref8'],4)} (reference {f(v('T_ref8'),0)}) | — | FAIL |")
    A(f"| fixed: governing allowed span at {f(v('T_cap'),0)} N·m | smaller of the two | {f(R['span_gov_peak'],4)} | needed {f(R['span'],4)} | FAIL |")
    A(f"| fixed: largest k_hi with k_lo = 1.0 | k_lo × allowed span | slip-hi {f(R['khi_max_peak'],4)} / back-driven {f(R['khi_max_bd_peak'],4)} ({f(v('T_cap'),0)}); slip-hi {f(R['khi_max_ref8'],4)} (reference {f(v('T_ref8'),0)}) | — | back-driven term is below 1.0 at {f(v('T_cap'),0)} N·m: no lever range works |")
    A(f"| fixed: smallest k_lo with k_hi kept | k_hi / allowed span | slip-hi {f(R['klo_min_peak'],4)} / back-driven {f(R['klo_min_bd_peak'],4)} ({f(v('T_cap'),0)}); slip-hi {f(R['klo_min_ref8'],4)} (reference {f(v('T_ref8'),0)}) | — | — |")
    A(f"| fixed: largest need that fits full range | cap/(margin·ratio·span) | {f(R['need_max_fixed_peak'])} ({f(v('T_cap'),0)}) / {f(R['need_max_fixed_ref8'])} (reference {f(v('T_ref8'),0)}) N·m | — | — |")
    A(f"| per-k set: felt slip-hi | margin × need × ratio | {f(R['perk_felt_hi'],3)} N·m | {f(v('T_cap'),0)} (reference {f(v('T_ref8'),0)}: {pf(C8['per-k set limiter, slip-hi felt <= 8 N*m reference'])}) | {pf(C['per-k set limiter, slip-hi felt <= 10 N*m cap'])} |")
    A(f"| per-k set: felt back-driven | margin × need × spread | {f(R['perk_felt_cl'],3)} N·m | {f(v('T_cap'),0)} | {pf(C['per-k set limiter, back-driven felt <= 10 N*m cap'])} |")
    A(f"| guard band case | true k = {f(R['k_guard'],4)} | low slip {f(R['lo_req_guard'])} N·m; fixed felt slip-hi {f(R['felt_hi_khi_guard'],3)} N·m | — | worse than k = 1.0 |")
    A("")
    A("**Per-k limiter: sensitivity to lever accuracy (FC round-1 #17)**")
    A("")
    A(f"The limiter is set from the measured lever k_m. If the true lever is k_m + Δk, the felt slip-hi is {f(R['perk_felt_hi'],3)} × (k_m + Δk)/k_m N·m. Lever accuracy is an unsourced placeholder (s ±{f(v('ds'),1)} mm, d ±{f(v('dd'),1)} mm) and is a **must-be-verified requirement**.")
    A("")
    A("| quantity | value |")
    A("|---|---|")
    A(f"| allowed relative lever error to stay ≤ {f(v('T_cap'),0)} N·m | Δk/k ≤ {f(R['dk_rel_allow_cap'],4)} |")
    A(f"| allowed Δk at k = {f(v('k_lo'),1)} / at k_hi | {f(R['dk_allow_klo'],4)} / {f(R['dk_allow_khi'],4)} |")
    A(f"| FC example Δk {f(R['dk_FC'],4)}: felt slip-hi at k = {f(v('k_lo'),1)} / at k_hi | {f(R['felt_dkFC_klo'],3)} / {f(R['felt_dkFC_khi'],3)} N·m (over {f(v('T_cap'),0)} at k = {f(v('k_lo'),1)}) |")
    A(f"| against the {f(v('T_ref8'),0)} N·m reference | already over at Δk = 0 (allowed relative error {f(R['dk_rel_allow_ref8'],4)}) |")
    A(f"| back-driven felt at Δk = 0 | {f(R['cl_dk0'],3)} N·m, already over {f(v('T_cap'),0)} (device + rotor definition) |")
    A("")

    A("What would make each pass (bisection in the script, other inputs at base):")
    A("")
    A("| target | largest assist | largest payload (kg) |")
    A("|---|---|---|")
    A(f"| need ≤ {f(v('T_cap'),0)} N·m (governing) | {f(S['assist_cap'],4)} | {f(S['pay_cap'],3)} |")
    A(f"| need ≤ {f(v('T_ref8'),0)} N·m (reference) | {f(S['assist_ref8'],4)} | {f(S['pay_ref8'],3)} |")
    A(f"| fixed full-range limiter, slip-hi ≤ {f(v('T_ref8'),0)} N·m (reference) | {f(S['assist_fixed_ref8'],4)} | — |")
    A(f"| fixed full-range limiter at 10 N·m (slip-hi and back-driven) | {f(S['assist_fixed_peak'],4)} | {f(S['pay_fixed_peak'],3)} |")
    A(f"| per-k set limiter, slip-hi ≤ {f(v('T_ref8'),0)} N·m (reference) | {f(S['assist_perk_ref8'],4)} | — |")
    A(f"| per-k set limiter at 10 N·m (slip-hi and back-driven) | {f(S['assist_perk_peak'],4)} | {f(S['pay_perk_peak'],3)} |")
    A("")
    A("### 3.6 Drive: gear chain, torque, speed, power")
    A("")
    A("| quantity | formula | value | spec / SF |")
    A("|---|---|---|---|")
    A(f"| gear chain | N = N_pl × N_cap, η = η_pl × η_cap | {R['N']}, {f(R['eta'],3)} | must verify η |")
    A(f"| joint peak torque (drive output) | need / k_lo | {f(R['T_j_pk'])} N·m | spec ≥ {f(R['T_j_pk_spec'])} N·m at SF {f(v('SF_motor'),1)} |")
    A(f"| joint continuous torque | hold / k_lo | {f(R['T_j_cont'])} N·m | — |")
    A(f"| firmware joint cap | {f(v('T_cap'),0)} / k | {f(R['firm_cap_j_klo'])} N·m at k = {f(v('k_lo'),1)}, {f(R['firm_cap_j_khi'])} N·m at k_hi | above the joint clamp {f(v('T_clamp'))} N·m for every k below {f(R['fw_k_over_clamp'],4)} ({f(R['fw_ref8_k_over_clamp'],4)} for the {f(v('T_ref8'),0)}/k variant); the clamp binds below those k |")
    A(f"| joint speed | k_hi × ω | {f(R['wj_degs'],1)} deg/s | — |")
    A(f"| capstan input speed | × N_cap | {f(R['w_cap'],1)} rpm | — |")
    A(f"| motor speed | × N | {f(R['w_m'],1)} rpm | spec ≥ {f(R['w_m_spec'],1)} rpm at SF {f(v('SF_speed'),1)} |")
    A(f"| motor peak torque | T_j/(Nη) + J_rot·α_j·N | {f(R['Tm_need'],4)} N·m | spec ≥ {f(R['Tm_pk_spec'],4)} N·m; Rev C spec {f(v('Tm_pk'),2)} gives SF {f(R['Tm_SF'],3)} → {pf(C['motor peak torque SF >= 1.5 (Rev C spec 1.0 N*m)'])} |")
    A(f"| motor continuous torque | T_cont/(Nη) | {f(R['Tm_cont_need'],4)} N·m | spec ≥ {f(R['Tm_cont_spec_40'],4)} N·m at 40 °C (≥ {f(R['Tm_cont_spec_25'],4)} N·m rated at 25 °C); Rev C spec derated {f(R['Tm_cont_40'],4)} → SF {f(R['therm_SF'],3)} {pf(C['motor continuous SF >= 1.5 at 40 C (Rev C spec 0.35 N*m)'])} |")
    A(f"| peak / continuous current | T_m / Kt | {f(R['I_pk'],3)} / {f(R['I_cont'],3)} A | driver must verify |")
    A(f"| speed available, empty pack, hot winding | (V_min − I·R_hot)/Ke | {f(R['w_avail'],1)} rpm (R_hot {f(R['R_hot'],4)} Ω, V_min {f(R['V_min'],1)} V) | SF {f(R['spd_SF'],4)} → {pf(C['motor speed SF >= 1.2 at k_hi, empty pack, hot winding'])} |")
    A(f"| output power, peak | need × ω | {f(R['P_out'],2)} W | motor mech. spec ≥ {f(R['P_m_spec'],2)} W (÷η, × SF {f(v('SF_motor'),1)}) |")
    A(f"| electrical input, peak | P_out/η + I²R_hot | {f(R['P_in'],2)} W | — |")
    A(f"| jam: motor stall at joint | Tm_pk × N × η | {f(R['stall_j'],2)} N·m | > required slip-hi {f(R['hi_req'],3)} → {pf(C['motor stall at joint > required limiter slip-hi (limiter, not motor, is the ceiling)'])} (the limiter is the ceiling) |")
    A("")
    A("### 3.7 Joint output shaft (solid, torsion)")
    A("")
    A(f"Design torque T = max({f(v('T_cap'),0)} N·m / k_lo, required back-driven slip, existing clamp) = **{f(R['T_sh'],3)} N·m**. d = (16·T·SF·Kts / (π·τ_y))^(1/3), τ_y = 0.577·Sy, SF = {f(v('SF_shaft'),1)}, Kts = {f(v('Kts'),1)}. Required Ø rounded up to whole mm. Torsion only. Every yield below is UNVERIFIED and must be verified against the datasheet or standard.")
    A("")
    A("| material and yield basis | Sy (MPa) | d required (mm) | d spec (mm) | τ at d spec with Kts (MPa) | SF at d spec | SF at the carried Ø (Rev A) | result at the carried Ø |")
    A("|---|---|---|---|---|---|---|---|")
    A(f"| steel, yield UNVERIFIED placeholder | {f(st['Sy'],0)} | {f(st['d_req'],3)} | {f(st['d_sel'],0)} | {f(st['tau'],2)} | {f(st['SF'],3)} | {f(st['SF_car'],3)} (Ø {f(st['d_car'],0)} mm) | {pf(C['shaft (steel, UNVERIFIED yield) SF >= 3 on torsional yield'])} |")
    A(f"| aluminium, minimum-yield basis (FC cites 6061-T6; UNVERIFIED by me) | {f(al['Sy'],0)} | {f(al['d_req'],3)} | {f(al['d_sel'],0)} | {f(al['tau'],2)} | {f(al['SF'],3)} | {f(al['SF_car'],3)} (Ø {f(al['d_car'],0)} mm) | {pf(C['shaft (Al, 241 MPa min-yield basis, at carried 13 mm) SF >= 3 on torsional yield'])} |")
    A(f"| aluminium, typical yield (labeled alternative, Rev A basis) | {f(alt['Sy'],0)} | {f(alt['d_req'],3)} | {f(alt['d_sel'],0)} | {f(alt['tau'],2)} | {f(alt['SF'],3)} | {f(alt['SF_car'],3)} (Ø {f(alt['d_car'],0)} mm) | not counted |")
    A("")
    A(f"Steel (FC #22): SF {f(st['SF'],4)} against the limit {f(v('SF_shaft'),1)} is a margin of {f(st['SF_margin'],4)}, within rounding of the limit. The yield that would just hold Ø {f(st['d_sel'],0)} mm is {f(st['Sy_min_for_dsel'],2)} MPa against the {f(st['Sy'],0)} MPa placeholder, so a yield lower by {f(st['Sy']-st['Sy_min_for_dsel'],2)} MPa would fail. Aluminium (FC #23): on the {f(al['Sy'],0)} MPa minimum basis the required Ø is {f(al['d_req'],3)} mm, above the carried {f(al['d_car'],0)} mm, so the carried shaft gives SF {f(al['SF_car'],3)} (FAIL against {f(v('SF_shaft'),1)}); Ø {f(al['d_sel'],0)} mm gives SF {f(al['SF'],3)}, but that larger shaft is not yet in the mass budget (§4). FC reported Ø {f(O['FCREF']['al_d'],3)} mm and SF {f(O['FCREF']['al_SF'],3)}; the script gives {f(al['d_req'],3)} mm and {f(al['SF_car'],3)}. The small difference is unresolved (FC's inputs are not in the room); the verdict is the same.")
    A("")
    A("")
    A("Torsion only for the shaft: combined bending from link and cable loads, fatigue, and bearing seats are not computed (§8).")
    A("")

    A("### 3.8 Sensitivity sweeps (other inputs at base)")
    A("")
    labels = dict(m_pay="payload (kg)", assist="assist fraction", k_lo="lever k_lo", w_pk="peak speed (deg/s)", a_pk="peak accel (deg/s²)",
                  T_cap="governing cap (N·m)", Sy_al="Al Sy (MPa)", b_h="b_h (N·m·s/rad)", m_body="body mass (kg)", lim_margin="limiter margin",
                  Sy_steel="steel Sy (MPa)", Tm_pk="motor peak spec (N·m)", Kts="Kts", ideal_link="lossless lever (A13)", V_cell_min="cell min (V)")
    for name, rows_ in SW.items():
        A(f"**{labels[name]}**")
        A("")
        A("| value | need arm (N·m) | joint need k_lo (N·m) | profile need (N·m) | per-k felt slip-hi (N·m) | fixed felt slip-hi k_hi (N·m) | motor torque SF | motor speed SF | power (W) | steel shaft (mm) | Al shaft (mm) | Al SF at carried Ø | flips vs base |")
        A("|---|---|---|---|---|---|---|---|---|---|---|---|---|")
        for r in rows_:
            val = str(r["v"]) if isinstance(r["v"], bool) else f(r["v"], 4 if name == "k_lo" else 2)
            fl = "; ".join(f"{c}: {d}" for c, d in r["flips"]) or "none"
            A(f"| {val} | {f(r['need'])} | {f(r['nj_klo'])} | {f(r['prof_need'])} | {f(r['perk_felt_hi'],3)} | {f(r['felt_hi_khi'],3)} | {f(r['Tm_SF'],3)} | {f(r['spd_SF'],3)} | {f(r['P_out'],2)} | {f(r['shaft_steel'],0)} | {f(r['shaft_al'],0)} | {f(r['al_SF_car'],3)} | {fl} |")
        A("")
    fl_ = {}
    for x_ in O["flips"]:
        if x_["dir"] == "PASS->FAIL": fl_.setdefault(x_["param"], []).append(f"{x_['v']}: {x_['check']}")
    A("Pass → fail flips (generated from the sweep tables above; fail → pass flips are in the 'flips vs base' column):")
    A("")
    for k_, vv_ in fl_.items(): A(f"- {labels[k_]}: " + "; ".join(vv_))
    A("")
    A(f"In the governing-cap sweep the check names keep their '{f(v('T_cap'),0)} N*m' wording but use the swept cap value.")
    A("")
    A("### 3.9 Cuff force and cuff pressure (FC round-1 #29)")
    A("")
    A(f"F = T / lever arm. The sources do not define which lever arm applies, so both are shown: the {f(v('e_axis'),0)} mm placeholder axis (the basis of the {f(v('T_cap'),0)} / {f(v('T_ref8'),0)} N·m caps) and the {f(R['s_stop'],1)} mm rail stop on s (Rev C/Rev U geometry). The caps have no source and there is no pressure limit in this package, so nothing in this table is a pass/fail.")
    A("")
    A("| torque (N·m) | force at lever arm " + f"{f(v('e_axis'),0)} mm (N)" + " | force at " + f"{f(R['s_stop'],1)} mm (N)" + " | pressure at " + f"{f(v('e_axis'),0)} mm (kPa)" + " | pressure at " + f"{f(R['s_stop'],1)} mm (kPa)" + " |")
    A("|---|---|---|---|---|")
    A(f"| {f(v('T_cap'),0)} (governing cap) | {f(R['F_cap_100'],1)} | {f(R['F_cap_stop'],1)} | {f(R['p_cap_100'],1)} | {f(R['p_cap_stop'],1)} |")
    A(f"| {f(v('T_ref8'),0)} (reference) | {f(R['F_ref8_100'],1)} | {f(R['F_ref8_stop'],1)} | {f(R['p_ref8_100'],1)} | {f(R['p_ref8_stop'],1)} |")
    A(f"| {f(R['need'],3)} (device + rotor need) | {f(R['F_need_100'],1)} | {f(R['F_need_stop'],1)} | {f(R['p_need_100'],1)} | {f(R['p_need_stop'],1)} |")
    A("")
    A(f"Pressure = F / A_eff, A_eff = cuff length × 2 × forearm radius × contact fraction = {f(v('cuff_l'),2)} m × 2 × {f(v('r_fa')/1000,3)} m × {f(v('f_contact'),2)} = {f(R['A_eff']*1e4,0)} cm². **The contact fraction is an UNSOURCED assumption** (A26). Sweep of the contact fraction at the {f(v('T_cap'),0)} N·m cap:")
    A("")
    A("| contact fraction | pressure at " + f"{f(v('e_axis'),0)} mm (kPa)" + " | pressure at " + f"{f(R['s_stop'],1)} mm (kPa)" + " |")
    A("|---|---|---|")
    for r_ in R["p_sweep"]: A(f"| {f(r_['f'],2)} | {f(r_['p_cap_100'],1)} | {f(r_['p_cap_stop'],1)} |")
    A("")
    A("Researchy's cuff-pressure sourcing is unverified and queued for FC; it is not used here. Whether these pressures are acceptable is not computed.")
    A("")
    # ---------------- 4
    A("## 4 Parts and BOM (required specs only)")
    A("")
    A("| item | qty | required specs | candidate type / family | material / process | confidence |")
    A("|---|---|---|---|---|---|")
    bom = [
        ("motor", "1", f"peak ≥ {f(R['Tm_pk_spec'],4)} N·m, cont. ≥ {f(R['Tm_cont_spec_25'],4)} N·m rated at {f(v('T_rate_amb'),0)} °C, speed ≥ {f(R['w_m_spec'],1)} rpm at {f(R['V_min'],1)} V with Kt ≤ {f(S['Kt_speed'],4)} N·m/A, rotor J ≤ {f(v('J_rot')*1e6,1)}×10⁻⁶ kg·m², winding ≥ {f(v('T_wmax'),0)} °C", "brushless, low-cogging", "—", "must be verified against datasheet"),
        ("planetary stage", "1", f"ratio {v('N_pl')}, η ≥ {f(v('eta_pl'),2)}, output rating ≥ required slip-hi / (N_cap·η_cap) = {f(R['pl_rating_req'],3)} N·m", "planetary gearhead", "steel gears", "must be verified against datasheet"),
        ("capstan drive", "1", f"ratio {v('N_cap')}, η ≥ {f(v('eta_cap'),2)}", "cable capstan", "steel rope, Al drum", "must be verified against datasheet"),
        ("slip limiter", "1", f"low slip {f(R['lo_req'],3)} N·m (k = 1.0) or per-k set, band ratio ≤ {f(R['r_band'],4)}, back-driven ≤ felt {f(v('T_cap'),0)} N·m / k", "friction or spring-wrap slip clutch", "—", "must be verified against datasheet"),
        ("joint output shaft", "1", f"Ø ≥ {f(st['d_sel'],0)} mm steel (Sy ≥ {f(v('Sy_steel'),0)} MPa, UNVERIFIED) or Ø ≥ {f(al['d_sel'],0)} mm Al (Sy ≥ {f(v('Sy_al'),0)} MPa minimum basis, UNVERIFIED), T design {f(R['T_sh'],3)} N·m, torsion only", "solid shaft with flat/key", "machined", "must be verified against datasheet (material cert)"),
        ("joint encoder + torque sense", "1", f"measures joint angle, speed and torque for the firmware cap {f(v('T_cap'),0)}/k", "absolute encoder + strain-gauge torque sense", "—", "must be verified against datasheet"),
        ("motor driver", "1", f"peak ≥ {f(R['I_pk'],3)} A, cont. ≥ {f(R['I_cont'],3)} A, bus {f(R['V_min'],1)} V minimum, STO input", "BLDC servo driver", "—", "must be verified against datasheet"),
        ("forearm interface (P+R rail)", "1", f"lever range k {f(v('k_lo'),1)}–{f(v('k_hi'),4)}, lever measurement s ±{f(v('ds'),1)} mm, d ±{f(v('dd'),1)} mm", "ball-guide rail + carriage + link", "Al link", "must be verified against datasheet"),
        ("cuffs and straps", "2", f"clearance ≥ {f(v('clr_min'),0)} mm through ROM", "shell cuffs", "polymer shell", "must be verified against datasheet"),
        ("hard stops", "2", f"angle WC ≤ {f(v('stop_ang_lim'),1)} deg", "steel stop pin", "steel pin in Al", "known standard (pin), geometry from Rev C"),
        ("e-stop + STO wiring", "1", "removes drive torque in hardware", "latching e-stop", "—", "must be verified against datasheet"),
    ]
    for b in bom: A("| " + " | ".join(b) + " |")
    A("")
    A(f"Arm-borne mass (Rev C budget, carried): {f(R['m_arm'],3)} kg vs {f(v('m_arm_lim'),1)} kg limit, margin {f(R['m_arm_margin'],3)} kg → {pf(C['arm-borne mass <= 1.5 kg (UNSOURCED limit; larger limiter and shaft not in sum)'])}. **The {f(v('m_arm_lim'),1)} kg limit is an unsourced placeholder** (A23). The sum does not include: the larger slip limiter required by §3.5, the larger joint shaft (Ø {f(al['d_sel'],0)} mm Al or Ø {f(st['d_sel'],0)} mm steel versus the Rev C shaft), and a planetary stage rated to the §4 output rating if the Rev C stage is smaller. I have not invented masses for these; they are listed in §8. Rough cost (estimate, Rev C items): {R['cost_total']} USD.")
    A("")
    A("| mass item | kg |")
    A("|---|---|")
    for k_, x in R["mass"].items(): A(f"| {k_} | {f(x,3)} |")
    A("")
    # ---------------- 5
    A("## 5 Interfaces and dimensions")
    A("")
    A("| interface | datum | fit / tolerance | stack-up | result |")
    A("|---|---|---|---|---|")
    A(f"| joint shaft in bearings | joint axis A | clearance/transition fit class to be chosen; numeric limits must be verified against the ISO 286 table | — | not computed |")
    A(f"| hard stop | joint axis A, stop face | Rev C tolerances ({R['n_stack']} items) | WC {f(R['stack_wc'],4)} mm / RSS {f(R['stack_rss'],4)} mm → {f(R['ang_wc'],4)} / {f(R['ang_rss'],4)} deg at r {f(v('r_stop'),0)} mm | SF {f(R['stop_SF'],3)} → {pf(C['hard-stop angle WC <= 1 deg'])} |")
    A(f"| lever measurement at k = 1.0 (s = d = {f(v('e_axis'),0)} mm), NOT independent | elbow axis landmark, device axis | s ±{f(v('ds'),1)}, d ±{f(v('dd'),1)} mm (assumed) | Δk WC {f(R['dk_wc'],4)} / RSS {f(R['dk_rss'],4)} vs guard {f(v('guard_dk'),4)} | {pf(C['lever stack WC <= guard band (NOT independent, FC #25)'])} (circular: assumed error bounds against a guard band from the same assumption) |")
    A(f"| forearm cuff vs upper cuff | upper-arm axis | Rev C geometry | min clearance {f(R['clr'],2)} mm at {f(R['clr_th'],1)} deg; static (at {f(v('rom_lo'),0)} deg) {f(R['clr_static'],2)} mm | margin {f(R['clr_margin'],2)} mm → {pf(C['cuff clearance >= 10 mm through full ROM'])} |")
    A("")
    A(f"Lever stack, what it does and does not cover (FC round-1 #25). The check above is not independent: the error bounds s ±{f(v('ds'),1)} mm and d ±{f(v('dd'),1)} mm are assumptions, and the guard band {f(v('guard_dk'),4)} comes from the same assumption set. It is valid only at s = d = {f(v('e_axis'),0)} mm (k = 1.0), which is below the {f(R['s_stop'],1)} mm rail stop, so that point cannot occur on the real rail. The same worst-case formula at other points:")
    A("")
    A("| point | worst-case Δk (absolute) | allowed Δk for per-k slip-hi ≤ cap (§3.5) | within |")
    A("|---|---|---|---|")
    A(f"| s = d = {f(v('e_axis'),0)} mm, k = {f(v('k_lo'),1)} (Rev A case) | {f(R['dk_wc'],4)} | {f(R['dk_allow_klo'],4)} | {pf(R['dk_wc_ok_allow'])} |")
    A(f"| s = {f(R['s_stop'],1)} mm (stop), k = {f(v('k_lo'),1)} | {f(R['dk_stop_klo'],4)} | {f(R['dk_allow_klo'],4)} | {pf(R['dk_stop_klo_ok'])} |")
    A(f"| s = {f(R['s_stop'],1)} mm (stop), k = {f(v('k_hi'),4)} | {f(R['dk_stop_khi'],4)} | {f(R['dk_allow_khi'],4)} | {pf(R['dk_stop_khi_ok'])} |")
    A(f"| s = {f(v('e_axis'),0)} mm, k = {f(v('k_hi'),4)} | {f(R['dk_s100_khi'],4)} | {f(R['dk_allow_khi'],4)} | {pf(R['dk_s100_khi']<=R['dk_allow_khi'])} |")
    A("")
    A("It does not cover: the real instrument and landmark error (no instrument chosen), carriage or rail play, soft-tissue shift, or any measured lever accuracy. These stay assumptions until measured (§8). Clearance below is carried from Rev C (FC round-1 #26), not recomputed for the new loads.")
    A("")
    A(f"Clearance through ROM ({v('n_clr')} points over {f(v('rom_lo'),0)}–{f(v('rom_hi'),0)} deg in the script; every {f(v('clr_tab_step'),0)} deg shown):")
    A("")
    A("| θ (deg) | clearance (mm) |")
    A("|---|---|")
    for r in R["clr_tab"]: A(f"| {f(r['th'],0)} | {f(r['clr'],2)} |")
    A("")
    # ---------------- 6
    A("## 6 Assembly order and bench test plan (fixture only, no people)")
    A("")
    A("Assembly: (1) shaft and bearings into joint housing; (2) capstan drum on shaft; (3) slip limiter set and marked; (4) planetary + motor; (5) capstan rope at pretension; (6) encoder and torque sense; (7) hard stops; (8) link, rail, carriage; (9) cuffs on a rigid fixture arm with adjustable s; (10) driver, e-stop, STO wiring.")
    A("")
    A("| test | setup | pass | fail |")
    A("|---|---|---|---|")
    A(f"| T1 limiter low slip | locked output, ramp torque | no slip below {f(R['lo_req'],3)} N·m joint (or per-k setting) | slip below it |")
    A(f"| T2 limiter slip-hi | as T1 | slips at ≤ {f(R['hi_req'],3)} N·m joint | no slip by then |")
    A(f"| T3 back-driven slip | drive output by hand-torque fixture | slips at ≤ {f(R['T3_lim_j'],3)} N·m joint at k_hi setting (≤ 10 N·m felt) | above it |")
    A(f"| T4 drive peak torque | locked output, firmware cap off on bench | ≥ {f(R['T_j_pk'],3)} N·m joint for {f(v('t_T4'),0)} s | below it |")
    A(f"| T5 continuous | fixture arm horizontal, 2 kg, 40 °C chamber | holds {f(R['T_j_cont'],3)} N·m joint without winding over {f(v('T_wmax'),0)} °C | over limit |")
    A(f"| T6 speed | unloaded fixture, empty-pack voltage {f(R['V_min'],1)} V | joint ≥ {f(R['wj_degs'],1)} deg/s | below it (expected FAIL per §3.6) |")
    A(f"| T7 cuff torque cap | fixture at k = 1.0 and k = {f(v('k_hi'),4)}, force at cuff | felt ≤ {f(v('T_cap'),0)} N·m at any slip and in normal use (reference {f(v('T_ref8'),0)} N·m, not a pass criterion) | above {f(v('T_cap'),0)} |")
    A(f"| T8 shaft proof | static torque {f(R['T_proof'],3)} N·m ({f(v('proof_fac'),1)} × design) | no permanent twist | twist |")
    A(f"| T9 clearance | rotate fixture {f(v('rom_lo'),0)}–{f(v('rom_hi'),0)} deg | ≥ {f(v('clr_min'),0)} mm everywhere | below |")
    A(f"| T10 jam | locked joint, motor at peak command | limiter slips, joint ≤ {f(R['hi_req'],3)} N·m | joint over it |")
    A(f"| T11 user-catch substitute (replaces {v('n_people_BA15')}-person B-A15) | fixture arm with relaxed-arm inertia J {f(R['J'],5)} kg·m² | pass/fail numbers not computed in this rev | — |")
    A("")
    # ---------------- 7
    A("## 7 Safety")
    A("")
    A("| hazard | control | number |")
    A("|---|---|---|")
    A(f"| crush at elbow flexion | hard stops + cuff clearance | clearance ≥ {f(v('clr_min'),0)} mm (min {f(R['clr'],2)} mm) |")
    A(f"| over-torque at the arm | firmware cap {f(v('T_cap'),0)}/k + mechanical limiter | need {f(Dh['need'])} / {f(Dn['need'])} / {f(Df['need'])} N·m (by definition) within the {f(v('T_cap'),0)} N·m cap; fixed limiter felt up to {f(R['felt_hi_khi'],3)} N·m (over); per-k back-driven felt {f(R['perk_felt_cl'],3)} N·m (over, device + rotor); cuff force §3.9 |")
    A("| pinch at capstan and rail | guard covers over rope, drum and carriage | guard design not computed |")
    A("| e-stop | latching e-stop cuts drive via STO (hardware) | STO timing carried from calc_SN5; not recomputed here |")
    A(f"| stored energy | spring/pretension in capstan, battery pack | pack {f(R['V_min'],1)} V min; rope pretension not recomputed |")
    A("| isolation | bench supply isolated from fixture frame; no person in loop in v1 | — |")
    A("| lockout | remove pack / bench supply before changing limiter setting or lever | — |")
    A("")
    # ---------------- 8
    A("## 8 Open risks (ranked) and handoff checklist")
    A("")
    A("| rank | risk | owner |")
    A("|---|---|---|")
    A(f"| 1 | Assist definition and cap. The {f(v('T_cap'),0)} N·m cap is Charlie's decision and an unsourced placeholder. Need {f(Dh['need'])} / {f(Dn['need'])} / {f(Df['need'])} N·m (human-only / without rotor / device + rotor) passes it; against the {f(v('T_ref8'),0)} N·m reference the margins are {f(Dh['ref8_margin'])} / {f(Dn['ref8_margin'])} / {f(Df['ref8_margin'])} N·m and the anthropometric spread ({f(AN['spread']['full']['width'])} N·m) is wider than them. Charlie picks the definition. | Charlie (decision) |")
    A(f"| 2 | Fixed full-range limiter infeasible at {f(v('T_cap'),0)} N·m (needed span {f(R['span'],4)} vs governing allowed {f(R['span_gov_peak'],4)}); per-k set limiter back-driven felt {f(R['perk_felt_cl'],3)} N·m > {f(v('T_cap'),0)} N·m on the device + rotor need. Needs a smaller spread than {f(v('spread'),4)} or margin {f(SW['lim_margin'][0]['v'],2)}. | Charlie / Hardware Engineer |")
    A(f"| 3 | Existing limiter slips at static hold of 2 kg at k = 1.0 (by {f(-R['hold_margin_lim'],4)} N·m); existing clamp blocks need below k = {f(R['clamp_k_min'],4)}; firmware cap {f(v('T_cap'),0)}/k is above the clamp below k = {f(R['fw_k_over_clamp'],4)}. | Hardware Engineer |")
    A(f"| 4 | Motor speed SF {f(R['spd_SF'],4)} < {f(v('SF_speed'),1)} at k_hi with lossless-lever assumption A13; passes if A13 is wrong, at ≤ {f(S['w_speed'],1)} deg/s, or Kt ≤ {f(S['Kt_speed'],4)}. | Hardware Engineer |")
    A(f"| 5 | **Unsourced placeholders:** the {f(v('T_cap'),0)} N·m cap (decision, no source) and the {f(v('T_ref8'),0)} N·m reference; cuff force {f(R['F_cap_100'],1)} / {f(R['F_cap_stop'],1)} N and pressure (§3.9) have no limit and an assumed contact area; the {f(v('m_arm_lim'),1)} kg arm-borne limit; per-k lever accuracy (must be verified: allowed Δk {f(R['dk_allow_klo'],4)} at k = {f(v('k_lo'),1)}). | Charlie / Researchy / Hardware Engineer |")
    A(f"| 6 | Unverified material data: steel yield {f(v('Sy_steel'),0)} MPa (pass by {f(st['SF_margin'],4)}); aluminium {f(v('Sy_al'),0)} MPa minimum basis taken from FC, not sourced by me; the carried Ø {f(al['d_car'],0)} mm Al shaft fails on it. | FC / Hardware Engineer |")
    A(f"| 7 | Mass sum {f(R['m_arm'],3)} kg excludes the larger limiter, the larger shaft and a planetary stage rated to {f(R['pl_rating_req'],3)} N·m; masses not computed. | Hardware Engineer |")
    A("| 8 | Not computed (FC #26, #31): clearance for the new loads (carried from Rev C), shaft combined bending + fatigue, bearing seats and fits, limiter slip drift over 0–40 °C, guard design, STO/e-stop timing for new torques (STO), user-catch substitute pass/fail (T11), 0 °C pack, battery for the new duty. | Hardware Engineer |")
    A("")
    A("Handoff checklist (every 'must be verified'):")
    A("")
    A("| # | item | value used |")
    A("|---|---|---|")
    hv = [
        ("segment mass fractions (Winter)", f"{f(v('f_forearm'),3)} / {f(v('f_hand'),3)}"),
        ("drivetrain efficiency", f"η_pl {f(v('eta_pl'),2)}, η_cap {f(v('eta_cap'),2)}"),
        ("motor peak / continuous / Kt / R / rotor J", f"{f(v('Tm_pk'),2)} / {f(v('Tm_cont'),2)} N·m, {f(v('Kt'),2)} N·m/A, {f(v('R_ll'),2)} Ω, {f(v('J_rot')*1e6,1)}×10⁻⁶ kg·m²"),
        ("winding temperature limit", f"{f(v('T_wmax'),0)} °C"),
        ("shaft yield, steel (UNVERIFIED) / Al minimum basis (UNVERIFIED) / Al typical (alternative)", f"{f(v('Sy_steel'),0)} / {f(v('Sy_al'),0)} / {f(v('Sy_al_typ'),0)} MPa"),
        ("stress concentration Kts", f"{f(v('Kts'),1)}"),
        ("limiter band ratio and spread", f"{f(R['r_band'],4)} / {f(v('spread'),4)}"),
        ("planetary output rating", f"≥ {f(R['pl_rating_req'],3)} N·m"),
        ("driver current", f"{f(R['I_pk'],3)} A peak"),
        ("shaft fit limits", "ISO 286 table"),
        ("arm caps: governing / reference", f"{f(v('T_cap'),0)} N·m (decision) / {f(v('T_ref8'),0)} N·m: UNSOURCED placeholders"),
        ("arm-borne mass limit", f"{f(v('m_arm_lim'),1)} kg: UNSOURCED placeholder; larger limiter and shaft not in the sum"),
        ("per-k lever accuracy", f"allowed Δk {f(R['dk_allow_klo'],4)} at k = {f(v('k_lo'),1)}: must be verified"),
        ("cuff contact-area fraction", f"{f(v('f_contact'),2)}: UNSOURCED assumption"),
        ("de Leva male segment parameters", "as recalled, must be verified against the table"),
        ("clearance (FC #26) and STO, T11, guarding, drift 0–40 °C, 0 °C pack (FC #31)", "not computed for the new torques"),
        ("lever measurement error", f"±{f(v('ds'),1)} / ±{f(v('dd'),1)} mm"),
    ]
    for i, (a, b) in enumerate(hv, 1): A(f"| {i} | {a} | {b} |")
    A("")
    # ---------------- 9
    A("## 9 Appendix: calc script")
    A("")
    A("Full script `calc_SN5_DailyLiving_RevB.py` (renderer and numcheck are beside it in /workspace/exo/):")
    A("")
    A("```python")
    L.append((ROOT / "calc_SN5_DailyLiving_RevB.py").read_text().rstrip("\n"))
    A("```")
    return "\n".join(L) + "\n"

if __name__ == "__main__":
    (ROOT / "SN5_DailyLiving_Package_RevB.md").write_text(build())
    print("wrote SN5_DailyLiving_Package_RevB.md")
