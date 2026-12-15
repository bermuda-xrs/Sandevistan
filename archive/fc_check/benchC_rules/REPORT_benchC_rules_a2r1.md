# FC report: SN5 Bench C rules, Rev D (attempt 2, round 1 of 3)

**Author:** HE. **Checked files:** `/workspace/exo/SN5_BenchC_rules.md` (Rev D), `calc_SN5_benchC_rules.py` (`O["revD"]`), `run_revD.txt`, `benchC_rules_out.json`. Prior docs used for T09/B9: `SN5_Shield_RevB1.md`, `calc_SN5.py`.
**FC script:** `check_benchC_rules_a2r1.py` (r3 plus an A2R1 block; r1–r3 scripts left as they were). Outputs are in `fc_out_a2r1.json` and `fc_run_a2r1.txt`. The number-by-number diff against the author is in `diff_a2r1.txt`.
**Method:** I ran my own pint/numpy/scipy check first. After that I ran the author's script in a scratch copy (`/tmp/authA2`); its output is byte-identical to the committed `benchC_rules_out.json` `revD`. Then I diffed every number. B9 uses my own RK4 integrator (h = 10 µs). Its only inputs from the package are J, Mr and assist_frac, taken from `calc_SN5.arm_model`.
**Date:** 2026-11-15 (KST).

## Overall: **FAIL**

No item is critical. The FAIL comes from five majors:
- T09 and B9 can't both be met by any rate_dn. This is an open requirement failure that HE disclosed.
- Bench test P6 can't produce the E trip it is supposed to time.
- The TVS spec is incomplete and could defeat the phase-open.
- The seize test leaves a detection gap for a drifted primary.
- E's response time has no feasible component basis at the assumed rise rate.

The ±2 % E sensor and the ±2 % test-mode torque accuracy are unsourced required specs (UNVERIFIABLE). Every one of HE's arithmetic numbers matches mine to ≤3e-5 relative. The only exceptions are the grid and integrator differences noted below.

## Verdict table

| # | Section | Claim | Status | Severity | Evidence | Correct value |
|---|---|---|---|---|---|---|
| 1 | §3c | 3-of-3 poles; a single weld leaves 1 terminal connected, so no loop | VERIFIED | – | Weld enumeration: 1 weld → 1 closed terminal; a loop needs ≥2 | – |
| 2 | §3c, P1 | Per-pole weld detection by mirror contact (IEC 61810-3) at every power-on; enable blocked on detection | VERIFIED | – | A forcibly guided mirror (NC) contact cannot close while its NO contact is welded, so detection works at standstill (IEC 61810-3 §4.1, [iteh sample](https://cdn.standards.iteh.ai/samples/21403/35b160dc13e448698da377c14250734e/IEC-61810-3-2015.pdf)). P1 runs every session; on detection there is no enable | – |
| 3 | §3c, P1 | "or per-pole voltage sense" as an equal alternative | MISLEADING | minor | At standstill with the drive idle, every node sits at the same potential, so a welded pole and an open pole read the same. P1 says only "read each pole's feedback" | The voltage-sense option detects a weld only if P1 defines a test excitation: drive one terminal, read the others through the motor star |
| 4 | §3c, §6 | Weld caught "at the next power-on" | VERIFIED (note) | minor | P1 runs only at power-on. It is not re-run after an E trip or re-enable, so a weld formed by that break stays latent for the rest of the session. A single weld is still safe | – |
| 5 | §3d | I window 2.263–2.410 A, I_test 2.337 A, applied 5.873–6.113 N·m, margins 0.184 / 0.191 | VERIFIED | – | FC: 2.26343–2.40961 A, I = 2.33652, T 5.87331–6.11304, margins 0.18372 / 0.19122 | – |
| 6 | §3d | A healthy primary always slips; seized worst case 6.113 ≤ 6.304 | VERIFIED | – | Forward slip max 5.6896 < 5.8733; 6.1130 ≤ 6.3043 | – |
| 7 | §3d | E stays armed during the test ("E not the discriminator") | VERIFIED | – | Applied band 5.873–6.113 equals E's actual-trip band 5.873–6.113. A seized unit may trip E, and both outcomes lock out. A healthy unit is held at ≤5.690 by its slipping primary, so E can't trip. E is not bypassed, so independence holds. Arm-side worst case if donned: 6.113 × k_hi 1.5862 = 9.697 N·m ≤ 10. The test assumes doffed + fixture by procedure only | – |
| 8 | B-A9 | Test-mode torque accuracy ±2 % ("Needed") | UNVERIFIABLE | major | No source. Combined Kt × current × η tolerance; 5.12 % is the feasibility limit | Must come from calibration including temperature; until then the test window is unproven |
| 9 | §3d | Seize test detects a lost primary | MISLEADING | major | The test flags only forward slip above the applied torque (surely only above 6.113, maybe from 5.873). A primary drifted into forward slip 5.690–6.113 can pass. Its back-drive slip is then 6.508–6.773 N·m, up to +0.469 over the 6.304 bound, which is 10.32–10.74 N·m at the arm at k_hi. That band is covered only by E | State the undetected band: forward 5.690–6.113 → back-drive up to 6.773 N·m joint / 10.74 N·m arm. Under IEC 60601-1 4.7 dd) (undetected first fault + E failure) the bound is exceeded by that amount |
| 10 | §3c | Blocking ≥89.7 V | VERIFIED | – | Back-EMF 55.816 V at 1066 deg/s (Kt 0.10, N 30), ×2/√3 = 64.450 V, + bus 25.2 V = 89.650 V (author identical) | – |
| 11 | B-A11 | Kt basis to be stated by datasheet | VERIFIED | – | Listed as required | – |
| 12 | §3c | Wye, neutral not brought out; delta only if P5 drag ≤0.5 N·m | VERIFIED | – | A requirement, not a sourced claim. The physics is right: with 3 lines open a wye has no loop, while a delta keeps an internal zero-sequence loop | – |
| 13 | §3c | Break 0.302–6.041 mJ, τ 0.167–3.333 ms (L 0.1–2 mH synthetic), DC-5 class | VERIFIED (L synthetic) | – | FC: 0.30204 / 6.04079 mJ, τ 0.1667 / 3.3333 ms. A DC-5 limit of 7.5 ms covers L ≤4.5 mH (DC-3 ≤1.2 mH, DC-1 ≤0.6 mH) | – |
| 14 | §3c | DC category limits (IEC 60947-4-1) | UNVERIFIABLE | minor | Source is a secondary manufacturer catalogue (ABB); the standard is paywalled. "τ ≥ 3.333 ms" should read "rated L/R ≥ 3.333 ms". Note: force-guided relays are usually rated under IEC 60947-5-1 DC-13 (for example Omron G7SA DC-13 24 V 1 A, [datasheet](https://assets.omron.com/m/366f43a9420c1361/original/G7SA_P7SA_Datasheet_en_201701_J73I-E-02_rev10_9-pdf.pdf)), far below 89.7 V / 2.458 A | Supplier rating at ≥89.7 V, ≥2.458 A, L/R ≥3.333 ms |
| 15 | §3c | "TVS standoff ≥89.7 V so it never conducts at back-EMF + bus" | MISLEADING | major | (a) While a contact breaks, the TVS clamps at V_C, not at the standoff. The smallest compliant part, Littelfuse SMBJ90A, is V_R 90 / V_BR 100–111 / V_C 146 V ([Littelfuse](https://www.littelfuse.com/products/overvoltage-protection/tvs-diodes/surface-mount/smbj/smbj90a)), which is 1.63× the stated 89.7 V switch blocking. (b) Back-EMF is bipolar. A unidirectional TVS across an open contact conducts forward at about 0.7 V, and two of them plus the bridge close a braking loop, which defeats the phase-open | The switch blocking/break rating must be ≥ V_C,max of the fitted TVS (≈146 V for a 90 V part); the TVS must be bidirectional |
| 16 | §3b | E window ±2 %: 5.803–6.178, set 5.991, actual 5.873–6.113, margins 0.184 / 0.191, need margin 1.035, t_resp 1.27 / 0.127 ms | VERIFIED | – | FC: 5.80339–6.17817, 5.99078, 5.87331–6.11304, 0.18372 / 0.19122, 1.03528, 1.2748 / 0.12748 ms. ±1 % and ±5 % rows match too | – |
| 17 | B-A5 | E sensor ±2 % ("REQUIRED spec, was assumed ±5 %") | UNVERIFIABLE | major | No source; feasibility limit t_s ≤ 5.12 % | – |
| 18 | §3b | t_resp ≤1.27 ms at 150 N·m/s achievable | UNVERIFIABLE | major | The rise rate is synthetic (B-A8). The mirror-contact relays that make item 2 work are slow: Omron G7SA response 10 ms max, release 20 ms max (datasheet above). At 10 ms the allowed rise rate is 19.1 N·m/s; at 5 ms, 38.2 N·m/s | Rise rate allowed = 0.1912 N·m / t_open. With a force-guided relay, rise rates above about 19 N·m/s are not covered |
| 19 | §3b | Healthy back-drive may trip E (safe-side nuisance) | VERIFIED | – | 71.8 % of the healthy back-drive slip band (5.704–6.304) lies above E's minimum trip 5.873, so most back-drive slip events will trip E | – |
| 20 | §6 P6 | Rise-rate test: primary locked, drive steps to 2.006 A; log dT/dt and E sensor-to-open time | WRONG | major | The maximum drive torque at 2.006 A is K_f·I·1.05 = 5.403 N·m, below E's minimum trip of 5.873, so E never trips and the sensor-to-open time can't be logged. A drive step is also not the over-bound case: above-bound torque comes only from external back-drive with the primary seized | P6 as written cannot verify t_resp |
| 21 | §0, B-A8, §3b, §4, §5 | Rise rate "measured in P4"; "power-on tests P1–P6" | WRONG | minor | P4 in the table is the seize test, and the rise rate is P6 (5 places say P4). The table runs P1–P8 | P6; P1–P8 |
| 22 | §2c | 29.1 % of offsets on a stop (25.2 % low), capacity 31.8 mm | VERIFIED (notes) | minor | On the 41×721 grid: FC 29.11 %, author 29.13 %; converged (801×7201) 28.99 %; low stop 25.16 %. Capacity, analytic (brentq): 31.875 mm. The author's bisection gives 31.848 (conservative). The "% of positions" is a polar-grid count that over-weights small offsets; area-weighted over the disc it is 42.6 % | 29.0 % (converged grid count) / 42.6 % (area-weighted); capacity 31.9 mm |
| 23 | §6 B8 | T09 cap-start fails for k ≤1.266: 217.3 / 235.0 / 237.6 ms; k_hi 199.7 PASS; rate_dn needed 44.60 / 49.33 / 50.03 / 39.93 | VERIFIED | – | Rev B1 definitions: T09 "off by 200 ms", t_emg_det 50 ms, rate_dn 40, T_resid 0.5 N·m arm (calc_SN5.py lines 25, 35–37). The Rev B1 reproduction at cap 6.319 gives 198.1 ms ✓. FC matches to 3e-5 ms. The failure is new because the Rule B cap rose from 6.319 to 7.899 | – |
| 24 | §6 B9 | Drop at rate_dn 40: comm 8.399, EMG 3.872, e-stop 8.765°; at 50.03: e-stop 10.16° FAIL | VERIFIED | – | FC RK4: 8.387 / 3.857 / 8.742° and 9.749 / 4.688 / 10.137°. The 0.01–0.03° differences come from the integrator and don't change any verdict | – |
| 25 | §5 item 3 | T09 vs B9 conflict needs a decision | UNSAFE/INFEASIBLE | major | The largest rate_dn with e-stop drop ≤10° is 48.90 N·m/s (FC model). T09 needs ≥50.03, so no rate_dn meets both. With the current parameters, T09 fails at cap-start for k ≤1.266 | No feasible rate_dn: window [50.03, 48.90] is empty |
| 26 | §6 B5 | Abort current 2.410 A = T_b/(K_f·1.02) | VERIFIED | minor | 2.40961 A. But `benchC_rules_out.json` still carries stale ±5 % keys: `I_abort_B5` 2.3408, `I_test` 2.3378, `seize_fwd_lo/hi` 5.697/6.296, `test_margin_slip_Nm` 0.0071. Only `I_test_req` holds the ±2 % values the doc uses | JSON keys should match the doc (traceability) |
| 27 | §6 P3 | E sensor vs encoder_ft "within ±2 %" | MISLEADING | minor | The reference's own accuracy is not stated, so "agree within ±2 %" doesn't prove ±2 % to truth | Reference accuracy must be stated and stacked |
| 28 | B-A4, §1 | Rule A at forearm COM 0.43 L_fa: 6.503 / 1.708 N·m | VERIFIED | – | 1.5·g·(0.326 + 0.43·0.27) = 6.50328; 1.5·g·0.43·0.27 = 1.70783. 0.430 is Winter's forearm COM fraction. "Charlie decision, 2026-11-15" is what the doc says; I have no record of it myself | – |

## Fix list (numbered)
1. **T09 / B9 (major):** No rate_dn satisfies both: T09 needs ≥50.03 N·m/s, while e-stop drop ≤10° needs ≤48.90. T09 currently fails from the cap for k ≤1.266. This needs a recorded decision, and until then it stays a FAIL on T09.
2. **P6 (major):** As written, P6 can't make E trip, because the 2.006 A drive gives ≤5.403 N·m against a 5.873 N·m minimum trip. It also doesn't reproduce the over-bound case (external back-drive with a seized primary), so t_resp stays unverified.
3. **TVS (major):** Stating standoff ≥89.7 V isn't enough. The switch blocking/break rating must be ≥ the TVS V_C,max (≈146 V for a 90 V standoff part, SMBJ90A), and the TVS must be bidirectional. A unidirectional part conducts at about 0.7 V across an open contact and can close a braking loop.
4. **Seize-test detection gap (major):** A drifted primary with forward slip 5.690–6.113 N·m can pass P4. Its back-drive slip is then up to 6.773 N·m joint (10.74 N·m arm at k_hi), +0.469 over the bound, and only E covers it. The doc's statement that "seized max 6.113 ≤ 6.304" is true for forward torque during the test, not for back-drive in use.
5. **E response vs relay (major, UNVERIFIABLE):** 1.27 ms at the synthetic 150 N·m/s isn't achievable with a force-guided relay (G7SA response 10 ms max, which allows ≤19.1 N·m/s). The rise rate and the switch's open time both have to be measured.
6. **±2 % E sensor and ±2 % test-mode torque accuracy (major, UNVERIFIABLE):** Both are required specs without a source. Either one above 5.12 % makes its window infeasible.
7. **Voltage-sense weld option (minor):** It needs a defined excitation in P1, otherwise it can't see a weld at standstill. P1 also isn't re-run after an E trip or re-enable.
8. **Labels (minor):** Five places say the rise rate is measured in "P4"; it is P6. "P1–P6" should be "P1–P8".
9. **§2c numbers (minor):** Converged 29.0 %; area-weighted 42.6 %; capacity 31.9 mm (analytic 31.875; 31.8 is the author's conservative bisection).
10. **JSON traceability (minor):** Stale ±5 % seize keys (`I_abort_B5`, `I_test`, `seize_fwd_*`, `test_margin_slip_Nm`) disagree with the doc's ±2 % values.
11. **DC category wording (minor):** "τ ≥ 3.333 ms" should be "rated L/R ≥ 3.333 ms". The category limits are via the ABB catalogue (the IEC text is UNVERIFIABLE, paywalled).

## Round-3 open-list resolution

| R3 item | Topic | Rev D status | FC finding |
|---|---|---|---|
| 1 | 3-of-3 + per-pole weld detection | Resolved (mirror contacts) / partly (voltage sense) | Mirror contacts detect a single weld at standstill, every power-on, no enable. The voltage-sense option needs a defined excitation. No re-check after an E trip (minor) |
| 2 | Seize test | Partly resolved | Arithmetic correct. Healthy always slips; seized ≤6.113 ≤ 6.304. E armed and not bypassed (independent-safe); arm-side 9.70 ≤ 10. Open: ±2 % unsourced; drifted-primary band undetected (back-drive up to 6.773) |
| 3 | Blocking voltage, Kt basis | Resolved | 89.650 V; Kt basis a required datasheet field |
| 4 | Winding, break duty, DC-5, RC/TVS | Partly resolved | Wye, break table and DC-5 (covers ≤4.5 mH) OK. The TVS spec is incomplete: switch blocking must be ≥ V_C (146 V class), and the TVS must be bidirectional |
| 5 | E set point ±2 %, t_resp | Arithmetic resolved; basis open | 5.991 / 5.873–6.113 / 1.27 ms verified. ±2 % unsourced; 1.27 ms not achievable with a force-guided relay at 150 N·m/s |
| 6 | Rise rate unverified (P6) | Labelled, but the test is wrong | P6 can't produce an E trip (5.403 < 5.873); five labels say P4 |
| 7 | 141.3 mm stop | Resolved as a CAD open item | 29.1 % is the 41×721 grid value; converged 29.0 %, area-weighted 42.6 %; capacity 31.875 → 31.9 mm (author 31.848) |
| 8 | Bench §6 P1–P8, B5/B8/B9 | Present; partly adequate | B5 / B8 / B9 numbers verified. P6 inadequate, P3 reference accuracy unstated, T09/B9 conflict unresolved (infeasible via rate_dn) |

New HE claim (T09 / B9): **VERIFIED**. There is also an independent result: no rate_dn exists in the window, since the maximum for a 10° e-stop drop is 48.90 and T09 needs 50.03.

## Appendix: FC script `check_benchC_rules_a2r1.py` (full text)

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
json.dump(O, open("/workspace/fc_check/benchC_rules/fc_out_a2r1.json", "w"), indent=1, default=lambda o: float(o) if hasattr(o, "__float__") else str(o))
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
json.dump(O, open("/workspace/fc_check/benchC_rules/fc_out_a2r1.json", "w"), indent=1, default=lambda o: float(o) if hasattr(o, "__float__") else str(o))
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
json.dump(O, open("/workspace/fc_check/benchC_rules/fc_out_a2r1.json", "w"), indent=1, default=lambda o: float(o) if hasattr(o, "__float__") else str(o))
print("A2R1", json.dumps(A, indent=1, default=lambda o: float(o) if hasattr(o, "__float__") else str(o)))
```

### Author vs FC diff (diff_a2r1.txt)

```
E set          author 5.990782  FC 5.990781  diff 1.13e-06
E act_min      author 5.873316  FC 5.873314  diff 1.11e-06
E act_max      author 6.113043  FC 6.113042  diff 1.16e-06
headroom       author 0.191219  FC 0.191219  diff 3.62e-08
t150           author 1.274790  FC 1.274790  diff 2.41e-07
nuis           author 1.035279  FC 1.035278  diff 1.11e-06
I_lo           author 2.263435  FC 2.263434  diff 4.28e-07
I_hi           author 2.409609  FC 2.409609  diff 4.56e-07
I_set          author 2.336522  FC 2.336522  diff 4.42e-07
T_lo           author 5.873316  FC 5.873314  diff 1.11e-06
T_hi           author 6.113043  FC 6.113042  diff 1.16e-06
Vblock         author 89.650337  FC 89.650337  diff 0.00e+00
Ibreak         author 2.457802  FC 2.457801  diff 4.65e-07
E2mH           author 6.040789  FC 6.040787  diff 2.29e-06
ts_max         author 0.051248  FC 0.051248  diff 1.39e-17
k_hi           author 1.586229  FC 1.586229  diff -3.00e-07
stop%          author 0.291330  FC 0.291093  diff 2.37e-04
ecap           author 31.847876  FC 31.875072  diff -2.72e-02
T09 k0.4138    author 217.262431  FC 217.262409  diff 2.19e-05
rd k0.4138     author 44.603315  FC 44.603309  diff 5.85e-06
T09 k1.0000    author 234.972354  FC 234.972354  diff 0.00e+00
rd k1.0000     author 49.325961  FC 49.325961  diff 0.00e+00
T09 k1.2660    author 237.598736  FC 237.598736  diff 0.00e+00
rd k1.2660     author 50.026330  FC 50.026330  diff 0.00e+00
T09 k1.5862    author 199.726205  FC 199.726177  diff 2.83e-05
rd k1.5862     author 39.926988  FC 39.926980  diff 7.56e-06
B9 estop40     author 8.765443  FC 8.741528  diff 2.39e-02
B9 comm40      author 8.398635  FC 8.386943  diff 1.17e-02
B9 emg40       author 3.872226  FC 3.857060  diff 1.52e-02
B9 estop50.03  author 10.162879  FC 10.137168  diff 2.57e-02
B9 comm50.03   author 9.761416  FC 9.749032  diff 1.24e-02
B9 emg50.03    author 4.704982  FC 4.687813  diff 1.72e-02
```
