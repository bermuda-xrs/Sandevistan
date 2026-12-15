# FC report: S-N5 Bench Rev C rules check, Rev B (round 2 of 3)

- **Checked:** `/workspace/exo/SN5_BenchC_rules.md` (Rev B, 2026-11-15), `calc_SN5_benchC_rules.py` (Rev B block), `benchC_rules_out.json`
- **Against:** round 1 report `REPORT_benchC_rules.md`
- **Author:** Hardware Engineer
- **Checker:** Fact Checker Bot
- **Date:** 2026-11-15 (KST)
- **Method:**
  - My own script was extended into `check_benchC_rules_r2.py`; the round-1 script is left intact (pint 0.26.2).
  - I implemented the P+R interface geometry myself from the formula in the `calc_revC.iface` docstring, using a 401×3601 grid instead of the author's 41×721.
  - I then reran the author's script in `/tmp/authC2`. Its output is identical to the shipped JSON.
  - Every Rev B number matches mine to within grid resolution. The largest difference is d_min 99.145 vs 99.130 mm, which gives a Rule B T_j bound of 6.9401 vs 6.9391 N·m.
- **Labels:** all values are design estimates or simulated unless a source is given. need = 4.838 N·m is simulated.

## Verdict table
| # | Section | Claim | Status | Severity | Evidence (recomputed / source) | Correct value |
|---|---|---|---|---|---|---|
| 1 | §2 | k = s/d, pinch F = T_j/d, so Rule B gives T_j ≤ 70 N·d | VERIFIED (derivation) | — | A frictionless carriage passes only rail-normal force F. Then T_j = F·d (d = B_x − D_x) and T_arm = F·s_B, so k = s_B/d. 70·s ≥ T_arm reduces to 70·d ≥ T_j. | — |
| 2 | §2 | d_min 99.14 mm, T_j(Rule B) 6.940 N·m | VERIFIED | — | d_min (clipped to rail) 99.130 mm; analytic unclipped value √(L² − (hB+e)²) = 99.121 mm; 6.9391 N·m | — |
| 3 | §2 | k_hi 1.5862 at s ≈ 259 mm, d 163.6 mm, not at 100 mm | VERIFIED | — | 1.58623 at s_B 259.6 mm, d 163.6 mm | — |
| 4 | §2 | Clip to 100–250 mm applied consistently | MISLEADING | minor | The T_j bound uses the **unclipped** k_hi (s 259.6, off the rail). Clipped k_hi is 1.58368, so 10/k = 6.3144. The clip is not applied, but the error is conservative (0.0101 N·m). | Say so |
| 5 | §2 | T_cl_lim = min(7.899, 6.304, 6.940) = 6.304; worst pinch 63.59 N; limiter forward min 5.148 PASS (+6.4 %) | VERIFIED **inside the model** | — | 6.30426; 63.596 N; 5.1477 (+6.40 %) | — |
| 6 | §2 | It is valid to rely on k(s) once CAD confirms that k_hi and d_min don't occur together | MISLEADING / UNVERIFIABLE | **major** | (a) The **package's own Rev C result** is that the interface FAILS at e = 100 mm: e_cap = 69.5 mm, SF 0.69 (EMG_Exo_Package_RevC.md:4, :116). At e = 100 the s_B range is 63.2–277.9 mm, and **11.2 % of offset configurations put the carriage off the 100–250 mm rail**. The clip throws exactly those cases away, but there the carriage sits on an end stop, the rail takes along-rail force, and F = T_j/d no longer holds. (b) A14 calls 100 mm a Schiele 2009 **lower** bound. At e = 110 mm the clipped model itself fails (T_cl 5.877, forward 4.799 < 4.838); at e = 120 forward is 3.922. (c) At e_cap 69.5 the model is valid (k_hi 1.401, d_min 135.2, T_cl 7.139, PASS). That case doesn't apply, though, because the design offset is 100 mm. | k(s) holds only if the offset stays ≤ 69.5 mm or CAD/kinematics shows no end-stop contact. Until then, only the conservative model is verified: force point **≥ 134.3 mm, or 141.3 mm** with −5 % position. The CAD fit check must show the s_B range across the real offset envelope and end-stop loads. |
| 7 | §2 | Conservative model 134.3 / 141.3 mm, 122 mm gives 4.396 (FAIL), 100 mm gives 3.603 (−25.5 %) | VERIFIED | — | 134.26 / 141.33 mm; 4.3962; 3.6034 (−25.52 %) | — |
| 8 | §2 | k(s) table values | VERIFIED (non-governing) | minor | The values depend on bin width. Mine (±2.5 mm bins) give k_max at 100 = 1.0317 (author 1.0264) and d_min at 175 = 119.58 (author 120.01). Rows 200–250 match. | State the bin rule |
| 9 | §2 | L_link −5 % (hB nominal or +5 %) → FAIL; others PASS; spec L_link ≥ 183.1 mm | VERIFIED (conservative) | minor | fL 0.95: hB 1.00 → T_cl 5.846, forward 4.774 FAIL; hB 1.05 → 5.584 / 4.559 FAIL (author 5.598 / 4.571, grid difference); hB 0.95 → 4.991 PASS. Exact minimum L_link at hB nominal, e 100: **174.65 mm**. | Spec ≥ 183.1 is safe-side; exact minimum 174.7 mm (e = 100 assumed) |
| 10 | §2b | Motor shaft 3.901 / needs 7.818 > 6.304, infeasible | VERIFIED | — | 3.9014 / 7.8177 | — |
| 11 | §2b | Planetary output 5.148 / needs 5.925, PASS | VERIFIED | — | 5.1477 / 5.9250 | — |
| 12 | §2b | Elbow joint 5.704 / needs 5.347 passes torque; fails Rule A except 1.0 kg magnet, midpoint reading, Rev C actuator | VERIFIED | — | 5.7039 / 5.3473. Rule A per #16 | — |
| 13 | §3 | Current limit resized 2.006 A gives drive-only back-drive 7.899 (> 6.304); old 1.6049 gives 6.319 | VERIFIED | — | 2.00607 A / 7.89889 N·m | — |
| 14 | §3 | Split limits unsafe: 9.217 joint, 11.668 arm (k_ratio), 14.62 (k_hi) | VERIFIED | — | 9.2168 / 11.6684 / 14.6199 | — |
| 15 | §3 | Option M, a second slip element in series at the planetary output, 1.0837–1.1978 N·m, holds ≤ 6.304 and ≥ 4.838 | Numbers VERIFIED; independence **MISLEADING** | **major** | Series pair transmits the smaller slip torque: forward min 5.1477 ≥ need; back-drive max 6.3043 ≤ bound. With the primary seized, backup alone gives 6.3043 joint, 10.00 N·m arm at k_hi, 63.6 N pinch: holds, at zero margin. Tolerances don't stack in series, because the weaker element governs. **But:** (a) It is the same type, same shaft, same housing and same environment, so ISO 13849-1 Annex F diversity scores 0 and the common-cause failure risk (contamination, corrosion, seizing) is shared. (b) The proposed power-on slip self-test can't tell which element slipped. A seized primary stays latent and the test still passes, which is the IEC 60601-1 ISH1 dd) second-fault case. (c) It inherits η_cap,bd sensitivity: at 0.90, back-drive max is 6.654 > 6.304. | Spec "shares no part with the primary" isn't met by a same-type element on the same shaft. A per-element slip detection method is needed. |
| 16 | §1 | Rule A both ways (COM 6.503 / 1.708; midpoint 6.781 / 1.986); only Rev C actuator + 1.0 kg joint magnet flips | VERIFIED | — | 6.50328 / 1.70783; 6.78130 / 1.98585. At base geometry the only sign change is c 0.5, Rev C act, 1.0 kg joint: +0.0216. | — |
| 17 | §1 | Flip points: 0.621 + 0.48 upstream fails only for x_act < 0.0027 m (−0.03 at L_ua 0.326; −0.123 at 0.344); midpoint Rev C joint fails for x_act < 0.0931; 2.5 kg / spring flips > 0.76 m; L_ua 0.283 → +0.038 | VERIFIED | minor | x_flip 0.002654 m; −0.0300 / −0.1233. At L_ua 0.344 the flip moves to x_act 0.0109 m (not stated). 0.0931 m confirmed; smallest heavy flip 0.767 m; +0.0378. | Add 0.0109 m at L_ua 0.344 |
| 18 | §1 | Item positions table; base 0.928 kg, 2.964 / 0.494 N·m | VERIFIED | — | Matches round-1 values exactly | — |
| 19 | §3 | Backup mass remaining (1.007 / 0.847 … 0.496; midpoint 1.132 … 0.621 kg) | VERIFIED | — | 1.0068 / 0.8468 / 0.7918 / 0.6318 / 0.6558 / 0.4958; midpoint 1.1322 / 0.9722 / 0.9172 / 0.7572 / 0.7812 / 0.6212 | — |
| 20 | §3 | Option E trip window 5.093–6.004 N·m with ±5 % sensor | **WRONG** (convention) | major | The author applied ±5 % to the trip point. A ±5 % **sensor** error means the sensor reads actual × (1 ± 0.05). Setting 6.004 then trips at up to 6.004/0.95 = **6.3201 N·m actual, 0.0158 over the bound**. | Trip set window **5.080–5.989 N·m** (sensor-gain reading), feasible |
| 21 | §3 | Option E response time "not computed (open risk)" | UNVERIFIABLE | major | No external torque-rise data exists in the docs. Headroom from the window top to 6.304 is 0 (or negative, per #20). From a mid-window set (5.548) it is 0.756 N·m, which allows **5.04 ms at an assumed 150 N·m/s and 0.50 ms at 1500 N·m/s** (rates are synthetic). A static current-limited stall at 2.006 A gives 7.899 N·m resisting, so E must trip in that case. | Needs a measured or simulated torque-rise rate and the monitor + disconnect latency |
| 22 | §3 | Option E "motor power disconnect", independent | **UNSAFE as specified** | **critical** | The spec doesn't say *where* power is cut. Rev B1 §3.5a: with no slip element, back-driving at 700 deg/s rectifies through the drive's diodes into the bus/brake chopper, giving **116.6 N·m** (236.3 at 1066 deg/s). If E cuts supply or uses the drive's STO, back-drive torque is not removed. STO also sits inside the drive, so it is not independent (round-1 answer). Independence also needs its own sensor: the existing `encoder_ft` is used by the controller. | Spec must require breaking the motor phases (open, not shorted) outside the drive, plus a separate sensor and logic, then show it holds 6.304 at 700 / 1066 deg/s back-drive |
| 23 | §0 B-A2 | x_act unsourced, CAD needed | UNVERIFIABLE (disclosed) | minor | No source in any doc | — |
| 24 | §5 | 70 N forearm value "must be verified" | VERIFIED (conservative); still listed open | minor | Round 1: Behrens 2022 Table 8 forearm sites 80–100 N | Could close with that citation |

## Overall verdict: **FAIL**
#22 is critical: Option E's disconnect point is unspecified, and a supply-side cut or STO leaves back-drive braking torque far above the bound. Round-1 critical items #15 and #20 are resolved. The arithmetic is otherwise sound. The two major open items are relying on k(s) at e = 100 mm (#6) and Option M's common-cause failure / latent-seize problem (#15).

## Top 3 problems
1. **Option E disconnect isn't specified (critical).** A supply cut or the drive's own STO doesn't remove back-drive torque (Rev B1: 116.6 N·m at 700 deg/s through the diodes). The trip window top is also over the bound under a sensor-gain reading (6.320 N·m actual; window should be 5.080–5.989). Response time is not computed.
2. **k(s) relief rests on geometry the package says fails.** Rev C's interface capacity is e_cap 69.5 mm < 100 mm. At e = 100, 11.2 % of offsets push the carriage off the rail onto end stops, where F = T_j/d is invalid. At e = 110 mm the model fails even after clipping. Until CAD/kinematics shows the offset envelope, only the conservative model is verified (rail force point ≥ 134.3 / 141.3 mm).
3. **Option M isn't independent of the primary.** Same type, same shaft, no diversity. A seized primary hides behind the backup's slip in the proposed self-test, which is the latent-fault case in IEC 60601-1 ISH1 dd). Smaller issues: the clip isn't applied to k_hi (conservative by 0.010 N·m), the k(s) table depends on bin width, and the exact minimum L_link is 174.7 mm vs the 183.1 spec.

## Round-1 flag resolution
| R1 # | Flag | R2 status |
|---|---|---|
| 2 | Midpoint vs COM | **Resolved.** Both computed and verified; only Rev C + 1.0 kg joint flips at base. |
| 9 | Sweep omitted high masses and flips | **Resolved.** All masses, L_ua 0.283, flip points verified (#17). Minor: the flip at L_ua 0.344 is not stated. |
| 11 | x_act unsourced | **Open, disclosed.** Still no source; CAD named as the fix. |
| 14 | 100 mm framing (−8.8 % vs −25.5 %) | **Resolved.** 3.603 N·m, −25.5 %. |
| 15 | 122 mm spec wrong | **Resolved (withdrawn).** Replaced by k(s) + conservative 134.3 / 141.3; new major on k(s) validity (#6). |
| 16 | Limiter location inconsistent | **Resolved.** One location (planetary output); table verified. |
| 18 | Current limit tied to the old 8 N·m cap | **Resolved.** 2.006 A / 7.899 N·m. |
| 20 | Split limits unsafe | **Resolved (withdrawn).** Stall numbers verified; backup required. New backup issues #15, #20–22. |
| 22 | "Nominal bound" wording | **Resolved**, with the minor clip inconsistency in #4. |
| 24 | 70 N forearm applicability | **Partly.** Still listed unverified; round-1 sources show 70 N is conservative. |
| 25 | k(s) for all s | **Partly.** k(s) now modelled, but valid only inside the interface capacity (#6). |

## Independence references (unchanged from round 1)
- [IEC 60601-1 ISH1:2021 on 4.7](https://assets.vde-verlag.de/iec-normen/preview-pdf/info_iec60601-1%7Bed3.2%7Den.pdf): a single fault can be "a device with a specified function (e.g. protective unit, control unit)", and dd) requires considering a second fault after an undetected first one.
- [ISO 13849-1 Annex F, via the IFA SISTEMA Cookbook](https://www.dguv.de/medien/ifa/en/pra/softwa/sistema/kochbuch/sistema_cookbook1_end.pdf): common-cause-failure score ≥ 65; separation 15, diversity 20.

## Files
- Script: `/workspace/fc_check/benchC_rules/check_benchC_rules_r2.py`
- Output: `fc_out_r2.json`, `fc_run_r2.txt`
- Author rerun: `/tmp/authC2/run.txt`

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
```
