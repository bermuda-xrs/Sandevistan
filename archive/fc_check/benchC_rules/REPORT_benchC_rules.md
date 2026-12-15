# FC report: S-N5 Bench Rev C rules check (Rules A/B), round 1 of 3

- **Checked:** `/workspace/exo/SN5_BenchC_rules.md` (Rev A, 2026-11-15), `/workspace/exo/calc_SN5_benchC_rules.py`, `/workspace/exo/benchC_rules_out.json`
- **Author:** Hardware Engineer
- **Checker:** Fact Checker Bot
- **Date:** 2026-11-15 (KST)
- **Method:** I wrote my own script first (`check_benchC_rules.py`, pint 0.26.2), then reran the author's script in a scratch copy (`/tmp/authC`; the author's files were not touched). The rerun output is byte-identical to the shipped JSON. Every author number matches mine (largest difference 0.0005, which is rounding).
- **Inputs:** item masses come from the Rev C mass budget (EMG_Exo_Package_RevC.md:171). Chain constants come from SN5_Shield_RevB1.md §0/§3.5 and FC sn5b. Item positions are **not stated in the .md**. I took them from the author's parameter block (cuff area split, upper cuff centre = 60 mm + 90 mm, links at L_link/2, cabling at x_act) and flag them as undocumented assumptions.
- **Synthetic/assumed:** every value is a design estimate unless a source link is given. need = 4.838 N·m is a simulated value (Rev B1 §3.2).

## Verdict table
| # | Section | Claim | Status | Severity | Evidence (recomputed / source) | Correct value |
|---|---|---|---|---|---|---|
| 1 | §1 Rule A | M_sh_lim 6.503 N·m, M_el_lim 1.708 N·m (1.5 kg at 0.43·L_fa) | VERIFIED (arithmetic) | — | 6.50328 / 1.70783 N·m (g = 9.80665; with g = 9.807 the result is 6.50351) | — |
| 2 | §1 Rule A | Rule "1.5 kg at forearm **midpoint**" is implemented as 0.43·L_fa (Winter forearm COM) | MISLEADING | minor | At the geometric midpoint 0.5·L_fa: M_sh_lim 6.7813, M_el_lim 1.9858 N·m (+0.2780). That flips Rev C act + 1.0 kg joint magnet to PASS (+0.0216 N·m). | State which one Charlie meant. Midpoint gives 6.781 / 1.986 N·m. |
| 3 | §1 | Base 0.928 kg, M_sh 2.964, M_el 0.494 N·m | VERIFIED | minor (positions undocumented) | 0.92779 kg, 2.96434, 0.49445 N·m | — |
| 4 | §1 table | Magnet upstream 0.32/0.48 kg PASS for all 3 actuators (margins +2.231…+1.099) | VERIFIED | — | +2.2313, +1.8767, +1.7548, +1.4002, +1.4534, +1.0988 N·m | — |
| 5 | §1 table | Magnet at joint 1.0/2.5 kg FAIL (−0.256…−5.83) | VERIFIED | — | −0.2564, −5.0519, −0.7329, −5.5284, −1.0344, −5.8298 | — |
| 6 | §1 table | Spring-wrap pair 2.136 kg FAIL (−3.888/−4.365/−4.666) | VERIFIED | — | −3.8882, −4.3647, −4.6661 | — |
| 7 | §1 | Max limiter mass, upstream 1.327/1.112/0.976 kg; joint 0.920/0.771/0.676 kg | VERIFIED | — | 1.3268/1.1118/0.9758; 0.9198/0.7707/0.6765 kg | — |
| 8 | §1 | Elbow moment 0.494 < 1.708 PASS | VERIFIED | — | 0.4944 N·m | — |
| 9 | §0 B-A1/B-A2 | Sweep: "upstream magnet PASS all"; joint 1.0 kg flips only at x_act ≥ 0.15 (L_ua 0.30) / 0.20 (0.326) | MISLEADING | minor | The author swept only the low mass of each range. 0.621 act + 0.48 kg upstream at x_act = 0 gives **−0.0300 FAIL**. 0.485 act + 1.0 kg joint also flips at L_ua 0.30 / x_act 0.20 (shown in the author's own JSON, left out of the .md). L_ua 0.283 (ANSUR II female P5) flips Rev C + 1.0 kg joint to +0.038 PASS. m_ref 1.6 kg also flips it. | The sweep statement must list these flips. |
| 10 | §0 B-A1 | L_ua = 0.326 m | VERIFIED (source); inconsistency minor | minor | Winter 0.186·H at H = 1.75 m → 0.3255 m ([Winter 4th ed. ch.4](https://courses.grainger.illinois.edu/me481/sp2021/Anthro-Winter.pdf), Fig 4.1, Drillis & Contini). ANSUR II acromion–radiale computed from the public CSVs: male mean 335.2 mm (SD 17.5, P5 307, P95 365, n 4082); female mean 311.2 mm (SD 17.2, P5 283, P95 340, n 1986) ([DCPH-A ANSUR II](https://ph.health.mil/topics/workplacehealth/ergo/Pages/Anthropometric-Database.aspx)). Package L_fa 0.27 m implies H = 1.849 m, which pairs with L_ua 0.344 m (the author swept this). | — |
| 11 | §0 B-A2 | Actuator CG 0.10 m proximal of elbow | UNVERIFIABLE | minor | No source in any package doc. Rev A–C and Shield Rev B1 never place the motor/gearbox CG. Verdict flips listed in #9. | Needs CAD or a stated layout |
| 12 | §2 | T_arm cap: 175 mm → 12.25 → 10; 100 mm → 7.0; 250 mm → 17.5 → 10 N·m | VERIFIED | — | 12.25 / 7.0 / 17.5 N·m. 70 N reaches 10 N·m at s = 0.14286 m. | — |
| 13 | §2 | s = 175: cap 7.899, T_cl_lim 6.304, Ts 1.0837–1.1978 N·m, PASS | VERIFIED (limiter at planetary output only) | — | 7.89889 / 6.30426 / 1.08373–1.19781. Limiter forward min 5.1477 N·m, +6.40 % over need. | — |
| 14 | §2 | s = 100: cap 5.529, T_cl_lim 4.413 < need 4.838 → FAIL; Ts 0.7586–0.8385 | VERIFIED numbers; comparison MISLEADING | minor | The FAIL is right, but T_cl_lim is the back-driven max, not what the limiter can deliver. The real limiter forward min is **3.6034 N·m, −25.5 %** (not −8.8 %). | Forward min 3.603 N·m |
| 15 | §2/§4 | Required spec: force point ≥ 122 mm, ±5 % tol (s_min 0.1096 / 0.1212 m) | **WRONG** | **critical** | 0.1212 m = need·k100/70·(1.05/0.95) only covers the **drive-current** window. The limiter's ±5 % calibration band, its efficiencies and the back-drive sizing give a spread of ×1.22467. **At 122 mm, limiter forward min = 4.3962 N·m < 4.838 (−9.13 %): FAIL.** At 122 mm −5 % (115.9 mm) it is 4.1764 (−13.7 %). The drive window also fails at 115.9 mm (it needs ≥ 127.5 mm). | Exact minimum with limiter ±5 %: **s ≥ 0.13426 m (134.3 mm)**. With an extra −5 % force-point position tolerance: **0.14133 m (141.3 mm)**. Drive window only: 0.12117 m (121.2 mm), or 0.12755 m with −5 % position (RSS of 3 × 5 %: 0.11913 m). All assume k = k100 (unverified k(s)). |
| 16 | §4 vs §2 | Limiter "upstream of gearbox at actuator" while the chain still uses the planetary-output model (N_cap 5, η_cap 0.95/0.95) | MISLEADING / INFEASIBLE if motor-side | major | If the limiter sits on the motor shaft (upstream of the 6:1 planetary), the spread goes through the whole drive (η 0.855, η_bd 0.80). Forward min at s = 175 is then 3.9014 N·m (−19.4 %): FAIL. To meet need it would need T_cl_lim 7.818 > 10/k100 = 6.304, so it is infeasible at any s. | State the limiter position. Only the planetary-output position passes. |
| 17 | §3 | Drive-only back-drive 6.319 N·m (I_lim 1.6049 A) > 6.304 nom / > 4.413 worst; arm 10.02 (k100), 8.0 (k_ratio) | VERIFIED | — | 6.31912 N·m (+0.0149, +0.24 %). Arm 10.0236 / 8.0000 N·m. | — |
| 18 | §3 | I_lim 1.6049 A used as "the drive setting" under Rule B | MISLEADING | minor | 1.6049 A was sized to the **replaced** 8 N·m op cap. Resized to the Rule B cap (7.899 joint), I = 2.0061 A, and drive-only back-drive rises to 7.899 N·m (further over 6.304). | Note in §3 |
| 19 | §3 | Symmetric limit 1.6011 / 1.1208 A → forward 3.901 / 2.731 < need, FAIL | VERIFIED | — | 1.60108 / 1.12076 A; 3.9014 / 2.7310 N·m | — |
| 20 | §3 | Split limits, nominal: fwd 1.985–2.341 A, bd ≤ 1.601 A, **feasible YES** | Numbers VERIFIED; feasibility **UNSAFE** | **critical** | The window ignores the stall / quadrant-ambiguity case. With the forward limit active and the arm resisting at ω ≈ 0, joint torque = K_bd·I_fwd = 3.9375 × 2.3408 = **9.2168 N·m** (> 6.304 by 2.91). That is 11.67 N·m at the arm (k 1.266) and 14.62 N·m (k100), against a 10 N·m hard limit. The same finding was already in Rev B1 R1 ("two-limit stall 11.70 N·m arm"; recomputed 11.6945). Picking forward vs back-drive needs the velocity/power sign, so it is not a plain hardware current limit. | Feasible only if power-quadrant switching is guaranteed at stall. Not shown, and no source. |
| 21 | §3 | Split limits, worst: 1.985…1.639 A infeasible, bound/need 0.912 < 1.105 | VERIFIED | — | 1.98545 > 1.63853 A; 0.91214 vs 1.10526 | — |
| 22 | §3 | "Nominal reading (bound 6.304)" | MISLEADING | minor | 6.304 = 10 N·m / k100. That pairs the s ≥ 142.9 mm cap (10 N·m) with k at s = 100 mm. If the carriage can reach 100 mm, the bound is 4.413. | Label as "rail_lo raised ≥ 142.9 mm, k100 kept as conservative" |
| 23 | §0 B-A3 / §5 | 70 N = Behrens humerus blunt-pinch value | VERIFIED | — | [Behrens et al. 2022, Front. Robot. AI 8:667818](https://www.frontiersin.org/journals/robotics-and-ai/articles/10.3389/frobt.2021.667818/full), Table 8: humerus pinching 70 N (Table 7 blunt pinching, 95 % CI 60–81 N). Pain onset, 75th percentile, group 70 % male, 30 mm compliant-foam probe (F-C30). | — |
| 24 | §0 B-A3 | Applying 70 N at the forearm cuff is "conservative" | VERIFIED (conservative) with applicability caveat | minor | Same Table 8, forearm sites: radial bone 100 N, forearm muscle 100 N, arm nerve 80 N, so 70 N is the lower value. [ISO/TS 15066:2016](http://www.diag.uniroma1.it/deluca/pHRI_elective/ISO_TS_15066_2016_en.pdf) Table A.2 quasi-static force: upper arm/elbow 150 N, lower arm/wrist 160 N (transient ×2); 160/70 = 2.286 (computed). Both are pain-onset limits for **unintended** cobot contact on industrial workers, not limits for an intended, continuous, cuff-distributed load on a patient. No source makes them a medical-exoskeleton cuff limit. | If the forearm value 80 N were used: s_min (limiter) 117.5 mm. With 100 N: 94.0 mm. At 100 mm the limiter needs F ≥ 93.98 N. |
| 25 | §2/§5 | k100 used for all s | UNVERIFIABLE | minor | k(s) not given. Conservative only if k falls with s (not shown). | — |

## Overall verdict: **FAIL**
Two critical items: #15 WRONG (the 122 mm fix spec fails the limiter at ±5 %) and #20 UNSAFE (split limits are called feasible while the stall case reaches 9.22 N·m joint / 11.67–14.62 N·m arm). All Rule A arithmetic, the Rule B torque caps and the seized-limiter exceedance numbers check out.

## Top 3 problems
1. **The 122 mm spec is too short.** It covers the drive-current window, not the limiter. With the limiter's ±5 % band, 122 mm gives 4.396 < 4.838 N·m. The exact minimum is **134.3 mm** (141.3 mm with ±5 % on the force-point position), and k100 is still assumed.
2. **Split forward/back-drive limits are not feasible as stated, even at nominal.** At stall the arm meets 9.217 N·m joint (11.67 arm at k 1.266, 14.62 at k100). This is the Rev B1 R1 finding again. The direction switch also depends on sensed velocity, so the "hardware split limit" is not purely hardware.
3. **Limiter position is inconsistent.** §4 says "upstream of gearbox", but the Rule B chain models it at the planetary output. On the motor shaft the limiter can't meet need at any s (forward min 3.901 at 175 mm; it would need T_cl_lim 7.818 > 6.304). Smaller issues: the Rule A "midpoint" vs 0.43·L wording flips the Rev C joint-magnet case, and the sweep left out the 0.48 kg case (FAIL at x_act 0).

## Can a hardware split drive current limit count as an independent safety channel?
**No. Not when it sits in the same drive whose fault or runaway it protects against, and not as the only backup for a seized limiter.**
- **The single fault can be the whole drive.** [IEC 60601-1:2005+A1, ISH1:2021 on 4.7](https://assets.vde-verlag.de/iec-normen/preview-pdf/info_iec60601-1%7Bed3.2%7Den.pdf): SINGLE FAULT CONDITION = "a single means for reducing a RISK is defective…". A component failure can be "a subassembly (e.g. … power supply unit …, PESS)" or "a device with a specified function (e.g. protective unit, control unit …)". A limit inside the drive therefore fails together with the drive.
- **A seized limiter is a latent fault, so a second fault must be considered.** The same ISH1 dd) requires "consideration of a second independent fault … following an initial SINGLE FAULT CONDITION that remains undetected during NORMAL USE". A seized slip limiter is not detected in normal use. After it seizes, the drive limit is the only remaining measure, and one drive fault removes it.
- **Two channels need CCF control.** [ISO 13849-1 Annex F, via IFA/DGUV SISTEMA Cookbook 1](https://www.dguv.de/medien/ifa/en/pra/softwa/sistema/kochbuch/sistema_cookbook1_end.pdf): redundant channels need ≥ 65 CCF points. Table F.1 gives separation (separate PCB/housing) 15 points and diversity (e.g. electronic + electromechanical) 20 points. Two limits in one drive (same current sensor, gate driver, supply, MCU) score neither.
- **Not verified:** IEC 61508-2 §7.4.3 and IEC 80601-2-78 independence text (paywalled; the amendment preview has no such clause). ISO 13482: **no source**. The IEC 61508-4 CCF definition (3.6.10) was not reached in the public preview.
- **What could count:** a channel in separate hardware with a different physical principle. That is the mechanical limiter itself, or a separate current-trip/STO path with its own sensor. This is a standards reading only, not a design choice.

## Files
- Script: `/workspace/fc_check/benchC_rules/check_benchC_rules.py`
- Output: `/workspace/fc_check/benchC_rules/fc_out.json`, `fc_run.txt`
- Author rerun: `/tmp/authC/run.txt`, identical to `/workspace/exo/benchC_rules_out.json`

## Appendix: check script (full text)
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
```
