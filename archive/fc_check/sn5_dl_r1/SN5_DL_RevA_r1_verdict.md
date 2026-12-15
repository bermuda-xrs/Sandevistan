# SN5_DailyLiving_RevA — Fact Checker Bot round 1 of 3 — verdict

Checked: SN5_DailyLiving_Package_RevA.md, calc/numcheck/render scripts, SN5_DailyLiving_RevA_out.json (sha256 in sha256_src_he.txt). Method: independent pint/numpy rebuild from primitives (fc_sn5_dl_check.py → fc_sn5_dl_check_output.txt), then HE scripts rerun unmodified in scratch/ (sitecustomize redirect; /workspace/exo sha256 identical before/after) and diffed (diff_vs_he.txt: 40/40 values within 7e-4 rel). Units N·m arm-side unless "joint". AA = Aluminum Association ASD Table 11.1 errata, https://www.aluminum.org/sites/default/files/2021-10/ASD20XXErrataPage11-3_October112019.pdf. de Leva 1996, https://doi.org/10.1016/0021-9290(95)00178-6. Winter 2009 Table 4.1, https://doi.org/10.1002/9780470549148.

| # | section | claim | status | severity | evidence / recomputed value | correct value |
|---|---|---|---|---|---|---|
| 1 | §0 A8 | Mr 1.050008 kg·m, J 0.33314 kg·m² | VERIFIED | — | rebuilt from primitives: Mr limb 0.307008 + pay 0.7 + dev 0.043; J limb 0.078092 + pay 0.245 + dev 0.005545 + rotor 0.0045 = 0.333137 | — |
| 2 | §1 | need 8.056 = 0.5(Tg 10.297 + Jα 5.814) | VERIFIED | — | 16.1114 × 0.5 = 8.0557; α 17.453 rad/s², ω 3.1416 rad/s | — |
| 3 | headline (a) | old 4.838 = calc_SN5 min-jerk 20→110° at 180 deg/s, peak accel 591.2, T 0.9375 s; ×1.665 is a change of case | VERIFIED | — | reproduced 4.838 / 591.2 / 0.9375 | — |
| 4 | §2 | Rev C cross-check 7.971, rotor explains difference | VERIFIED | — | 7.971 without rotor/carriage | — |
| 5 | §2 (b) | peak power 25.31 W; realistic min-jerk profile 7.973 N·m, 19.15 W | VERIFIED | — | 25.308 W; D 53.21°, T 0.5543 s, 7.9731 at 79.9°, 19.147 W | — |
| 6 | §1 | worst posture 90° | VERIFIED | — | Mr·g·sinθ bound at 90° | — |
| 7 | headline | 8 N·m cap fails by 0.056 at every lever; 10 N·m SF 1.241 | VERIFIED | — | need and cap both arm-side, so k-independent; SF 0.9931 / 1.2414 | — (but see #8–#10) |
| 8 | §0/§1 | "50 % assist" applied to limb + payload + device + reflected rotor | MISLEADING | major | brief gives 50 % assist of the user's task; device and rotor are not the user's load. Human-only (limb+payload) need 7.757 → felt cap PASSES (+0.243). Headline FAIL sign depends on this definition; not stated as a choice | need 7.757 (human-only) or label the definition as an assumption |
| 9 | §1 | reflected rotor J 0.0045 in arm-side felt need | WRONG | minor | rotor inertia is carried by the motor (already in Tm term), not transmitted through the cuff | need 8.016; margin −0.016 |
| 10 | §0/§6 sweeps | 0.70 % violation stated as a firm result | MISLEADING | minor | margin 0.056 is inside model spread not swept: de Leva fractions 8.162; payload offset 0.06/0.10 m 7.622/8.503; L_fa 0.25/0.29 m 7.435/8.696; m_body 60/100 kg 7.509/8.602; device 0.6 kg 8.270 | state result as within model uncertainty |
| 11 | §3.1 | lever table k 1.0–1.5862; k_min 1.5649 (limiter) / 1.2778 (clamp) | VERIFIED | — | 8.0557/5.148 = 1.5649; 8.0557/6.304 = 1.2778 | — |
| 12 | §3.2 | existing limiter/clamp cannot carry need at k=1; 6.304 joint cap reported | VERIFIED | — | 4 corresponding FAIL rows reproduced; limiter vs static hold −0.0008 | — |
| 13 | §3.3 | required band 8.458/9.349/10.359 joint; fixed felt 14.829/16.431 | VERIFIED | — | reproduced | — |
| 14 | headline (b) | span needed 1.5862, allowed 0.8557 / 1.0696 | VERIFIED | — | slip-hi ratio 1.1053 and 1.05 margin included; #27 min-slip-at-both-ends error not repeated | — |
| 15 | headline | span allowed 1.0696 at 10 N·m | MISLEADING | minor | headline omits back-driven spread 1.2247 that HE's own bisection uses; with it 0.7723 (8) / 0.9654 (10). Conclusion (fixed limiter fails) unchanged | 0.7723 / 0.9654 |
| 16 | §3.4 | fixed full-range limiter rejected | VERIFIED | — | no dead end reintroduced | — |
| 17 | §3.4 | per-k limiter: slip-hi felt 9.349 ≤ 10 PASS | UNVERIFIABLE | major | depends on measured k; true k error +0.0471/+0.0706 → 9.789/10.009 (>10). Lever-measurement accuracy is unverified (fitting-trial Rev A r1 FAIL; SD ~1 cm) | pass only if Δk < ~0.069 is demonstrated |
| 18 | §3.5 | firmware joint cap 8/k | MISLEADING | minor | 8.000 joint at k=1 exceeds the brief's 6.304 joint cap/clamp for k < 1.269; firmware cap set above mechanical cap not flagged as a conflict | flag conflict |
| 19 | §6 (c) | break-evens assist ≤ 0.4965, payload ≤ 1.980 kg, accel ≤ 980.8 | VERIFIED | — | brentq 0.49654 / 1.9800 / 980.84; fixed/per-k limits 0.2697/0.3043/0.4279/0.4827, payload 0.8679/1.8998 | — |
| 20 | §3.6 | motor peak SF 3.143, cont 0.2007 N·m, derate 0.9220, SF 1.608, stall 25.65 | VERIFIED | — | reproduced (motor spec values C/V, unsourced, labelled) | — |
| 21 | §3.6 (d) | speed SF 1.024 < 1.2 FAIL; needs Kt ≤ 0.0820 or speed ≤ 153.5 deg/s | VERIFIED | — | 1427.6 vs 1461.3 rpm, R_hot 0.8476 Ω, I 3.182 A; lossless lever consistent with virtual work (ω_joint = k·ω_arm) | — |
| 22 | §3.7 A18 | steel shaft 250 MPa, Ø13, SF 3.004 PASS | UNVERIFIABLE | minor | arithmetic verified (d_req 12.995); 250 MPa unsourced (labelled A/V); passes by 0.004, any grade < 250 MPa fails | source Sy |
| 23 | §3.7 A18 | Al shaft 276 MPa, Ø13, SF 3.316 PASS | MISLEADING | major | 276 MPa is a typical 6061-T6 value; AA ASD minimum Sy 35 ksi ≈ 241 MPa → d_req 13.149 mm > 13, SF 2.899 → FAIL. Checks become 11/23 | SF 2.899 FAIL; 11 of 23 |
| 24 | headline | "Shafts … pass" | MISLEADING | minor | §3.7 is torsion only; bending, fatigue, bearing seats not computed (disclosed in §3.7/§8, not in headline) | "torsion only" |
| 25 | §3.1 | lever stack check PASS (0.0352 ≤ 0.0471) | MISLEADING | minor | tolerance limit derived from the same margin it checks (circular); evaluated at s = d = 100 mm, below the 141.3 mm rail stop (0.0249 there) | — |
| 26 | §5 | clearance min 31.79 mm ≥ 10 | UNVERIFIABLE | minor | carried from Rev C geometry, not re-derived for new parts | — |
| 27 | §5 | hard stop WC 0.5228° / RSS 0.3273°, SF 1.913 | VERIFIED | — | reproduced | — |
| 28 | §4 | arm-borne mass 1.258 ≤ 1.5 kg PASS | UNVERIFIABLE | minor | sum verified; 1.5 kg limit unsourced; per-k limiter at 8.5–10.4 N·m joint and new shaft not reflected in part masses | — |
| 29 | brief/§3 | cuff caps 8 / 10 N·m at 100 mm; no cuff-pressure check | UNVERIFIABLE | major | placeholders, no primary source; 100/80 N at 100 mm vs 70.8/56.6 N at the 141.3 mm force point — basis of the cap (torque vs force) undefined; headline rests on it | source caps; define basis |
| 30 | §7/§8 (e) | not-computed items disclosed; none silently asserted | VERIFIED | — | §8 risk 6, §5 rows (guard, STO "not recomputed"), T11 "not computed", A22 drift; only headline shaft wording (#24) overstates | — |
| 31 | §5/§7 | STO/e-stop timing, T11 B-A15 substitute, guarding, limiter drift 0–40 °C, battery at 0 °C | UNVERIFIABLE | major | safety items not computed for the new torques (disclosed); speed SF 1.024 has no margin for 0 °C pack sag | — |
| 32 | §0 | Winter segment fractions 0.016/0.43/0.303, hand 0.006 | VERIFIED | — | Winter 2009 Table 4.1; de Leva alternative gives 8.162 (sign of #7 unchanged) | — |
| 33 | all | md/JSON/script consistent | VERIFIED | — | rerun byte-identical md+JSON; numcheck PASS (0 untraced, appendix == script) | — |
| 34 | §3 | 12 of 23 checks pass | VERIFIED | — | all 23 reproduced as defined | 11/23 with AA minimum Al yield (#23) |

**Overall: PASS WITH UNVERIFIED ITEMS.** 34 rows: 20 VERIFIED, 1 WRONG, 7 MISLEADING, 6 UNVERIFIABLE, 0 UNSAFE-INFEASIBLE. Severity of non-verified: 0 critical, 5 major (#8, #17, #23, #29, #31), 9 minor. The verdict is on the package's arithmetic and claims; the design itself fails its own 8 N·m felt cap and motor speed SF as HE states.

**Top 3 problems**
1. Headline FAIL sign is definition-dependent (#8–#10): assist applied to device + rotor. Human-only need 7.757 passes (+0.243); without rotor 8.016 (−0.016). The 0.056 margin is smaller than the anthropometry/payload-offset spread (±0.4–0.6).
2. Al shaft PASS uses typical 276 MPa; AA minimum 241 MPa → SF 2.899 FAIL, 11/23 checks (#23). Steel passes by 0.004 on an unsourced 250 MPa (#22).
3. The only surviving limiter option (per-k, 10 N·m) depends on unverified lever accuracy: Δk +0.07 → 10.009 > 10 (#17); cuff caps, 1.5 kg and all new-torque safety items (STO, T11, guarding, drift) are placeholders or not computed (#28, #29, #31).

## Appendix — independent script (fc_sn5_dl_check.py)

```python
"""FC independent check, S-N5 daily-living sizing Rev A, round 1. Own formulas from stated inputs (Rev C primitives,
package §0). No HE code imported."""
import math, json
import numpy as np, pint
from scipy.optimize import brentq
u = pint.UnitRegistry(); Q = u.Quantity; g = 9.80665
O = {}
def P(*a): print(*a)
# ---- primitives (Rev C calc_revC P, package A1/A6/A8)
base = dict(m_body=80.0, f_fa=0.016, f_h=0.006, L_fa=0.27, com_fa=0.430, rg_fa=0.303, hand_off=0.06,
            m_pay=2.0, pay_off=0.08, m_dev=0.30, r_dev=0.12, m_carr=0.04, s_mid=0.175, J_rot=5e-6, N=30,
            assist=0.5, w=180.0, a=1000.0, b_h=0.0)
def terms(p):
    mfa, mh = p["f_fa"]*p["m_body"], p["f_h"]*p["m_body"]
    rfa, rh, rp = p["com_fa"]*p["L_fa"], p["L_fa"]+p["hand_off"], p["L_fa"]+p["pay_off"]
    Mr = dict(limb=mfa*rfa+mh*rh, pay=p["m_pay"]*rp, dev=p["m_dev"]*p["r_dev"]+p["m_carr"]*p["s_mid"])
    J = dict(limb=mfa*(rfa**2+(p["rg_fa"]*p["L_fa"])**2)+mh*rh**2, pay=p["m_pay"]*rp**2,
             dev=p["m_dev"]*p["r_dev"]**2+p["m_carr"]*p["s_mid"]**2, rotor=p["J_rot"]*p["N"]**2)
    return Mr, J
def need(p, incl=("limb", "pay", "dev", "rotor")):
    Mr, J = terms(p); al = math.radians(p["a"]); w = math.radians(p["w"])
    Tg = sum(v for k, v in Mr.items() if k in incl)*g; Ti = sum(v for k, v in J.items() if k in incl)*al
    return p["assist"]*(Tg+Ti+p["b_h"]*w), Tg, Ti
Mr, J = terms(base); MrT, JT = sum(Mr.values()), sum(J.values())
P("Mr terms", {k: round(v, 6) for k, v in Mr.items()}, "sum %.6f (pkg 1.050008)" % MrT)
P("J terms", {k: round(v, 6) for k, v in J.items()}, "sum %.6f (pkg 0.33314)" % JT)
n0, Tg0, Ti0 = need(base)
P("alpha %.4f rad/s^2 ; omega %.5f rad/s" % (math.radians(1000), math.radians(180)))
P("Tg %.4f Ti %.4f total %.4f need %.4f ; felt margin %.4f SF %.4f ; peak SF %.4f" % (Tg0, Ti0, Tg0+Ti0, n0, 8-n0, 8/n0, 10/n0))
th = np.radians(np.arange(5, 130.01, 1)); P("gravity max over 5-130: %.4f at %.0f deg" % ((MrT*g*np.sin(th)).max(), np.degrees(th[np.argmax(np.sin(th))])))
P("decomposition of need (x0.5): limb grav %.4f, pay grav %.4f, dev grav %.4f | limb inert %.4f, pay inert %.4f, dev inert %.4f, rotor inert %.4f" % tuple(
  0.5*x for x in (Mr["limb"]*g, Mr["pay"]*g, Mr["dev"]*g, J["limb"]*math.radians(1000), J["pay"]*math.radians(1000), J["dev"]*math.radians(1000), J["rotor"]*math.radians(1000))))
for lab, inc in (("no rotor (joint-output basis)", ("limb", "pay", "dev")), ("human only (limb+payload)", ("limb", "pay")), ("human + rotor-free device grav only", None)):
    if inc: v = need(base, inc)[0]; P("variant %-36s need %.4f -> felt margin %+.4f" % (lab, v, 8-v))
O["need"] = n0
P("hold 0.5*Mr*g %.4f ; Rev C cross 0.5(Tg+J_noRotorNoCarr*a) %.4f" % (0.5*MrT*g, 0.5*((MrT-0.007)*g+(JT-0.0045-0.001225)*math.radians(1000))))
# ---- old 4.838 reproduction (calc_SN5 minjerk 20->110 deg at 180 deg/s, 1 kHz, Mr/J with payload, carriage, rotor)
def mj(th0, D, w_pk, dt=1e-3):
    T = 1.875*D/w_pk; t = np.arange(0, T, dt); x = t/T
    s = 10*x**3-15*x**4+6*x**5; sd = (30*x**2-60*x**3+30*x**4)/T; sdd = (60*x-180*x**2+120*x**3)/T**2
    return T, (th0+D*s, D*sd, D*sdd), (th0+D-D*s, -D*sd, -D*sdd)
T, up, dn = mj(math.radians(20), math.radians(90), math.radians(180))
tc = [0.5*(JT*a_+MrT*g*np.sin(t_)) for (t_, w_, a_) in (up, dn)]
P("old minjerk: T %.4f s, peak accel %.1f deg/s^2, max|Tc| %.4f (old 4.838)" % (T, math.degrees(5.7735*math.radians(90)/T**2), max(np.abs(np.concatenate(tc)))))
# ---- realistic profile (hits 180 and 1000), starts every 1 deg, both directions
w_, a_ = math.radians(180), math.radians(1000); Tm = 5.7735*w_/(1.875*a_); D = w_*Tm/1.875
best, bth, bP = 0, 0, 0
for s0 in range(5, 131):
    if s0+math.degrees(D) > 130+1e-9: break
    T_, upp, dnn = mj(math.radians(s0), D, w_)
    for (t_, ww, aa) in (upp, dnn):
        Tc = 0.5*(JT*aa+MrT*g*np.sin(t_)); i = np.argmax(np.abs(Tc))
        if abs(Tc[i]) > best: best, bth = abs(Tc[i]), math.degrees(t_[i])
        bP = max(bP, (Tc*ww).max())
P("profile: D %.2f deg T %.4f s ; need %.4f at %.1f deg ; peak power %.2f W ; starts %d" % (math.degrees(D), Tm, best, bth, bP, s0-5))
P("power coincident %.2f W" % (n0*w_))
# ---- lever table, caps, limiters
klo, khi, sl, sh, cl, sp, mg = 1.0, 1.5862287, 5.147730, 5.689596, 6.304261, 1.2246683, 1.05
rb = sh/sl; P("band ratio %.4f" % rb)
for k in (0.4138, 0.6, 0.8, 1.0, 1.1, 1.2, 1.3, 1.4, 1.5, khi):
    P(" k %.4f joint need %.3f lim %s clamp %s felt slip-hi %.3f felt clamp %.3f fw cap %.3f speed %.1f" % (
      k, n0/k, sl >= n0/k, cl >= n0/k, sh*k, cl*k, 8/k, 180*k))
P("lim k_min %.4f clamp k_min %.4f ; slip-hi felt >8 above k %.4f ; static hold margin %.4f" % (n0/sl, n0/cl, 8/sh, sl-0.5*MrT*g))
lo = mg*n0/klo; hi = lo*rb; bd = lo*sp
P("required low %.3f hi %.3f back-driven %.3f ; fixed felt hi at khi %.3f bd %.3f" % (lo, hi, bd, hi*khi, bd*khi))
for cap in (8, 10):
    P(" cap %d: span allowed slip-hi only %.4f ; incl back-driven %.4f ; no 1.05 margin %.4f ; need max fixed (hi) %.3f (bd) %.3f ; klo_min %.4f" % (
      cap, cap/(mg*n0*rb), cap/(mg*n0*sp), cap/(n0*rb), cap/(mg*rb*khi), cap/(mg*sp*khi), khi/(cap/(mg*n0*rb))))
P("per-k felt hi %.3f bd %.3f" % (mg*n0*rb, mg*n0*sp))
for dk in (0.0471, 0.0706, 0.1009):
    P(" per-k set from measured k=1.0, true k=%.4f: felt slip-hi %.3f, back-driven %.3f (vs 10)" % (1+dk, mg*n0*rb*(1+dk), mg*n0*sp*(1+dk)))
P("guard k 0.9529: nj %.3f low %.3f fixed felt hi %.3f" % (n0/0.9529, mg*n0/0.9529, mg*n0/0.9529*rb*khi))
# ---- break-evens
def nd(**kw): q = dict(base); q.update(kw); return need(q)[0]
P("assist felt %.5f ; payload felt %.4f ; accel felt %.2f" % (8/(n0/0.5), brentq(lambda m: nd(m_pay=m)-8, 0, 5), brentq(lambda a: nd(a=a)-8, 100, 2000)))
P("assist fixed8 %.4f fixed10(bd) %.4f perk8 %.4f perk10(bd) %.4f ; payload fixed10 %.4f perk10 %.4f" % (
  8/(2*n0*mg*rb*khi)*1, 10/(2*n0*mg*sp*khi), 8/(2*n0*mg*rb), 10/(2*n0*mg*sp),
  brentq(lambda m: nd(m_pay=m)*mg*sp*khi-10, 0, 5), brentq(lambda m: nd(m_pay=m)*mg*sp-10, 0, 5)))
# ---- drive
eta = 0.9*0.95; N = 30; kt = 0.10; R0 = 0.6
Tj = n0/klo; Tm_pk = Tj/(N*eta)+5e-6*a_*khi*N; Tm_c = 0.5*MrT*g/klo/(N*eta)
wm = 180*khi*N/360*60; Rh = R0*(1+0.00393*(125-20)); I = Tm_pk/kt
wav = (18-I*Rh)/kt*60/(2*math.pi); der = math.sqrt((125-40)/(125-25))
P("Tm_pk %.4f (SF %.3f) Tm_cont %.4f derate %.4f cont SF %.3f ; motor rpm %.1f avail %.1f SF %.4f ; I %.3f R_hot %.4f" % (
  Tm_pk, 1/Tm_pk, Tm_c, der, 0.35*der/Tm_c, wm, wav, wav/wm, I, Rh))
P("rotor counted twice: in need 0.5*Jref*a = %.4f arm N*m and again in motor term J_rot*a_j*N" % (0.5*J["rotor"]*a_))
P("P_in %.2f ; P_m_spec %.2f ; stall at joint %.2f ; speed at SF1.2 %.2f deg/s" % (n0*w_/eta+I**2*Rh, n0*w_/eta*1.5, 1.0*N*eta, 180*(wav/wm)/1.2))
Kt_s = brentq(lambda K: (18-(Tm_pk/K)*Rh)/K*60/(2*math.pi) - 1.2*wm, 0.05, 0.1); P("Kt for speed SF 1.2: %.4f (I then %.2f A)" % (Kt_s, Tm_pk/Kt_s))
# ---- shaft
Tsh = max(10/klo, bd, cl)
for nm, Sy in (("steel 250", 250e6), ("Al 276 typical", 276e6), ("Al 6061-T6 min 241 (AA ASD T11.1 35 ksi)", 241.3e6)):
    ty = 0.577*Sy; d = (16*Tsh*3*2/(math.pi*ty))**(1/3); tau13 = 16*Tsh*2/(math.pi*0.013**3)
    P(" shaft %s: T %.3f d_req %.3f mm ; tau@13 %.2f MPa SF %.3f" % (nm, Tsh, d*1e3, tau13/1e6, ty/tau13))
P("proof 1.5xT %.3f" % (1.5*Tsh))
# ---- de Leva / anthropometry sweep (own sensitivity)
P("== own sensitivity (felt margin 8 - need)")
for lab, kw in (("de Leva male fa 1.62% COM .4574 L .2689, hand .61% (COM WJC+79%*86.2mm~0.068)", dict(f_fa=0.0162, com_fa=0.4574, L_fa=0.2689, f_h=0.0061, hand_off=0.068)),
                ("payload offset 0.10 m", dict(pay_off=0.10)), ("payload offset 0.06 m", dict(pay_off=0.06)),
                ("L_fa 0.25", dict(L_fa=0.25)), ("L_fa 0.29", dict(L_fa=0.29)), ("rg 0.28", dict(rg_fa=0.28)),
                ("com 0.40", dict(com_fa=0.40)), ("m_body 60", dict(m_body=60)), ("m_body 100", dict(m_body=100)),
                ("device 0.6 kg on forearm", dict(m_dev=0.6)), ("J_rot 0", dict(J_rot=0.0))):
    v = nd(**kw); P(" %-80s need %.4f margin %+.4f" % (lab, v, 8-v))
# ---- lever stack
s0 = d0 = 100.0; P("lever stack at s=d=100: %.4f ; at s=d=141.3 (stop): %.4f ; + sampling 0.0093 = %.4f vs 0.0471" % ((s0+3)/(d0-0.5)-1, (141.3+3)/(141.3-0.5)-1, (s0+3)/(d0-0.5)-1+0.0093))
P("cuff force at 10/8 N*m: 100 mm %.0f/%.0f N ; 141.3 mm %.1f/%.1f N ; 250 mm %.1f/%.1f N" % (100, 80, 10/0.1413, 8/0.1413, 40, 32))
P("arm-borne mass sum %.3f" % sum([0.15, 0.12, 0.15, 0.099, 0.099, 0.30, 0.10, 0.06, 0.05, 0.08, 0.05]))
P("hard stop angle WC %.4f RSS %.4f deg SF %.3f" % (math.degrees(0.1825/20), math.degrees(0.1143/20), 1/math.degrees(0.1825/20)))
```
