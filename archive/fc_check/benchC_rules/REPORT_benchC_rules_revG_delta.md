# FC report: SN5 Bench C rules, Rev G (delta check after D-1 decision)

**Author:** HE. **Checked:**
- `/workspace/exo/SN5_BenchC_rules.md` (Rev G), compared against `_RevF.md`
- `calc_SN5_benchC_rules.py` (Rev G block), compared against `_revF_bak.py`
- `benchC_rules_out.json` (`revG`)
- `run_revG.txt`

**D-1 context:** per the doc and Seren, Charlie decided D-1 at 20:56 KST on 2026-11-15: Option 1, a 6.304 N·m start-torque clamp at signal loss, with the drive limit staying at 2.006 A. I have no direct record of the decision.

**FC script:** `check_benchC_rules_revG.py`, which is a2r3 plus a Rev G block. All older scripts are intact. It is a full independent rerun, not just the changed lines. Outputs: `fc_out_revG.json`, `fc_run_revG.txt`. Diff: `diff_revG.txt`.

**Author rerun:** I ran HE's script in a scratch copy (`/tmp/authA5`).
- Its JSON is identical to the shipped `benchC_rules_out.json`, and its log is identical to `run_revG.txt`.
- The `revB`–`revF` JSON blocks are byte-identical to the Rev F shipped output; only `revG` was added.
- Every Rev G number matches mine to ≤6e-5.

**Date:** 2026-11-15 (KST).

## Overall: **PASS WITH UNVERIFIED ITEMS**
All four a2r3 fixes are in and correct. No critical or major item. Two minor points:
- Row 6: the T09 margin is thinner than one control-loop tick, and the doc doesn't say so.
- Row 12: open risk #6 is framed as a single-fault Rule B issue, which it isn't. That wording came from my own a2r3 report.

The T09 pass at k_hi is a bench item, and the doc labels it so (§5 item 3).

## Verdict table

| # | Section | Claim | Status | Severity | Evidence | Correct value |
|---|---|---|---|---|---|---|
| 1 | §5b, §4, §6, change log | D-1 DECIDED: Option 1, clamp 6.304, drive limit stays 2.006 A, Option 2 rejected | VERIFIED (per doc/Seren) | – | §5b decision line; §4 rows "Drive current limit … must not be re-derived" and "Start-torque clamp (D-1)"; §6 B8/T09 test lines; "Rejected: Option 2". "Package recommends neither" removed | – |
| 2 | §5b | T09 with the clamp: 177.4 / 195.1 / 197.7 / 199.73 ms at k 0.4138 / 1 / 1.266 / 1.5862; worst margin 0.274 ms | VERIFIED | – | FC 177.397 / 195.107 / 197.733 / 199.726 ms. Worst exactly at k = 10/6.304 = 1.58623; above that 10/k governs and t_off falls (1.6 → 198.4, 2.0 → 168.8 ms). So **widening the k range can't make it worse** | – |
| 3 | §5b | Clamp 1.466 N·m above need | VERIFIED | – | 6.30426 − 4.83804 = 1.46622 | – |
| 4 | whole doc | 6.315 removed | VERIFIED | – | grep: only in the change log ("6.315 removed as a chosen value") | – |
| 5 | §5b | Interactions: no assist lost; B9 unchanged | VERIFIED | – | Deliverable forward 5.4028 < 6.304, so the clamp doesn't bind in normal use. B9 start 5.149 < 6.304, unchanged. E window, seize gate and Rule B are physical and unaffected. Arm torque at the clamp at k_hi = 10.000 (= Rule B). The seize-test abort (test mode, 2.410 A → ≤ 6.304 at ±2 %) is consistent with the clamp | – |
| 6 | §5 #3, §6 B8 | T09 margin 0.274 ms "decided on the bench by measured t_det and ramp rate" | VERIFIED (bench item) / MISLEADING (incomplete) | minor | Each input ±5 % flips T09: t_det +5 % → 202.2 ms; rate_dn −5 % → 207.6; T_resid −5 % → 200.12; clamp +5 % → 207.2. Flip points: t_det **50.27 ms (+0.55 %)**, rate_dn **39.93 (−0.18 %)**, T_resid **0.4826 (−3.5 %)**, clamp 6.315. The firmware loop runs at 1 kHz (calc_SN5 S7), so one ramp tick (1 ms) is **3.7× the margin**: tick timing or detection rounding alone can flip it. The doc names t_det and ramp rate but not tick quantisation or T_resid | Add: margin < one 1 ms loop tick; flips at t_det +0.55 %, rate_dn −0.18 %, T_resid −3.5 % |
| 7 | B-A9, §3d, §4, §5 | All-healthy-rejected limit 4.05 % (both sides); ±4 % row 98.0 % (actual > 5.252 or < 5.241) | VERIFIED | – | FC 4.0510 %; at ±4 % the sure-pass band is 5.2412–5.2519, so 98.02 % may be rejected. Sweep 20.8 / 41.2 / 61.2 / 98.0 / 100 % | – |
| 8 | B-A12, B-A14, §6 P1 | Voltage sense valid only with bus ≥ 4.3 V or drive side isolated; charge 0.57 / 2.695 / 5.733 s at 100 / 470 / 1000 µF, 0.75 mA | VERIFIED | – | t = C·4.3 V/0.75 mA = 0.5733 / 2.6947 / 5.7333 s. The wrong "off at 0 V" text is gone | – |
| 9 | B-A12 | Text | Typo | minor | "…no source Valid only…": missing full stop | – |
| 10 | §6 P6, B-A13 | Hold 7.899, source ≥ 9.479 (9.953 conservative), ×1.2 unsourced | VERIFIED | – | K_bd·2.006 = 7.89889; ×1.2 = 9.47867; ×1.05×1.2 = 9.95261. B-A13 labelled | – |
| 11 | §5 #6 | Stall 10.50 N·m arm at k 1.266 if a separate 5 % current tolerance is real | VERIFIED (arithmetic) | – | 8.29384 × 1.266 = 10.500 | – |
| 12 | §5 #6 | Framed as "0.5 over Rule B" from the current tolerance | MISLEADING | minor | See "Why row 12 is not a single-fault Rule B violation" below. Not a single-fault Rule B violation; a double fault (primary seized + E failed). My a2r3 wording started this framing | Risk #6 should say: reachable only with primary seized **and** E failed. Under that double fault, arm torque at k_hi is 12.53 N·m at one tolerance, 13.16 at two. Single-fault Rule B compliance holds either way |
| 13 | – | Nothing else changed | VERIFIED | – | All 17 md diff hunks match change-log items 1–4 or file and appendix references. The script diff only appends the Rev G block. Older JSON blocks are identical | – |

### Why row 12 is not a single-fault Rule B violation
The 7.899 / 8.294 N·m figure is the drive's back-drive hold reaction. It reaches the joint only when the primary is seized and E has also failed.

| State | What limits joint torque | Arm torque at k_hi |
|---|---|---|
| Healthy primary | Primary back-drive slip ≤ 6.304 | ≤ 10.0 |
| Seized primary, E working | E trips at ≤ 6.113 | ≤ 9.70 |
| Forward drive with an extra 5 % current tolerance | 5.673 N·m (still below the 5.690 slip) | 9.00 |
| Seized primary **and** E failed | Hold reaction 7.899 / 8.294 | 12.53 / 13.16 |

So it is not a single-fault Rule B violation, whether or not the extra tolerance is real. The doc's "10.50 at k 1.266" picks k_ratio rather than k_hi and understates the double-fault value.

## Fix list (minor; none blocks PASS WITH UNVERIFIED ITEMS)
1. §5 #3 / §6 B8: say that the 0.274 ms T09 margin is below one 1 ms loop tick. List the flip points: t_det +0.55 % (50.27 ms), rate_dn −0.18 % (39.93), T_resid −3.5 % (0.4826).
2. §5 #6: reframe as double-fault only (seized primary + failed E), with arm torque 12.53 N·m (one tolerance) / 13.16 N·m (two) at k_hi. It is not a single-fault Rule B violation, so the separate-tolerance question is not a Rule B issue. *Corrects FC's own a2r3 framing.*
3. B-A12: missing full stop ("no source. Valid only…").

## Change list (RevF.md → Rev G .md, 17 hunks)
1. Header and change log replaced (Rev G items 1–4); script and log references → revG.
2. B-A9: "at ±5.00 %" → "above ±4.05 % … (either side of the gate)".
3. B-A12: "Valid only with drive bus ≥ 4.3 V or the drive side isolated" appended (typo, row 9).
4. B-A13: margin over hold 7.899 (→ 9.479).
5. B-A14 new: bus capacitance 100–1000 µF.
6. §3d table: header "(share of slip band)"; ±4 % row → "> 5.252 or < 5.241 (98.0 %)"; ±5 % row → "100 % (all healthy above ±4.05 %)".
7. §4: seize-test limit → 4.05 %; drive current limit "must not be re-derived from the start-torque clamp"; new row "Start-torque clamp (D-1) ≤ 6.304".
8. §5: #3 → D-1 decided / thin margin; #4 → 4.05 %; new #6 drive current tolerance; #7–#10 renumbered, text unchanged.
9. §5b rewritten as D-1 DECIDED: clamp formula, clamped T09 table, cost and condition, Option 2 rejected; "Package recommends neither" removed.
10. Handoff checklist: "decision D-1" replaced by "D-1 clamp 6.304 in firmware and 2.006 A unchanged; drive current tolerance; bus capacitance (B-A14)".
11. §6 P1: bus ≥ 4.3 V / isolation condition and charge times; wrong "off at 0 V" removed.
12. §6 P6: source ≥ 9.479 (9.953 if separate tolerance).
13. §6 B8: lead sentence refers to the clamped table; T09 test line → test at k 1.0 / 1.266 / 1.5862 from the 6.304 clamp.
14. Appendix: Rev D–G blocks, revD–revG JSON, `_revF_bak.py`.

No unlisted changes. The script adds only the Rev G block, and JSON `revB`–`revF` are unchanged.

## Remaining UNVERIFIED items (unchanged from a2r3, plus Rev G additions)
1. **T09 at k 1.5862 from the 6.304 clamp:** must be measured on the bench (0.274 ms margin, below one loop tick).
2. **D-1 firmware:** clamp implemented; drive limit 2.006 A unchanged.
3. **Drive current tolerance:** one combined 5 % or separate (affects the P6 source and the double-fault stall only).
4. **Drive bus capacitance (B-A14):** affects only the P1 voltage-sense method.
5. Items carried over from a2r3:
   - E sensor ±2 %; seize reading ±2 % (limit 4.05 %).
   - Rise rate (P6) and chain time (P8).
   - Phase switch rating (IEC 60947-4-1 limits UNVERIFIABLE, paywalled); TVS part.
   - Motor datasheet (winding, L_ll, R_ll, pole pairs, Kt basis); open-phase drag (P5).
   - Primary slip ±5 % and mass.
   - P1 R_pd and source current; P3 reference accuracy; P6 margin B-A13.
   - Drive torque/A behind the 2.410 A abort.
   - End stops (29.0 % / 42.6 %), stop loads, L_link and the 141.3 mm stop in CAD.
   - x_act; 70 N forearm.
   - Rule A and D-1 decision records (per Seren; not checked).

## Appendix A: author vs FC diff (`diff_revG.txt`)

```
T09 k0.4138            author 177.396608  FC 177.396557  diff 5.18e-05
T09 k1.0000            author 195.106532  FC 195.106502  diff 2.98e-05
T09 k1.2660            author 197.732914  FC 197.732884  diff 2.98e-05
T09 k1.5862            author 199.726205  FC 199.726177  diff 2.83e-05
T09 worst              author 199.726205  FC 199.726177  diff 2.83e-05
clamp-need             author 1.466225  FC 1.466224  diff 1.19e-06
gate t all             author 0.040510  FC 0.040510  diff 4.72e-08
rej both 0.01          author 0.207921  FC 0.207921  diff 2.50e-16
rej both 0.02          author 0.411765  FC 0.411765  diff -9.99e-16
rej both 0.03          author 0.611650  FC 0.611650  diff -1.78e-15
rej both 0.04          author 0.980200  FC 0.980202  diff -1.83e-06
rej both 0.05          author 1.000000  FC 1.000000  diff 0.00e+00
P1 charge 100          author 0.573333  FC 0.573333  diff 0.00e+00
P1 charge 470          author 2.694667  FC 2.694667  diff 0.00e+00
P1 charge 1000         author 5.733333  FC 5.733333  diff 0.00e+00
P6 hold                author 7.898894  FC 7.898894  diff 0.00e+00
P6 src                 author 9.478673  FC 9.478673  diff 0.00e+00
P6 src cons            author 9.952607  FC 9.952607  diff 0.00e+00
stall arm k1.266       author 10.500000  FC 10.500000  diff 0.00e+00
```

## Appendix B: FC script `check_benchC_rules_revG.py` (full text)

```python
"""FC independent check of S-N5 Bench Rev C rules (Hardware Engineer, 2026-11-15).
Written from the formulas/inputs in SN5_BenchC_rules.md + package inputs (Rev C mass budget line 171,
Rev C/B1 chain constants in SN5_Shield_RevB1.md sec 0/3.5). Does NOT import the author's script.
Item positions are not stated in the .md; FC takes them as described in the author's parameter block
(cuff area split, upper cuff centre = uc_dist + uc_l/2, link at L_link/2, cabling at x_act) and flags that.
All values synthetic/assumed unless sourced. pint units throughout."""
import json, math, itertools
import pint
u = pint.UnitRegistry(); Q = u.Quantity
g = Q(9.80665, "m/s^2")   # standard gravity (CGPM 1901)
O = {}
# ---------- inputs (package) ----------
m_ref = Q(1.5, "kg"); com = 0.43; L_fa = Q(0.27, "m"); L_ua0 = Q(0.326, "m"); x_act0 = Q(0.10, "m")
mass = dict(motor=0.150, gearbox=0.120, capstan_joint=0.150, link_upper=0.0988966915523467, link_fore=0.0988966915523467,
            cuffs=0.300, rail_carriage_pivot=0.100, clutch=0.060, encoder_ft=0.050, drive_emg_amp=0.080, cabling=0.050)  # Rev C line 171 (links from Rev C geometry)
L_link = Q(0.18314202139323463, "m")
r_cuff = Q(0.175, "m"); rail_lo = Q(0.100, "m"); rail_hi = Q(0.250, "m")
A_fc = Q(0.11, "m")*Q(0.15, "m"); A_uc = Q(0.11, "m")*Q(0.18, "m"); f_fc = (A_fc/(A_fc+A_uc)).to("").m
uc_ctr = Q(60, "mm") + Q(0.18, "m")/2
act = {"0.27": Q(0.27, "kg"), "0.485": Q(0.485, "kg"), "0.621": Q(0.621, "kg")}
lims = [("mag_up", 0.32, "act"), ("mag_up", 0.48, "act"), ("mag_joint", 1.0, "joint"), ("mag_joint", 2.5, "joint"), ("spring_pair", 2.136, "joint")]

def budget(Lua, mref=m_ref, Lfa=L_fa):
    return (mref*g*(Lua + com*Lfa)).to("N*m"), (mref*g*com*Lfa).to("N*m")

def items(xa):
    return [(mass["capstan_joint"], "ua", Q(0, "m")), (mass["encoder_ft"], "ua", Q(0, "m")), (mass["link_upper"], "ua", L_link/2),
            (mass["cuffs"]*(1-f_fc), "ua", uc_ctr), (mass["drive_emg_amp"], "ua", uc_ctr), (mass["cabling"], "ua", xa),
            (mass["link_fore"], "fa", L_link/2), (mass["cuffs"]*f_fc, "fa", r_cuff), (mass["rail_carriage_pivot"], "fa", r_cuff)]

def mom(it, Lua):
    m = Q(0, "kg"); Ms = Q(0, "N*m"); Me = Q(0, "N*m")
    for kg, side, d in it:
        k = Q(kg, "kg") if not isinstance(kg, Q) else kg
        lev = Lua - d if side == "ua" else Lua + d
        m += k; Ms += (k*g*lev).to("N*m")
        if side == "fa": Me += (k*g*d).to("N*m")
    return m, Ms, Me

def case(am, lm, pos, xa, Lua):
    return mom(items(xa) + [(am, "ua", xa), (Q(lm, "kg"), "ua", xa if pos == "act" else Q(0, "m"))], Lua)

Msh_lim, Mel_lim = budget(L_ua0)
O["M_sh_lim"] = Msh_lim.m; O["M_el_lim"] = Mel_lim.m
O["M_sh_ref_check_Lfa0.256"] = budget(L_ua0, Lfa=Q(0.256, "m"))[0].m
O["M_sh_lim_g9.807"] = (m_ref*Q(9.807, "m/s^2")*(L_ua0+com*L_fa)).to("N*m").m
O["base_check_sum_kg"] = sum(mass.values()) - 0.27 - 0.06
m0, Ms0, Me0 = mom(items(x_act0), L_ua0); O.update(base_m=m0.m, base_Msh=Ms0.m, base_Mel=Me0.m)
rows = []
for an, am in act.items():
    for ln, lm, pos in lims:
        m, Ms, Me = case(am, lm, pos, x_act0, L_ua0)
        rows.append(dict(act=an, lim=ln, kg=lm, mass=round(m.m, 4), Msh=round(Ms.m, 4), margin=round((Msh_lim-Ms).m, 4),
                         PASS=bool(Ms <= Msh_lim), Mel=round(Me.m, 4)))
O["rows"] = rows
def maxlim(am, pos, xa, Lua, mref=m_ref):
    lim, _ = budget(Lua, mref); _, Ms, _ = case(am, 0.0, pos, xa, Lua)
    lev = (Lua - xa) if pos == "act" else Lua
    return ((lim - Ms)/(g*lev)).to("kg").m
O["max_lim"] = {an: dict(up=maxlim(am, "act", x_act0, L_ua0), joint=maxlim(am, "joint", x_act0, L_ua0)) for an, am in act.items()}
# ---------- Rule A sensitivity ----------
sensA = []
for Lua, xa, mref in itertools.product([0.30, 0.3255, 0.326, 0.344, 0.36], [0.0, 0.05, 0.10, 0.15, 0.20], [1.4, 1.5, 1.6]):
    lim, _ = budget(Q(Lua, "m"), Q(mref, "kg"))
    res = {}
    for an, am in act.items():
        for ln, lm, pos in lims:
            _, Ms, _ = case(am, lm, pos, Q(xa, "m"), Q(Lua, "m")); res[f"{an}|{ln}|{lm}"] = bool(Ms <= lim)
    sensA.append(dict(L_ua=Lua, x_act=xa, m_ref=mref, res=res))
base = {k: v for s in sensA if s["L_ua"] == 0.326 and s["x_act"] == 0.10 and s["m_ref"] == 1.5 for k, v in s["res"].items()}
O["sensA_flips"] = [dict(L_ua=s["L_ua"], x_act=s["x_act"], m_ref=s["m_ref"], flipped=[k for k in base if s["res"][k] != base[k]]) for s in sensA if any(s["res"][k] != base[k] for k in base)]
# ---------- Rule B chain (Rev B1 sec 0 / 3.5b constants) ----------
F = Q(70, "N"); T_hard = Q(10, "N*m"); T_cap_m = Q(7.90, "N*m"); k_nom = 1.266; k100 = 1.5862286754583168  # k100 from Rev B1 iface (verified FC sn5b)
N_cap = 5; eta_cap = 0.95; eta_cap_bd = 0.95; cl_tol = 0.05; brk = 1.0
Kt = Q(0.10, "N*m/A"); N = 30; eta = 0.855; eta_bd = 0.80; i_tol = 0.05
need = Q(4.838036096752376, "N*m")   # As_need, Rev B1 3.2 (FC-verified earlier)
def chainB(s, F=F, k_bound=k100):
    Tarm = min((F*s).to("N*m"), T_hard)
    cap = min(T_cap_m, Tarm/k_nom); Tcl = min(cap, Tarm/k_bound)
    Ts_max = Tcl*eta_cap_bd/N_cap; Ts_nom = Ts_max/((1+cl_tol)*brk); Ts_min = Ts_nom*(1-cl_tol)
    fwd_min = Ts_min*N_cap*eta_cap
    return dict(Tarm=Tarm.m, cap=cap.m, T_cl_lim=Tcl.m, Ts_max=Ts_max.m, Ts_min=Ts_min.m, lim_fwd_min=fwd_min.m,
                lim_margin=(fwd_min/need-1).m, Tcl_ge_need=bool(Tcl >= need), lim_fwd_PASS=bool(fwd_min >= need))
for nm, s in [("s175", r_cuff), ("s100", rail_lo), ("s250", rail_hi), ("s122", Q(0.122, "m"))]:
    O["B_"+nm] = chainB(s)
# min s
spread_lim = (1+cl_tol)*brk/((1-cl_tol)*eta_cap*eta_cap_bd)
tolr = (1+i_tol)/(1-i_tol)
O["s_min_Tcl_eq_need"] = (need*k100/F).to("m").m
O["s_min_drive_tol5"] = (need*tolr*k100/F).to("m").m
O["s_min_limiter_chain"] = (need*spread_lim*k100/F).to("m").m
O["limiter_spread"] = spread_lim; O["tol_ratio"] = tolr
# 122 mm at -5 % force point position tolerance? (interpret tol as on s and on F)
for lab, s in [("122", 0.122), ("122m5pct", 0.122*0.95)]:
    O["B_s"+lab] = chainB(Q(s, "m"))
O["s_min_if_5pct_position_tol"] = O["s_min_drive_tol5"]/0.95
# limiter placed upstream of planetary (motor shaft): spread through whole drive
eta_pl = eta/eta_cap; eta_pl_bd = eta_bd/eta_cap_bd
for nm, s in [("s175", r_cuff), ("s100", rail_lo)]:
    Tcl = O["B_"+nm]["T_cl_lim"]
    O["motorside_lim_fwd_min_"+nm] = Tcl*eta*eta_bd*(1-cl_tol)/((1+cl_tol)*brk)
O["motorside_s_min"] = (need*(1+cl_tol)*brk/((1-cl_tol)*eta*eta_bd)*k100/F).to("m").m
O["motorside_s_min_capped"] = "needs T_cl_lim=%.3f > 10/k100=%.3f -> impossible" % ((need*(1+cl_tol)/((1-cl_tol)*eta*eta_bd)).m, 10/k100)
# ---------- Seized limiter ----------
K_bd = (Kt*(1+i_tol)*N/eta_bd).to("N*m/A")       # back-driven joint torque per A at +tol
K_f = (Kt*N*eta).to("N*m/A")
I_lim = Q(1.6048546854234056, "A")              # Rev A/B drive limit (sized to old 8 N*m op cap)
Tbd = (K_bd*I_lim).to("N*m"); O.update(K_bd=K_bd.m, K_fwd=K_f.m, Tj_bd_max=Tbd.m, Tarm_bd_k100=Tbd.m*k100, Tarm_bd_knom=Tbd.m*k_nom)
O["I_lim_if_resized_RuleB_nom"] = (Q(O["B_s175"]["cap"], "N*m")/K_bd).to("A").m
for nm in ("s175", "s100"):
    B = Q(O["B_"+nm]["T_cl_lim"], "N*m")
    I_sym = (B/K_bd).to("A"); fwd_sym = (K_f*I_sym*(1-i_tol)).to("N*m")
    If_lo = (need/(K_f*(1-i_tol))).to("A"); If_hi = (B/(K_f*(1+i_tol))).to("A")
    O["seize_"+nm] = dict(bound=B.m, drive_exceeds=bool(Tbd > B), excess=(Tbd-B).m, I_sym=I_sym.m, fwd_sym=fwd_sym.m, sym_PASS=bool(fwd_sym >= need),
                          If_lo=If_lo.m, If_hi=If_hi.m, split_feasible=bool(If_lo <= If_hi), ratio=(B/need).m, bd_limit_A=I_sym.m)
O["bound_ratio_needed_split"] = tolr
# ---------- Rule B sensitivity ----------
sensB = []
for Fv, s_mm, ctol in itertools.product([50, 60, 70, 80, 150], [100, 122, 135, 175], [0.03, 0.05, 0.08, 0.10]):
    Tarm = min(Fv*s_mm/1000, 10.0); Tcl = min(7.90, Tarm/k_nom, Tarm/k100)
    fwd = Tcl*eta_cap*eta_cap_bd*(1-ctol)/((1+ctol)*brk)
    split = need.m/(K_f.m*(1-ctol)) <= Tcl/(K_f.m*(1+ctol))
    sensB.append(dict(F=Fv, s_mm=s_mm, tol=ctol, T_cl_lim=round(Tcl, 4), lim_fwd=round(fwd, 4), lim_PASS=fwd >= need.m, split_PASS=bool(split)))
O["sensB"] = sensB
json.dump(O, open("/workspace/fc_check/benchC_rules/fc_out.json", "w"), indent=1, default=str)
for k, v in O.items():
    if k not in ("rows", "sensB", "sensA_flips"): print(k, v)
for r in rows: print(r)
# ---------- additions (round 1, same file) ----------
A = {}
# Split limits: stall / quadrant-ambiguity case. With forward limit active and arm resisting at w~0,
# joint torque the arm must overcome = K_bd * I_fwd_limit (same model as Rev B1 R1 "two-limit stall").
for nm in ("s175",):
    If_hi = O["seize_"+nm]["If_hi"]
    T_stall = (K_bd*Q(If_hi, "A")).to("N*m").m
    A["split_stall_joint_"+nm] = T_stall; A["split_stall_arm_knom"] = T_stall*k_nom; A["split_stall_arm_k100"] = T_stall*k100
    A["split_stall_vs_bound"] = T_stall - O["seize_"+nm]["bound"]
A["revB1_R1_stall_arm_check"] = (Kt*Q(2.346, "A")*(1+i_tol)*N/eta_bd).to("N*m").m*k_nom
# s_min variants
base_s = O["s_min_Tcl_eq_need"]
A["s_min_drive_tol5_plus_pos5_worst"] = base_s*tolr/0.95
A["s_min_RSS_I_I_pos"] = base_s*(1+math.sqrt(3*0.05**2))
A["s_min_limiter_chain_plus_pos5"] = O["s_min_limiter_chain"]/0.95
for Fv in (80, 100):
    A[f"s_min_limiter_F{Fv}"] = (need*spread_lim*k100/Q(Fv, "N")).to("m").m
    A[f"s_min_drive_F{Fv}"] = (need*tolr*k100/Q(Fv, "N")).to("m").m
A["F_needed_at_100mm_limiter"] = (need*spread_lim*k100/rail_lo).to("N").m
A["F_needed_at_100mm_drive"] = (need*tolr*k100/rail_lo).to("N").m
# anthropometry
A["Winter_0.186H_H1.75"] = 0.186*1.75; A["Winter_0.146H_H1.75"] = 0.146*1.75; A["H_for_Lfa0.27"] = 0.27/0.146; A["Lua_for_that_H"] = 0.186*0.27/0.146
for Lua in (0.283, 0.311, 0.335, 0.365):
    lim, _ = budget(Q(Lua, "m")); r = {}
    for an, am in act.items():
        for ln, lm, pos in lims:
            _, Ms, _ = case(am, lm, pos, x_act0, Q(Lua, "m")); r[f"{an}|{ln}|{lm}"] = round((lim-Ms).m, 3)
    A[f"RuleA_margins_Lua{Lua}"] = r
# x_act=0 high-mass case detail
lim, _ = budget(L_ua0); _, Ms, _ = case(act["0.621"], 0.48, "act", Q(0, "m"), L_ua0); A["x0_0.621_mag0.48_margin"] = (lim-Ms).m
# cross-check: same value used in two places
A["xcheck_Tcl_nom_vs_RevB1_6.304"] = O["B_s175"]["T_cl_lim"] - 6.304261267443454
A["xcheck_fwd_window_hi_equals_bound"] = (K_f*Q(O["seize_s175"]["If_hi"], "A")*(1+i_tol)).to("N*m").m
A["xcheck_I_lim_bd_nom_equals_I_sym"] = O["seize_s175"]["I_sym"]
O["add"] = A
json.dump(O, open("/workspace/fc_check/benchC_rules/fc_out.json", "w"), indent=1, default=str)
print("ADD", json.dumps(A, indent=1))
# Rule A wording: "forearm midpoint" (0.5 L_fa) vs author's 0.43 L_fa (Winter forearm COM)
M = {}
Msh_mid = (m_ref*g*(L_ua0 + 0.5*L_fa)).to("N*m"); Mel_mid = (m_ref*g*0.5*L_fa).to("N*m")
M["M_sh_lim_mid"] = Msh_mid.m; M["M_el_lim_mid"] = Mel_mid.m; M["delta_sh"] = (Msh_mid - Msh_lim).m
for an, am in act.items():
    for ln, lm, pos in lims:
        _, Ms, _ = case(am, lm, pos, x_act0, L_ua0); M[f"{an}|{ln}|{lm}"] = round((Msh_mid-Ms).m, 4)
    M[f"maxlim_mid_{an}_up"] = ((Msh_mid - case(am, 0.0, "act", x_act0, L_ua0)[1])/(g*(L_ua0-x_act0))).to("kg").m
    M[f"maxlim_mid_{an}_joint"] = ((Msh_mid - case(am, 0.0, "joint", x_act0, L_ua0)[1])/(g*L_ua0)).to("kg").m
O["midpoint"] = M
json.dump(O, open("/workspace/fc_check/benchC_rules/fc_out.json", "w"), indent=1, default=str)
print("MID", json.dumps(M, indent=1))
X = {}
X["s_where_70N_reaches_10Nm"] = (T_hard/F).to("m").m
X["seize_nom_excess_pct"] = (O["Tj_bd_max"]/O["seize_s175"]["bound"]-1)*100
X["s100_Tcl_vs_need_pct"] = (O["B_s100"]["T_cl_lim"]/need.m-1)*100
X["s100_limfwd_vs_need_pct"] = O["B_s100"]["lim_margin"]*100
X["s122_limfwd_vs_need_pct"] = O["B_s122"]["lim_margin"]*100
X["motorside_s175_vs_need_pct"] = (O["motorside_lim_fwd_min_s175"]/need.m-1)*100
X["F_ratio_TS15066_lowerarm_160_over_70"] = 160/70
O["extra"] = X
json.dump(O, open("/workspace/fc_check/benchC_rules/fc_out.json", "w"), indent=1, default=str)
print("EXTRA", json.dumps(X, indent=1))

# =====================================================================================
# ROUND 2 (FC, 2026-11-15). Own implementation of the P+R interface geometry from the
# calc_revC.iface docstring/formula: device axis D=(ex,ey) anywhere in disc r<=e (forearm frame,
# x along forearm from anatomical elbow, y toward pivot B); B on rail line y=hB with |B-D|=L.
# Carriage transmits only rail-normal force F (frictionless rail): T_j = F*d (d = Bx-Dx),
# T_arm = F*sB  ->  k = sB/d, F = T_j/d.
# =====================================================================================
import numpy as np
R2 = {}
r_fa = Q(40, "mm"); shell_t = Q(4, "mm"); rail_h = Q(10, "mm")
hB0 = (r_fa + shell_t + rail_h).to("mm").m
s_mid = ((rail_lo + rail_hi)/2).to("mm").m
L0 = math.hypot(s_mid, hB0)
R2.update(hB_mm=hB0, L_link_mm=L0)
def geo(e, L, hB, nr=401, nph=3601):
    r = np.linspace(0, e, nr)[:, None]; ph = np.linspace(0, 2*np.pi, nph)[None, :]
    ex = r*np.cos(ph); ey = r*np.sin(ph)
    arg = L**2 - (hB - ey)**2
    d = np.sqrt(np.where(arg > 0, arg, np.nan)); sB = ex + d
    return ex, ey, sB, d
lo_mm, hi_mm = rail_lo.to("mm").m, rail_hi.to("mm").m
def summarize(e, L, hB, nr=401, nph=3601):
    ex, ey, sB, d = geo(e, L, hB, nr, nph); k = sB/d
    inr = (sB >= lo_mm) & (sB <= hi_mm)
    i = np.nanargmax(k); j = np.nanargmin(d)
    out = dict(s_lo=float(np.nanmin(sB)), s_hi=float(np.nanmax(sB)), k_hi_all=float(np.nanmax(k)), k_hi_all_sB=float(sB.flat[i]),
               k_hi_all_d=float(d.flat[i]), d_min_all=float(np.nanmin(d)), d_min_all_sB=float(sB.flat[j]),
               k_hi_rail=float(np.nanmax(np.where(inr, k, np.nan))), d_min_rail=float(np.nanmin(np.where(inr, d, np.nan))),
               frac_outside_rail=float(np.mean(~inr)))
    out["d_min_rail_sB"] = float(sB[inr][np.argmin(d[inr])])
    return out
G = summarize(100.0, L0, hB0); R2["geo_nom"] = G
# analytic d_min (unclipped): ey=-e, ex=0
R2["d_min_analytic_unclipped"] = math.sqrt(L0**2 - (hB0 + 100.0)**2)
# k(s) table, bins +-2.5 mm, within rail
ex, ey, sB, d = geo(100.0, L0, hB0); k = sB/d
tab = []
for s0 in (100, 110, 120, 134.3, 150, 175, 200, 225, 250):
    m_ = np.abs(sB - s0) <= 2.5
    if s0 == 100: m_ = (sB >= 100) & (sB <= 102.5)
    if s0 == 250: m_ = (sB >= 247.5) & (sB <= 250)
    tab.append(dict(s=s0, k_max=round(float(np.nanmax(np.where(m_, k, np.nan))), 4), d_min=round(float(np.nanmin(np.where(m_, d, np.nan))), 2)))
R2["k_table"] = tab
# bounds
need_m = need.m
Tcl_hard_all = 10/G["k_hi_all"]; Tcl_hard_rail = 10/G["k_hi_rail"]; TjB = 70*G["d_min_rail"]/1000
capB = O["B_s175"]["cap"]
Tcl = min(capB, Tcl_hard_all, TjB)
R2.update(Tcl_hard_all=Tcl_hard_all, Tcl_hard_rail=Tcl_hard_rail, Tj_RuleB=TjB, T_cl_lim=Tcl,
          F_pinch_worst=Tcl/(G["d_min_rail"]/1000), lim_fwd_min=Tcl*spread_lim**-1, lim_fwd_margin=Tcl/spread_lim/need_m-1,
          F_pinch_worst_unclipped=Tcl/(G["d_min_all"]/1000))
# spec L_link >= 183.1: sweep L, hB
gs = []
for fL in (0.95, 0.98, 1.0, 1.05):
    for fh in (0.95, 1.0, 1.05):
        g_ = summarize(100.0, L0*fL, hB0*fh); tb = 70*g_["d_min_rail"]/1000; tc_ = min(capB, 10/g_["k_hi_all"], tb)
        gs.append(dict(fL=fL, fh=fh, d_min_rail=round(g_["d_min_rail"], 2), k_hi=round(g_["k_hi_all"], 4), TjB=round(tb, 4), T_cl=round(tc_, 4),
                       fwd=round(tc_/spread_lim, 4), PASS=bool(tc_/spread_lim >= need_m)))
R2["geo_sweep"] = gs
# minimum L_link (hB nominal) for which Rule B does not push fwd below need: solve by bisection
def fwd_at(L, hB=hB0, e=100.0):
    g_ = summarize(e, L, hB, nr=201, nph=1801); return min(capB, 10/g_["k_hi_all"], 70*g_["d_min_rail"]/1000)/spread_lim
a_, b_ = L0*0.9, L0*1.05
for _ in range(30):
    mid = (a_+b_)/2
    if fwd_at(mid) >= need_m: b_ = mid
    else: a_ = mid
R2["L_link_min_for_need_mm"] = b_
# offset e sensitivity (A14: 100 mm is a LOWER bound per Schiele 2009)
es = []
for e in (50, 80, 100, 110, 120, 129, 140, 150):
    g_ = summarize(float(e), L0, hB0, nr=201, nph=1801); tb = 70*g_["d_min_rail"]/1000; tc_ = min(capB, 10/g_["k_hi_all"], tb)
    es.append(dict(e=e, s_lo=round(g_["s_lo"], 1), s_hi=round(g_["s_hi"], 1), k_hi=round(g_["k_hi_all"], 3), k_hi_rail=round(g_["k_hi_rail"], 3),
                   d_min_rail=round(g_["d_min_rail"], 1), T_cl=round(tc_, 3), fwd=round(tc_/spread_lim, 3), PASS=bool(tc_/spread_lim >= need_m),
                   out_of_rail_pct=round(100*g_["frac_outside_rail"], 1)))
R2["e_sweep"] = es
# conservative model reproduced
R2["cons_s_min"] = O["s_min_limiter_chain"]; R2["cons_s_min_pos5"] = O["s_min_limiter_chain"]/0.95
# ---- location table ----
R2["loc_motor_fwd"] = Tcl*eta*eta_bd*(1-cl_tol)/((1+cl_tol)*brk); R2["loc_motor_need"] = need_m*(1+cl_tol)*brk/((1-cl_tol)*eta*eta_bd)
R2["loc_planet_fwd"] = Tcl/spread_lim; R2["loc_planet_need"] = need_m*spread_lim
R2["loc_joint_fwd"] = Tcl*(1-cl_tol)/((1+cl_tol)*brk); R2["loc_joint_need"] = need_m*(1+cl_tol)*brk/(1-cl_tol)
# ---- Option M: second slip element in series at planetary output ----
Tsmax = Tcl*eta_cap_bd/N_cap; Tsnom = Tsmax/((1+cl_tol)*brk); Tsmin = Tsnom*(1-cl_tol)
M2 = dict(Ts_min=Tsmin, Ts_max=Tsmax)
M2["both_ok_fwd_min_joint"] = min(Tsmin, Tsmin)*N_cap*eta_cap         # series: transmits min of the two
M2["both_ok_bd_max_joint"] = min(Tsmax, Tsmax)*N_cap/eta_cap_bd
M2["primary_seized_bd_max_joint"] = Tsmax*N_cap/eta_cap_bd
M2["primary_seized_fwd_min_joint"] = Tsmin*N_cap*eta_cap
M2["arm_at_khi"] = M2["primary_seized_bd_max_joint"]*G["k_hi_all"]
M2["pinch_worst"] = M2["primary_seized_bd_max_joint"]/(G["d_min_rail"]/1000)
M2["bd_max_if_eta_cap_bd_0.90"] = Tsmax*N_cap/0.90
R2["optM"] = M2
# ---- Option E: torque monitor + disconnect ----
t = 0.05
E2 = dict(thr_conv_lo=need_m/(1-t), thr_conv_hi=Tcl/(1+t),          # threshold +-5% (author convention)
          gain_conv_lo=need_m*(1+t), gain_conv_hi=Tcl*(1-t))         # sensor gain error convention: reads actual*(1+-t)
E2["thr_window_ok"] = E2["thr_conv_lo"] <= E2["thr_conv_hi"]; E2["gain_window_ok"] = E2["gain_conv_lo"] <= E2["gain_conv_hi"]
# response-time budget: torque headroom from worst trip point to bound, divided by an ASSUMED external torque rise rate
for rate in (50, 150, 500, 1500):
    E2[f"t_resp_max_ms_at_{rate}Nm_s_from_hi"] = (Tcl - Tcl)/rate*1000 if False else (Tcl - E2["thr_conv_hi"]*(1+t))/rate*1000
    E2[f"t_resp_max_ms_at_{rate}Nm_s_from_nominal_set"] = (Tcl - (E2["thr_conv_lo"]+E2["thr_conv_hi"])/2)/rate*1000
# drive-current-limited static torques with Rule B current limit 2.006 A
I_B = Q(O["I_lim_if_resized_RuleB_nom"], "A")
E2["fwd_drive_max_joint"] = (K_f*I_B*(1+i_tol)).to("N*m").m
E2["stall_resist_joint"] = (K_bd*I_B).to("N*m").m
# reflected inertia (Rev C A10: J_rot 5e-6, N=30)
J_ref = (Q(5e-6, "kg*m^2")*N**2).to("kg*m^2"); E2["J_ref"] = J_ref.m
R2["optE"] = E2
# ---- Rule A midpoint / flips ----
def margin(am, lm, pos, xa, Lua, c=0.43):
    lim = (m_ref*g*(Q(Lua, "m") + c*L_fa)).to("N*m"); _, Ms, _ = case(am, lm, pos, Q(xa, "m"), Q(Lua, "m")); return (lim - Ms).m
def flip_x(am, lm, pos, Lua, c):
    f = lambda x: margin(am, lm, pos, x, Lua, c)
    a_, b_ = -0.5, 1.5
    if f(a_)*f(b_) > 0: return None
    for _ in range(60):
        mid = (a_+b_)/2
        if f(a_)*f(mid) <= 0: b_ = mid
        else: a_ = mid
    return (a_+b_)/2
FL = {}
for c in (0.43, 0.5):
    for an, am in act.items():
        for ln, lm, pos in lims:
            FL[f"c{c}|{an}|{ln}|{lm}"] = {"m_base": round(margin(am, lm, pos, 0.10, 0.326, c), 4), "x_flip_Lua0.326": flip_x(am, lm, pos, 0.326, c),
                                               **{f"m_Lua{L}": round(margin(am, lm, pos, 0.10, L, c), 4) for L in (0.283, 0.30, 0.344)}}
R2["ruleA_flip"] = FL
R2["x_flip_0621_048_Lua0.344"] = flip_x(act["0.621"], 0.48, "act", 0.344, 0.43)
R2["m_0621_048_x0_Lua0.344"] = margin(act["0.621"], 0.48, "act", 0.0, 0.344, 0.43)
# backup mass remaining
BM = {}
for c in (0.43, 0.5):
    for an, am in act.items():
        lim = (m_ref*g*(L_ua0 + c*L_fa)); _, Ms, _ = case(am, 0.0, "act", x_act0, L_ua0)
        mx = ((lim - Ms)/(g*(L_ua0 - x_act0))).to("kg").m
        BM[f"c{c}|{an}"] = {"max": round(mx, 4), "rem_after_0.32": round(mx-0.32, 4), "rem_after_0.48": round(mx-0.48, 4)}
R2["backup_mass"] = BM
O["r2"] = R2
json.dump(O, open("/workspace/fc_check/benchC_rules/fc_out_r2.json", "w"), indent=1, default=lambda o: float(o) if hasattr(o, "__float__") else str(o))
print("R2", json.dumps({k: v for k, v in R2.items() if k not in ("ruleA_flip",)}, indent=1, default=lambda o: float(o) if hasattr(o, "__float__") else str(o)))
# r2 extras
X2 = {}
g69 = summarize(69.4936, L0, hB0, nr=201, nph=1801)
X2["e_cap_69.5"] = dict(s_lo=g69["s_lo"], s_hi=g69["s_hi"], k_hi=g69["k_hi_all"], d_min=g69["d_min_all"], out_pct=100*g69["frac_outside_rail"],
                        T_cl=min(capB, 10/g69["k_hi_all"], 70*g69["d_min_rail"]/1000))
X2["E_actual_trip_max_at_author_hi_gainconv"] = R2["optE"]["thr_conv_hi"]/(1-t)
X2["E_excess_over_bound"] = X2["E_actual_trip_max_at_author_hi_gainconv"] - Tcl
X2["E_actual_trip_min_at_author_lo_gainconv"] = R2["optE"]["thr_conv_lo"]/(1+t)
X2["clip_conservatism_Tcl"] = Tcl_hard_rail - Tcl_hard_all
X2["Tj_RuleB_author_vs_FC"] = 6.940135784720351 - TjB
O["r2x"] = X2
json.dump(O, open("/workspace/fc_check/benchC_rules/fc_out_r2.json", "w"), indent=1, default=lambda o: float(o) if hasattr(o, "__float__") else str(o))
print("R2X", json.dumps(X2, indent=1, default=float))

# =====================================================================================
# ROUND 3 (FC, 2026-11-15): Option E phase-open backup, governing spec, latent-fault tests.
# Motor data from Rev C A10 / Shield Rev B1: Kt 0.10 N*m/A (Ke = Kt numerically, convention not stated),
# R_ll 0.6 ohm, N 30, eta 0.855, eta_bd 0.80, bus 18.0 / 21.6 / 25.2 V. No winding (wye/delta), no inductance,
# no pole count in any package doc -> those items synthetic sweeps only.
# =====================================================================================
R3 = {}
bound = Tcl; t_s = 0.05
set_lo = need_m*(1+t_s); set_hi = bound*(1-t_s); set_mid = (set_lo+set_hi)/2
R3.update(set_lo=set_lo, set_hi=set_hi, set_mid=set_mid,
          trip_act_mid_min=set_mid/(1+t_s), trip_act_mid_max=set_mid/(1-t_s))
for nm, sset in (("lo", set_lo), ("mid", set_mid), ("hi", set_hi)):
    hw = bound - sset/(1-t_s); hn = bound - sset
    R3[f"headroom_worst_{nm}"] = hw; R3[f"headroom_nomread_{nm}"] = hn
    R3[f"nuisance_margin_{nm}"] = sset/(1+t_s) - need_m          # actual trip min minus need
    for rate in (150, 1500):
        R3[f"t_resp_ms_worst_{nm}_{rate}"] = hw/rate*1000; R3[f"t_resp_ms_nomread_{nm}_{rate}"] = hn/rate*1000
# back-EMF at joint speeds
Ke = Q(0.10, "V*s/rad")
for wd in (700, 1066):
    w_ = Q(wd, "deg/s").to("rad/s")
    E = (Ke*N*w_/u.rad).to("V").m
    R3[f"Vbemf_{wd}"] = E
    R3[f"Vbemf_{wd}_x2_over_sqrt3"] = E*2/math.sqrt(3)      # LL peak if Kt is per A-peak, sinusoidal (Kt = 1.5*p*lambda)
    R3[f"Vbemf_{wd}_plus_bus25.2"] = E + 25.2
    R3[f"Vbemf_{wd}_x2s3_plus_bus25.2"] = E*2/math.sqrt(3) + 25.2
    R3[f"motor_rpm_{wd}"] = (w_*N).to("rpm").m
# break currents
R3["I_bound_fwd"] = (Q(bound, "N*m")/(Kt*N*eta)).to("A").m
R3["I_bound_bd"] = (Q(bound, "N*m")*eta_bd/(Kt*N)).to("A").m
R3["I_drive_limit_max"] = O["I_lim_if_resized_RuleB_nom"]*(1+i_tol)
# inductive energy, L synthetic sweep (no inductance in docs)
R_ll = Q(0.6, "ohm")
for Lm in (0.1, 0.5, 1.0, 2.0):
    Lq = Q(Lm, "mH")
    R3[f"E_break_mJ_L{Lm}mH_I2.458"] = (0.5*Lq*Q(R3["I_bound_fwd"], "A")**2).to("mJ").m
    R3[f"tau_ms_L{Lm}mH"] = (Lq/R_ll).to("ms").m      # L/R vs IEC 60947-4-1 DC-1 <=1 ms, DC-3 <=2 ms, DC-5 <=7.5 ms (ABB catalogue)
# diode-bridge onset speed (one line left closed is not enough; 2 closed lines = rectifier path), at 18 V, no I*R
for Vb in (18.0, 21.6, 25.2):
    R3[f"w_on_degps_{Vb}V"] = (Q(Vb, "V")/(Ke*N)*u.rad).to("deg/s").m
# primary seize power-on test feasibility
fwd_slip_lo = Tsmin*N_cap*eta_cap; fwd_slip_hi = Tsmax*N_cap*eta_cap
I_B = O["I_lim_if_resized_RuleB_nom"]
drv_lo = K_f.m*I_B*(1-i_tol); drv_hi = K_f.m*I_B*(1+i_tol)
R3.update(prim_fwd_slip_lo=fwd_slip_lo, prim_fwd_slip_hi=fwd_slip_hi, drive_fwd_lo=drv_lo, drive_fwd_hi=drv_hi,
          drive_can_always_slip_primary=bool(drv_lo >= fwd_slip_hi),
          I_needed_to_always_slip=fwd_slip_hi/(K_f.m*(1-i_tol)),
          E_set_needed_no_false_seize=fwd_slip_hi*(1+t_s))
R3["E_set_needed_no_false_seize_in_window"] = bool(R3["E_set_needed_no_false_seize"] <= set_hi)
R3["headroom_at_that_set"] = bound - R3["E_set_needed_no_false_seize"]/(1-t_s)
R3["t_resp_ms_at_that_set_150"] = R3["headroom_at_that_set"]/150*1000
R3["fwd_at_test_current_seized_max"] = K_f.m*R3["I_needed_to_always_slip"]*(1+i_tol)
# welded contact logic (enumerate switch states)
def loop_exists(closed):   # closed: set of motor terminals connected to drive. A loop through bridge needs >=2.
    return len(closed) >= 2
W = {}
for cfg, switched in (("2of3", ("A", "B")), ("3of3", ("A", "B", "C"))):
    fixed = {"A", "B", "C"} - set(switched)
    res = {}
    for weld in [()] + [(x,) for x in switched] + [tuple(p) for p in itertools.combinations(switched, 2)]:
        closed = fixed | set(weld)
        res["weld:" + ("".join(weld) or "none")] = dict(closed=sorted(closed), loop=loop_exists(closed))
    # active test: drive energizes each terminal pair with switch commanded open; current flows iff both terminals connected
    det = {}
    for weld in [(x,) for x in switched]:
        closed = fixed | set(weld)
        det["single weld " + weld[0]] = any(a in closed and b in closed for a, b in itertools.combinations("ABC", 2))
    res["active_pair_test_detects"] = det
    res["passive_standstill_test_detects_any"] = False   # no back-EMF at standstill, no current regardless
    W[cfg] = res
R3["weld"] = W
O["r3"] = R3
json.dump(O, open("/workspace/fc_check/benchC_rules/fc_out_revG.json", "w"), indent=1, default=lambda o: float(o) if hasattr(o, "__float__") else str(o))
print("R3", json.dumps(R3, indent=1, default=lambda o: float(o) if hasattr(o, "__float__") else str(o)))
# end-stop exposure if the force point is held >= 141.3 mm (rail_lo raised / hard stop), e = 100 mm design offset
ex_, ey_, sB_, d_ = geo(100.0, L0, hB0, 201, 1801)
for lo_ in (100.0, 134.3, 141.3):
    R3[f"frac_offsets_off_rail_lo{lo_}"] = float(np.mean((sB_ < lo_) | (sB_ > hi_mm)))
R3["e_max_no_endstop_lo141.3"] = None
a_, b_ = 1.0, 100.0
for _ in range(40):
    m_ = (a_+b_)/2; g_ = summarize(m_, L0, hB0, 101, 721)
    if g_["s_lo"] >= 141.3 and g_["s_hi"] <= hi_mm: a_ = m_
    else: b_ = m_
R3["e_max_no_endstop_lo141.3"] = a_
json.dump(O, open("/workspace/fc_check/benchC_rules/fc_out_revG.json", "w"), indent=1, default=lambda o: float(o) if hasattr(o, "__float__") else str(o))
print("R3b", {k: R3[k] for k in R3 if k.startswith(("frac_offsets", "e_max_no"))})

# =====================================================================================
# ATTEMPT 2 ROUND 1 (FC, 2026-11-15): HE Rev D. Independent recompute; author's script diffed afterwards.
# =====================================================================================
A = {}
bd_of_fwd = lambda S: S/(eta_cap*eta_cap_bd)          # forward slip at joint -> back-drive slip at joint
A["bound"] = bound; A["need"] = need_m; A["prim_fwd_slip"] = [fwd_slip_lo, fwd_slip_hi]
A["prim_bd_slip"] = [bd_of_fwd(fwd_slip_lo), bd_of_fwd(fwd_slip_hi)]
# --- item 5: E set window vs sensor tolerance (gain convention: actual trip = set/(1 -/+ t)) ---
def Ewin(ts, lower=fwd_slip_hi):
    lo = lower*(1+ts); hi = bound*(1-ts); s = (lo+hi)/2
    amin, amax = s/(1+ts), s/(1-ts)
    return dict(t_s=ts, set_lo=lo, set_hi=hi, feasible=bool(lo <= hi), set=s, act_min=amin, act_max=amax,
                margin_slip=amin-lower, headroom=bound-amax, nuis_vs_need=amin-need_m,
                t_resp_ms_150=(bound-amax)/150*1000, t_resp_ms_1500=(bound-amax)/1500*1000)
A["E"] = {f"{ts:.2f}": Ewin(ts) for ts in (0.01, 0.02, 0.03, 0.04, 0.05)}
A["E_ts_max_feasible"] = (bound-fwd_slip_hi)/(bound+fwd_slip_hi)
E2 = A["E"]["0.02"]
A["E_set_5.991_act"] = [5.991/1.02, 5.991/0.98]
# fraction of healthy back-drive slip band above E min trip -> nuisance trips during back-drive slip
A["bd_band_above_E_min_frac"] = (A["prim_bd_slip"][1]-E2["act_min"])/(A["prim_bd_slip"][1]-A["prim_bd_slip"][0])
# relay response time sensitivity: allowed torque rise rate for a given open time (Omron G7SA response 10 ms max, release 20 ms max)
for tr_ms in (1.27, 5, 10, 20):
    A[f"rate_allowed_Nm_s_open_{tr_ms}ms"] = E2["headroom"]/(tr_ms/1000)
# --- item 2: seize test ---
def Iwin(i):
    lo = fwd_slip_hi/(K_f.m*(1-i)); hi = bound/(K_f.m*(1+i)); I = (lo+hi)/2
    return dict(i=i, I_lo=lo, I_hi=hi, I=I, feasible=bool(lo < hi), T_lo=K_f.m*I*(1-i), T_hi=K_f.m*I*(1+i),
                m_slip=K_f.m*I*(1-i)-fwd_slip_hi, m_bound=bound-K_f.m*I*(1+i))
A["seize"] = {f"{i:.3f}": Iwin(i) for i in (0.01, 0.02, 0.03, 0.04, 0.05)}
A["seize_i_max_feasible"] = (bound-fwd_slip_hi)/(bound+fwd_slip_hi)
S2 = A["seize"]["0.020"]
A["seize_at_I2.337"] = [K_f.m*2.337*0.98, K_f.m*2.337*1.02]
k_hi_now = summarize(100.0, L0, hB0, 401, 3601)["k_hi_all"]
A["k_hi"] = k_hi_now
A["seize_arm_side_if_donned_max"] = S2["T_hi"]*k_hi_now
A["seize_overlap_E"] = [max(S2["T_lo"], E2["act_min"]), min(S2["T_hi"], E2["act_max"])]
# detection gap: a drifted primary with forward slip between healthy max and applied torque passes the test
A["undetected_drift_fwd_max"] = S2["T_hi"]; A["undetected_drift_fwd_sure"] = S2["T_lo"]
A["undetected_drift_bd_max"] = bd_of_fwd(S2["T_hi"]); A["undetected_drift_bd_sure"] = bd_of_fwd(S2["T_lo"])
A["undetected_drift_bd_excess_over_bound"] = bd_of_fwd(S2["T_hi"]) - bound
# P6 rise-rate test: drive step to 2.006 A on a locked primary; can it ever reach E min trip?
A["P6_step_torque_max"] = K_f.m*I_B*(1+i_tol); A["P6_reaches_E"] = bool(A["P6_step_torque_max"] >= E2["act_min"])
# --- item 3/4: voltages, break, TVS ---
A["Vblock_req"] = R3["Vbemf_1066_x2s3_plus_bus25.2"]
A["I_break"] = R3["I_bound_fwd"]
for Lm in (0.1, 2.0):
    A[f"E_mJ_{Lm}"] = (0.5*Q(Lm, "mH")*Q(A["I_break"], "A")**2).to("mJ").m; A[f"tau_ms_{Lm}"] = (Q(Lm, "mH")/R_ll).to("ms").m
A["L_max_mH_DC5_7.5ms"] = (Q(7.5, "ms")*R_ll).to("mH").m
A["L_max_mH_DC3_2ms"] = (Q(2, "ms")*R_ll).to("mH").m
A["L_max_mH_DC1_1ms"] = (Q(1, "ms")*R_ll).to("mH").m
# Littelfuse SMBJ90A: VR 90, VBR 100-111, VC 146 @ Ipp 4.1 A (datasheet). Smallest standard standoff >= 89.7 V is 90 V.
A["TVS_SMBJ90A"] = dict(VR=90, VBR_min=100, VBR_max=111, VC=146)
A["TVS_VC_over_Vblock_req"] = 146/A["Vblock_req"]
A["TVS_VC_over_VR_ratio"] = 146/90
A["TVS_VBR_min_margin_over_Vreq_V"] = 100 - A["Vblock_req"]
# --- item 7: stop exposure, author grid 41x721 vs fine grids ---
def stop_stats(nr, nph, stop=141.3):
    ex, ey, sB, d = geo(100.0, L0, hB0, nr, nph)
    fr = float(np.mean((sB < stop) | (sB > hi_mm))); fr_lo = float(np.mean(sB < stop))
    return dict(frac=fr, frac_lo=fr_lo, span=float(np.nanmax(sB)-np.nanmin(sB)))
A["stop_grid"] = {f"{nr}x{nph}": stop_stats(nr, nph) for nr, nph in ((41, 721), (101, 721), (201, 1801), (401, 3601), (801, 7201))}
# area-weighted (uniform over the offset disc) fraction: weight by r
def stop_area(nr, nph, stop=141.3):
    ex, ey, sB, d = geo(100.0, L0, hB0, nr, nph); r = np.sqrt(ex**2+ey**2)
    m = (sB < stop) | (sB > hi_mm); return float(np.sum(r*m)/np.sum(r))
A["stop_frac_area_weighted_801x7201"] = stop_area(801, 7201)
def e_cap(nr, nph, stop=141.3):
    a, b = 1.0, 100.0
    for _ in range(40):
        m = (a+b)/2; g_ = summarize(m, L0, hB0, nr, nph)
        if g_["s_lo"] >= stop and g_["s_hi"] <= hi_mm: a = m
        else: b = m
    return a
A["e_cap_stop"] = {f"{nr}x{nph}": e_cap(nr, nph) for nr, nph in ((41, 721), (101, 721), (401, 3601))}
# analytic e_cap: s_lo(e) = min over disc of ex + sqrt(L^2-(hB-ey)^2); worst at boundary r=e
from scipy.optimize import minimize_scalar, brentq
def slo(e):
    f = lambda ph: e*math.cos(ph) + math.sqrt(L0**2-(hB0-e*math.sin(ph))**2)
    return min(minimize_scalar(f, bounds=(a0, a0+math.pi/2), method="bounded").fun for a0 in np.linspace(0, 2*math.pi, 8, endpoint=False))
def shi(e):
    f = lambda ph: -(e*math.cos(ph) + math.sqrt(L0**2-(hB0-e*math.sin(ph))**2))
    return -min(minimize_scalar(f, bounds=(a0, a0+math.pi/2), method="bounded").fun for a0 in np.linspace(0, 2*math.pi, 8, endpoint=False))
A["e_cap_analytic_lo"] = brentq(lambda e: slo(e)-141.3, 1, 100)
A["e_cap_analytic_hi"] = brentq(lambda e: shi(e)-hi_mm, 1, 100) if shi(100) > hi_mm else None
A["e_cap_analytic"] = min(x for x in (A["e_cap_analytic_lo"], A["e_cap_analytic_hi"]) if x is not None)
# --- T09 (EMG loss, off by 200 ms) per Shield Rev B1 / calc_SN5.py: t_det 50 ms, rate_dn 40, T_resid 0.5 N*m at arm ---
t_det9, rd9, Tres9, tlim9 = 0.050, 40.0, 0.5, 0.200
A["T09"] = []
for k in (A_k_lo := float(np.nanmin(geo(100.0, L0, hB0, 401, 3601)[2]/geo(100.0, L0, hB0, 401, 3601)[3])), 1.0, 1.266, k_hi_now):
    c = min(capB, 10/k); t9 = t_det9 + (c - Tres9/k)/rd9
    T5 = t_det9 + (A["P6_step_torque_max"] - Tres9/k)/rd9 if A["P6_step_torque_max"] < c else t9
    A["T09"].append(dict(k=k, cap=c, t_off_ms=t9*1000, PASS=bool(t9 <= tlim9 + 1e-12), rate_needed=(c-Tres9/k)/(tlim9-t_det9),
                         t_off_if_start_at_drive_max_ms=T5*1000))
A["revB1_check_cap6.319_k1.266_ms"] = (t_det9 + (6.319 - Tres9/1.266)/rd9)*1000
# --- B9 drop: own integrator (RK4 + fine Euler) with the package arm model inputs J, Mr, assist_frac (from calc_SN5) ---
import sys, importlib
sys.path.insert(0, "/tmp/authA2_inputs"); S5 = importlib.import_module("calc_SN5")
J9, Mr9 = S5.arm_model(S5.P, True); af = S5.P0["assist_frac"]; g9 = 9.80665
T0_9 = af*Mr9*g9
A["B9_inputs"] = dict(J=J9, Mr=Mr9, assist_frac=af, T0=T0_9, t_react=0.2, t_sto=0.15, t_emg=0.05, t_comm=3/1000)
def drop(kind, rd, k=1.266, h=1e-5):
    tdet = {"comm": 0.003, "emg": 0.05, "estop": 0.0}[kind]
    Th = Mr9*g9 - T0_9
    def Tdev(t):
        if t < tdet: return T0_9
        T = max(T0_9 - rd*(t-tdet), 0.0)
        if kind == "estop" and t >= 0.15: T = 0.0
        return T
    def f(t, y): return np.array([y[1], (Tdev(t) + Th - Mr9*g9*math.sin(y[0]))/J9])
    y = np.array([math.pi/2, 0.0]); t = 0.0
    while t < 0.2 - 1e-12:
        k1 = f(t, y); k2 = f(t+h/2, y+h/2*k1); k3 = f(t+h/2, y+h/2*k2); k4 = f(t+h, y+h*k3)
        y = y + h/6*(k1+2*k2+2*k3+k4); t += h
    return math.degrees(math.pi/2 - y[0])
A["B9"] = {f"rd{rd}": {kd: drop(kd, rd) for kd in ("comm", "emg", "estop")} for rd in (40.0, 50.03, 50.0)}
# rate_dn window that satisfies e-stop drop <= 10 deg
A["rd_max_estop_10deg"] = brentq(lambda r: drop("estop", r, h=1e-4) - 10.0, 40, 60)
A["rd_min_T09_k1.266"] = [r["rate_needed"] for r in A["T09"] if abs(r["k"]-1.266) < 1e-9][0]
A["rd_min_T09_all_k"] = max(r["rate_needed"] for r in A["T09"])
A["T09_B9_rate_window_exists"] = bool(A["rd_min_T09_all_k"] <= A["rd_max_estop_10deg"])
# --- Rule A (doc says COM 0.43 L_fa) ---
g_ = 9.80665
A["RuleA_COM"] = dict(M_sh=1.5*g_*(0.326+0.43*0.27), M_el=1.5*g_*0.43*0.27)
A["RuleA_mid"] = dict(M_sh=1.5*g_*(0.326+0.5*0.27), M_el=1.5*g_*0.5*0.27)
O["a2r1"] = A
json.dump(O, open("/workspace/fc_check/benchC_rules/fc_out_revG.json", "w"), indent=1, default=lambda o: float(o) if hasattr(o, "__float__") else str(o))
print("A2R1", json.dumps(A, indent=1, default=lambda o: float(o) if hasattr(o, "__float__") else str(o)))

# =====================================================================================
# ATTEMPT 2 ROUND 2 (FC, 2026-11-15): HE Rev E. Independent recompute; author's script diffed afterwards.
# =====================================================================================
B = {}
Tb_ = bound; khi = k_hi_now; klo = A_k_lo
# --- D-1: B9 max rate_dn reconciliation ---
def drop_euler(kind, rd, dt=1e-4, lead=True, float_t=True):
    """Replica of a semi-implicit Euler scheme: T decremented before dynamics each step (lead), t accumulated as float."""
    tdet = {"comm": 0.003, "emg": 0.05, "estop": 0.0}[kind]; Th = Mr9*g9 - T0_9
    th, w, T, t, n = math.pi/2, 0.0, T0_9, 0.0, 0
    nsteps = int(round(0.2/dt))
    while (t < 0.2) if float_t else (n < nsteps):
        tt = t if float_t else n*dt
        if tt >= tdet:
            T = max(T - rd*dt, 0.0) if lead else max(T0_9 - rd*(tt - tdet), 0.0)
            if kind == "estop" and tt >= 0.15: T = 0.0
        a = (T + Th - Mr9*g9*math.sin(th))/J9; w += a*dt; th += w*dt
        n += 1; t = t + dt if float_t else n*dt
    return math.degrees(math.pi/2 - th), n
B["euler_replica_rd40_estop"] = drop_euler("estop", 40.0)[0]
B["euler_replica_steps"] = drop_euler("estop", 40.0)[1]
B["author_fault_rd40_estop"] = S5.fault(dict(S5.P), "estop")["drop"]
def rd_max(fn):
    return brentq(lambda r: fn(r) - 10.0, 40, 60, xtol=1e-6)
B["rdmax_euler_dt1e-4_lead_floatT"] = rd_max(lambda r: drop_euler("estop", r)[0])
B["rdmax_euler_dt1e-4_lead_exactN"] = rd_max(lambda r: drop_euler("estop", r, float_t=False)[0])
B["rdmax_euler_dt1e-4_nolead_exactN"] = rd_max(lambda r: drop_euler("estop", r, lead=False, float_t=False)[0])
B["rdmax_euler_dt1e-5_nolead_exactN"] = rd_max(lambda r: drop_euler("estop", r, dt=1e-5, lead=False, float_t=False)[0])
B["rdmax_rk4_h1e-5"] = rd_max(lambda r: drop("estop", r, h=1e-5))
B["rdmax_rk4_h1e-4"] = rd_max(lambda r: drop("estop", r, h=1e-4))
# scipy reference with tight tolerances and the ramp kink/STO handled as events-free dense max_step
from scipy.integrate import solve_ivp
def drop_ivp(rd):
    Th = Mr9*g9 - T0_9
    def Tdev(t): return 0.0 if t >= 0.15 else max(T0_9 - rd*t, 0.0)
    sol = solve_ivp(lambda t, y: [y[1], (Tdev(t) + Th - Mr9*g9*math.sin(y[0]))/J9], (0, 0.2), [math.pi/2, 0.0],
                    method="DOP853", rtol=1e-12, atol=1e-12, max_step=1e-4)
    return math.degrees(math.pi/2 - sol.y[0, -1])
B["rdmax_dop853"] = rd_max(drop_ivp)
B["drop_dop853_rd40"] = drop_ivp(40.0); B["drop_dop853_rd50.03"] = drop_ivp(50.02632964718272)
# --- D-1 option 1 ---
t_det9, rd9, Tres9, tlim9 = 0.050, 40.0, 0.5, 0.200
Tu = Tres9/khi + rd9*(tlim9 - t_det9)
B["opt1_Tstart_k"] = {f"{k:.4f}": Tres9/k + rd9*(tlim9-t_det9) for k in (klo, 1.0, 1.266, khi)}
B["opt1_uniform"] = Tu
kgrid = np.linspace(klo, khi, 200001)
Tst = np.minimum(Tu, np.minimum(capB, 10/kgrid))
toff = t_det9 + (Tst - Tres9/kgrid)/rd9
B["opt1_uniform_worst_toff_ms"] = float(toff.max()*1000); B["opt1_uniform_worst_k"] = float(kgrid[np.argmax(toff)])
B["opt1_uniform_min_margin_ms"] = float((tlim9 - toff.max())*1000)
B["opt1_uniform_k_limit_if_no_10k_cap"] = Tres9/(Tu - rd9*(tlim9-t_det9))
B["opt1_uniform_minus_bound"] = Tu - Tb_
# same with clamp = bound 6.304
Tst2 = np.minimum(Tb_, np.minimum(capB, 10/kgrid)); toff2 = t_det9 + (Tst2 - Tres9/kgrid)/rd9
B["opt1_clamp_at_bound_worst_toff_ms"] = float(toff2.max()*1000)
# deliverable forward torque now (independent of command cap)
B["deliverable_fwd_max"] = min(K_f.m*I_B*(1+i_tol), fwd_slip_hi)
B["deliverable_fwd_drive"] = [K_f.m*I_B*(1-i_tol), K_f.m*I_B*(1+i_tol)]
# if the Rule-B current sizing I = cap/K_bd were re-applied with cap 6.315
I_re = Tu/K_bd.m
B["opt1_if_I_resized_A"] = I_re
B["opt1_if_I_resized_fwd"] = [K_f.m*I_re*(1-i_tol), K_f.m*I_re, K_f.m*I_re*(1+i_tol)]
B["opt1_if_I_resized_meets_need_nom"] = bool(K_f.m*I_re >= need_m)
B["opt1_if_I_resized_meets_need_lo"] = bool(K_f.m*I_re*(1-i_tol) >= need_m)
# option 2: residual at 200 ms from cap start, k 1.266 (command and arm)
for k in (1.0, 1.266):
    Tc200 = capB - rd9*(tlim9 - t_det9)
    B[f"opt2_residual_at_200ms_k{k}"] = dict(joint=Tc200, arm=Tc200*k)
B["opt2_worst_toff_ms"] = (t_det9 + (capB - Tres9/1.266)/rd9)*1000
# --- P6 ---
B["P6_2Tb"] = 2*Tb_
B["P6_reaction_drive_hold_bd"] = K_bd.m*I_B          # back-drive torque the drive can resist at its current limit (+5 %)
B["P6_source_over_reaction"] = 2*Tb_/(K_bd.m*I_B)
# --- TVS one-way loop onset (both Kt bases) ---
for Vb in (18.0, 21.6, 25.2):
    w_ll = (Vb + 4*0.7)/(0.10*30)                     # rad/s, LL-peak basis
    B[f"uniTVS_onset_degps_{Vb}_LLbasis"] = math.degrees(w_ll)
    B[f"uniTVS_onset_degps_{Vb}_phasebasis"] = math.degrees(w_ll/(2/math.sqrt(3)))
# one-way TVS line-line on motor side: loop through windings at one diode drop
B["uniTVS_LL_motor_side_onset_degps"] = [math.degrees(0.7/(0.10*30)), math.degrees(0.7/(0.10*30)/(2/math.sqrt(3)))]
# --- seize gate ---
def gate(t):
    lo, hi = need_m*(1+t), fwd_slip_hi*(1-t)
    fr = hi/(1+t)
    return dict(t=t, lo=lo, hi=hi, rej_from=fr, rej_frac_band=max(0.0, min(1.0, (fwd_slip_hi-fr)/(fwd_slip_hi-fwd_slip_lo))),
                healthy_lo_ok=bool(fwd_slip_lo*(1-t) >= lo), drift_min_reading=fwd_slip_hi*(1-t),
                drift_caught=bool(fwd_slip_hi*(1-t) >= hi - 1e-12))
B["gate"] = {f"{t:.2f}": gate(t) for t in (0.01, 0.02, 0.03, 0.04, 0.05)}
B["gate_t_lo_end_limit"] = (fwd_slip_lo - need_m)/(fwd_slip_lo + need_m)
B["gate_t_all_rejected"] = (fwd_slip_hi - fwd_slip_lo)/(fwd_slip_hi + fwd_slip_lo)
B["gate_t_exists"] = (fwd_slip_hi - need_m)/(fwd_slip_hi + need_m)
# abort at 2.410 A: actual joint torque with drive torque-per-amp tolerance ±2 % (Rev D B-A9) vs ±5 % (package i_tol)
B["abort_2.410_Tj"] = {f"{tt}": K_f.m*2.4096094742359266*(1+tt) for tt in (0.02, 0.05)}
# --- E chain table ---
B["chain"] = {f"{t}": E2["headroom"]/(t/1000) for t in (1, 2, 5, 10, 20)}
# --- P3 stack ---
B["P3_band"] = {f"{tr}": 0.02 - tr for tr in (0.002, 0.005, 0.01)}
# --- P1 voltage sense: star-point loading with motor-side pull-downs (synthetic R values) ---
P1 = {}
for Rpd in (10e3, 100e3, 1e6):
    for Ilim in (1e-4, 1e-3, 1e-2):
        Rload = Rpd/3                                    # weld on A puts the whole star (0.6 ohm LL) on the excitation: 3 pull-downs in parallel
        V = min(5.0, Ilim*Rload)
        P1[f"Rpd{int(Rpd)}_I{Ilim}"] = dict(V_weld=V, detected=bool(V >= 2.5))
B["P1_weld_reading"] = P1
B["P1_backemf_false_flag_degps"] = [math.degrees(2.5/(0.10*30)), math.degrees(2.5/(0.10*30)/(2/math.sqrt(3)))]
# --- stop numbers ---
B["ecap_exact_stop"] = brentq(lambda e: slo(e) - 141.32914737433347, 1, 100)
O["a2r2"] = B
json.dump(O, open("/workspace/fc_check/benchC_rules/fc_out_revG.json", "w"), indent=1, default=lambda o: float(o) if hasattr(o, "__float__") else str(o))
print("A2R2", json.dumps(B, indent=1, default=lambda o: float(o) if hasattr(o, "__float__") else str(o)))

# =====================================================================================
# ATTEMPT 2 ROUND 3 (FINAL, FC, 2026-11-15): HE Rev F.
# =====================================================================================
C = {}
# --- B9 drops, converged (DOP853) at 40 and 50.03, all three kinds ---
def drop_ivp_kind(kind, rd):
    tdet = {"comm": 0.003, "emg": 0.05, "estop": 0.0}[kind]; Th = Mr9*g9 - T0_9
    def Tdev(t):
        if kind == "estop" and t >= 0.15: return 0.0
        return T0_9 if t < tdet else max(T0_9 - rd*(t - tdet), 0.0)
    sol = solve_ivp(lambda t, y: [y[1], (Tdev(t) + Th - Mr9*g9*math.sin(y[0]))/J9], (0, 0.2), [math.pi/2, 0.0],
                    method="DOP853", rtol=1e-12, atol=1e-12, max_step=1e-4)
    return math.degrees(math.pi/2 - sol.y[0, -1])
C["B9_rd40"] = {kd: drop_ivp_kind(kd, 40.0) for kd in ("comm", "emg", "estop")}
C["B9_rd50.03"] = {kd: drop_ivp_kind(kd, 50.02632964718272) for kd in ("comm", "emg", "estop")}
C["B9_rdmax"] = B["rdmax_dop853"]
# held-load T09 t_off analytic (start = assist share T0_9)
C["T09_heldload_toff_ms"] = {f"{k:.4f}": (0.05 + (T0_9 - 0.5/k)/40)*1000 for k in (klo, 1.0, 1.266, khi)}
# --- Option 1 / 2 ---
C["opt1_I_from_clamp"] = B["opt1_if_I_resized_A"]; C["opt1_fwd"] = B["opt1_if_I_resized_fwd"]
C["opt2_resid"] = B["opt2_residual_at_200ms_k1.266"]
# --- P6 hold reaction: single vs double 5 % ---
C["P6_hold_single_tol"] = K_bd.m*I_B                      # Kt*(1+0.05)*N/eta_bd * I  (package convention: one combined 5 %)
C["P6_hold_double_tol"] = K_bd.m*I_B*(1+i_tol)           # HE Rev F: extra 5 % on current
C["P6_source_HE"] = 1.2*C["P6_hold_double_tol"]; C["P6_source_single"] = 1.2*C["P6_hold_single_tol"]
C["P6_min_to_reach_Emax"] = E2["act_max"]; C["P6_min_to_reach_bound"] = bound
C["RuleB_stall_if_double_tol_arm_k1.266"] = C["P6_hold_double_tol"]*1.266
# --- TVS / P1 onsets ---
C["uniTVS_phase"] = [B[f"uniTVS_onset_degps_{v}_phasebasis"] for v in (18.0, 21.6, 25.2)]
C["uniTVS_ll"] = [B[f"uniTVS_onset_degps_{v}_LLbasis"] for v in (18.0, 21.6, 25.2)]
C["uniTVS_motor_ll"] = B["uniTVS_LL_motor_side_onset_degps"]; C["P1_false_flag"] = B["P1_backemf_false_flag_degps"]
# --- seize gate: criteria ---
sl_, sh_, nd_ = fwd_slip_lo, fwd_slip_hi, need_m
def crit(t):
    lo, hi = nd_*(1+t), sh_*(1-t)
    sure_lo, sure_hi = max(lo/(1-t), sl_), min(hi/(1+t), sh_)        # healthy actuals that pass for every sensor error
    return dict(t=t, interval_nonempty=bool(lo <= hi), drift_caught=bool(sh_*(1-t) >= hi - 1e-12),
                lo_end_safe=bool(sl_*(1-t) >= lo), sure_pass_band=[sure_lo, sure_hi] if sure_lo <= sure_hi else None,
                may_reject_frac=1.0 if sure_lo > sure_hi else 1 - (sure_hi - sure_lo)/(sh_ - sl_),
                high_side_only_frac=max(0.0, min(1.0, (sh_ - hi/(1+t))/(sh_ - sl_))))
C["gate_crit"] = {f"{t:.3f}": crit(t) for t in (0.01, 0.02, 0.03, 0.031, 0.04, 0.0405, 0.045, 0.05, 0.08, 0.0809)}
C["t_interval_nonempty"] = (sh_ - nd_)/(sh_ + nd_)                   # 8.09 %
C["t_lo_end"] = (sl_ - nd_)/(sl_ + nd_)                              # 3.10 %
C["t_high_side_all"] = (sh_ - sl_)/(sh_ + sl_)                       # 5.00 % (high side only)
r_ = math.sqrt(sh_/nd_); C["t_no_sure_pass_any"] = (r_ - 1)/(r_ + 1)  # no actual value passes for every error
C["t_all_healthy_may_reject"] = min(C["t_no_sure_pass_any"], C["t_high_side_all"])
# --- P1: bridge diode at 5 V with bus discharged ---
C["P1_node_clamp_bus0_V"] = 0.7
C["P1_bus_min_for_valid_V"] = 5.0 - 0.7
for Cbus_uF in (100, 470, 1000):
    C[f"P1_t_to_charge_bus_{Cbus_uF}uF_at_0.75mA_s"] = (Cbus_uF*1e-6*4.3)/0.75e-3
C["P3_span"] = E2["set"]
O["a2r3"] = C
json.dump(O, open("/workspace/fc_check/benchC_rules/fc_out_revG.json", "w"), indent=1, default=lambda o: float(o) if hasattr(o, "__float__") else str(o))
print("A2R3", json.dumps(C, indent=1, default=lambda o: float(o) if hasattr(o, "__float__") else str(o)))

# =====================================================================================
# REV G DELTA (FC, 2026-11-15): D-1 decided per doc/Seren: clamp 6.304 N*m, drive limit 2.006 A.
# =====================================================================================
G = {}
clamp = bound
def toff(k, clamp=clamp, tdet=0.050, Tres=0.5, rd=40.0, cap=capB):
    st = min(clamp, cap, 10/k); return (tdet + (st - Tres/k)/rd)*1000
G["T09"] = {f"{k:.4f}": toff(k) for k in (klo, 1.0, 1.266, khi)}
ks = np.linspace(klo, khi, 200001); tt = np.array([toff(k) for k in ks[::100]])
G["T09_worst_ms"] = float(tt.max()); G["T09_worst_k"] = float(ks[::100][np.argmax(tt)])
G["T09_worst_exact_k"] = 10/clamp; G["T09_worst_exact_ms"] = toff(10/clamp)
# k-range extension: worst stays at k = 10/clamp because 10/k governs above it
G["T09_k_ext"] = {f"{k:.3f}": toff(k) for k in (1.5862, 1.60, 1.70, 2.0)}
G["clamp_minus_need"] = clamp - need_m
# sensitivity: ±5 % on each input, and the flip point
base = toff(khi)
sens = {}
for nm, kw, b0 in (("t_det", "tdet", 0.050), ("T_resid", "Tres", 0.5), ("rate_dn", "rd", 40.0), ("clamp", "clamp", clamp)):
    for f in (0.95, 1.05):
        v = toff(10/clamp, **{kw: b0*f}) if nm != "clamp" else max(toff(k, clamp=b0*f) for k in ks[::100])
        sens[f"{nm}x{f}"] = dict(t_off=v, PASS=bool(v <= 200.0 + 1e-9))
G["T09_sens"] = sens
G["flip_t_det_ms"] = 50 + (200 - base)                     # t_det at which it flips
G["flip_T_resid"] = 0.5 - (200 - base)/1000*40*khi          # T_resid below which it flips
G["flip_rate_dn"] = (clamp - 0.5/khi)/0.150
G["flip_rate_dn_pct"] = (G["flip_rate_dn"]/40 - 1)*100
G["flip_T_resid_pct"] = (G["flip_T_resid"]/0.5 - 1)*100
G["flip_t_det_pct"] = (G["flip_t_det_ms"]/50 - 1)*100
G["flip_clamp"] = 0.5/khi + 40*0.150 + 1e-12                # uniform clamp limit (6.315)
G["loop_period_ms"] = 1.0                                   # f_loop 1 kHz (calc_SN5 S7): ramp tick vs margin
G["margin_vs_loop_tick"] = (200 - base)/1.0
# interactions
G["B9_start"] = T0_9; G["B9_unaffected"] = bool(T0_9 <= clamp)
G["deliverable_fwd_max"] = B["deliverable_fwd_max"]; G["clamp_binding_normal_use"] = bool(B["deliverable_fwd_max"] >= clamp)
G["arm_at_clamp_khi"] = clamp*khi
G["seize_abort_Tj_2pct"] = B["abort_2.410_Tj"]["0.02"]
# seize gate both sides
G["gate_t_all"] = C["t_all_healthy_may_reject"]
G["gate_4pct"] = C["gate_crit"]["0.040"]
# P1
G["P1_charge_s"] = {f"{c}": c*1e-6*4.3/0.75e-3 for c in (100, 470, 1000)}
# P6 / stall
G["P6_hold"] = C["P6_hold_single_tol"]; G["P6_src"] = 1.2*C["P6_hold_single_tol"]; G["P6_src_cons"] = C["P6_source_HE"]
tol2 = 1 + i_tol
G["stall_arm"] = {
  "single_tol_k1.266": C["P6_hold_single_tol"]*1.266, "double_tol_k1.266": C["P6_hold_double_tol"]*1.266,
  "single_tol_khi": C["P6_hold_single_tol"]*khi, "double_tol_khi": C["P6_hold_double_tol"]*khi}
# what limits arm torque in each state (joint -> arm at k_hi)
G["arm_healthy_primary_bd_max_khi"] = bound*khi                       # primary slips at <= 6.304 back-driven
G["arm_seized_E_ok_khi"] = E2["act_max"]*khi                          # E trips at <= 6.113
G["arm_fwd_drive_double_tol_khi"] = K_f.m*I_B*(1+i_tol)*tol2*khi       # forward drive with extra 5 % current
G["fwd_drive_double_tol"] = K_f.m*I_B*(1+i_tol)*tol2
G["fwd_double_tol_below_slip"] = bool(G["fwd_drive_double_tol"] <= fwd_slip_hi)
O["revG"] = G
json.dump(O, open("/workspace/fc_check/benchC_rules/fc_out_revG.json", "w"), indent=1, default=lambda o: float(o) if hasattr(o, "__float__") else str(o))
print("REVG", json.dumps(G, indent=1, default=lambda o: float(o) if hasattr(o, "__float__") else str(o)))
```
