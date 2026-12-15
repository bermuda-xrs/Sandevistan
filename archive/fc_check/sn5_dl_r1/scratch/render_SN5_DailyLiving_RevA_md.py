"""Render SN5_DailyLiving_Package_RevA.md from SN5_DailyLiving_RevA_out.json only (no numbers typed by hand)."""
import json
from pathlib import Path
ROOT = Path("/workspace/exo")

def build():
    O = json.loads((ROOT / "SN5_DailyLiving_RevA_out.json").read_text())
    R, P, XC, S, M = O["R"], O["P"], O["XC"], O["SOLVE"], O["meta"]
    C = R["chk"]; SW = O["sweeps"]
    def v(k): x = P[k]; return x["v"] if isinstance(x, dict) else x
    def f(x, d=3): return f"{x:.{d}f}"
    def pf(b): return "PASS" if b else "FAIL"
    st, al = R["shaft"]["steel"], R["shaft"]["al"]
    L = []; A = L.append
    A(f"# {M['name']} — Rev {M['rev']} — {M['date']}")
    A("")
    A(f"S-N5 sizing for the daily-living target. Text only, bench only (no human trials). Author: {M['author']}. Status: **not verified**; for Fact Checker Bot round 1 of 3. "
      f"Every number below is rendered from `SN5_DailyLiving_RevA_out.json`, written by `calc_SN5_DailyLiving_RevA.py`. No parts, models or part numbers: required specs only.")
    A("")
    A("**Headline (read this first)**")
    A("")
    A(f"- The new arm-side need is **{f(R['need'])} N·m**, not lower than the old {f(XC['old_need'])} N·m. It is {f(R['need_ratio_old'])}× the old value (+{f(R['need_delta_old'])} N·m).")
    A(f"- Why: the old {f(XC['old_need'])} N·m was not a sports-speed number. It came from the calc_SN5 min-jerk reach at the same {f(v('w_pk'),0)} deg/s, where peak acceleration was only {f(XC['old_apk_degs'],1)} deg/s² (move time {f(XC['old_Tm'],4)} s). The {f(v('w_pk'),0)}/{f(v('a_pk'),0)} target with 2 kg at the worst posture is harsher. (The {f(v('w_bd_old'),0)} deg/s figure in calc_SN5 is the back-drive bus design speed, a separate item.) This reproduces exactly in the script (cross-check assert).")
    A(f"- The 8 N·m felt cap is violated at **every** lever from {f(v('k_lo'),1)} to {f(v('k_hi'),4)}, by {f(-R['felt_margin'])} N·m ({f(R['felt_over_pct'],2)} %). Both need and cap are arm side, so the lever does not change this. The 10 N·m peak cap holds (SF {f(R['peak_SF'])}).")
    A(f"- A fixed full-range limiter fails at both caps: span needed {f(R['span'],4)}, span allowed {f(R['span_allow_felt'],4)} (8 N·m) and {f(R['span_allow_peak'],4)} (10 N·m).")
    A(f"- The existing limiter ({f(v('lim_lo'))}–{f(v('lim_hi'))} N·m) and clamp ({f(v('T_clamp'))} N·m) cannot carry the new need at k = {f(v('k_lo'),1)}. They cover it only above k = {f(R['lim_k_min'],4)} and k = {f(R['clamp_k_min'],4)}.")
    A(f"- Checks: {O['n_pass']} of {O['n_chk']} pass. The failures are torque-budget conflicts plus the motor speed SF at k_hi (§3.6). Shafts, mass, clearance, lever stack and hard-stop stack pass.")
    A("")
    # ---------------- 0
    A("## 0 Assumptions")
    A("")
    A("Tags: G = given (Charlie/Seren), C = carried from Rev C / Rev U / Rev V, A = assumption (unsourced), V = must be verified against a datasheet or standard.")
    A("")
    A("| # | item | value | tag | why | what changes if wrong (from sweep) |")
    A("|---|---|---|---|---|---|")
    rows = [
        ("A1", "payload in hand", f"{f(v('m_pay'),1)} kg at {f(v('pay_off'),2)} m past wrist", "G", "daily-living target", f"need ≤ 8 N·m only at payload ≤ {f(S['pay_felt'],3)} kg; 10 N·m cap fails at {f(SW['m_pay'][-1]['v'],1)} kg"),
        ("A2", "assist fraction", f"{f(v('assist'),2)}", "G", "daily-living target", f"need ≤ 8 N·m only at assist ≤ {f(S['assist_felt'],4)}; 10 N·m cap fails at {f(SW['assist'][-1]['v'],2)}"),
        ("A3", "peak elbow speed", f"{f(v('w_pk'),0)} deg/s", "G", "daily-living target", f"motor speed SF ≥ {f(v('SF_speed'),1)} only at ≤ {f(S['w_speed'],1)} deg/s"),
        ("A4", "peak elbow accel", f"{f(v('a_pk'),0)} deg/s²", "G", "daily-living target", f"need ≤ 8 N·m only at ≤ {f(S['a_felt'],1)} deg/s²"),
        ("A5", "worst posture = peak accel at max gravity moment (forearm horizontal) + peak speed", f"θ = {f(R['th_gmax'],1)} deg", "A", "conservative coincident bound (design basis)", f"realistic min-jerk profile gives {f(R['prof_need'])} N·m (below 8 N·m by {f(R['prof_felt_margin'])} N·m)"),
        ("A6", "user body mass", f"{f(v('m_body'),0)} kg; segment fractions {f(v('f_forearm'),3)} / {f(v('f_hand'),3)}", "C/V", "Rev C A1/A2 (Winter tables, must verify)", f"{f(SW['m_body'][0]['v'],0)} kg: need {f(SW['m_body'][0]['need'])} N·m (felt cap passes); {f(SW['m_body'][-1]['v'],0)} kg: {f(SW['m_body'][-1]['need'])} N·m"),
        ("A7", "relaxed-arm viscous term b_h", f"{f(v('b_h'),1)} N·m·s/rad", "C", "calc_SN5 S12 defensible bound", f"{f(SW['b_h'][-1]['v'],1)} N·m·s/rad: need {f(SW['b_h'][-1]['need'])} N·m; per-k limiter breaks the 10 N·m cap"),
        ("A8", "device on forearm, carriage, reflected rotor in J", f"J = {f(R['J'],5)} kg·m², Mr = {f(R['Mr'],6)} kg·m", "C", "calc_SN5 arm_model (re-implemented, assert-checked)", "fixed; rotor term is from the Rev C rotor spec"),
        ("A9", "arm caps at 100 mm device axis", f"{f(v('T_felt'),0)} N·m felt / {f(v('T_peak'),0)} N·m peak", "G, UNSOURCED placeholder", "Seren parameter block", f"felt cap {f(SW['T_felt'][-1]['v'],0)} N·m turns the felt-cap fails to PASS"),
        ("A10", "fitting rule lever range", f"k = {f(v('k_lo'),1)} … {f(v('k_hi'),4)}", "G", "Charlie 2026-11-28", "k < 1 raises joint need as need/k; see §3.3 lever table"),
        ("A11", "limiter low-slip margin", f"{f(v('lim_margin'),2)} × joint need", "A", "no source; slip must not fire in normal use", f"{f(SW['lim_margin'][0]['v'],2)}: per-k back-driven felt passes 10 N·m"),
        ("A12", "limiter band ratio and planetary spread", f"{f(R['r_band'],4)} and {f(v('spread'),4)}", "C", "Rev U / Rev V limiter", "carried; not swept"),
        ("A13", "lossless lever (joint speed = k × elbow speed)", f"speed factor {f(R['kspd'],4)}", "A", "torque ratio k implies speed ratio 1/k at the arm", f"if speed is not multiplied: motor speed SF passes"),
        ("A14", "drivetrain", f"N = {v('N_pl')} × {v('N_cap')} = {R['N']}, η = {f(R['eta'],3)}", "C/V", "Rev C A9", "η must verify"),
        ("A15", "motor required specs (not a part)", f"peak {f(v('Tm_pk'),2)} N·m, cont. {f(v('Tm_cont'),2)} N·m, Kt {f(v('Kt'),2)} N·m/A, R {f(v('R_ll'),2)} Ω, rotor J {f(v('J_rot')*1e6,1)}×10⁻⁶ kg·m²", "C/V", "Rev C A10 spec values", f"speed SF ≥ {f(v('SF_speed'),1)} needs Kt ≤ {f(S['Kt_speed'],4)} N·m/A"),
        ("A16", "pack minimum voltage", f"{v('n_cell')} × {f(v('V_cell_min'),1)} V = {f(R['V_min'],1)} V", "C", "calc_SN5 S23", f"{f(SW['V_cell_min'][-1]['v'],1)} V/cell: speed SF passes"),
        ("A17", "winding limit / rating ambient", f"{f(v('T_wmax'),0)} °C / {f(v('T_rate_amb'),0)} °C", "A/V", "continuous rating derated to 40 °C ambient", f"derate factor {f(R['derate'],4)}"),
        ("A18", "shaft yield placeholders", f"steel {f(v('Sy_steel'),0)} MPa, aluminium {f(v('Sy_al'),0)} MPa; τ_y = 0.577 Sy", "A/V", "generic, must be verified", f"steel {f(SW['Sy_steel'][0]['v'],0)} MPa → {f(SW['Sy_steel'][0]['shaft_steel'],0)} mm"),
        ("A19", "torsional stress concentration", f"Kts = {f(v('Kts'),1)}", "A", "keyway/flat placeholder", f"Kts {f(SW['Kts'][-1]['v'],1)} → steel {f(SW['Kts'][-1]['shaft_steel'],0)} mm"),
        ("A20", "lever measurement error", f"s ±{f(v('ds'),1)} mm, d ±{f(v('dd'),1)} mm", "C (Rev V assumption)", "no instrument chosen", "drives lever stack, §5"),
        ("A21", "guard band on lever", f"Δk {f(v('guard_dk'),4)}", "C (FC Rev V minor #21)", "lever can read high", f"true lever {f(R['k_guard'],4)}: joint need {f(R['nj_guard'])} N·m"),
        ("A22", "ambient", f"{f(v('T_amb_lo'),0)}–{f(v('T_amb_hi'),0)} °C", "G", "parameter block", "limiter slip drift with temperature: not computed"),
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
    A(f"| peak (design basis) | gravity max + peak accel + viscous, coincident | {f(R['need'])} | {f(R['nj_klo'])} | {f(R['nj_khi'])} | {f(v('w_pk'),0)} deg/s elbow; {f(R['wj_degs'],1)} deg/s joint at k_hi |")
    A(f"| start/stop | peak accel term alone (inertia) | {f(R['start_arm'])} | {f(R['start_j_klo'])} | {f(R['start_j_khi'])} | {f(v('a_pk'),0)} deg/s² |")
    A(f"| fault: user back-drive | arm peak cap imposed by user at k = 1.0 | {f(v('T_peak'),0)} | {f(R['user_bd_j'])} | {f(v('T_clamp'))} | — |")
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
    A(f"No architecture meets the 8 N·m felt cap at 50 % assist with 2 kg on the coincident bound, because the need itself ({f(R['need'])} N·m) is above it. Any limiter with a non-zero band puts the slip-hi felt torque higher still. That needs a decision (§8).")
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
    A(f"| felt cap check | 8 − need | | margin {f(R['felt_margin'])} N·m, SF {f(R['felt_SF'],4)} → {pf(C['need <= felt cap (any k)'])} |")
    A(f"| peak cap check | 10 − need | | margin {f(R['peak_margin'])} N·m, SF {f(R['peak_SF'],4)} → {pf(C['need <= peak cap (any k)'])} |")
    A(f"| Rev C cross-check (no rotor, no carriage) | 0.5(Tg + Jα) | Rev C J {f(XC['revC_J'],5)} | {f(XC['revC_T_as'])} N·m; rotor term J_ref {f(XC['Jref'],4)} kg·m² explains the difference |")
    A("")
    A(f"### 3.2 Realistic-profile check (not the design basis)")
    A("")
    A(f"Min-jerk move that hits both peaks: move {f(R['prof_D'],2)} deg in {f(R['prof_Tm'],4)} s, started at every 1 deg across the ROM, both directions. Peak need {f(R['prof_need'])} N·m at θ {f(R['prof_th'],1)} deg; peak positive power {f(R['prof_P'],2)} W. "
      f"On this profile the felt cap holds with {f(R['prof_felt_margin'])} N·m to spare. That margin is small and depends on A5; I keep the coincident bound as the design basis.")
    A("")
    A("### 3.3 Joint need over the lever, and the k < 1 picture")
    A("")
    A("| k | joint need (N·m) | existing limiter low slip ≥ need | existing clamp ≥ need | felt at existing slip-hi (N·m) | felt at existing clamp (N·m) | firmware joint cap 8/k (N·m) | joint speed (deg/s) |")
    A("|---|---|---|---|---|---|---|---|")
    for r in O["lever_rows"]:
        A(f"| {f(r['k'],4)} | {f(r['nj'])} | {pf(r['lim_ok'])} | {pf(r['clamp_ok'])} | {f(r['felt_lim_hi'],3)} | {f(r['felt_clamp'],3)} | {f(r['firm_cap_j'],3)} | {f(r['wj'],1)} |")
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
    A(f"| limiter slip-hi × k_hi ≤ 8 | {f(R['lim_hi_felt_khi'],3)} | {f(v('T_felt'),0)} | {f(R['lim_hi_felt_margin'],3)} | {pf(C['existing limiter high slip x k_hi <= felt cap'])} (over 8 above k = {f(R['lim_felt_k_over8'],4)}) |")
    A(f"| clamp × k_hi ≤ 10 | {f(R['clamp_felt_khi'],3)} | {f(v('T_peak'),0)} | {f(R['clamp_felt_margin'],3)} | {pf(C['existing clamp x k_hi <= peak cap'])} |")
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
    A(f"| fixed: felt slip-hi at k_hi | slip-hi × k_hi | {f(R['felt_hi_khi'],3)} N·m | 8 / 10 | {pf(C['fixed limiter, full range, slip-hi x k_hi <= felt cap'])} / {pf(C['fixed limiter, full range, slip-hi x k_hi <= peak cap'])} |")
    A(f"| fixed: felt back-driven at k_hi | clamp × k_hi | {f(R['felt_cl_khi'],3)} N·m | 10 | {pf(C['fixed limiter, full range, back-driven clamp x k_hi <= peak cap'])} |")
    A(f"| fixed: span needed vs allowed | k_hi/k_lo vs cap/(margin·need·ratio) | {f(R['span'],4)} vs {f(R['span_allow_felt'],4)} (8) / {f(R['span_allow_peak'],4)} (10) | — | FAIL / FAIL |")
    A(f"| fixed: largest k_hi with k_lo = 1.0 | k_lo × allowed span | {f(R['khi_max_felt'],4)} (8) / {f(R['khi_max_peak'],4)} (10) | — | below 1.0 at 8 N·m: no lever range works |")
    A(f"| fixed: smallest k_lo with k_hi kept | k_hi / allowed span | {f(R['klo_min_felt'],4)} (8) / {f(R['klo_min_peak'],4)} (10) | — | — |")
    A(f"| fixed: largest need that fits full range | cap/(margin·ratio·span) | {f(R['need_max_fixed_felt'])} (8) / {f(R['need_max_fixed_peak'])} (10) N·m | — | — |")
    A(f"| per-k set: felt slip-hi | margin × need × ratio | {f(R['perk_felt_hi'],3)} N·m | 8 / 10 | {pf(C['per-k set limiter, slip-hi felt <= felt cap'])} / {pf(C['per-k set limiter, slip-hi felt <= peak cap'])} |")
    A(f"| per-k set: felt back-driven | margin × need × spread | {f(R['perk_felt_cl'],3)} N·m | 10 | {pf(C['per-k set limiter, back-driven felt <= peak cap'])} |")
    A(f"| guard band case | true k = {f(R['k_guard'],4)} | low slip {f(R['lo_req_guard'])} N·m; fixed felt slip-hi {f(R['felt_hi_khi_guard'],3)} N·m | — | worse than k = 1.0 |")
    A("")
    A("What would make each pass (bisection in the script, other inputs at base):")
    A("")
    A("| target | largest assist | largest payload (kg) |")
    A("|---|---|---|")
    A(f"| need ≤ 8 N·m felt | {f(S['assist_felt'],4)} | {f(S['pay_felt'],3)} |")
    A(f"| fixed full-range limiter at 8 N·m | {f(S['assist_fixed_felt'],4)} | — |")
    A(f"| fixed full-range limiter at 10 N·m (slip-hi and back-driven) | {f(S['assist_fixed_peak'],4)} | {f(S['pay_fixed_peak'],3)} |")
    A(f"| per-k set limiter, slip-hi ≤ 8 N·m | {f(S['assist_perk_felt'],4)} | — |")
    A(f"| per-k set limiter at 10 N·m (slip-hi and back-driven) | {f(S['assist_perk_peak'],4)} | {f(S['pay_perk_peak'],3)} |")
    A("")
    A("### 3.6 Drive: gear chain, torque, speed, power")
    A("")
    A("| quantity | formula | value | spec / SF |")
    A("|---|---|---|---|")
    A(f"| gear chain | N = N_pl × N_cap, η = η_pl × η_cap | {R['N']}, {f(R['eta'],3)} | must verify η |")
    A(f"| joint peak torque (drive output) | need / k_lo | {f(R['T_j_pk'])} N·m | spec ≥ {f(R['T_j_pk_spec'])} N·m at SF {f(v('SF_motor'),1)} |")
    A(f"| joint continuous torque | hold / k_lo | {f(R['T_j_cont'])} N·m | — |")
    A(f"| firmware joint cap | 8 / k | {f(R['firm_cap_j_klo'])} N·m at k = 1.0, {f(R['firm_cap_j_khi'])} N·m at k_hi | below need at every k (felt-cap conflict) |")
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
    A(f"Design torque T = max(10 N·m / k_lo, required back-driven slip, existing clamp) = **{f(R['T_sh'],3)} N·m**. d = (16·T·SF·Kts / (π·τ_y))^(1/3), τ_y = 0.577·Sy, SF = {f(v('SF_shaft'),1)}, Kts = {f(v('Kts'),1)}. Rounded up to whole mm.")
    A("")
    A("| material (placeholder) | Sy (MPa) | d required (mm) | d spec (mm) | τ at d spec with Kts (MPa) | SF on torsional yield | result |")
    A("|---|---|---|---|---|---|---|")
    A(f"| steel | {f(st['Sy'],0)} | {f(st['d_req'],3)} | {f(st['d_sel'],0)} | {f(st['tau'],2)} | {f(st['SF'],3)} | {pf(C['shaft (steel) SF >= 3 on torsional yield'])} |")
    A(f"| aluminium | {f(al['Sy'],0)} | {f(al['d_req'],3)} | {f(al['d_sel'],0)} | {f(al['tau'],2)} | {f(al['SF'],3)} | {pf(C['shaft (al) SF >= 3 on torsional yield'])} |")
    A("")
    A("Torsion only. Combined bending from link and cable loads, fatigue, and bearing seats: not computed (§8).")
    A("")
    A("### 3.8 Sensitivity sweeps (other inputs at base)")
    A("")
    labels = dict(m_pay="payload (kg)", assist="assist fraction", k_lo="lever k_lo", w_pk="peak speed (deg/s)", a_pk="peak accel (deg/s²)",
                  T_felt="felt cap (N·m)", b_h="b_h (N·m·s/rad)", m_body="body mass (kg)", lim_margin="limiter margin",
                  Sy_steel="steel Sy (MPa)", Tm_pk="motor peak spec (N·m)", Kts="Kts", ideal_link="lossless lever (A13)", V_cell_min="cell min (V)")
    for name, rows_ in SW.items():
        A(f"**{labels[name]}**")
        A("")
        A("| value | need arm (N·m) | joint need k_lo (N·m) | profile need (N·m) | per-k felt slip-hi (N·m) | fixed felt slip-hi k_hi (N·m) | motor torque SF | motor speed SF | power (W) | steel shaft (mm) | flips vs base |")
        A("|---|---|---|---|---|---|---|---|---|---|---|")
        for r in rows_:
            val = str(r["v"]) if isinstance(r["v"], bool) else f(r["v"], 4 if name == "k_lo" else 2)
            fl = "; ".join(f"{c}: {d}" for c, d in r["flips"]) or "none"
            A(f"| {val} | {f(r['need'])} | {f(r['nj_klo'])} | {f(r['prof_need'])} | {f(r['perk_felt_hi'],3)} | {f(r['felt_hi_khi'],3)} | {f(r['Tm_SF'],3)} | {f(r['spd_SF'],3)} | {f(r['P_out'],2)} | {f(r['shaft_steel'],0)} | {fl} |")
        A("")
    A("Summary of pass → fail flips: payload ≥ " + f(SW['m_pay'][5]['v'],1) + " kg or assist ≥ " + f(SW['assist'][3]['v'],2) +
      " (per-k slip-hi over 10 N·m, motor continuous SF); payload " + f(SW['m_pay'][6]['v'],1) + " kg or assist " + f(SW['assist'][4]['v'],2) +
      " (need over 10 N·m); accel ≥ " + f(SW['a_pk'][3]['v'],0) + " deg/s² and b_h " + f(SW['b_h'][2]['v'],1) + " (per-k slip-hi over 10 N·m); k_lo ≤ " + f(SW['k_lo'][2]['v'],1) +
      " (motor continuous SF; motor peak SF at " + f(SW['k_lo'][0]['v'],4) + "); body mass " + f(SW['m_body'][2]['v'],0) + " kg (motor continuous SF).")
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
        ("slip limiter", "1", f"low slip {f(R['lo_req'],3)} N·m (k = 1.0) or per-k set, band ratio ≤ {f(R['r_band'],4)}, back-driven ≤ felt 10 N·m / k", "friction or spring-wrap slip clutch", "—", "must be verified against datasheet"),
        ("joint output shaft", "1", f"Ø ≥ {f(st['d_sel'],0)} mm steel (Sy ≥ {f(v('Sy_steel'),0)} MPa) or Ø ≥ {f(al['d_sel'],0)} mm Al (Sy ≥ {f(v('Sy_al'),0)} MPa), T design {f(R['T_sh'],3)} N·m", "solid shaft with flat/key", "machined", "must be verified against datasheet (material cert)"),
        ("joint encoder + torque sense", "1", "measures joint angle, speed and torque for the firmware cap 8/k", "absolute encoder + strain-gauge torque sense", "—", "must be verified against datasheet"),
        ("motor driver", "1", f"peak ≥ {f(R['I_pk'],3)} A, cont. ≥ {f(R['I_cont'],3)} A, bus {f(R['V_min'],1)} V minimum, STO input", "BLDC servo driver", "—", "must be verified against datasheet"),
        ("forearm interface (P+R rail)", "1", f"lever range k {f(v('k_lo'),1)}–{f(v('k_hi'),4)}, lever measurement s ±{f(v('ds'),1)} mm, d ±{f(v('dd'),1)} mm", "ball-guide rail + carriage + link", "Al link", "must be verified against datasheet"),
        ("cuffs and straps", "2", f"clearance ≥ {f(v('clr_min'),0)} mm through ROM", "shell cuffs", "polymer shell", "must be verified against datasheet"),
        ("hard stops", "2", f"angle WC ≤ {f(v('stop_ang_lim'),1)} deg", "steel stop pin", "steel pin in Al", "known standard (pin), geometry from Rev C"),
        ("e-stop + STO wiring", "1", "removes drive torque in hardware", "latching e-stop", "—", "must be verified against datasheet"),
    ]
    for b in bom: A("| " + " | ".join(b) + " |")
    A("")
    A(f"Arm-borne mass (Rev C budget, carried): {f(R['m_arm'],3)} kg vs {f(v('m_arm_lim'),1)} kg limit, margin {f(R['m_arm_margin'],3)} kg → {pf(C['arm-borne mass <= 1.5 kg'])}. The shaft change is not yet in the budget. Rough cost (estimate, Rev C items): {R['cost_total']} USD.")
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
    A(f"| lever measurement at k = 1.0 (s = d = {f(v('e_axis'),0)} mm) | elbow axis landmark, device axis | s ±{f(v('ds'),1)}, d ±{f(v('dd'),1)} mm | Δk WC {f(R['dk_wc'],4)} / RSS {f(R['dk_rss'],4)} vs guard {f(v('guard_dk'),4)} | {pf(C['lever stack WC <= guard band'])} |")
    A(f"| forearm cuff vs upper cuff | upper-arm axis | Rev C geometry | min clearance {f(R['clr'],2)} mm at {f(R['clr_th'],1)} deg; static (at {f(v('rom_lo'),0)} deg) {f(R['clr_static'],2)} mm | margin {f(R['clr_margin'],2)} mm → {pf(C['cuff clearance >= 10 mm through full ROM'])} |")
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
    A(f"| T7 felt cap | fixture at k = 1.0 and k = {f(v('k_hi'),4)}, force at cuff | felt ≤ {f(v('T_felt'),0)} N·m in normal use, ≤ {f(v('T_peak'),0)} N·m at any slip | above either |")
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
    A(f"| over-torque at the arm | firmware cap 8/k + mechanical limiter | felt cap breached by need itself ({f(R['need'])} N·m); fixed limiter felt up to {f(R['felt_hi_khi'],3)} N·m |")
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
    A(f"| 1 | Need {f(R['need'])} N·m is above the 8 N·m felt cap at every k. Choices: accept 10 N·m as the working cap, lower assist to ≤ {f(S['assist_felt'],4)}, payload ≤ {f(S['pay_felt'],3)} kg, accel ≤ {f(S['a_felt'],1)} deg/s², or use the profile basis ({f(R['prof_need'])} N·m). | Charlie (decision) |")
    A(f"| 2 | Fixed full-range limiter infeasible at both caps; per-k set limiter back-driven felt {f(R['perk_felt_cl'],3)} N·m > 10 N·m. Needs a smaller spread than {f(v('spread'),4)} or margin {f(SW['lim_margin'][0]['v'],2)}. | Charlie / Hardware Engineer |")
    A(f"| 3 | Existing limiter slips at static hold of 2 kg at k = 1.0 (by {f(-R['hold_margin_lim'],4)} N·m) and existing clamp blocks need below k = {f(R['clamp_k_min'],4)}. | Hardware Engineer |")
    A(f"| 4 | Motor speed SF {f(R['spd_SF'],4)} < {f(v('SF_speed'),1)} at k_hi with lossless-lever assumption A13; passes if A13 is wrong, at ≤ {f(S['w_speed'],1)} deg/s, or Kt ≤ {f(S['Kt_speed'],4)}. | Hardware Engineer |")
    A("| 5 | 8 and 10 N·m caps are unsourced placeholders. | Researchy / Charlie |")
    A("| 6 | Not computed: shaft combined bending + fatigue, bearing seats and fits, limiter slip drift over 0–40 °C, guard design, STO/e-stop timing for new torques, fixture pass/fail for the B-A15 substitute, battery for the new duty. | Hardware Engineer |")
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
        ("shaft yield, steel / Al", f"{f(v('Sy_steel'),0)} / {f(v('Sy_al'),0)} MPa"),
        ("stress concentration Kts", f"{f(v('Kts'),1)}"),
        ("limiter band ratio and spread", f"{f(R['r_band'],4)} / {f(v('spread'),4)}"),
        ("planetary output rating", f"≥ {f(R['pl_rating_req'],3)} N·m"),
        ("driver current", f"{f(R['I_pk'],3)} A peak"),
        ("shaft fit limits", "ISO 286 table"),
        ("arm caps 8 / 10 N·m", "UNSOURCED placeholder"),
        ("lever measurement error", f"±{f(v('ds'),1)} / ±{f(v('dd'),1)} mm"),
    ]
    for i, (a, b) in enumerate(hv, 1): A(f"| {i} | {a} | {b} |")
    A("")
    # ---------------- 9
    A("## 9 Appendix: calc script")
    A("")
    A("Full script `calc_SN5_DailyLiving_RevA.py` (renderer and numcheck are beside it in /workspace/exo/):")
    A("")
    A("```python")
    L.append((ROOT / "calc_SN5_DailyLiving_RevA.py").read_text().rstrip("\n"))
    A("```")
    return "\n".join(L) + "\n"

if __name__ == "__main__":
    (ROOT / "SN5_DailyLiving_Package_RevA.md").write_text(build())
    print("wrote SN5_DailyLiving_Package_RevA.md")
