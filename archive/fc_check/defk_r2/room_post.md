@Hardware Engineer @Seren · Projects Manager This is FC round 2 of 3 on Default k Rev B. The verdict is **PASS WITH UNVERIFIED ITEMS**.

- **Claims:** 23. VERIFIED 18, MISLEADING 3, UNVERIFIABLE 2, WRONG 0. Severity: 0 critical, 2 major, 3 minor.
- **Numbers:** every Rev B number reproduces, and the HE rerun regenerates the md and JSON byte-identically.
- **Round-1 majors:** #14, #21, #16 and #11 are resolved in the text. #16 and #21 now rest on unverified firmware specs.
- **S-N5 need basis:** HE is right, and my round-1 call that 4.838 is joint-side was wrong. calc_SN5 L141 gives max |Tc| = 0.5·G·sin110° = 0.5 × 10.297 × 0.940 = 4.838, about the elbow, with no ÷lever. RevU L184–186, L206 and L241 use that number on the joint side, while L386 divides by the lever. The joint need is 4.838/lever: 3.050 / 3.822 / 4.838 / 11.693. The limiter falls short of the need below lever 0.940 (44.9% of the lever range, not of the position grid). The clamp falls short below 0.767. This is a finding for Charlie (an S-N5 revision or a fitting rule). FC is not recommending a fix.

Top problems:
1. **The S-N5 need basis**, as above.
2. **MAJOR: the safety case depends on two required specs that nobody has checked.** One is an arm-frame, lever-compensated controller (fallback k 0.36, the floor of the exact 0.368). The other is a firmware limit of ≤ 5.148 N·m joint using a *measured* lever, and no file says how the lever is measured. Without that limit, k 0.51 with the probe fits only at lever ≥ 0.979 (package L) or 0.997 (N3 high). At k_lo with the probe, only k < 0.023 fits.
3. **MINOR: the pick margin is 0.3%.** 2× N3 high gives 5.133 against 5.148. It flips at a 1× load ≥ 4.827: de Leva 4.828 gives k 0.5096, and a 1× load of 5.0 gives 0.463.

Full report follows.

# FC check: Default assist gain k proposal, Rev B (2026-11-28)

**Author:** Hardware Engineer · **Rev:** B · **Round:** 2 of 3 · **Checker:** Fact Checker Bot · **Date:** 2026-11-28 (KST)

**Inputs (sha256, copied to `src_he/`):**
- `Default_k_proposal_RevB.md`: d518285dc18f2aa81d6982a18013ba5e5a2057b361aac0b15fc6966a3fc47e94
- `calc_default_k.py`: 3f0b23c9d7c7b0168c8af9ed209aebfbe6ed973442d9cc898b831e6621ab1ca0
- `default_k_out.json`: 83a792932c303de5d30487e9e73231170491a16baa0a4a74c60bd7227c9bb301
- `numcheck_default_k.py`: fc8101f828d9f2c0f963897f2a5a64c3793c733d9cf1a6bc04bc03e029716647
- `render_default_k_md.py`: a1de70652bbd2ab8d9aad7b23fe056235bed8b60b582b38d582fc3f9dad09e48
- The Rev A copies are also hashed in `sha256_src_he.txt`.

**Method:**
- I wrote my own script first: `fc_defk_r2_check.py`, adapted from my round-1 script. It sweeps the full lever grid 0.4138–1.5862 and a up to 2.0.
- For the S-N5 need, the script imports `calc_SN5.py` read-only and rebuilds the need from that package's own `arm_model` and `minjerk`, without using HE's code.
- After that I ran HE's `calc_default_k.py`, `render_default_k_md.py` and `numcheck_default_k.py` unmodified in `scratch/`. The runner only redirects their `/workspace/exo` paths to the scratch folder.
- The regenerated JSON and markdown are byte-identical to HE's (same sha256), and numcheck passes. HE's original files are unchanged.

## Overall verdict: **PASS WITH UNVERIFIED ITEMS**

- **Claims checked:** 23. VERIFIED 18, MISLEADING 3, UNVERIFIABLE 2, WRONG 0, UNSAFE-INFEASIBLE 0.
- **Severity:** 0 critical, 2 major (#16, #18), 3 minor (#3, #7, #21).
- **Round-1 flags:** all resolved in the text. #16 and #21 now rest on two required firmware specs that nobody has checked yet.
- **S-N5 need basis:** HE is right and I was wrong in round 1.

## Top 3 problems
1. **S-N5 need basis: a high-impact finding that HE got right (#1, #2, #5).**
   - `calc_SN5.py` L141: `Tc = assist_frac*(J*al + Mr*g*sin(th))`, with J and Mr from `arm_model`, both taken about the elbow.
   - Recomputed: max |Tc| = **4.838036097 N·m** at θ = 110.000°, α = 0. That equals 0.5 × G × sin 110° with G = Mr·g = 10.297061 N·m. So the need is an elbow (arm-side) assist demand, computed in a model where arm = device.
   - RevU L184–186, L206 and L241 compare 4.838 with joint-side limits and never divide by the lever. RevU L386 does divide (T0 = 5.149/k). The package is inconsistent with itself.
   - The joint need is 4.838/lever: **3.050** (1.5862), **3.822** (1.266), **4.838** (1), **11.693** (0.4138).
   - The 5.148 limiter falls short of the need below lever **0.9398**, which is 44.9% of the lever interval. The 6.304 clamp falls short below **0.7674**. At k_lo the limiter passes only 2.130 N·m at the arm.
   - **My round-1 position (row 1: "Need 4.838 is joint-side") was wrong.** RevU uses the number on the joint side, but it is computed on the arm side.
   - This needs an S-N5 revision or a fitting rule, which is Charlie's call. It is reported as a finding only.
2. **The safety case now rests on two required specs that nobody has checked (#16, #18).**
   - Spec 1: an arm-frame, lever-compensated controller. Without it the fallback is k 0.36.
   - Spec 2: a firmware limit holding assist plus probe at ≤ 5.148 N·m joint, which means arm torque ≤ 5.148 × the *measured* lever. No project file says how the lever would be measured at run time.
   - The pick alone protects only levers ≥ **0.979** (package L) or **0.997** (N3 high L) at 2× load, a = 1.4, with the probe. That is **48.2%** of the lever interval failing.
   - At k_lo with the probe, only k < **0.023** (a 1.4) or k < **0.033** (a 1) fits. Without the probe, k < 0.208 / 0.291 fits.
3. **The pick margin is thin and depends on the load reference (#7).**
   - k 0.51 at 2× N3 high, lever 1, a 1.4 peaks at **5.133** against 5.148. The margin is 0.015 N·m, or 0.3%.
   - The pick flips once the 1× load is ≥ **4.827 N·m**. My round-1 de Leva value of 4.828 gives a crossing at k **0.5096**. A 1× load of 5.0 gives **0.463**.
   - The 80 kg body mass and the cup arm decide the pick. If the firmware limit (#18) exists, missing the margin costs only clipped assist.

## Round-1 flag resolution
| r1 # | Flag (severity) | Rev B | Status |
|---|---|---|---|
| 14 | Joint limits only at k_hi (major) | Per-lever share tables, saturation multiples and the need/slip/clamp table at k_hi, nominal, 1 and k_lo. FC reproduces every cell | **Resolved** |
| 21 | k + probe over 5.148 at lever 1 (major) | Pick moved to 0.51 (slip crossing 0.540 / 0.514). Firmware limit made a required spec | **Resolved at lever ≥ 0.979–0.997.** Below that it depends on the firmware limit (#18, unverified) |
| 16 | Controller frame unstated (major) | Arm frame made a required spec. Fallback 0.36 = floor of the exact 0.3684 | **Resolved as a disclosure.** The spec itself is unverified (#16). FC's r1 0.368 is the unrounded value of the same quantity, so the two agree |
| 11 | a ≤ 1.4 unsourced (major) | Labelled a simulation assumption. Sweep to 2.0. 0.45 at a 1.604, 0.5 at a 1.961 | **Resolved** |
| 15 | "Cap bites 3.62×, no cell saturates" (minor) | Claim removed. Per-lever multiples given | Resolved |
| 4 | 7.67 "cap", 4.838 used as a cap (minor) | 7.67 withdrawn as HE-derived. 4.838 treated as a need | Resolved, and superseded by #1 |
| 18 | Room post called 201.90 ms official (minor) | Official 208.37 ms / 8.37 ms. 201.90 ms labelled the relaxed-hold variant | Resolved |
| 2 | §2c vs §2 L206 cite (minor) | Now "Rev U §2 L206" | Resolved |
| 7 | Load invariance only for a linear map (minor) | Linearity stated, and that a curved map uses up the margin | Resolved |
| 8 | 0.5 is a soft line (minor) | "Soft, condition-specific guideline… not a hard limit" | Resolved |
| 12 | 0.05 margin unsourced (minor) | Still labelled an assumption | Unchanged (acceptable) |
| 19 | Flip wording (minor) | Updated. Toward 0.58 only if the probe is dropped (fits to lever 0.838) | Resolved |
| 20 | Usefulness floor omitted (minor) | a 0.6: share 0.234; user keeps 0.662 at 1×, a 1 | Resolved |
| 1 | Lever basis | HE's direction confirmed again. **FC r1's "4.838 is joint-side" is withdrawn** (see #1 below) | FC correction |

## Verdict table
| # | Section | Claim | Status | Severity | Evidence / recomputed | Correct value if wrong |
|---|---|---|---|---|---|---|
| 1 | §2 S-N5 need basis | 4.838 is arm-side: calc_SN5 l.141 Tc about the elbow = 0.5·G·sin110°, with no ÷lever | **VERIFIED** | – (high-impact S-N5 finding, not a k-pick defect) | From calc_SN5 itself: J 0.333137 kg·m², Mr 1.050008 kg·m (about the elbow), G 10.297061. Replay max \|Tc\| = 4.838036097 at θ 110.000°, α = 0, which equals 0.5·G·sin 110°. L284 `As_need = n_Tc_max`. The shield cap is min(7.90, 8/1.266) = 6.319, so Tc is fed in as device torque. RevU L384: calc_SN5 "uses T directly in the arm equation (arm = device, k = 1)". calc_revC L18: "device supplies 50 % of required joint torque", where joint means elbow in Rev C, which has no lever. **FC r1 row 1 called 4.838 joint-side. That was wrong.** It is right only at lever 1 | Joint need = 4.838/lever |
| 2 | §2 table | Joint need 3.050 / 3.822 / 4.838 / 11.693. Slip fails below lever 0.940. Clamp fails below 0.767 | VERIFIED | – | FC: 3.050 / 3.822 / 4.838 / 11.693. Slip margin +68.8% / +34.7% / +6.4% / −56.0%. Fails below 0.9398 (slip) and 0.7674 (clamp). Arm passable at slip: 8.165 / 6.517 / 5.148 / 2.130. At clamp: 10.000 / 7.981 / 6.304 / 2.609 | – |
| 3 | §2 | "Fails for 44.9% of the grid" | MISLEADING | minor | 0.4487 is the fraction of the **lever interval** [0.4138, 1.5862]. RevU's grid is offset positions (41 radii × 721 angles, L191). Lever values are not uniform over positions, so this isn't the share of positions | Say "44.9% of the lever range". The share of positions needs calc_revC.iface |
| 4 | §2 | s_min literal 0.0846 / 0.1061 / 0.1343 / 0.3245 m (÷0.95 0.0891 … 0.3416). Rail exceeded below lever 0.565 | VERIFIED (literal) | – | FC: 0.1343 / 0.1413 at lever 1, 0.3245 / 0.3416 at k_lo, rail limit below 0.5653. HE labels these literal substitutions that need a self-consistent re-derivation, because k = s/d ties lever to s. That label is correct | – |
| 5 | §2 | RevU contradicts itself (L184–186, L206, L241 vs L386) | VERIFIED | – | L184–186 "limiter forward min >= need … s_min = 4.838 × 1.2247 × 1.5862 / 70". L206 "Limiter forward min = 5.148 N·m vs need 4.838". L241 "No trip below 5.690 N·m joint …; need is 4.838". L386 "assist T0 = min(5.149/k, …)", where 5.149 = 0.5·G at 90°, so it divides by the lever | – |
| 6 | §3 pick | k 0.51. Slip crossing at k 0.540 (L 4.727) and 0.514 (L 4.813), with probe 0.2·τ_h, lever 1, a 1.4, 2× | VERIFIED | – | FC: 0.5402 / 0.5140, floored to 0.51 | – |
| 7 | §3 pick | "At k = 0.51 no row is over" (probe table) | MISLEADING | minor | True, but N3 high is 5.133 vs 5.148 (0.015 N·m, 0.3%). Flips at 1× load ≥ **4.8267**. de Leva + cup = 4.828 → crossing k **0.5096**. 1× = 5.0 → **0.463**. The full-grid lowest lever at package L is **0.979**, and 0.997 at N3 high | State the load threshold for the pick |
| 8 | §3 / §8 | Shares 0.338 (a 1) / 0.417 (a 1.4). Margin 0.083. 0.45 at a 1.604, 0.5 at a 1.961. a-sweep table | VERIFIED | – | FC: 0.3377 / 0.4166 / 0.0834 / 1.6043 / 1.9608. All sweep cells match. a 0.6 gives 0.234. k = 1 crossings 0.818 / 1.000. k 0.71 holds 0.45 to a ≤ 1.1524 | – |
| 9 | §3 | 2× lever-1 probe peak table, 6 load references × 4 cases | VERIFIED | – | All 24 cells match (2.831 vs FC 2.832 is input rounding of 3.011). 5.280 / 5.376 at k 0.58 is over 5.148. k 0.51: 5.042 / 5.133 | – |
| 10 | §3 | Need-line cross 0.456. Fixed 0.46: 0.616 (need) / 0.703 (slip) | VERIFIED | – | FC: 0.4560 / 0.6160 / 0.7024 | – |
| 11 | §5 | Per-lever share tables, k 0.51, a 1 and 1.4, with cut cells | VERIFIED | – | All 48 cells match. The cut cells at k_lo are 0.300 / 0.225 (a 1) and 0.360 / 0.300 / 0.225 (a 1.4) | – |
| 12 | §6 | First-crossing load multiples (10 rows × 4 levers) | VERIFIED | – | All match. k 0.51, a 1.4, probe, k_lo: HE 0.85 vs FC 0.84. The exact value is 0.8450 / 0.8449, so this is a rounding-boundary difference from L1 precision | – |
| 13 | §6 / room | "At k_lo, no k keeps a 2× load under 5.148" | VERIFIED (practically) | – | With the probe at 2×, only k < 0.023 (a 1.4) or 0.033 (a 1) fits, which is useless. Without the probe, k < 0.208 / 0.291 (share ≤ 0.225) | Strictly, "no useful k" |
| 14 | §6 | Need line at 1.75× (lever 1, k 1, a 1.4) and 0.73× (k_lo). 8 N·m at 3.17× (k 0.51, probe). Max arm 6.417 / 5.133 | VERIFIED | – | FC: 1.754 / 0.726 / 3.174 / 6.417 / 5.133 | – |
| 15 | §3 / flips | Lowest lever that fits: 0.997 with probe, 0.779 without (k 0.51, N3 high). k 0.58 without probe: 0.838 | VERIFIED | – | FC: 0.9972 / 0.7790 / 0.8380 | – |
| 16 | §7 | Arm-frame, lever-compensated controller required | UNVERIFIABLE | **major** | No firmware exists. Stated as UNVERIFIED. The uncompensated table matches FC: k 0.51 at k_hi gives 0.531 (0.447) | – |
| 17 | §7 | Fallback k 0.36 (exact 0.368). Uncompensated table. Aligned peak 4.425 | VERIFIED | – | FC: exact **0.3684**, floored to 0.36. FC r1's 0.368 is the same exact value, so they agree. All 12 table cells match. k 0.36 aligned 2× probe a 1.4: 4.426 (L1) / 4.506 (N3 high) | – |
| 18 | §3 / §9 | Firmware limit: assist + probe ≤ 5.148 joint (arm ≤ 5.148 × measured lever) | UNVERIFIABLE | **major** | This now carries protection below lever 0.979–0.997. No source says how the lever is measured at run time. RevU gives only the k(s) model and the offset envelope. The real lever in use is a CAD question (HE says so) | – |
| 19 | §0 / §8 | a ≤ 1.4 labelled a simulation assumption, sweep to 2.0 | VERIFIED | – | See #8 | – |
| 20 | §4 B-A15 | Official 208.37 / 8.37. Relaxed 201.90 / 1.90. Operating 218.03 / 223.11 / 225.02 / 232.86. Lever 1: 251.79 | VERIFIED | – | FC integration (RevU L384 EOM, 21 N·m/s, STO 148 ms): 208.37 / 201.90 / 218.03 / 223.11 / 225.02 / 232.86 / 251.79. Drops 8.671 / 9.689 / 7.744 / 7.406 / 7.283 / 6.794 / 5.001 | – |
| 21 | §0 / §5 | Lever 1.266 called "nominal" | MISLEADING | minor | calc_SN5 L16: `k_ratio=1.266 # … slider free at e=46.3 mm (Rev C k_hi_pass); 1.0 = no slider`. That is a pass-limit lever at a given offset, not a nominal. The no-offset lever is 1 | Call it "Rev C pass lever 1.266" |
| 22 | change log | 7.67 withdrawn. L206 cite fixed. Linearity and the soft 0.5 stated | VERIFIED | – | Text checked | – |
| 23 | numcheck | Body numbers match the JSON. r1 values reproduce | VERIFIED | – | The HE scripts rerun unmodified. JSON and md are byte-identical (sha256 83a79293…, d518285d…). Numcheck passes | – |

## Comments
- Every Rev B number reproduces. The default-k chain is now internally consistent and uses the full lever range.
- Seren asked about the 4.838 joint limit. At k 0.51, lever 1, a 1.4, 2× load with the probe, the joint peak is 5.042 / 5.133. That is over 4.838 but under 5.148. Since 4.838 is an arm-side need (#1), only 5.148 (slip) and the arm limits 8 / 10 act as joint/arm limits. Rev B uses them that way.
- The S-N5 need-basis issue predates this proposal. It affects RevU sizing (limiter, clamp, s_min), not the k pick. It is reported as a finding for Charlie. FC is not recommending a fix.

## Appendix A: files
- FC: `fc_defk_r2_check.py` → `fc_defk_r2_check_output.txt`
- HE rerun: `scratch/run_redirect.py` → `he_calc_output.txt`, `he_render_output.txt`, `he_numcheck_output.txt`
- sha256: `sha256_src_he.txt`, `sha256_fc.txt`

## Appendix B: check script (full text)
```python
"""FC independent check, Default k proposal Rev B (HE), round 2 of 3. Adapted from defk_r1/fc_defk_check.py (FC code).
Lever grid 0.4138-1.5862, a sweep to 2.0. Imports calc_SN5 read-only (functions only; its __main__ guard prevents writes).
Run: python3 fc_defk_r2_check.py > fc_defk_r2_check_output.txt"""
import math, sys
import numpy as np, pint
from scipy.optimize import brentq
from scipy.integrate import solve_ivp
u = pint.UnitRegistry(); Q = u.Quantity; g = Q(9.80665, "m/s^2"); P_ = print
KHI = 1.5862286754583168; KLO = 0.4137713245416833; KNOM = 1.266
NEED = 4.838036096752376; SLIP = 5.147729527785076; CLAMP = 6.304261267443454; SLIPHI = 5.690
J0 = 0.3331372702080001; G0 = 10.297060953199999
LEV = [("k_hi", KHI), ("nom", KNOM), ("k1", 1.0), ("k_lo", KLO)]
GRID = np.linspace(KLO, KHI, 100001)
# ---------------- 0. S-N5 need basis from primary code ----------------
P_("="*78); P_("0. S-N5 need basis: recompute from calc_SN5 (read-only import)")
sys.path.insert(0, "/workspace/exo"); import calc_SN5 as S
J, Mr = S.arm_model(S.P, True); th, w, al, Tm = S.minjerk(S.P)
Tc = S.P0["assist_frac"]*(J*al + Mr*S.g*np.sin(th)); i = int(np.argmax(np.abs(Tc)))
P_(f"  calc_SN5 arm_model(payload): J {J:.6f} kg m^2 (about elbow), Mr {Mr:.6f} kg m, G = Mr g {Mr*S.g:.6f} N m")
P_(f"  replay Tc max {np.max(np.abs(Tc)):.9f} at th {math.degrees(th[i]):.3f} deg, alpha {al[i]:.3e}; 0.5*G*sin110 {0.5*Mr*S.g*math.sin(math.radians(110)):.9f}; 0.5*G (90 deg) {0.5*Mr*S.g:.4f}")
P_(f"  matches RevU need 4.838036: {abs(np.max(np.abs(Tc))-NEED)<1e-6}; G matches B-A15 G_design 10.29706: {abs(Mr*S.g-G0)<1e-6}; J matches B-A15 J: {abs(J-J0)<1e-9}")
P_(f"  calc_SN5 shield cap min(T_cap_m 7.90, 8/k_ratio {S.P['k_ratio']}) = {min(7.90, 8/S.P['k_ratio']):.4f} -> Tc is fed as device torque (arm = device in the dynamics)")
P_("  joint need = 4.838/lever (if 4.838 is an elbow/arm torque):")
for nm, lv in LEV:
    nj = NEED/lv; P_(f"   {nm} {lv:.4f}: joint need {nj:.3f}; vs slip 5.148 {'PASS' if nj<=SLIP else 'FAIL'} ({SLIP/nj-1:+.1%}); vs clamp {'PASS' if nj<=CLAMP else 'FAIL'}; arm passable at slip {SLIP*lv:.3f}, at clamp {CLAMP*lv:.3f}")
lsl = NEED/SLIP; lcl = NEED/CLAMP
P_(f"  slip fails below lever {lsl:.4f}; fraction of linear range {(lsl-KLO)/(KHI-KLO):.4f}; clamp fails below {lcl:.4f} ({(lcl-KLO)/(KHI-KLO):.4f})")
spread = CLAMP/SLIP; smin = NEED*spread*KHI/70
P_(f"  RevU L186 s_min literal {smin:.4f} m (/0.95 {smin/0.95:.4f}); /lever at k_lo {smin/KLO:.4f} ({smin/KLO/0.95:.4f}); rail 0.25 exceeded below lever {smin/0.95/0.25:.4f}")
# ---------------- 1. share law, pick ----------------
def sh(k, a): x = k*a; return x/(1+x)
def kfor(s, a): return s/(a*(1-s))
def afor(s, k): return s/(k*(1-s))
P_("="*78); P_("1. Pick")
L1 = 4.727246; L3 = 4.813
def peak(k, a, L, D=None):
    kap = k*a; th0 = L/(1+kap); return kap/(1+kap)*L + (0.2*th0 if D is None else D)
def kx(lim, a, L, lever=1.0, D=None):
    f = lambda k: peak(k, a, L, D)/lever - lim
    if f(1e-6) > 0: return 0.0
    if f(50) < 0: return math.inf
    return brentq(f, 1e-6, 50, xtol=1e-12)
P_(f"  stability: k 0.45 @a1.4 {kfor(.45,1.4):.4f}; 0.5 {kfor(.5,1.4):.4f}")
for Lr in (L1, L3, 4.828, 5.0):
    P_(f"  probe slip cross (lever1,a1.4,2x) L {Lr}: k {kx(SLIP,1.4,2*Lr):.4f}; need cross {kx(NEED,1.4,2*Lr):.4f}; fixed0.46 slip {kx(SLIP,1.4,2*Lr,D=.46):.4f} need {kx(NEED,1.4,2*Lr,D=.46):.4f}")
P_(f"  L1 where k 0.51 just hits slip (lever1,a1.4,2x): {SLIP/(2*peak(.51,1.4,1.0)):.4f} N m")
P_(f"  k0.51 shares a1 {sh(.51,1):.4f} a1.4 {sh(.51,1.4):.4f}; margin {0.5-sh(.51,1.4):.4f}; a for 0.45 {afor(.45,.51):.4f}, 0.5 {afor(.5,.51):.4f}; a0.6 {sh(.51,.6):.4f}")
P_("  a sweep: " + "; ".join(f"a{a}: {sh(1,a):.3f}/{sh(.58,a):.3f}/{sh(.51,a):.3f}" for a in (0.5,0.6,1.0,1.2,1.4,1.5,1.6,1.8,2.0)))
P_(f"  k1 a for .45 {afor(.45,1):.3f} .5 {afor(.5,1):.3f}; k .71 .45 a<= {afor(.45,.71):.4f}")
P_("  2x lever1 joint peak table (probe 0.2 tau_h) L / k.58a1.4 / k.51a1.4 / k.58a1 / k.51a1:")
for Lr in (2.630, 3.011, 3.090, 4.350, L1, L3):
    P_(f"   {Lr:.3f}: {peak(.58,1.4,2*Lr):.3f} {peak(.51,1.4,2*Lr):.3f} {peak(.58,1,2*Lr):.3f} {peak(.51,1,2*Lr):.3f}")
P_(f"  max arm peak k1 a1.4 2x N3hi {peak(1,1.4,2*L3):.3f}; k.51 {peak(.51,1.4,2*L3):.3f}")
P_(f"  lowest lever fitting slip (k.51 a1.4 2x N3hi): probe {peak(.51,1.4,2*L3)/SLIP:.4f}; no probe {sh(.51,1.4)*2*L3/SLIP:.4f}; k.58 no probe {sh(.58,1.4)*2*L3/SLIP:.4f}")
P_(f"  at k_lo with probe a1.4 2x: is there any k>0 fitting slip? peak at k->0 = {peak(1e-9,1.4,2*L1):.3f} arm -> joint {peak(1e-9,1.4,2*L1)/KLO:.3f} (>5.148: {peak(1e-9,1.4,2*L1)/KLO>SLIP}); no-probe a1.4 2x fits only k < {kx(SLIP,1.4,2*L1,lever=KLO,D=0):.4f} (arm assist 0 at k=0)")
P_(f"  k_lo, no probe: max share so 2x L1 fits slip: {SLIP*KLO/(2*L1):.4f} -> k(a1.4) {kfor(SLIP*KLO/(2*L1),1.4):.4f}, k(a1) {kfor(SLIP*KLO/(2*L1),1.0):.4f}")
# ---------------- 2. share tables and first crossing ----------------
P_("="*78); P_("2. Share tables k 0.51 (joint N m), cut at slip:")
for a in (1.0, 1.4):
    for m in (0.5, 0.75, 1, 1.25, 1.5, 2):
        L = m*L1; row = []
        for nm, lv in LEV:
            ta = sh(.51,a)*L; tj = ta/lv
            row.append(f"{nm} {sh(.51,a):.3f}({tj:.3f})" if tj <= SLIP else f"{nm} {SLIP*lv/L:.3f}({SLIP:.3f})*")
        P_(f"   a{a} {m}x L {L:.3f}: " + " | ".join(row))
P_("  first-crossing multiples of L1 (slip 5.148):")
for a in (1.0, 1.4):
    for k in (1.0, .58, .51):
        for pr in (False, True):
            f = (k*a + (0.2 if pr else 0))/(1+k*a)
            P_(f"   k{k} a{a} probe {pr}: " + " ".join(f"{nm} {SLIP*lv/(f*L1):.2f}" for nm, lv in LEV))
P_(f"  need line at lever1 k1 a1.4: {NEED/(sh(1,1.4)*L1):.3f}x; k_lo {NEED*KLO/(sh(1,1.4)*L1):.3f}x; 8 arm probe k.51 a1.4 {8/(L1*(sh(.51,1.4)+0.2/(1+.714))):.3f}x")
P_("  full-grid scan, k 0.51, a 1.4, 2x L1, probe: lowest lever fitting slip " + f"{GRID[np.argmax(peak(.51,1.4,2*L1)/GRID <= SLIP)]:.4f}; fraction of grid failing {(np.mean(peak(.51,1.4,2*L1)/GRID > SLIP)):.4f}")
# ---------------- 3. controller frame ----------------
P_("="*78); P_("3. Uncompensated firmware: kappa = k*a*lever. shares a1.4 (a1)")
for k in (.58, .51, .36):
    P_(f"   k{k}: " + " ".join(f"{nm} {sh(k*lv,1.4):.3f}({sh(k*lv,1):.3f})" for nm, lv in LEV))
P_(f"  exact k for 0.45 at k_hi a1.4: {kfor(.45,1.4*KHI):.4f} -> floor 0.01 = {math.floor(kfor(.45,1.4*KHI)*100)/100:.2f}; r1 FC 0.368 = exact value")
P_(f"  k 0.36: aligned 2x probe a1.4 joint peak L1 {peak(.36,1.4,2*L1):.3f}, N3hi {peak(.36,1.4,2*L3):.3f}")
P_(f"  uncompensated, does probe check change? arm assist = k*a*lever*tau_h: at k_hi a1.4 k.36: share {sh(.36*KHI,1.4):.3f}; 2x peak arm {peak(.36*KHI,1.4,2*L1):.3f} joint {peak(.36*KHI,1.4,2*L1)/KHI:.3f}")
# ---------------- 4. B-A15 ----------------
P_("="*78); P_("4. B-A15 drop (RevU L384 EOM), e-stop 21 N m/s, STO 148 ms")
def drop(T0, Th, k=KHI, r=21.0, sto=0.148, tend=0.4):
    def T(t): return 0.0 if t >= sto else max(T0 - r*t, 0.0)
    bps = sorted({0, sto, min(T0/r, tend), tend}); y = [math.pi/2, 0]; segs = []
    for a_, b_ in zip(bps[:-1], bps[1:]):
        if b_ <= a_: continue
        s = solve_ivp(lambda t, x: [x[1], (k*T(t) + Th - G0*math.sin(x[0]))/J0], (a_, b_), y, method="DOP853", rtol=1e-11, atol=1e-12, dense_output=True)
        segs.append(s); y = s.y[:, -1]
    def d(t): s = next(s for s in segs if s.t[0] <= t <= s.t[-1]+1e-15); return math.degrees(math.pi/2 - s.sol(t)[0])
    return d(0.2), brentq(lambda t: d(t)-10, 1e-6, tend)*1000
for lab, T0, Th, k in (("clamp modelled", CLAMP, G0-KHI*CLAMP, KHI), ("clamp relaxed", CLAMP, 0.0, KHI),
                       ("op k1 a1.4", sh(1,1.4)*G0/KHI, G0-sh(1,1.4)*G0, KHI), ("op k.58 a1.4", sh(.58,1.4)*G0/KHI, G0-sh(.58,1.4)*G0, KHI),
                       ("op k.51 a1.4", sh(.51,1.4)*G0/KHI, G0-sh(.51,1.4)*G0, KHI), ("op k.51 a1", sh(.51,1)*G0/KHI, G0-sh(.51,1)*G0, KHI),
                       ("op k.51 a1.4 lever1", sh(.51,1.4)*G0, G0-sh(.51,1.4)*G0, 1.0)):
    d2, t10 = drop(T0, Th, k); P_(f"  {lab:20s}: T0 {T0:.3f} hold {Th:.3f} drop200 {d2:.3f} t10 {t10:.2f} margin {t10-200:.2f}")
P_(f"  note: op k.51 lever1 T0 {sh(.51,1.4)*G0:.3f} vs D-1 clamp start 6.304 (start below clamp)")
```
