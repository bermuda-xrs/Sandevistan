# FC report: SN5 Bench C rules, Rev F (attempt 2, round 3 of 3, FINAL)

**Author:** HE. **Checked:** `/workspace/exo/SN5_BenchC_rules.md` (Rev F; Rev E kept as `_RevE.md`), `calc_SN5_benchC_rules.py` (`O["revF"]`), `benchC_rules_out.json`, `run_revF.txt`.
**FC script:** `check_benchC_rules_a2r3.py`, which is a2r2 plus an A2R3 block. All older scripts are intact. Outputs: `fc_out_a2r3.json`, `fc_run_a2r3.txt`. Diff: `diff_a2r3.txt`.
**Method:**
1. I ran my own independent check first (pint/numpy/scipy; B9 with DOP853 at rtol 1e-12).
2. I ran HE's script in a scratch copy (`/tmp/authA4`). Its JSON is identical to the committed file.
3. I diffed every Rev F number: all match to ≤3e-5. The exception is the seize-gate "all healthy rejected" limit (row 13).
4. I checked each a2r2 fix in the doc text itself rather than trusting the change log.

**Date:** 2026-11-15 (KST).

## Overall: **PASS WITH UNVERIFIED ITEMS**
- No critical or major item is open.
- Both a2r2 majors are fixed: the D-1 Option 1 cost, and the seize-gate figure reframed as a per-session lockout risk.
- Four minor items remain: rows 13 and 14 are WRONG, rows 10 and 15 are MISLEADING.
- **Two of the minor errors came from FC's own a2r2 report and HE copied them; I correct them here.**
  - The "all healthy rejected" limit is 4.05 %, not 5.00 %.
  - With the bus at 0 V, the bridge diodes are *not* off at 5 V.
- Everything else still open is a required spec, or bench or CAD data that the author labels unverified (list below).
- D-1 is accurate and neutral. The choice remains Charlie's.

## Verdict table

| # | Section | Claim | Status | Severity | Evidence | Correct value |
|---|---|---|---|---|---|---|
| 1 | §5b Opt 1 | Re-deriving the current from the clamp: 6.315/K_bd = 1.604 A gives 3.908–4.320 N·m (nominal 4.114), below need 4.838 | VERIFIED | – | FC 1.60386 A; 3.90821 / 4.11391 / 4.31961 | – |
| 2 | §5b Opt 1 | No deliverable assist lost while the limit stays at 2.006 A; deliverable ≤ 5.403 | VERIFIED | – | min(K_f·2.006·1.05 = 5.4028, slip max 5.6896) = 5.4028 < 6.315 | – |
| 3 | §5b Opt 1 | 6.315 is a joint command clamp, 0.011 above the 6.304 bound, with no conflict. Worst t_off 199.986 ms at k 1.5835 (0.014 ms margin); a 6.304 clamp gives 199.73 ms (0.274 ms margin) | VERIFIED | – | FC 0.01095; 199.98629 at k 1.58347; 199.72618 | – |
| 4 | §5b Opt 2 | Residual at 200 ms: 1.899 N·m joint, 2.404 N·m arm at k 1.266, against 0.5; worst t_off 237.6 ms | VERIFIED | – | 7.8989 − 40·0.15 = 1.89889; ×1.266 = 2.40400; 237.599 ms | – |
| 5 | §5b | D-1 is accurate and neutral | VERIFIED | – | Both options carry their cost and what they violate. Option 1: no T09 or B9 violation if the limit is kept; 0.014 ms margin stated; the re-derivation trap stated. Option 2: a T09 exception, 37.6 ms over and 2.404 N·m arm residual. "Package recommends neither." Held-load t_off 148.5–170.8 ms checked analytically (148.50 / 166.21 / 168.84 / 170.83) | – |
| 6 | §5b, §6 B9 | B9 max rate_dn 48.90; drops at rate 40: 8.387 / 3.857 / 8.742°; e-stop 10.14° at 50.03 | VERIFIED | – | DOP853: 48.8962; 8.38694 / 3.85706 / 8.74153°; at 50.03: 9.74861 / 4.68754 / **10.13673°**. HE's `fault2` agrees within 2e-6° (rate_dn_max 48.8962). "10.14" is 10.137 rounded | – |
| 7 | §5b | T09 window empty (≥ 50.03 vs ≤ 48.90) | VERIFIED | – | 50.0263 > 48.8962 | – |
| 8 | §6 P6 | The drive holds at 2.006 A, which provides the reaction; doffed, fixture, no person | VERIFIED | – | Text present | – |
| 9 | §6 P6, B-A13 | Hold reaction 8.294 N·m × 1.2 gives a source ≥ 9.953 N·m | VERIFIED (arithmetic) | – | 8.294 = K_bd·I·1.05 = 7.899 × 1.05 | – |
| 10 | §6 P6 | Basis of 8.294 | MISLEADING | minor | 8.294 applies the package's 5 % tolerance a second time: K_bd already contains Kt·(1+0.05), and HE adds another 5 % on current. Everywhere else the package treats 5 % as one combined torque-per-amp tolerance (K_f·I·(1 ± 0.05), Rule B cap 7.899 = K_bd·I). Under the package convention the hold reaction is 7.899, so ×1.2 gives 9.479 N·m. 9.953 is conservative, so it works for sizing a source. But if a separate 5 % current tolerance is real, the drive-limit stall is 8.294 N·m joint = 10.50 N·m arm at k 1.266, which exceeds Rule B's 10 N·m cap. The ×1.2 factor has no source but is labelled B-A13, which is acceptable. Physically, the source only needs ≥ 6.304 to show the trip and bound; the excess is margin | State that 8.294 assumes a separate drive-current tolerance, or use 7.899 (→ 9.479) |
| 11 | §3c | One-way TVS onset 344.0–463.1 deg/s per-phase, 397.3–534.8 line-line; motor-side line-line from 11.58–13.37 deg/s; opposite orientation needed for the contact loop | VERIFIED | – | FC 344.029 / 403.573 / 463.116; 397.251 / 466.006 / 534.761; 11.578 / 13.369 | – |
| 12 | §3d, B-A9 | Seize abort at 2.410 A: joint ≤ 6.304 (±2 %), ≤ 6.490 (±5 %) | VERIFIED | – | 6.30426 / 6.48968 | – |
| 13 | B-A9, §4, §5, §3d table | Seize gate: low end can fail above 3.10 %; "at ±5.00 % every healthy unit can be rejected"; gate exists to 8.09 %; ±4 % row "80.8 %" | WRONG (partly; my a2r2 error) | minor | The gate is ±2 %, so the conclusions at the required spec are unaffected. See the reconciliation below: the all-rejected limit is 4.05 %, not 5.00 %, and the ±4 % row is 98.0 %, not 80.8 %. 3.10 % and 8.09 % are correct for what they measure | Every healthy unit can be rejected above **4.05 %**; ±4 % row **98.0 %**; 8.09 % = interval non-empty only |
| 14 | §6 P1 | "bridge diodes (off at 5 V while bus is 0 V or ≥ 5 V)" | WRONG (my a2r2 error) | minor | With the bus discharged (0 V), the high-side body diode (anode = phase node, cathode = bus+) is forward-biased when the node exceeds about 0.7 V. The 5 V excitation is clamped to about 0.7 V while it charges the bus caps through its current limit; at 0.75 mA that takes 0.57 / 2.7 / 5.7 s for 100 / 470 / 1000 µF to reach 4.3 V. During that time a **welded pole reads < 2.5 V = "open"**. A single weld is still safe under 3-of-3, the mirror-contact option is unaffected, and P1 does list bridge diodes as a sneak path to check | Valid only with the bus ≥ 4.3 V (charged, or pre-charged and held), or with the drive side isolated from the bridge during P1 |
| 15 | §6 P1 | False weld flags above 41.35–47.75 deg/s; drive disabled; R_pd reference; I ≥ 7.5 V/R_pd | VERIFIED (except row 14) | – | 2.5/(Kt·N) → 47.746 deg/s on the line-line basis, 41.350 on the per-phase basis; 3·2.5 = 7.5 V | – |
| 16 | §6 P3 | Span point at 5.991 N·m (the E set) | VERIFIED | – | 5.99078 | – |
| 17 | §3b, §6 P8 | Chain time measured from torque crossing (reference sensor) to current zero; P6 peak ≤ 6.304 governs | VERIFIED | – | t_sense is now included | – |
| 18 | §3d, §5 | 41.2 % is a share of the slip band, not of units; per-session availability risk | VERIFIED | – | At ±2 % the low side can't reject (2 % < 3.10 %), so the may-reject share is the high side only: 41.18 % | – |
| 19 | Line 15 | Rule A COM: "per Seren; Notion log not checked by me" | VERIFIED (wording) / UNVERIFIABLE (decision) | – | Honest wording now. I have no Notion access in this task | – |

### Seize gate tolerance reconciliation (row 13)
The gate is on the E reading: need·(1+t) ≤ R ≤ 5.690·(1−t), with actual = R/(1 ± t). Healthy forward slip runs from 5.148 to 5.690 N·m. Each statement below is correct only for its own criterion.

| Criterion | Condition | Limit | Who's right |
|---|---|---|---|
| (a) Gate interval non-empty | need·(1+t) ≤ 5.690·(1−t) | t ≤ **8.09 %** | HE (as "exists") |
| (b) Drift gap closed: actual > 5.690 always rejected | reading ≥ 5.690·(1−t) = gate top | **any t** (holds by construction) | – |
| (c) Pass implies need ≤ actual ≤ 5.690 | by construction | any t | – |
| (d) Healthy low end never fails low | 5.148·(1−t) ≥ need·(1+t) | t ≤ **3.10 %** | HE = FC |
| (e) Every healthy unit can fail high | 5.690·(1−t)/(1+t) ≤ 5.148 | t ≥ 5.00 % | high side only |
| (f) Every healthy unit can be rejected (either side) | no actual slip value passes for every sensor error: ((1+t)/(1−t))² > 5.690/4.838 | t > **4.05 %** | **correct limit**; a2r2 FC "5.00 %" and Rev F were wrong |

May-reject share of the slip band, both sides: 20.8 / 41.2 / 61.2 / **98.0** / 100 % at ±1 / 2 / 3 / 4 / 5 %. The doc's ±4 % row says 80.8 %, which counts the high side only. The healthy-units-pass guarantee holds only for t < 4.05 %; above that, (a) is meaningless in practice.

## Fix list (all open problems; none critical or major)
1. **Seize-gate limit (minor, WRONG):** "every healthy unit can be rejected" above **4.05 %**, not 5.00 % (B-A9, §4, §5). In the §3d ±4 % row, 80.8 % should be **98.0 %**. 8.09 % only means the gate interval is non-empty. *This error came from FC's a2r2 report.*
2. **P1 bridge-diode sneak path (minor, WRONG):** with the bus at 0 V, the high-side diodes clamp the 5 V excitation to about 0.7 V and a weld reads open. P1 voltage sense is valid only with the bus ≥ 4.3 V, or with the drive side isolated. *This error came from FC's a2r2 report.*
3. **P6 hold reaction (minor, MISLEADING):** 8.294 applies the 5 % tolerance twice. Either state the separate current-tolerance assumption, or use 7.899 (source ≥ 9.479). If the separate tolerance is real, note that drive-limit stall at k 1.266 is 10.50 N·m arm, above Rule B's 10 N·m.
4. **D-1 (open decision, not an error):** Charlie still has to choose. Until then, T09 fails from the cap for k ≤ 1.266 (237.6 ms) under the current design.

## a2r2 fix resolution (checked in the doc text, not the change log)

| a2r2 fix | Topic | Status | Evidence in Rev F |
|---|---|---|---|
| 1 | D-1 Option 1 cost and current-limit trap | **Resolved** | §5b "no deliverable assist lost … provided the drive current limit stays 2.006 A"; "do not re-derive … 1.604 A … 3.908–4.320" |
| 2 | Seize-gate per-session lockout | **Resolved** | §3d trade-off and §5 item 5 |
| 3 | 6.315 command clamp vs bound; margins | **Resolved** | §5b: 0.011 above, no conflict; 199.986 / 0.014 ms; 199.73 / 0.274 ms |
| 4 | Option 2 residual | **Resolved** | §5b: 1.899 joint / 2.404 arm |
| 5 | B9 rate_dn_max 48.90 | **Resolved** | §5b, §6 B9; `fault2` agrees with DOP853 |
| 6 | P6 drive hold, source, no person | **Resolved** (row 10 minor) | §6 P6 |
| 7 | One-way TVS explanation | **Resolved** | §3c, both bases, orientation, motor-side line-line |
| 8 | Seize abort torque | **Resolved** | §3d: 6.304 / 6.490 |
| 9 | Seize-gate tolerance limits | **Partly resolved** | 3.10 % right; 5.00 % should be 4.05 % (my a2r2 error); ±4 % row 80.8 → 98.0 % |
| 10 | P8 includes t_sense; P6 governs | **Resolved** | §3b, §6 P8 |
| 11 | P1 excitation spec | **Partly resolved** | R_pd, I ≥ 7.5 V/R_pd, drive disabled, at rest: yes. The bus-0 V diode statement is wrong (my a2r2 error) |
| 12 | P3 span point | **Resolved** | 5.991 N·m |

## Remaining UNVERIFIED items (bench, CAD, datasheet or decision needed)
1. E torque sensor ±2 % incl. temperature (B-A5). Required spec, no source; E window infeasible above 5.12 %.
2. Seize-test reading accuracy ±2 % (B-A9). Gate guarantee lost above 4.05 %; low end can fail above 3.10 %.
3. Torque rise rate with a seized primary (B-A8; P6) and the E chain time, torque crossing to current zero (P8). Pass rule: P6 peak ≤ 6.304.
4. Phase switch: 3-pole, normally-open, ≥ max(89.7 V, TVS V_C,max ≈ 146 V), DC break 2.458 A at rated L/R ≥ 3.333 ms, ≥ 6.041 mJ, per-pole weld feedback. DC category limits are via the ABB catalogue; IEC 60947-4-1 is paywalled (UNVERIFIABLE).
5. TVS part: bidirectional, standoff ≥ 89.7 V, V_C,max ≤ switch rating.
6. Motor datasheet: winding (wye), L_ll (B-A10, 0.1–2 mH synthetic), R_ll, pole pairs, Kt basis (B-A11).
7. Open-phase drag ≤ 0.5 N·m arm at 700 / 1066 deg/s (P5).
8. Primary limiter slip ±5 % (1.0837–1.1978 N·m at its shaft) and mass ≤ the §1 COM limit.
9. P1 voltage-sense values: R_pd, source current, drive-node loading, bus state (fix 2) (B-A12).
10. P3 reference accuracy t_ref.
11. P6 source margin 1.2 (B-A13) and the hold-reaction basis (fix 3).
12. Drive torque-per-amp ±2 % behind the 2.410 A abort (not a listed spec; bench-only, E trips first).
13. End-stop exposure: 29.0 % (42.6 % area-weighted) of offsets on a stop. Stop loads (63.6 N link force, others not computed), L_link ≥ 183.1 mm, and the 141.3 mm force-point stop all need CAD.
14. x_act 0.10 m (B-A2, CAD) and 70 N forearm value (B-A3).
15. Decision D-1 (Charlie). Rule A COM decision record (Notion; not checked).

## Appendix A: author vs FC diff (`diff_a2r3.txt`)

```
B9 rd40 comm                     author 8.386941  FC 8.386943  diff -1.72e-06
B9 rd50.03 comm                  author 9.748604  FC 9.748605  diff -1.99e-06
B9 rd40 emg                      author 3.857058  FC 3.857060  diff -1.55e-06
B9 rd50.03 emg                   author 4.687539  FC 4.687541  diff -1.74e-06
B9 rd40 estop                    author 8.741527  FC 8.741528  diff -1.73e-06
B9 rd50.03 estop                 author 10.136729  FC 10.136731  diff -2.01e-06
B9 rdmax                         author 48.896197  FC 48.896183  diff 1.32e-05
fwd deliverable                  author 5.402844  FC 5.402844  diff 0.00e+00
I from clamp                     author 1.603864  FC 1.603864  diff 1.52e-08
fwd@I clamp 0                    author 3.908215  FC 3.908215  diff 3.69e-08
fwd@I clamp 1                    author 4.113910  FC 4.113910  diff 3.89e-08
fwd@I clamp 2                    author 4.319606  FC 4.319606  diff 4.08e-08
clamp6.315 worst                 author 199.986288  FC 199.986288  diff 1.84e-09
clamp6.304 worst                 author 199.726205  FC 199.726177  diff 2.83e-05
clamp over bound                 author 0.010952  FC 0.010953  diff -1.13e-06
opt2 resid joint                 author 1.898894  FC 1.898894  diff 0.00e+00
opt2 resid arm                   author 2.404000  FC 2.404000  diff 0.00e+00
P6 hold                          author 7.898894  FC 7.898894  diff 0.00e+00
P6 hold max                      author 8.293839  FC 8.293839  diff 0.00e+00
P6 source                        author 9.952607  FC 9.952607  diff 0.00e+00
uniTVS ph 18.0                   author 344.029231  FC 344.029231  diff 5.68e-14
uniTVS ll 18.0                   author 397.250738  FC 397.250738  diff 0.00e+00
uniTVS ph 21.6                   author 403.572751  FC 403.572751  diff 5.68e-14
uniTVS ll 21.6                   author 466.005673  FC 466.005673  diff 0.00e+00
uniTVS ph 25.2                   author 463.116272  FC 463.116272  diff 1.14e-13
uniTVS ll 25.2                   author 534.760609  FC 534.760609  diff 0.00e+00
motor ll lo                      author 11.577907  FC 11.577907  diff 0.00e+00
motor ll hi                      author 13.369015  FC 13.369015  diff 0.00e+00
abort 2%                         author 6.304261  FC 6.304261  diff 0.00e+00
abort 5%                         author 6.489681  FC 6.489681  diff 0.00e+00
gate t lo end                    author 0.031013  FC 0.031013  diff 9.45e-08
gate t all rej (HE)              author 0.050000  FC 0.050000  diff 1.53e-16
gate t all rej (FC both sides)   author 0.050000  FC 0.040510  diff 9.49e-03
gate t exists                    author 0.080888  FC 0.080888  diff 9.40e-08
P1 flag lo                       author 41.349667  FC 41.349667  diff 0.00e+00
P1 flag hi                       author 47.746483  FC 47.746483  diff 0.00e+00
P3 span                          author 5.990782  FC 5.990781  diff 1.13e-06
```

## Appendix B: FC script `check_benchC_rules_a2r3.py` (full text)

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
json.dump(O, open("/workspace/fc_check/benchC_rules/fc_out_a2r3.json", "w"), indent=1, default=lambda o: float(o) if hasattr(o, "__float__") else str(o))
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
json.dump(O, open("/workspace/fc_check/benchC_rules/fc_out_a2r3.json", "w"), indent=1, default=lambda o: float(o) if hasattr(o, "__float__") else str(o))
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
json.dump(O, open("/workspace/fc_check/benchC_rules/fc_out_a2r3.json", "w"), indent=1, default=lambda o: float(o) if hasattr(o, "__float__") else str(o))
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
json.dump(O, open("/workspace/fc_check/benchC_rules/fc_out_a2r3.json", "w"), indent=1, default=lambda o: float(o) if hasattr(o, "__float__") else str(o))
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
json.dump(O, open("/workspace/fc_check/benchC_rules/fc_out_a2r3.json", "w"), indent=1, default=lambda o: float(o) if hasattr(o, "__float__") else str(o))
print("A2R3", json.dumps(C, indent=1, default=lambda o: float(o) if hasattr(o, "__float__") else str(o)))
```
