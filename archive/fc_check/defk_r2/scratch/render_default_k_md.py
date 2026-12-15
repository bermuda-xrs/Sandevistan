"""Formats default_k_out.json into Default_k_proposal_RevB.md. Formatting only: every number is read from the JSON.
Run after calc_default_k.py: python3 render_default_k_md.py"""
import json
R = json.load(open("/workspace/exo/default_k_out.json"))
I = R["inputs"]; K = R["k"]; NB = R["need_basis"]; PC = R["pct"]; LV = R["levers"]
kr = f"{K['recommended']:.2f}"; ks = f"{K['stab']:.2f}"; kf = f"{K['fallback_uncomp']:.2f}"
def f(x, n=3): return f"{x:.{n}f}"
LN = [("k_hi", "k_hi"), ("nominal", "nominal"), ("aligned", "aligned"), ("k_lo", "k_lo")]
def lvl(nm): return {"k_hi": f(LV["k_hi"], 4), "nominal": f(LV["nominal"], 3), "aligned": "1", "k_lo": f(LV["k_lo"], 4)}[nm]
hdr_lv = " | ".join(f"{n} {lvl(n)}" for n, _ in LN)
D = R["drop"]
SM = R["satm"]; PP = R["probe_peaks"]; SW = R["sweep"]; AC = R["a_cross"]; FR = R["frame"]; PL = R["probe_lever"]
def cell(x, lim=2.0): return f"**{x:.2f}**" if x <= lim else f"{x:.2f}"

out = []
w = out.append
w("# Default assist gain k proposal — Rev B — 2026-11-28\n")
w(f"""**Change log (Rev A to Rev B, after Fact Checker Bot round 1).**
- Joint need, slip and clamp are now checked across the full Rev U lever range {f(LV['k_lo'],4)} to {f(LV['k_hi'],4)}, not only at k_hi. The Rev A claim that no cell saturates is removed (sections 3, 5, 6).
- Innovator's probe (0.2·τ_h, or a fixed {f(I['probe_fixed'],2)} N·m) is in the limit checks. **The pick moves from k = {ks} to k = {kr}.**
- The controller frame is now a required spec, with a fallback k = {kf} (section 7).
- a ≤ {f(I['a_hi'],1)} is labelled a simulation assumption. The sweep now runs to a = 2.0 (section 8).
- New section "S-N5 need basis (FC flag)": the {f(I['T_need'])} N·m need is an arm-side torque used as joint side. **High-impact S-N5 finding, needs Charlie's call.**
- Minor fixes: official B-A15 clamp-start is {f(D['clamp_hold']['t10'],2)} ms / {f(D['clamp_hold']['margin'],2)} ms margin; the 10 N·m ÷ k_hi = {f(I['ten_over_khi'])} N·m cite is Rev U §2 L206; the {f(I['cap_arm_HE_derived'],2)} N·m figure is HE-derived ({f(I['T_need'])} × k_hi), not a Rev U number; share-law linearity and the soft 0.5 line are stated.

Rev A files are kept (`*_RevA.*`). This is a control-gain proposal, not a mechanical redesign. Every number is from `calc_default_k.py` (output `default_k_out.json`, formatted by `render_default_k_md.py`). Drop figures are SYNTHETIC (B-A15 model, worst D-4 cell: e-stop +5 %, STO {f(I['sto_b_ms'],0)} ms). The letter k below is the force-assist gain; the Rev U lever is written "lever" or k_hi.

**Recommendation: default k = {kr}, with a lever-compensated (arm-frame) controller as a required spec.** If the firmware cannot meet that spec, use k = {kf}. Both depend on a firmware limit: assist plus probe, in joint torque, held at or under {f(I['T_slip_lo'])} N·m. Lower k alone cannot protect lever values below 1 (section 6).
""")

w("## 0 Assumptions\n")
w("| Item | Value | Why | What changes if wrong |\n|---|---|---|---|")
w(f"| 1× reference load L | {f(I['L_ref'])} N·m (arm side) | Package Winter fractions, {f(I['m_body'],0)} kg body, plus a {f(I['m_cup'],1)} kg cup at the A4 payload offset. Forearm+hand alone is {f(I['G_fah'])} N·m. Charlie allowed submaximal loaded holds. | Share does not depend on L until a limit bites. Sensitivities: FC forearm+hand {f(I['L_fah_FC'][0],2)}–{f(I['L_fah_FC'][1],2)} N·m; Innovator N3 cup {f(I['L_cup_N3'][0],2)}–{f(I['L_cup_N3'][1],2)} N·m (probe check uses {f(I['L_N3_hi_exact'])}). |")
w(f"| Stability line | {f(I['share_lim'],1)} | Team-cited (TBME 2013; arXiv 2611.03418). A soft, condition-specific guideline from proportional force-to-force studies, not a hard limit. UNVERIFIED here. | If it is {f(0.40,2)}, k must fall to {f(R['sens_thr']['0.40']['k_bound'])} at a = {f(I['a_hi'],1)} (no margin) or {f(R['sens_thr']['0.40']['k_margin'])} with the margin. |")
w(f"| Decoder scale a high | {f(I['a_hi'],1)} | **SIMULATION ASSUMPTION.** N2 sims used a up to {f(I['a_hi'],1)}. No measured bound. FC cites a between-day biceps EMG CV of about {f(I['cv_biceps']*100,0)} % (UNVERIFIED here). | See the a sweep (section 8). Per-session recalibration would narrow the range. |")
w(f"| Share margin | {f(I['share_margin'],2)} | ASSUMPTION: worst-case share at or under {f(I['share_tgt'],2)}. | Dropping it allows k = {f(R['k']['bound_exact'],3)} before the probe and lever checks. |")
w(f"| Control law | κ = k·a; share = κ / (1 + κ) | Team N2/N3 model, linear EMG-to-torque map assumed. A curved map would raise share at high load and use up the margin. | A different law (S-N3 intent + torque estimate) is out of scope. |")
w(f"| Controller frame | **Arm frame, lever-compensated** | Firmware commands arm torque and divides by the measured lever (the Rev U B9 start does this: T0 = 5.149 / lever, L386). A required spec. | If not met, use k = {kf} (section 7). |")
w(f"| Limits used | joint: need {f(I['T_need'])}, slip min {f(I['T_slip_lo'])}, clamp {f(I['T_clamp'])} N·m. Arm: {f(I['T_arm_op'],0)} N·m felt operating, {f(I['T_arm_hard'],0)} N·m hard | Rev U. Joint demand = arm torque / lever (L192, L384). Steady assist is held at the slip minimum (conservative) and {f(I['T_arm_op'],0)} N·m at the arm. | Section 2 shows the need itself is arm-side. |")
w(f"| Design lever for the probe corner | {f(I['lever_design'],0)} (aligned) | ASSUMPTION: the lowest listed lever where the S-N5 need still passes the limiter ({f(NB['lever_min_slip'],3)} is the exact limit). | Levers under 1 saturate regardless of k (section 6). |")
w(f"| Cup-case drop inertia | Design J {f(I['J'])} kg·m² | ASSUMPTION, conservative. | Not computed for lower J. |\n")

w("## 1 Requirements\n")
w(f"""- Charlie: default k lower than 1 (share {f(0.5,3)} at a = 1).
- Stay inside S-N5 Rev U: joint need {f(I['T_need'])} N·m, limiter min slip {f(I['T_slip_lo'])} N·m, lever {f(I['k_lo'],4)}–{f(I['k_hi'],4)}, L_link {f(I['L_link_mm'],1)} mm, felt {f(I['T_arm_op'],0)} N·m, clamp {f(I['T_clamp'])} N·m. No exact parts.
- Worst-case share under the {f(I['share_lim'],1)} guideline, with margin, at a up to {f(I['a_hi'],1)}.
- Show share at 0.5×–2× load, per lever, and where each limit saturates it.
- Show B-A15 / S-N5 fault margins at the lower gain. Do not assert a safety improvement.
""")

w("## 2 S-N5 need basis (FC flag)\n")
w(f"""**Question.** Is the {f(I['T_need'])} N·m need an arm (elbow) torque that Rev U then used as joint side, or is there a hidden ÷ lever step?

**Answer (decided in code, `calc_default_k.py`): arm side, no ÷ lever step.**
- `calc_SN5.py` l.141: Tc = {f(I['assist_frac'],1)}·(J·α + Mr·g·sin θ), with J and Mr about the elbow, so Tc is an elbow torque. Its peak is at θ = {f(I['theta_b_deg'],0)}°, where α = 0, so need = {f(I['assist_frac'],1)}·G·sin θ. The script reproduces {f(NB['recalc'],6)} N·m from that formula exactly (assert in code).
- l.284: `As_need = n_Tc_max`. No division by the lever anywhere in the chain. In l.88 the device cap is 8 / k_ratio (joint side), yet Tc is fed to it as if it were device torque.
- Rev U L184–186, L206 and L241 then compare the same number with the joint-side limiter ({f(I['T_slip_lo'])}) and no-trip bound ({f(I['T_slip_hi'])}). Rev U's B9 start (L386) does divide: T0 = 5.149 / lever. So Rev U is inconsistent with itself. L384 itself notes calc_SN5 treats arm = device (lever 1).
- So the {f(I['T_need'])} N·m is right at lever 1 only. The joint need is {f(I['T_need'])} / lever.

| Lever | Joint need (N·m) | vs limiter min {f(I['T_slip_lo'])} | vs clamp {f(I['T_clamp'])} | Arm assist the limiter can pass (N·m) | s_min (L186, literal), with ÷0.95 |
|---|---|---|---|---|---|""")
for nm, _ in LN:
    b = NB["by_lever"][nm]
    w(f"| {nm} {lvl(nm)} | {f(b['joint_need'])} | {'PASS' if b['pass_slip'] else '**FAIL**'} ({PC['margin_slip'][nm]:+.1f} %) | {'PASS' if b['pass_clamp'] else '**FAIL**'} | {f(b['arm_deliverable_slip'])} | {f(b['s_min'],4)} m, {f(b['s_min_tol'],4)} m{' (over the '+f(I['s_rail_max_mm'],0)+' mm rail window)' if b['s_min_over_rail'] else ''} |")
w(f"""
Consequences, one line each:
- **Limiter min {f(I['T_slip_lo'])}:** passes at k_hi, nominal and aligned; **fails below lever {f(NB['lever_min_slip'],3)}**. At k_lo the joint need is {f(NB['by_lever']['k_lo']['joint_need'])} N·m, so the limiter slips at {f(NB['by_lever']['k_lo']['arm_deliverable_slip'])} N·m at the arm against a {f(I['T_need'])} N·m need.
- **s_min (L186):** the quoted {f(NB['s_min_RevU'],4)} m is the lever-1 value. It scales as 1 / lever. It exceeds the {f(I['s_rail_max_mm'],0)} mm rail window below lever {f(NB['lever_rail'],3)}. Caveat: k = s/d (L192) ties the lever to s, so a self-consistent s_min needs a re-derivation in S-N5; not done here.
- **Clamp {f(I['T_clamp'])}:** is under the joint need below lever {f(NB['lever_min_clamp'],3)}; at k_lo the clamp lets only {f(NB['by_lever']['k_lo']['arm_deliverable_clamp'])} N·m through at the arm. The {f(I['T_arm_hard'],0)} and {f(I['T_arm_op'],0)} N·m felt limits are arm-side and are not affected.
- **Default k:** the stability pick uses no S-N5 number, so it stands. The Rev A cap ({f(I['cap_arm_HE_derived'],2)} N·m arm, "need × k_hi") is withdrawn: the need is a minimum to deliver, not a command cap, and the {f(I['cap_arm_HE_derived'],2)} figure is HE-derived. Saturation is now per lever against the limiter minimum (section 6).

**High-impact finding for Charlie's call.** If the need is arm-side, Rev U's limiter sizing ({f(I['T_slip_lo'])} N·m forward min) fails for lever {f(I['k_lo'],4)} to {f(NB['lever_min_slip'],3)}, which is {f(PC['frac_grid_fail_slip'],1)} % of Rev U's own lever grid ({f(PC['frac_grid_fail_clamp'],1)} % for the {f(I['T_clamp'])} N·m clamp). This needs a separate S-N5 revision. No S-N5 file was edited here. Whether normal use ever reaches those levers is a geometry question; if CAD keeps the lever at 1 or above, the sizing holds (aligned margin {PC['margin_slip']['aligned']:+.1f} %).
""")

w("## 3 Calculations\n")
w(f"""Unsaturated share is κ / (1 + κ), κ = k·a. k for the {f(I['share_lim'],1)} line at a = {f(I['a_hi'],1)} is {f(K['bound_exact'])}; for the {f(I['share_tgt'],2)} target it is {f(K['stab_exact'])}. That stability pick, rounded down, is k = {ks} (Rev A).

**Probe check (new).** Peak arm torque with the probe = L·(κ + {f(I['probe_frac'],1)}) / (1 + κ). Joint = arm / lever. At the aligned lever, a = {f(I['a_hi'],1)}, 2× load, the joint peak equals the {f(I['T_slip_lo'])} N·m slip minimum at k = {f(K['probe_exact_pkg'],3)} (package L) and k = {f(K['probe_exact_n3'],3)} (N3 high L {f(I['L_N3_hi_exact'])}). The {f(I['T_need'])} N·m need line is crossed at k = {f(K['probe_exact_pkg_need'],3)}. With the fixed {f(I['probe_fixed'],2)} N·m probe the crossings are k = {f(K['probe_fixed_need'],3)} (need) and k = {f(K['probe_fixed_slip'],3)} (slip). The tighter of stability and probe wins: **k = {kr}**, rounded down.

At k = {kr}: share = {f(R['share_unsat'][kr]['1.0'])} (a = 1) and {f(R['share_unsat'][kr]['1.4'])} (a = {f(I['a_hi'],1)}); margin to {f(I['share_lim'],1)} is {f(PC['margin_to_lim_k_rec'])}. At k = {ks} the margin was {f(PC['margin_to_lim_k_stab'])}. At 1× and a = 1 the user keeps {f(PC['user_share_k_rec_a1'])} of the load, against {f(PC['user_share_k1_a1'])} at k = 1. Usefulness floor: at a = 0.6 the share is {f(SW[kr]['0.6'])}, against {f(SW['1.00']['0.6'])} at k = 1.

Probe check, joint peak (N·m) at 2× load, aligned lever, 0.2·τ_h probe, by load reference (limit {f(I['T_slip_lo'])}):

| Load reference | L (N·m) | k = {ks}, a = {f(I['a_hi'],1)} | k = {kr}, a = {f(I['a_hi'],1)} | k = {ks}, a = 1 | k = {kr}, a = 1 |
|---|---|---|---|---|---|""")
names = {"FC_fah_lo": "FC forearm+hand low", "package_fah": "Package forearm+hand", "FC_fah_hi": "FC forearm+hand high",
         "N3_cup_lo": "N3 cup low", "package_cup": "Package cup (1× ref.)", "N3_cup_hi": "N3 cup high"}
refL = {"FC_fah_lo": I["L_fah_FC"][0], "package_fah": I["G_fah"], "FC_fah_hi": I["L_fah_FC"][1], "N3_cup_lo": I["L_cup_N3"][0], "package_cup": I["L_ref"], "N3_cup_hi": I["L_N3_hi_exact"]}
def pk(nm, k, a):
    v = PP[nm][k][a]["frac"]["joint_peak"]; return f"**{v:.3f}**" if v > I["T_slip_lo"] else f"{v:.3f}"
for nm in names:
    w(f"| {names[nm]} | {f(refL[nm])} | {pk(nm, ks, '1.4')} | {pk(nm, kr, '1.4')} | {pk(nm, ks, '1.0')} | {pk(nm, kr, '1.0')} |")
w(f"""
Bold is over the slip minimum. At k = {ks} the probe pushes the aligned-lever joint peak over {f(I['T_slip_lo'])} N·m at a = {f(I['a_hi'],1)} for the heavier references. At k = {kr} no row is over. The arm-side peak stays under {f(I['T_arm_op'],0)} N·m everywhere (largest {f(R['arm_peak_max']['1.00'])} at k = 1; {f(R['arm_peak_max'][kr])} at k = {kr}).

**Firmware spec (probe).** Hold assist plus probe, in joint torque, at or under {f(I['T_slip_lo'])} N·m (arm torque ≤ {f(I['T_slip_lo'])} × measured lever). Without it, any lever under 1 can push the sum over the limiter minimum at high load. With k = {kr} the lowest lever whose 2×, a = {f(I['a_hi'],1)} probe peak fits the minimum is {f(R['lever_min_probe'][kr],3)} (N3 high L); without the probe it is {f(R['lever_min_noprobe'][kr],3)}. Innovator's probe-depth rule (set depth from the measured lever) is the same idea at the probe level.
""")

w("## 4 B-A15 fault margins (SYNTHETIC)\n")
w(f"Same worst D-4 cell, instant catch. Operating rows use lever k_hi (conservative: the lever {f(I['lever_design'],0)} row below is later).\n")
w("| Start condition | Device T0 (N·m) | Hold (N·m) | Drop at 200 ms (°) | 10° time (ms) | Margin (ms) |\n|---|---|---|---|---|---|")
def drow(lab, d, dec=1):
    w(f"| {lab} | {f(d['T0'])} | {f(d['Th'])} | {f(d['drop200'])} | {f(d['t10'],dec)} | {f(d['margin'],2)} |")
drow("**Clamp, modelled hold (official case)**", D["clamp_hold"], 2)
drow("Clamp, relaxed hold (variant)", D["clamp_relaxed"], 2)
drow(f"Operating, design 2 kg load, k = 1, a = {f(I['a_hi'],1)}", D["op_k1_ahi"])
drow(f"Operating, k = {ks}, a = {f(I['a_hi'],1)}", D["op_krecA_ahi"])
drow(f"Operating, k = {kr}, a = {f(I['a_hi'],1)}", D["op_krec_ahi"])
drow(f"Operating, k = {kr}, a = 1", D["op_krec_a1"])
drow(f"Operating, k = {kr}, a = {f(I['a_hi'],1)}, lever 1", D["op_krec_ahi_lever1"])
w(f"""
The official clamp-start case is {f(D['clamp_hold']['t10'],2)} ms, margin {f(D['clamp_hold']['margin'],2)} ms (Rev U L459 basis). The relaxed hold ({f(D['clamp_relaxed']['t10'],2)} ms, margin {f(D['clamp_relaxed']['margin'],2)} ms) is a variant, not the official case. A lower default k does not change either: a fault can still begin at the D-1 clamp. From a normal operating hold the lower gain leaves more human torque at onset and the 10° crossing moves later; that is a computed operating-start result, not a change to the acceptance case. Rev U's B9 start already divides arm assist by the lever (L386), so these rows are consistent with it.
""")

w("## 5 Share tables across the lever range (0.5×–2×), k = " + kr + "\n")
w(f"Cell = share (joint torque N·m). L and share are arm side; joint = arm / lever. `*` = share cut by the limiter minimum {f(I['T_slip_lo'])} N·m (or {f(I['T_arm_op'],0)} N·m at the arm). Steady assist, no probe.\n")
for a, lab in (("1.0", "a = 1 (decoder on scale)"), ("1.4", f"a = {f(I['a_hi'],1)} (simulation high)")):
    w(f"**{lab}**\n\n| Load | L (N·m) | {hdr_lv} |\n|---|---|---|---|---|---|")
    for i, m in enumerate(R["load_mult"]):
        cells = []
        for nm, _ in LN:
            r = R["table"][a][nm][i]; cells.append(f"{r['share']:.3f} ({r['joint']:.3f}){'*' if r['sat'] else ''}")
        w(f"| {f(m,2).rstrip('0').rstrip('.') if m!=1 else '1'}× | {f(R['table'][a]['k_hi'][i]['L'])} | " + " | ".join(cells) + " |")
    w("")
w(f"At k_hi and the nominal lever nothing is cut inside 0.5×–2×. At lever 1 and k_lo the cut cells are marked; the limiter, not the stability pick, sets share there.\n")

w("## 6 Where each lever saturates (limit crossing, load multiple of 1×)\n")
w(f"Load multiple at which joint demand first exceeds the limiter minimum {f(I['T_slip_lo'])} N·m. **Bold** = inside 0.5×–2×. ‘probe’ = 0.2·τ_h overlay.\n")
w(f"| k | a | probe | {hdr_lv} |\n|---|---|---|---|---|---|---|")
rows = [(1.0, False), (K["stab"], False), (K["stab"], True), (K["recommended"], False), (K["recommended"], True)]
for a in ("1.0", "1.4"):
    for k, pr in rows:
        key = f"{k:.2f}|a{float(a)}|probe{int(pr)}"
        w(f"| {k:.2f} | {a} | {'yes' if pr else 'no'} | " + " | ".join(cell(SM[key][nm]['slip']) for nm, _ in LN) + " |")
w(f"""
Reading: at k_hi and the nominal lever the limiter minimum is not reached inside 0.5×–2× for the picks. At lever 1 the Rev A pick {ks} with the probe bites inside the range at a = {f(I['a_hi'],1)}. At k_lo it bites inside the range for every k with a = {f(I['a_hi'],1)}: no gain choice fixes that, only the firmware limit (section 3) and the S-N5 revision (section 2). The need line {f(I['T_need'])} N·m bites sooner: at lever 1, k = 1, a = {f(I['a_hi'],1)} it is crossed at {f(SM['1.00|a1.4|probe0']['aligned']['need'],2)}×, at k_lo at {f(SM['1.00|a1.4|probe0']['k_lo']['need'],2)}×. The {f(I['T_arm_op'],0)} N·m felt limit at the arm is reached, with the probe at a = {f(I['a_hi'],1)}, at {f(R['felt_mult'][kr],2)}× (k = {kr}).
""")

w("## 7 Controller frame (required spec) and fallback\n")
w(f"""**Required spec.** The firmware works in the arm frame: it estimates the human arm torque, commands arm assist κ·τ̂_h, and divides by the measured lever to get the joint command. All shares above assume this. It is the same convention as the Rev U B9 start (L386).

**If the firmware instead commands joint torque k·a·τ̂_h without knowing the lever,** the effective gain is k·a·lever and the share rises with the lever. Shares at a = {f(I['a_hi'],1)} (a = 1 in brackets):

| k | {hdr_lv} |
|---|---|---|---|---|""")
for k in (ks, kr, kf):
    w(f"| {k} | " + " | ".join(f"{FR[k][nm]['1.4']:.3f} ({FR[k][nm]['1.0']:.3f})" for nm, _ in LN) + " |")
w(f"""
Uncompensated, k = {ks} and k = {kr} both pass the {f(I['share_lim'],1)} line at a = 1 but not at a = {f(I['a_hi'],1)} and lever k_hi. **Fallback: k = {kf}** (exact {f(K['fallback_exact'],3)} for the {f(I['share_tgt'],2)} target at k_hi, a = {f(I['a_hi'],1)}). It also keeps the aligned-lever joint peak (2×, probe, a = {f(I['a_hi'],1)}) at {f(R['fb_probe']['aligned'])} N·m, under {f(I['T_slip_lo'])}. This frame is UNVERIFIED: Rev U and calc_SN5 do not state it for the share law. Open Risk 2.
""")

w("## 8 Sensitivity of the pick to a (simulation assumption a ≤ " + f(I['a_hi'], 1) + ")\n")
w("Share = κ / (1 + κ), arm frame, steady assist.\n")
w("| a | " + " | ".join(f"k = {k:.2f}" for k in R["KS"]) + " |\n|---|---|---|---|")
for a in R["a_grid"]:
    w(f"| {f(a,1)} | " + " | ".join(f"{SW[f'{k:.2f}'][str(a)]:.3f}" for k in R["KS"]) + " |")
w(f"""
Crossing values of a: k = {kr} reaches {f(I['share_tgt'],2)} at a = {f(AC[kr]['a045'],3)} and {f(I['share_lim'],1)} at a = {f(AC[kr]['a050'],3)}. k = {ks} (Rev A): {f(AC[ks]['a045'],3)} and {f(AC[ks]['a050'],3)}. k = 1: {f(AC['1.00']['a045'],3)} and {f(AC['1.00']['a050'],3)}. A k = 0.71 pick holds {f(I['share_tgt'],2)} only up to a = {f(AC['0.71']['a045'],3)}. With a 1 ± {f(I['cv_biceps']*100,0)} % between-day change, a = {f(R['a_cv_hi'],2)} is inside the k = {kr} range. Per-session recalibration is recommended to keep a bounded; no within-session drift data exists.
""")

w("## 9 Open risks and handoff\n")
w(f"""1. **S-N5 need basis (high impact).** Section 2: the limiter and clamp sizing fail below lever {f(NB['lever_min_slip'],3)} / {f(NB['lever_min_clamp'],3)} if the need is arm-side. Needs a separate S-N5 revision and Charlie's call. Owner: Seren / Charlie.
2. **Controller frame.** Arm-frame, lever-compensated firmware is a required spec and is UNVERIFIED. Fallback k = {kf}. Owner: firmware.
3. The {f(I['share_lim'],1)} share guideline is team-cited and UNVERIFIED. At {f(0.40,2)} the pick falls to {f(R['sens_thr']['0.40']['k_margin'])}.
4. a ≤ {f(I['a_hi'],1)} is a simulation assumption (section 8).
5. Probe depth and the firmware joint-torque limit ({f(I['T_slip_lo'])} N·m) are required specs; the real lever in use is a geometry question for CAD.
6. Official B-A15 still starts from the {f(I['T_clamp'])} N·m clamp. Lower default k does not change D-1, D-2 or the {f(D['clamp_relaxed']['margin'],2)} ms relaxed-hold margin.
7. Winter fractions, {f(I['m_body'],0)} kg and the cup moment arm are package assumptions (must be verified).
8. A different assistance law (S-N3) would need its own k; not computed.

Handoff: Fact Checker Bot checks Rev B (round 2 of 3). Charlie to accept k = {kr} and the two required specs, and to decide the S-N5 revision. Do not change D-1 from this note.

**What flips the recommendation.** Back toward k = {ks}: only if the probe is dropped (without it, k = {ks} fits the slip minimum down to lever {f(R['lever_min_noprobe'][ks],3)}, N3 high load, 2×, a = {f(I['a_hi'],1)}). Down to k = {kf}: if the firmware is not lever-compensated. Lower again: if the share guideline is under {f(0.45,2)}, or a can exceed {f(AC[kr]['a045'],2)} (the {f(I['share_tgt'],2)} target) in use.
""")

w("## Appendix: calc script\n")
w("Full text of `/workspace/exo/calc_default_k.py` follows. `render_default_k_md.py` only formats its JSON output.\n")
w("```python\n" + open("/workspace/exo/calc_default_k.py").read().rstrip("\n") + "\n```\n")
open("/workspace/exo/Default_k_proposal_RevB.md", "w").write("\n".join(out))
print("written")
