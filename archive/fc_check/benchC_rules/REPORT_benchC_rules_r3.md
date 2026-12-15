# FC report: S-N5 Bench Rev C rules check, Rev C (round 3 of 3, final)

- **Checked:** `/workspace/exo/SN5_BenchC_rules.md` (Rev C, 2026-11-15), `calc_SN5_benchC_rules.py`, `run_revC.txt`, `benchC_rules_out.json`
- **Against:** `REPORT_benchC_rules_r2.md`
- **Author:** Hardware Engineer
- **Checker:** Fact Checker Bot
- **Date:** 2026-11-15 (KST)
- **Method:**
  - I extended my own script into `check_benchC_rules_r3.py` (r1 and r2 are left intact; pint 0.26.2) and reran the full check.
  - I reran the author's script in `/tmp/authC3`. Its JSON is identical to the shipped JSON.
  - Every Rev C number matches mine to at least 6 significant figures, or to grid resolution for k_hi clipped (author 6.3147 vs mine 6.3144).
- **Labels:** synthetic values are the torque-rise rates (150 / 1500 N·m/s, B-A8) and every inductance value. The docs give no winding type (wye/delta), no inductance and no pole count. need = 4.838 N·m is simulated.

## Verdict table
| # | Section | Claim | Status | Severity | Evidence (recomputed / source) | Correct value |
|---|---|---|---|---|---|---|
| 1 | §3 E | ≥ 2 of 3 phase lines open → no closed loop through bridge or diodes → i = 0, T_em = 0 | VERIFIED (intact switch) | — | State enumeration: with 0 or 1 motor terminal connected, no loop exists through the drive. With 2 connected, the bridge diodes form a rectifier above ω_on = 343.8 / 412.5 / 481.3 deg/s (18.0 / 21.6 / 25.2 V). So opening only 1 of 3 is **not** enough, which is correct as stated. | — |
| 2 | §3 E | "At least 2 of 3 lines (3 recommended)" is acceptable | **UNSAFE** | **critical** | 2-of-3 with one welded contact leaves 2 terminals connected, which is a loop: the same rectifier path that gives 116.6 N·m at 700 deg/s (Rev B1 §3.5a). Welding is the dominant failure of NO contacts, and the weld is latent. The specified power-on test ("command open, confirm zero phase current") gives zero current at standstill whether or not a contact is welded, because there is no back-EMF. The primary seize test also doesn't work (#11). Under [IEC 60601-1 ISH1 dd)](https://assets.vde-verlag.de/iec-normen/preview-pdf/info_iec60601-1%7Bed3.2%7Den.pdf), an undetected first fault must be combined with a second, and a seized primary plus a welded pole is not caught. | 3 of 3 tolerates one weld (enumerated: no loop). Weld detection still needs per-pole feedback: a phase-current pair test can't see a single weld in 3-of-3 (enumerated), so it needs mirror contacts per [IEC 61810-3 §4.1](https://cdn.standards.iteh.ai/samples/21403/35b160dc13e448698da377c14250734e/IEC-61810-3-2015.pdf) or per-pole voltage sensing. For 2-of-3, an active per-pair energising test detects a single weld (enumerated). |
| 3 | §3 E | Delta vs wye | UNVERIFIABLE | minor | No document states the winding. Externally, the result in #1 holds for both. A **delta** keeps its internal loop with all lines open, so zero-sequence (3rd-harmonic) back-EMF drives circulating current and drag. The magnitude needs back-EMF harmonic data. That is covered only by "open-phase drag ≤ 0.5 N·m arm, must verify". | State the winding; include it in the drag test |
| 4 | §3 E | Switch must block ≥ back-EMF Ke·N·ω = 36.65 V (700 deg/s) / 55.82 V (1066 deg/s) | Back-EMF arithmetic VERIFIED; rating **WRONG (understated)** | major | Recomputed 36.652 / 55.816 V (motor at 3500 / 5330 rpm). (a) Ke = Kt = 0.10 assumes line-line peak equals Kt·ω. If Kt is per peak amp on a sinusoidal machine, line-line peak is 2/√3 times that: 42.32 / 64.45 V. (b) An open contact sees the motor terminal minus the drive-side terminal. With the drive powered, its output swings 0–25.2 V, so the contact must block EMF + V_bus: **81.02 V** (or 89.65 V with the 2/√3 factor). | Blocking ≥ 81.0 V (Ke as given) or ≥ 89.7 V if Kt is per peak amp, plus margin |
| 5 | §3 E | Break current ≥ 2.458 A (drive) / 1.681 A (back-drive) plus the rise during t_resp | VERIFIED | — | 2.4578 / 1.6811 A. The forward drive limit caps current at 2.106 A (2.006 A + 5 %), so 2.458 is safe-side. In back-drive above ω_on the current is diode-limited, not drive-limited, so the rise during t_resp is real. It is correctly flagged as not computed. | — |
| 6 | §3 E | Inductive turn-off clamp "must verify" | UNVERIFIABLE (labelled) | major | No winding inductance in the docs. Synthetic sweep at 2.458 A: ½Li² = 0.30 / 1.51 / 3.02 / 6.04 mJ for L = 0.1 / 0.5 / 1 / 2 mH; L/R (R_ll 0.6 Ω) = 0.17 / 0.83 / 1.67 / 3.33 ms. At stall (resisting case) the current is DC. That needs a DC-rated break: IEC 60947-4-1 DC-1 ≤ 1 ms, DC-3 ≤ 2 ms, DC-5 ≤ 7.5 ms L/R ([ABB catalogue p.304](https://resources.ipd.com.au/Flipbook/Contactor/files/basic-html/page304.html)). An RC snubber across an open contact passes AC at the electrical frequency while rotating, so it forms a loop. A TVS must clamp above the blocking voltage in #4. The spec names no DC utilization category or contact technology. | Needs motor L, pole count, and a DC rating for the switch (category, L/R) |
| 7 | §3 E | Trip set window 5.080–5.989 N·m (sensor reads actual × (1 ± 0.05)); mid 5.534 → actual 5.271–5.826 | VERIFIED | — | 5.07994 / 5.98905; mid 5.53449 → 5.27095–5.82578 | — |
| 8 | §3 E | t_resp ≤ (6.304 − T_trip,act,max)/(dT/dt): mid set, worst reading 3.19 / 0.319 ms; nominal reading 5.13 / 0.513 ms; top 0 ms | VERIFIED | — | 3.1899 / 0.31899; 5.1318 / 0.51318; 0.000 ms (150 / 1500 N·m/s, synthetic) | — |
| 9 | §3 E | "The set point must not sit at the window top" (no set point fixed) | MISLEADING (spec gap) | major | t_resp depends on the set point and the set point isn't fixed. Low set (5.080): headroom 0.957 → 6.38 / 0.638 ms, but nuisance margin **0.000** (actual trip min = need). Mid: 0.478 N·m headroom, 0.433 N·m nuisance margin. Top: 0 ms. | **An explicit set point rule is needed**, with the matching t_resp limit, e.g. "set = mid 5.534 N·m, t_resp ≤ 3.19 ms at 150 N·m/s" |
| 10 | §3 E | Independence: own sensor (not encoder_ft), own logic, own power; outside the drive; NO fail-safe | VERIFIED (design intent) | — | It meets the separation idea in [ISO 13849-1 Annex F](https://www.dguv.de/medien/ifa/en/pra/softwa/sistema/kochbuch/sistema_cookbook1_end.pdf). It is also diverse from the primary (electronic vs mechanical), which Annex F scores at 20. Loss of E power opens the switch, which is fail-safe. The cross-check against encoder_ft is a diagnostic, not a dependency. | — |
| 11 | §3 E | Primary seize power-on test: drive against a stop; the primary must slip below the E trip, else seized | **WRONG** (can't discriminate) | major | Primary forward slip at the joint is 5.148–5.690 N·m. The drive at its Rule B limit 2.006 A gives only **4.888–5.403 N·m**, so a healthy primary often can't be made to slip. Always slipping it needs 2.335 A. The E trip must also sit above the primary's maximum slip: set ≥ 5.974 N·m, which is inside the window but leaves 0.0158 N·m headroom (0.105 ms at 150 N·m/s), against #9. At the mid set, actual trip 5.271–5.826 overlaps the slip band, so a healthy primary can be flagged as seized. | The test needs a defined test current (≥ 2.335 A) and a slip detection independent of the E trip threshold. Not specified. |
| 12 | §3 | Supply cut or STO not acceptable | VERIFIED | — | Same diode path as #1; STO sits inside the drive | — |
| 13 | §3 M | Option M "NOT ACCEPTABLE as sole backup" (no diversity, latent seize, 6.654 at η_cap,bd 0.90) | VERIFIED (wording and numbers) | — | 6.6545 N·m | — |
| 14 | §2 | Governing spec: force point ≥ 141.3 mm including −5 % (134.3 nominal), s_min = need·spread·k_hi/70 | VERIFIED (arithmetic) | — | spread 1.22467; 134.263 / 141.329 mm | — |
| 15 | §2 | Unclipped k_hi on purpose (clipped would raise T_cl by 0.0105 to 6.3147) | VERIFIED | — | Clipped 1.58368 (my grid) / 1.58360 (author grid) → 6.3144 / 6.3147 | — |
| 16 | §2 | Bin rule stated (41 × 721 grid, off-rail removed, ±2.5 mm) | VERIFIED | — | Stated; consistent with the r2 table differences | — |
| 17 | §2 | "Rail_lo raised or a hard stop" keeps force point ≥ 141.3 mm; cuff centre unchanged | MISLEADING (unstated cost) | major | With the stop at 141.3 mm and the 100 mm design offset, **29.0 %** of offset positions put the carriage on the stop (11.2 % at 100 mm). The interface absorbs the full disc only up to e = **31.9 mm** (vs Rev C e_cap 69.5). At an end stop the rail takes along-rail force. Then neither F = T_j/d nor arm torque = T_j·k_hi holds, so the conservative model is also unproven there. | State the capacity loss. Needs a CAD / end-stop load check (open risk 3/4 is listed) |
| 18 | §1 | Rule A both ways (6.503 / 1.708; 6.781 / 1.986) | VERIFIED | — | Unchanged from r2 | — |
| 19 | §1 | L_ua 0.344 flip x_act 0.0109 m | VERIFIED | — | 0.010924 m | — |
| 20 | §2 | L_link ≥ 183.1 mm, exact min 174.65 mm | VERIFIED | — | 174.650 mm | — |
| 21 | §0 | x_act unsourced; 70 N forearm value unverified | UNVERIFIABLE (disclosed) | minor | No new source. Round-1 Behrens 2022 Table 8 (forearm sites 80–100 N) shows 70 N is conservative. | — |

## Overall verdict: **FAIL**
#2 is critical. Option E allows 2-of-3 switching, where one welded contact restores the diode back-drive path. Neither power-on test, as specified, detects a welded contact or a seized primary, so the double latent fault required by IEC 60601-1 ISH1 dd) goes uncaught. Bench-data items are correctly labelled UNVERIFIED by the author and would not by themselves stop a PASS WITH UNVERIFIED ITEMS: torque-rise rate, inductance / arcing, open-phase drag.

## Top 3 problems
1. **2-of-3 phase switching and weld detection (critical).** One welded pole in 2-of-3 leaves two terminals connected, which is the rectifier path (116.6 N·m at 700 deg/s). The "zero phase current" test reads zero at standstill regardless. 3-of-3 tolerates one weld. Detecting welds needs per-pole feedback (IEC 61810-3 mirror contacts or voltage sensing), or an active per-pair test in the 2-of-3 case.
2. **The primary seize test can't work as written.** The drive reaches only 4.888–5.403 N·m against a primary slip band of 5.148–5.690. The E trip window overlaps that band unless the set is ≥ 5.974 N·m, which leaves 0.105 ms response at 150 N·m/s.
3. **Switch rating and set point are underspecified.** Blocking must cover EMF + bus: ≥ 81.0 V, or 89.7 V if Kt is per peak amp, not 55.82 V. A DC break rating is needed and the inductance is unknown. The set point must be fixed together with its t_resp, because the low end of the window has zero nuisance margin and the top has zero time.

## All open problems (final round)
1. (critical) #2: the 2-of-3 option plus no working weld detection.
2. (major) #11: the primary seize test can't discriminate at the Rule B drive limit and the current trip window.
3. (major) #4: switch blocking voltage understated (≥ 81.0 / 89.7 V).
4. (major) #6: motor inductance, pole count and DC break category missing; snubber/TVS must not form a loop. UNVERIFIABLE until there is a datasheet.
5. (major) #9: no explicit E set point; t_resp is undefined without it.
6. (major, bench) Torque-rise rate with the primary seized (B-A8, synthetic) is unmeasured, so E's response time is UNVERIFIED. Author-labelled.
7. (major) #17: a hard stop at 141.3 mm cuts the interface capacity to 31.9 mm (29.0 % of 100 mm offsets on the stop); end-stop loads are unmodelled; needs CAD.
8. (minor) #3: winding type unstated; delta circulating-current drag goes into the ≤ 0.5 N·m drag test.
9. (minor, carried) x_act unsourced; Rule A reading (COM vs midpoint) awaits Charlie; 70 N listed unverified (conservative per Behrens 2022 Table 8); bench B5/B8/B9 and power-on tests not yet in the bench plan.

## Round-2 flag resolution
| R2 # | Flag | R3 status |
|---|---|---|
| 4 | k_hi clip inconsistency | **Resolved.** Unclipped value used on purpose, safe side stated. |
| 6 | k(s) validity at e = 100 | **Resolved as governing choice.** Conservative model governs; k(s) kept as a note only. New: hard-stop capacity cost (#17). |
| 8 | Bin rule | **Resolved.** |
| 9 | L_link exact min | **Resolved** (174.65 mm). |
| 15 | Option M independence | **Resolved.** Labelled not acceptable as sole backup. |
| 17 | L_ua 0.344 flip | **Resolved** (0.0109 m). |
| 20 | E trip window convention | **Resolved** (5.080–5.989). |
| 21 | E response time | **Partly.** Formula and values verified and labelled UNVERIFIED, but no set point is fixed (#9). |
| 22 | E disconnect point | **Partly.** Phase-open outside the drive is correct. New problems: 2-of-3 / weld (#2), blocking voltage (#4), DC break (#6), seize test (#11). |
| 23 | x_act unsourced | **Open, disclosed.** |
| 24 | 70 N forearm | **Open, disclosed** (conservative per Behrens 2022). |

## Files
- Script: `/workspace/fc_check/benchC_rules/check_benchC_rules_r3.py`
- Output: `fc_out_r3.json`, `fc_run_r3.txt`
- Author rerun: `/tmp/authC3/run.txt`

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
json.dump(O, open("/workspace/fc_check/benchC_rules/fc_out_r3.json", "w"), indent=1, default=lambda o: float(o) if hasattr(o, "__float__") else str(o))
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
json.dump(O, open("/workspace/fc_check/benchC_rules/fc_out_r3.json", "w"), indent=1, default=lambda o: float(o) if hasattr(o, "__float__") else str(o))
print("R3b", {k: R3[k] for k in R3 if k.startswith(("frac_offsets", "e_max_no"))})
```
