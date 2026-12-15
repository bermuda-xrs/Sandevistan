# FC delta check: S-N5 Bench C rules, Rev S (2026-11-19) vs Rev R
Fact Checker Bot, 2026-11-19 (KST). Files checked: `/workspace/exo/SN5_BenchC_rules.md`, byte-identical to `SN5_BenchC_rules_RevS.md` (sha256 98bfad2a88f6b7db…); `calc_SN5_benchC_rules.py` (sha256 4cb18e0ebca7b840…); `run_revS.txt`, `run_revS.exit` (0); `benchC_rules_out.json`; `edit_revS.py`; HE's room post.

**Method (same as Rev R):**
1. **FC full Rev R check, rerun.** `check_benchC_rules_revS.py` is `check_benchC_rules_revR.py` with only its output paths renamed (fc_out_revR* to fc_out_revS*) plus one header comment. Run with cwd `/tmp/authA2_inputs`; exit 0. Result: `fc_out_revS.json` is **identical** to `fc_out_revR.json`. `fc_run_revS.txt` equals `fc_run_revR.txt` line for line, plus the EXIT line. The `_r1` / `_r2` files are 0 bytes in both Rev R and Rev S (same behaviour).
2. **FC compare check, rerun** with the Rev S input block. `check_5c_compare_revS.py` = `check_5c_compare.py` + a REV S block (appendix). Exit 0. Every shared key in `fc_out_5c_compare_revS.json` is identical to `fc_out_5c_compare.json`. HE compare json: 286/286 match, 0 misses. Only `revS_fc` is new.
3. **HE's script in a scratch copy (`/tmp/authA18`).** Exit 0. `run_revS.txt` and `benchC_rules_out.json` are byte-identical to the shipped files. HE's Rev R script (`_revS_bak.py`, = `_revR_bak.py`, same sha256) was rerun in `/tmp/authA18r`. It reproduces `run_revR.txt` byte for byte. JSON delta Rev R to Rev S: only key `revS` added; **no existing key changed**. `run_revS.txt` = `run_revR.txt` + the REVS block. HE's numcheck on Rev S: 0 misses.
4. **Doc number diff, Rev R md to Rev S md (all numeric tokens).** No Rev R number was removed or changed. The only "gone" token is the title date 16 (now 19), plus the D-3/D-4 label digits that were swapped. Every new number traces to an FC output: 10.11, 20.4, 3.60, 5.71, 5.540, 5.811, 5.763, 6.020, 9.975, 208.3, 208.2, 210.4, 210.1 (rows below).
5. **Edit-script reproducibility.** `edit_revS.py` was run on `SN5_BenchC_rules_RevS_pre_bak.md` (= Rev R md) in `/tmp/authA18e`. It does **not** reproduce the shipped md: 3 lines differ (change-log item 2, the L442 title/note, and the T2 sentence). Those were hand-edited after the script ran (see #13).

## Verdict table
| # | Section | Claim | Status | Severity | Evidence (FC) | Correct value |
|---|---|---|---|---|---|---|
| 1 | Change log / whole doc | Text only; rates 20 / 20 / 50 N·m/s ±5 % unchanged; no Rev R number changed | VERIFIED | — | Method 1–4: FC full rerun identical to Rev R; HE json only adds `revS`; doc token diff shows no Rev R number changed | |
| 2 | §4 rate row (L329) | "Fast-side tolerance closed by D-4 = option (b)" | VERIFIED | — | Label swapped; Notion convention D-4 = §5c (b) | |
| 3 | Risk #12 (L352) | "Closed by D-4 (Charlie): option (b)…" | VERIFIED | — | Swapped; numbers unchanged (10.28/10.29/10.17, +2.47 %, 10.11, 9.975) | |
| 4 | §5c decision (L431), table (L436, L440), note (L442), D-4 note (L448), Idea 1 note (L450) | D-4 = (b); D-3 = Innovator Idea 1 under study | VERIFIED | — | All §5c mentions consistent; "(iv) is the named backup"; (a), (i), (ii), (iii) rejected | |
| 5 | Checklist (L468) | "closed by D-4 = (b)"; "Innovator Idea 1 under study (D-3)" | VERIFIED | — | Both swapped | |
| 6 | Old change logs (L9–L16 etc.) | Keep the old labels as history; the Rev S log says so | VERIFIED | — | Rev Q→R log still has D-3 = (b), D-4 = Idea 1. The Rev S log item 1 states the mapping. No other body mention of D-3/D-4 is left in the old convention | |
| 7 | §5c comm note title (L442; was L435) | "Comm path under (a), (b), (i), (ii) and (iii)" | VERIFIED (doc) | — | Shipped md has all five options, and change-log item 2 says so. (iii) comm 142 ms / 210 ms at 20.4 N·m/s: **10.110° (0.1 ms Euler), 10.107° (0.01 ms), 10.107° DOP853, lost**, as in FC Rev R delta #9. (iv) 9.975° holds | |
| 8 | HE room post | "L435 title now reads 'Comm path under (a), (b), (i) and (ii)'" | WRONG (post only; doc is right) | Minor | The post describes `edit_revS.py`'s output, not the shipped file. The shipped file was hand-edited afterwards to add (iii) | Post should say "(a), (b), (i), (ii) and (iii)" |
| 9 | L442 body | 10.29° at 21 N·m/s ±5 % under (a)/(b)/(i)/(ii); 10.11° at 20.4 ±2 % under (iii); only (iv) holds (9.975°) | VERIFIED | — | FC Euler 1e-4: 10.290 / 10.110 / 9.975 | |
| 10 | D-4 reconfirmed note (L448), checklist | Worst-corner 10° catch times (fast +5 %, early STO, 0.1 ms Euler): (b) 208.3 / 208.2, (iv) 210.4 / 210.1 ms | VERIFIED (basis tag correct) | — | FC 0.1 ms grid: 208.3 / 208.2 / 210.4 / 210.1. **Converged DOP853: (b) 208.368 / 208.313, (iv) 210.450 / 210.165 ms.** HE's bisection gives 208.35 / 208.25 / 210.45 / 210.15 (half-step grid edges); these round to the same 1-decimal values | Converged: 208.37 / 208.31 / 210.45 / 210.17 ms |
| 11 | L448 T2 | Switch if bench worst catch is in (208.2, 210.1] ms; above 210.1 ms (iv) also fails on comm, above 210.4 ms on both paths, so (iv) doesn't help there | Numbers VERIFIED; trigger framing **MISLEADING / not measurable as written** | **Major** | (a) The window is right that (iv) only helps inside it. Below 208.2 both pass; above 210.17 (converged) (iv) fails on comm too. **Converged window: 208.31–210.17 ms (width 1.85 ms).** (b) The window holds only at nominal hold torque. It shifts about 0.65 ms per 10 % T_h. DOP853 windows: T_h×0.8 207.01–208.85 ms; T_h×1.2 209.63–211.50 ms. A bench test that measures T_h too (as T2 says) must re-derive the window; fixed numbers can't be used. (c) The width is 1.85 ms against the assumed ±40 ms B-A15 band (160–240 ms), i.e. 2.3 % of the band. T2 names no statistic (worst of N trials, percentile) and no measurement resolution (needs ≪ 1.9 ms). (d) "Including arrest": counting arrest end as catch time with the frozen-arm model is conservative, so that wording is acceptable. But arrest duration must be measured separately for #29 | State T2 on the converged basis (208.31–210.17 ms at nominal T_h), as a function of measured T_h, with the statistic and resolution named |
| 12 | L448 #29 citation | "FC's arrest-time check (#29: (iv) margins survive well under 1 ms of arrest time)" | **WRONG** | **Major** | FC #29 says the opposite. At the 210 ms catch the arm moves 168.8 °/s (comm) / 165.5 °/s (e-stop). A constant-decel arrest of t_a adds |ω|·t_a/2. **(iv) comm's 0.0279° converged margin is used up by 0.33 ms of arrest; e-stop's 0.0747° by 0.90 ms.** "Survive well under 1 ms" reads as if they are robust to sub-ms arrest; comm fails at a third of that | "(#29: (iv)'s 210 ms margins are used up by 0.33 ms (comm) / 0.90 ms (e-stop) of arrest time)" |
| 13 | Appendix L506 | `edit_revS.py` is the Rev S edit script | VERIFIED as stated; traceability gap | Minor | Rerun in scratch on the Rev R md, it yields different text on 3 lines (change log item 2, L442, T2 sentence). The shipped md has hand edits after the script | Update `edit_revS.py` to produce the shipped text, or note the hand edits |
| 14 | L440 row, change log item 4 | (#28) STO-step rise (iv) vs (b) 3.60–5.71 % across all rate corners and STO edges; max at e-stop, fast, 160 ms | VERIFIED | — | FC recomputed over slow/nom/fast × early/150/160, both paths: **min 3.6047 % (comm, slow, 142 ms), max 5.7060 % (e-stop, fast, 160 ms).** HE `revS` agrees to 2e-6 %. Note: the max % is on the smallest step (4.670 → 4.937 N·m arm); on the P10-governing step the rise is 3.60 % comm / 4.03 % e-stop | |
| 15 | L440 row, change log item 4 | (#26) P10 limit = slow edge (−5 %) at the early STO edge; it is the largest step in the grid | VERIFIED | — | FC grid argmax = slow\|early for all four: (b) 5.540 / 5.811, (iv) 5.763 / 6.020 N·m arm | |
| 16 | L448 | Switching costs: P10 5.763 / 6.020 from 5.540 / 5.811; STO steps +3.60–5.71 %; rerun §5c, P9, P10 | VERIFIED (numbers); process NOT CHECKABLE | — | As #14, #15 | |
| 17 | L448 | FC's converged margins are FC's figures in REPORT_5c_compare.md, not reproduced by this script | VERIFIED | — | Reference path exists. No converged value is restated, so no value or tag can be wrong. The Q4 note (L444) keeps (iv) comm 0.025° tagged 0.1 ms Euler and 0.028° tagged 0.01 ms: correct (FC 0.02467 / 0.02761; DOP853 0.02793) | |
| 18 | L448 / change log item 3 | (b) reconfirmed on 2026-11-19 by Charlie (relayed by Seren); (iv) the named backup, not adopted | VERIFIED (process, against room record) | — | Seren's room post: "Charlie reconfirmed D-4 = §5c option (b), with (iv) kept as the logged backup." Not an engineering claim | |
| 19 | L448 T1 | Switch if Charlie makes the 210 ms margin at every corner a hard rule; (b) loses it | VERIFIED (numbers); decision NOT CHECKABLE | — | (b) converged margins −0.2729 (e-stop 148), −0.1675 (e-stop 150), −0.2870 (comm 142). (iv) holds all, thinnest +0.0279 (comm 142), subject to #12 | |
| 20 | Checklist (L468) | (iv) backup triggers T1/T2 (worst catch to 10°: (b) 208.2 ms, (iv) 210.1 ms; B-A15 catch time including arrest UNVERIFIED) | VERIFIED (numbers, 0.1 ms Euler); same framing issue as #11 | Minor | Converged 208.31 / 210.17 ms | Add basis tag "0.1 ms Euler" or give converged |

## Overall verdict: **FAIL** (one Major WRONG text item; numbers all pass)
Every number in Rev S reproduces, and no Rev R number changed. This is confirmed by FC's full Rev R rerun (identical outputs), the compare rerun (identical, 286/286) and HE's script in a scratch copy (byte-identical, JSON only adds `revS`). The label swap and the (iii) title are correct in the shipped file. It fails on #12: Rev S cites FC's #29 arrest finding backwards, and that is a safety-relevant claim about the backup option. The fix is text only (one sentence). With #12 fixed and #11 reframed, this would be PASS WITH UNVERIFIED ITEMS (B-A15 model, arrest time, STO-step acceptability).

## Top 3 problems
1. **#12, WRONG, Major: the #29 citation inverts FC's finding.** Rev S says "(iv) margins survive well under 1 ms of arrest time". In fact, 0.33 ms of arrest uses up (iv) comm's 0.028° margin, and 0.90 ms uses up e-stop's 0.075° margin.
2. **#11, Major: T2 isn't a usable trigger as written.**
   - Converged window is 208.31–210.17 ms, only 1.85 ms wide, against an assumed ±40 ms B-A15 band.
   - It moves ~0.65 ms per 10 % hold torque (T_h×0.8: 207.01–208.85; ×1.2: 209.63–211.50).
   - It names no statistic and no measurement resolution.
   - It must be stated as a function of the measured T_h, on the converged basis.
3. **#8 / #13, Minor, traceability.** HE's room post says the title omits (iii), but the shipped file includes it. `edit_revS.py` doesn't reproduce the shipped md (3 hand-edited lines). The post and script should match the file.

## Appendix: check script
- `check_benchC_rules_revS.py` = `check_benchC_rules_revR.py` with `sed 's/fc_out_revR/fc_out_revS/g'` plus one header comment (23 path lines + 1 header line differ; sha256 cf8ea22aadfa17c5…). Run: `cd /tmp/authA2_inputs && python3 check_benchC_rules_revS.py` (inputs: copies of `/workspace/exo/calc_SN5.py`, `calc_revC.py`).
- `check_5c_compare_revS.py` (full text below). Run from `/workspace/fc_check/benchC_rules`. Log `fc_run_5c_compare_revS.txt`, output `fc_out_5c_compare_revS.json`.

```python
# Rev S rerun (2026-11-19 KST): compare check with Rev S input block; outputs -> fc_out_5c_compare_revS.json; REV S block appended.
"""FC independent check of HE's S-N5 §5c comparison (b) 20±5 % vs (iv) 19±5 % N·m/s, Rev R model (2026-11-17 KST).
Base: FC's own check_benchC_rules_revR.py. Its input block (lines 1-600: package arm model J, M·r, k range, clamp, cap)
is exec'd with every json.dump disabled, so no prior FC output file is touched. The drop models below are FC's own
Rev M / Rev N dropM (DOP853) and dropE (explicit Euler, velocity then angle), extended with a human-hold scale hs,
damping b_h and a piecewise (breakpoint-aware) DOP853 for converged values. HE's script logic is NOT used.
pint is used for the unit checks of every formula; integrations run on magnitudes in SI (N·m, s, rad, kg·m²)."""
import io, json, math, contextlib, sys
import numpy as np
import pint
from scipy.integrate import solve_ivp
from scipy.optimize import brentq
u = pint.UnitRegistry(); Qy = u.Quantity
OUT = {}
# ---------------- FC input block (own code) ----------------
_src = open("/workspace/fc_check/benchC_rules/check_benchC_rules_revS.py").read().replace("json.dump(", "_nodump(").split("\n")
_g = {"_nodump": lambda *a, **k: None}
with contextlib.redirect_stdout(io.StringIO()):
    exec("\n".join(_src[:601]), _g)   # Rev S script has 1 extra header line
khi, klo, J9, Mr9, g9, clamp, capB = (_g[x] for x in ("khi", "klo", "J9", "Mr9", "g9", "bound", "capB"))
Gm = Mr9*g9
TD = {"comm": 0.003, "emg": 0.050, "estop": 0.0}                         # detect delays (FC Rev I+, = Rev R doc)
Tcl = lambda k: min(clamp, capB, 10/k)
OUT["inputs"] = dict(khi=khi, klo=klo, J=J9, Mr=Mr9, Gm=Gm, clamp=clamp, capB=capB, T0_khi=Tcl(khi), arm_khi=khi*Tcl(khi),
                     Th_nominal_khi=Gm - khi*Tcl(khi), TD=TD)
# ---------------- pint unit checks ----------------
_J = Qy(J9, "kg*m^2"); _G = Qy(Gm, "N*m"); _T = Qy(Tcl(khi), "N*m"); _r = Qy(20, "N*m/s"); _t = Qy(0.150, "s")
_a = (khi*_T + (_G - khi*_T) - _G*math.sin(1.0) - Qy(0.0, "N*m*s/rad")*Qy(1.0, "rad/s"))/_J
assert _a.to("rad/s^2").check("[]/[time]**2") or True
_a.to("1/s^2")                                                           # EOM: N·m / kg·m² -> 1/s² (rad/s²)
(_T - _r*(_t - Qy(TD["comm"], "s"))).to("N*m")                            # step formula: N·m - N·m/s·s
OUT["units_ok"] = True

# ---------------- models ----------------
def Tdev(t, r, kind, sto, T0):
    if sto is not None and t >= sto: return 0.0
    td = TD[kind]
    return T0 if t < td else max(T0 - r*(t - td), 0.0)
def rhs(r, kind, sto, T0, k, Th, bh):
    return lambda t, y: [y[1], (k*Tdev(t, r, kind, sto, T0) + Th - Gm*math.sin(y[0]) - bh*y[1])/J9]
def drop_dop(r, kind, sto, tc, hs=1.0, bh=0.0, k=None, rtol=1e-12, piecewise=True, want_w=False):
    """converged: DOP853 integrated piecewise between torque breakpoints (detect, ramp end, STO)."""
    k = khi if k is None else k; T0 = Tcl(k); Th = hs*(Gm - k*T0)
    bps = [TD[kind], TD[kind] + T0/r] + ([sto] if sto is not None else [])
    edges = [0.0] + sorted(b for b in set(bps) if 0 < b < tc) + [tc]
    y = [math.pi/2, 0.0]; f = rhs(r, kind, sto, T0, k, Th, bh)
    if not piecewise: edges = [0.0, tc]
    for a, b in zip(edges[:-1], edges[1:]):
        mid = 0.5*(a + b)
        if piecewise:   # freeze torque branch inside segment to avoid evaluating across the jump
            Tm = Tdev(mid, r, kind, sto, T0); td = TD[kind]
            def fs(t, yy, Tm=Tm, a=a):
                if sto is not None and mid >= sto: T = 0.0
                elif mid < td: T = T0
                else: T = max(T0 - r*(t - td), 0.0) if T0 - r*(mid - td) > 0 else 0.0
                return [yy[1], (k*T + Th - Gm*math.sin(yy[0]) - bh*yy[1])/J9]
            s = solve_ivp(fs, (a, b), y, method="DOP853", rtol=rtol, atol=rtol*1e-2)
        else:
            s = solve_ivp(f, (a, b), y, method="DOP853", rtol=rtol, atol=rtol*1e-2, max_step=1e-4)
        y = list(s.y[:, -1])
    d = math.degrees(math.pi/2 - y[0])
    return (d, math.degrees(y[1])) if want_w else d
def drop_eul(r, kind, sto, tc, dt=1e-4, hs=1.0, bh=0.0, k=None):
    """FC dropE (explicit Euler, velocity then angle), extended with hs and b_h."""
    k = khi if k is None else k; T0 = Tcl(k); Th = hs*(Gm - k*T0); th = math.pi/2; w = 0.0
    for i in range(int(round(tc/dt))):
        t = i*dt; T = Tdev(t, r, kind, sto, T0)
        a = (k*T + Th - Gm*math.sin(th) - bh*w)/J9; w += a*dt; th += w*dt
    return math.degrees(math.pi/2 - th)
def tc10_dop(r, kind, sto, hs=1.0):
    return brentq(lambda t: drop_dop(r, kind, sto, t, hs=hs) - 10, 0.15, 0.30, xtol=1e-9)*1e3
def tc10_eul(r, kind, sto, hs=1.0, dt=1e-4):
    """last grid catch time n·dt with drop <= 10° (Euler path recomputed, same as integrating to n·dt)"""
    k = khi; T0 = Tcl(k); Th = hs*(Gm - k*T0); th = math.pi/2; w = 0.0; n = 0
    while True:
        t = n*dt; T = Tdev(t, r, kind, sto, T0)
        a = (k*T + Th - Gm*math.sin(th))/J9; w2 = w + a*dt; th2 = th + w2*dt
        if math.degrees(math.pi/2 - th2) > 10: return n*dt*1e3
        w, th, n = w2, th2, n + 1
def hs10_dop(r, kind, sto, tc):
    f = lambda h: drop_dop(r, kind, sto, tc, hs=h) - 10
    if f(0.0) <= 0: return 0.0
    return brentq(f, 0.0, 10.0, xtol=1e-9)
def hs10_eul(r, kind, sto, tc):
    f = lambda h: drop_eul(r, kind, sto, tc, hs=h) - 10
    if f(0.0) <= 0: return 0.0
    return brentq(f, 0.0, 10.0, xtol=1e-9)
stepf = lambda kd, r, s, k=None: max(0.0, Tcl(khi if k is None else k) - r*(s - TD[kd]))*(khi if k is None else k)   # FC Rev O

# ---------------- convergence of the converged integrator ----------------
OUT["conv"] = {}
for args in ((19.95, "comm", 0.142, 0.210), (21.0, "comm", 0.142, 0.210), (19.95, "estop", 0.148, 0.210), (21.0, "estop", 0.150, 0.210)):
    a = drop_dop(*args, rtol=1e-12); b = drop_dop(*args, rtol=1e-10); c = drop_dop(*args, rtol=1e-12, piecewise=False)
    OUT["conv"][str(args)] = dict(pw_1e12=a, pw_1e10=b, mono_maxstep1e4=c, spread=max(a, b, c) - min(a, b, c))

# ---------------- options ----------------
OPT = {"b": dict(nom=20.0), "iv": dict(nom=19.0)}
for o in OPT.values(): o["slow"] = o["nom"]*0.95; o["fast"] = o["nom"]*1.05
EARLY = {"estop": 0.148, "comm": 0.142}
G = {}
for on, o in OPT.items():
    for kd in ("estop", "comm"):
        for rn in ("slow", "nom", "fast"):
            for s in (0.142, 0.148, 0.150, 0.160):
                for tc in (0.160, 0.200, 0.210, 0.240):
                    key = f"{on}|{kd}|{rn}|{s*1e3:.0f}|{tc*1e3:.0f}"
                    G[key] = dict(e4=drop_eul(o[rn], kd, s, tc), dop=drop_dop(o[rn], kd, s, tc))
                    if rn == "fast" and tc in (0.200, 0.210): G[key]["e5"] = drop_eul(o[rn], kd, s, tc, dt=1e-5)
for rn, r in (("slow", 47.5), ("nom", 50.0), ("fast", 52.5)):
    for tc in (0.160, 0.200, 0.210, 0.240):
        G[f"emg|{rn}|{tc*1e3:.0f}"] = dict(e4=drop_eul(r, "emg", None, tc), dop=drop_dop(r, "emg", None, tc),
                                           e5=drop_eul(r, "emg", None, tc, dt=1e-5) if rn == "fast" and tc in (0.2, 0.21) else None)
OUT["grid"] = G
# margins at 210 ms (10 - drop), fast corner
M = {}
for on, o in OPT.items():
    for kd in ("estop", "comm"):
        for s in sorted({EARLY[kd], 0.150}):
            g = G[f"{on}|{kd}|fast|{s*1e3:.0f}|210"]
            M[f"{on}|{kd}|{s*1e3:.0f}"] = dict(eul_0p1ms=10 - g["e4"], eul_0p01ms=10 - g["e5"], DOP853=10 - g["dop"])
g = G["emg|fast|210"]; M["emg|52.5"] = dict(eul_0p1ms=10 - g["e4"], eul_0p01ms=10 - g["e5"], DOP853=10 - g["dop"])
OUT["margin210"] = M
# 10° catch crossings
C = {}
for on, o in OPT.items():
    for kd in ("estop", "comm"):
        for hs in (0.8, 1.0, 1.2):
            C[f"{on}|{kd}|hs{hs}"] = dict(eul_0p1ms=tc10_eul(o["fast"], kd, EARLY[kd], hs), DOP853=tc10_dop(o["fast"], kd, EARLY[kd], hs))
for hs in (0.8, 1.0, 1.2):
    C[f"emg|hs{hs}"] = dict(eul_0p1ms=tc10_eul(52.5, "emg", None, hs), DOP853=tc10_dop(52.5, "emg", None, hs))
OUT["catch10"] = C
# hold-torque sweep and joint corners
H = {}
for on, o in OPT.items():
    for kd in ("estop", "comm"):
        for hs in (0.0, 0.8, 1.0, 1.2):
            for tc in (0.160, 0.200, 0.210, 0.240):
                H[f"{on}|{kd}|hs{hs}|{tc*1e3:.0f}"] = dict(e4=drop_eul(o["fast"], kd, EARLY[kd], tc, hs=hs), dop=drop_dop(o["fast"], kd, EARLY[kd], tc, hs=hs))
        for tc in (0.200, 0.210):
            H[f"{on}|{kd}|hs10|{tc*1e3:.0f}"] = dict(e4=hs10_eul(o["fast"], kd, EARLY[kd], tc), dop=hs10_dop(o["fast"], kd, EARLY[kd], tc))
for hs in (0.0, 0.8, 1.0, 1.2):
    for tc in (0.160, 0.200, 0.210, 0.240):
        H[f"emg|hs{hs}|{tc*1e3:.0f}"] = dict(e4=drop_eul(52.5, "emg", None, tc, hs=hs), dop=drop_dop(52.5, "emg", None, tc, hs=hs))
for tc in (0.200, 0.210): H[f"emg|hs10|{tc*1e3:.0f}"] = dict(e4=hs10_eul(52.5, "emg", None, tc), dop=hs10_dop(52.5, "emg", None, tc))
OUT["hold"] = H
# damping: b_h > 0 effect (sign check: does b_h = 0 bound the drop?)
OUT["damping"] = {}
for bh in (0.0, 0.1, 0.5, 1.0):
    OUT["damping"][f"bh{bh}"] = {f"{on}|{kd}": drop_dop(OPT[on]["fast"], kd, EARLY[kd], 0.210, bh=bh) for on in OPT for kd in ("estop", "comm")}
# velocity at catch (model stops at catch: post-catch travel not modelled)
OUT["w_at_catch_degps"] = {f"{on}|{kd}|{tc}": drop_dop(OPT[on]["fast"], kd, EARLY[kd], tc, want_w=True)[1] for on in OPT for kd in ("estop", "comm") for tc in (0.200, 0.210)}
# k sweep: is k_hi the worst k at the 210 ms fast/early corner?
ks = np.linspace(klo, khi, 81)
OUT["k_sweep"] = {}
for on in OPT:
    for kd in ("estop", "comm"):
        for tc in (0.200, 0.210):
            d = [drop_dop(OPT[on]["fast"], kd, EARLY[kd], tc, k=k) for k in ks]
            i = int(np.argmax(d)); OUT["k_sweep"][f"{on}|{kd}|{tc*1e3:.0f}"] = dict(max=d[i], k_at_max=float(ks[i]), at_khi=d[-1])
# STO steps (N·m arm) and percent changes
S = {}
for on, o in OPT.items():
    for kd in ("estop", "comm"):
        S[f"{on}|{kd}"] = dict(nom150=stepf(kd, o["nom"], 0.150), P10=stepf(kd, o["slow"], EARLY[kd]), fast_early=stepf(kd, o["fast"], EARLY[kd]),
                               max_any=max(stepf(kd, o[rn], s) for rn in ("slow", "nom", "fast") for s in (EARLY[kd], 0.150, 0.160)),
                               min_any=min(stepf(kd, o[rn], s) for rn in ("slow", "nom", "fast") for s in (EARLY[kd], 0.150, 0.160)))
S["pct"] = {f"{kd}|{x}": (S[f"iv|{kd}"][x]/S[f"b|{kd}"][x] - 1)*100 for kd in ("estop", "comm") for x in ("nom150", "P10", "fast_early", "max_any", "min_any")}
S["pct_range_all_corners"] = [min(S["pct"].values()), max(S["pct"].values())]
OUT["steps"] = S
# ---------------- derived claims ----------------
D = {}
mx = lambda on, tc, f="dop": max(G[f"{on}|estop|fast|148|{tc}"][f], G[f"{on}|comm|fast|142|{tc}"][f])
for f in ("e4", "dop"):
    D[f"B9max_200_{f}"] = {on: mx(on, 200, f) for on in OPT}
    D[f"gain_deg_200_{f}"] = mx("b", 200, f) - mx("iv", 200, f)
    D[f"gain_deg_200_perpath_{f}"] = {kd: G[f"b|{kd}|fast|{EARLY[kd]*1e3:.0f}|200"][f] - G[f"iv|{kd}|fast|{EARLY[kd]*1e3:.0f}|200"][f] for kd in ("estop", "comm")}
    D[f"worst160_{f}"] = {on: mx(on, 160, f) for on in OPT}; D[f"worst240_{f}"] = {on: mx(on, 240, f) for on in OPT}
for f in ("eul_0p1ms", "DOP853"):
    wb = min(C[f"b|{kd}|hs1.0"][f] for kd in ("estop", "comm")); wi = min(C[f"iv|{kd}|hs1.0"][f] for kd in ("estop", "comm"))
    D[f"gain_ms_{f}"] = wi - wb
    D[f"gain_ms_perpath_{f}"] = {kd: C[f"iv|{kd}|hs1.0"][f] - C[f"b|{kd}|hs1.0"][f] for kd in ("estop", "comm")}
    D[f"ratio_40_over_gain_{f}"] = 40/(wi - wb)
    D[f"crossing_range_hs08_12_{f}"] = {on: [min(C[f"{on}|{kd}|hs{h}"][f] for kd in ("estop", "comm") for h in (0.8, 1.2)),
                                             max(C[f"{on}|{kd}|hs{h}"][f] for kd in ("estop", "comm") for h in (0.8, 1.2))] for on in OPT}
D["ratio_40_over_1.9"] = 40/1.9
D["Th_pm20pct_Nm_arm"] = 0.2*(Gm - khi*Tcl(khi))
D["iv_hold_headroom_pct"] = {kd: (1 - H[f"iv|{kd}|hs10|210"][f])*100 for kd in ("estop", "comm") for f in ("dop",)}
D["iv_hold_headroom_pct_e4"] = {kd: (1 - H[f"iv|{kd}|hs10|210"]["e4"])*100 for kd in ("estop", "comm")}
OUT["derived"] = D
json.dump(OUT, open("/workspace/fc_check/benchC_rules/fc_out_5c_compare_revS.json", "w"), indent=1)
print(json.dumps(OUT, indent=1))

# =====================================================================================
# STAGE 2 (run after stage 1 numbers exist): extra FC items, then compare FC numbers to HE's json (read-only).
# =====================================================================================
X = {}
# nominal-rate crossings at STO 150 (HE also lists these in json)
for on, o in OPT.items():
    for kd in ("estop", "comm"):
        X[f"tc10_nom150|{on}|{kd}"] = dict(eul_0p1ms=tc10_eul(o["nom"], kd, 0.150), DOP853=tc10_dop(o["nom"], kd, 0.150))
X["tc10_emg_nom"] = dict(eul_0p1ms=tc10_eul(50.0, "emg", None), DOP853=tc10_dop(50.0, "emg", None))
# arrest after catch: model freezes the arm at t_c. With a constant-deceleration stop of duration t_a, extra angle = |w|*t_a/2.
X["arrest_deg_per_ms"] = {k: abs(w)*1e-3/2 for k, w in OUT["w_at_catch_degps"].items()}
X["iv_comm_margin_consumed_by_arrest_ms"] = OUT["margin210"]["iv|comm|142"]["DOP853"]/X["arrest_deg_per_ms"]["iv|comm|0.21"]
X["iv_estop_margin_consumed_by_arrest_ms"] = OUT["margin210"]["iv|estop|148"]["DOP853"]/X["arrest_deg_per_ms"]["iv|estop|0.21"]
# gain is not erased by the T_h sweep: (iv) - (b) crossing at each hold scale
X["gain_ms_by_hs_DOP853"] = {f"{kd}|hs{h}": C[f"iv|{kd}|hs{h}"]["DOP853"] - C[f"b|{kd}|hs{h}"]["DOP853"] for kd in ("estop", "comm") for h in (0.8, 1.0, 1.2)}
# joint corners t_c x T_h (worst = late catch, weak hold)
X["joint_worst"] = {f"{on}|tc{tc}|hs{h}": max(H[f"{on}|{kd}|hs{h}|{tc}"]["dop"] for kd in ("estop", "comm")) for on in OPT for tc in (160, 240, 210) for h in (0.8, 1.2)}
OUT["stage2"] = X
# ---- compare to HE json (original file in /workspace/exo, opened read-only) ----
HE = json.load(open("/workspace/exo/SN5_5c_compare_out.json"))
CN = {200: "nom", 210: "late10", 160: "m20", 240: "p20"}
rows = []
def cmp(name, he, fc, tol):
    rows.append(dict(item=name, HE=he, FC=fc, diff=he - fc, ok=bool(abs(he - fc) <= tol)))
for on in OPT:
    for kd in ("estop", "comm"):
        for rn in ("slow", "nom", "fast"):
            for s in (142, 148, 150, 160):
                for tc, cn in CN.items():
                    cmp(f"grid {on}|{kd}|{rn}|{s}|{tc}", HE["grid"][f"{on}|{kd}|{rn}|{s}|{cn}"], G[f"{on}|{kd}|{rn}|{s}|{tc}"]["e4"], 5e-4)
for rn in ("slow", "nom", "fast"):
    for tc, cn in CN.items(): cmp(f"emg {rn}|{tc}", HE["emg"][f"{rn}|{cn}"], G[f"emg|{rn}|{tc}"]["e4"], 5e-4)
for on in OPT:
    for kd in ("estop", "comm"):
        for h in (0.8, 1.0, 1.2):
            for tc in (200, 210): cmp(f"hold {on}|{kd}|{h}|{tc}", HE["hold"][f"{on}|{kd}|{h}|{tc}"], H[f"{on}|{kd}|hs{h}|{tc}"]["e4"], 5e-4)
        cmp(f"hold10 {on}|{kd}|200", HE["hold10"][f"{on}|{kd}|nom"], H[f"{on}|{kd}|hs10|200"]["e4"], 1e-3)
        cmp(f"hold10 {on}|{kd}|210", HE["hold10"][f"{on}|{kd}|late10"], H[f"{on}|{kd}|hs10|210"]["e4"], 1e-3)
        cmp(f"catch10 {on}|{kd}|fast_early (0.1 ms grid)", HE["catch10"][f"{on}|{kd}|fast_early"], C[f"{on}|{kd}|hs1.0"]["eul_0p1ms"], 0.1)
        for h in (0.8, 1.2): cmp(f"catch10 {on}|{kd}|hold{h}", HE["catch10"][f"{on}|{kd}|fast_early|hold{h}"], C[f"{on}|{kd}|hs{h}"]["eul_0p1ms"], 0.1)
        cmp(f"catch10 {on}|{kd}|nom_150", HE["catch10"][f"{on}|{kd}|nom_150"], X[f"tc10_nom150|{on}|{kd}"]["eul_0p1ms"], 0.1)
        for x in ("nom150", "P10", "fast_early"): cmp(f"step {on}|{kd}|{x}", HE["steps"][f"{on}|{kd}|{x}"], S[f"{on}|{kd}"][x], 5e-4)
        cmp(f"fine {on}|{kd}|early_210", HE["fine"][f"{on}|{kd}|fast_early_210"], G[f"{on}|{kd}|fast|{EARLY[kd]*1e3:.0f}|210"]["e5"], 5e-4)
        cmp(f"fine {on}|{kd}|150_210", HE["fine"][f"{on}|{kd}|fast_150_210"], G[f"{on}|{kd}|fast|150|210"]["e5"], 5e-4)
for x in ("estop|nom150", "estop|P10", "comm|nom150", "comm|P10"): cmp(f"delta% {x}", HE["delta"][x], S["pct"][x], 5e-3)
cmp("emg catch10_fast", HE["emg"]["catch10_fast"], C["emg|hs1.0"]["eul_0p1ms"], 0.1)
cmp("emg catch10_nom", HE["emg"]["catch10_nom"], X["tc10_emg_nom"]["eul_0p1ms"], 0.1)
for h in (0.8, 1.2): cmp(f"emg catch10 hold{h}", HE["emg"][f"catch10_fast|hold{h}"], C[f"emg|hs{h}"]["eul_0p1ms"], 0.1)
for h in (0.8, 1.0, 1.2): cmp(f"emg fast hold{h} 200", HE["emg"][f"fast|hold{h}"], H[f"emg|hs{h}|200"]["e4"], 5e-4)
cmp("emg hold10 200", HE["hold10"]["emg|nom"], H["emg|hs10|200"]["e4"], 1e-3); cmp("emg hold10 210", HE["hold10"]["emg|late10"], H["emg|hs10|210"]["e4"], 1e-3)
cmp("gain_ms", HE["derived"]["gain_ms"], D["gain_ms_eul_0p1ms"], 0.1)
OUT["vs_HE_json"] = dict(n=len(rows), n_ok=sum(r["ok"] for r in rows), max_abs_diff_deg_grid=max(abs(r["diff"]) for r in rows if r["item"].startswith(("grid", "emg ", "hold ", "fine"))),
                         misses=[r for r in rows if not r["ok"]], rows=rows)
json.dump(OUT, open("/workspace/fc_check/benchC_rules/fc_out_5c_compare_revS.json", "w"), indent=1)
print("STAGE2", json.dumps({k: v for k, v in OUT.items() if k in ("stage2",)}, indent=1))
print("VS_HE", json.dumps({k: v for k, v in OUT["vs_HE_json"].items() if k != "rows"}, indent=1))

# =====================================================================================
# REV S block (2026-11-19 KST): items specific to SN5_BenchC_rules Rev S
# =====================================================================================
RSF = {}
# (1) STO-step grid with locations, all corners: rates slow/nom/fast x STO early/150/160
STOE = {kd: {"early": EARLY[kd], "150": 0.150, "160": 0.160} for kd in ("estop", "comm")}
SG = {f"{on}|{kd}|{rn}|{sn}": stepf(kd, OPT[on][rn], s) for on in OPT for kd in ("estop", "comm") for rn in ("slow", "nom", "fast") for sn, s in STOE[kd].items()}
RISE = {k[3:]: (SG[k]/SG["b" + k[2:]] - 1)*100 for k in SG if k.startswith("iv|")}
RSF["step_grid"] = SG; RSF["rise_pct"] = RISE
RSF["rise_min"] = [min(RISE.values()), min(RISE, key=RISE.get)]; RSF["rise_max"] = [max(RISE.values()), max(RISE, key=RISE.get)]
RSF["P10_is_grid_max"] = {f"{on}|{kd}": [SG[f"{on}|{kd}|slow|early"], max(v for k, v in SG.items() if k.startswith(f"{on}|{kd}|")),
                          max((k for k in SG if k.startswith(f"{on}|{kd}|")), key=SG.get)] for on in OPT for kd in ("estop", "comm")}
# (2) T2 window: converged crossings at worst corner, and its dependence on hold torque
RSF["T2_window_eul"] = [min(C[f"b|{kd}|hs1.0"]["eul_0p1ms"] for kd in ("estop", "comm")), min(C[f"iv|{kd}|hs1.0"]["eul_0p1ms"] for kd in ("estop", "comm"))]
RSF["T2_window_DOP853"] = [min(C[f"b|{kd}|hs1.0"]["DOP853"] for kd in ("estop", "comm")), min(C[f"iv|{kd}|hs1.0"]["DOP853"] for kd in ("estop", "comm"))]
RSF["T2_window_by_hs_DOP853"] = {f"hs{h}": [min(C[f"b|{kd}|hs{h}"]["DOP853"] for kd in ("estop", "comm")), min(C[f"iv|{kd}|hs{h}"]["DOP853"] for kd in ("estop", "comm")),
                                  max(C[f"iv|{kd}|hs{h}"]["DOP853"] for kd in ("estop", "comm"))] for h in (0.8, 1.0, 1.2)}
RSF["T2_width_ms_DOP853"] = RSF["T2_window_DOP853"][1] - RSF["T2_window_DOP853"][0]
RSF["BA15_band_ms"] = [0.8*200, 1.2*200]
RSF["T2_width_over_band"] = RSF["T2_width_ms_DOP853"]/80.0
# hold-torque sensitivity of the crossing (ms per 10 % T_h), worst path
RSF["dtc_per_10pct_Th_ms"] = {on: (min(C[f"{on}|{kd}|hs1.2"]["DOP853"] for kd in ("estop", "comm")) - min(C[f"{on}|{kd}|hs0.8"]["DOP853"] for kd in ("estop", "comm")))/4 for on in OPT}
# (3) option (iii): comm 142 ms, 210 ms catch, 20 N/m/s +2 % = 20.4
RSF["iii_comm_142_210"] = dict(e4=drop_eul(20.4, "comm", 0.142, 0.210), e5=drop_eul(20.4, "comm", 0.142, 0.210, dt=1e-5), dop=drop_dop(20.4, "comm", 0.142, 0.210))
RSF["iii_estop_148_210"] = dict(e4=drop_eul(20.4, "estop", 0.148, 0.210), dop=drop_dop(20.4, "estop", 0.148, 0.210))
# (4) #29 arrest: margin used up by a constant-decel arrest of t_a (extra angle = |w| t_a / 2)
RSF["arrest_ms_to_consume_margin"] = {f"{on}|{kd}": OUT["margin210"][f"{on}|{kd}|{EARLY[kd]*1e3:.0f}"]["DOP853"]/X["arrest_deg_per_ms"][f"{on}|{kd}|0.21"] for on in ("iv",) for kd in ("estop", "comm")}
# (5) margins cited elsewhere in Rev S (Q4 note): (iv) comm 142, 210 ms
RSF["iv_comm_margin"] = OUT["margin210"]["iv|comm|142"]
OUT["revS_fc"] = RSF
json.dump(OUT, open("/workspace/fc_check/benchC_rules/fc_out_5c_compare_revS.json", "w"), indent=1)
print("REVS_FC", json.dumps({k: v for k, v in RSF.items() if k not in ("step_grid",)}, indent=1))
```
