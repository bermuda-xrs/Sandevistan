"""FC independent check, Default k proposal Rev A (HE), round 1. Written from the stated formulas and RevU text,
not from HE's code. pint for units; numpy/scipy. Run: python3 fc_defk_check.py > fc_defk_check_output.txt"""
import math, json
import numpy as np, pint
from scipy.optimize import brentq
from scipy.integrate import solve_ivp
u = pint.UnitRegistry(); Q = u.Quantity; g = Q(9.80665, "m/s^2")
P_ = print
# ---------------- RevU inputs (SN5_BenchC_rules_RevU.md; benchC_rules_out.json) ----------------
KHI = 1.5862286754583168; KLO = 0.4137713245416833          # RevU L503 "k_lo 0.4138 to k_hi 1.5862"; L192 k = T_arm/T_joint
NEED = 4.838036096752376; SLIP = 5.147729527785076          # joint side (RevU L206, L215)
CLAMP = 6.304261267443454; ARM_OP = 8.0; ARM_HARD = 10.0    # 8: calc_SN5 L15 "at the arm"; 10: RevU L206 arm limit
J0 = 0.3331372702080001; G0 = 10.297060953199999            # B-A15 arm (BA15_testplan_out.json)
P_("="*78); P_("0. Lever: arm torque = k * joint torque (RevU L192, L384). k range", KLO, "-", KHI, "; k_lo + k_hi =", round(KLO+KHI, 12))
P_(f"  10 N*m arm / k_hi = {10/KHI:.4f} joint (RevU L206 T_cl_lim 6.304) ; need*k_hi = {NEED*KHI:.4f} arm (HE's 7.67, not in RevU)")
P_(f"  slip 5.148 joint * k_hi = {SLIP*KHI:.3f} arm ; 8 arm / k_hi = {8/KHI:.3f} joint")
# ---------------- A. anthropometry: elbow gravity torque, forearm horizontal ----------------
P_("="*78); P_("A. Elbow gravity torque (forearm horizontal), 80 kg body")
def tq(m, r): return (m*g*r).to("N*m").m
M = Q(80, "kg")
# Winter Table 4.1: forearm 0.016 M, COM 0.430 prox; hand 0.006 M, COM 0.506 of wrist-knuckle II
for Lfa, Lh in [(0.27, 0.0), (0.27, 0.06*2/1.012)]:
    pass
Lfa = Q(0.27, "m")
W_fa = tq(0.016*M, 0.430*Lfa)
for hand_len in (0.10, 0.1186, 0.13):                          # wrist->knuckle II length (m), assumption
    W_h = tq(0.006*M, Lfa + 0.506*Q(hand_len, "m"))
    P_(f"  Winter: forearm {W_fa:.3f} + hand(wrist-knuckle {hand_len} m) {W_h:.3f} = {W_fa+W_h:.3f} N*m")
W_h_HE = tq(0.006*M, Lfa + Q(0.06, "m")); W_fah = W_fa + W_h_HE
P_(f"  Winter as HE (hand COM 0.06 m past wrist): {W_fah:.3f} N*m")
# de Leva 1996 Table 4 male: forearm EJC-WJC 268.9 mm, 1.62 %, COM 45.74 %; hand WJC-MET3 86.2 mm, 0.61 %, COM 79.00 %
D_fa = tq(0.0162*M, 0.4574*Q(268.9, "mm")); D_h = tq(0.0061*M, Q(268.9 + 0.79*86.2, "mm"))
P_(f"  de Leva male (73 kg/1.741 m lengths, 80 kg mass): forearm {D_fa:.3f} + hand {D_h:.3f} = {D_fa+D_h:.3f} N*m")
for H in (1.70, 1.80):
    s = H/1.741; P_(f"   de Leva lengths scaled to H {H}: {tq(0.0162*M,0.4574*Q(268.9*s,'mm'))+tq(0.0061*M,Q((268.9+0.79*86.2)*s,'mm')):.3f}")
cup = Q(0.5, "kg")
for r in (0.33, 0.337, 0.35):
    P_(f"  cup 0.5 kg at {r} m: {tq(cup, Q(r,'m')):.3f}")
L1 = W_fah + tq(cup, Q(0.35, "m")); L1_dl = D_fa + D_h + tq(cup, Q(0.337, "m"))
P_(f"  1x load: Winter/HE {L1:.3f} ; de Leva + cup at hand COM {L1_dl:.3f} ; N3 range 4.35-4.81")
P_(f"  -> elbow (anatomical) torque, i.e. RevU 'arm' side. Innovator x1.5862 'to arm' double counts; on k=1 joint=arm.")
# ---------------- B. share law ----------------
P_("="*78); P_("B. Proportional law tau_a = k*a*tau_h_hat, tau_h + tau_a = L -> share = ka/(1+ka)")
def sh(k, a): x = k*a; return x/(1+x)
def kfor(s, a): return s/(a*(1-s))
def afor(s, k): return s/(k*(1-s))
P_(f"  share k1 a1 {sh(1,1):.3f}; k1 a1.4 {sh(1,1.4):.4f}; k1 a1.2 {sh(1,1.2):.4f}")
P_(f"  k for 0.5 @a1.4 {kfor(.5,1.4):.4f}; k for 0.45 @a1.4 {kfor(.45,1.4):.4f}; floor->0.58; share 0.58 a1 {sh(.58,1):.4f} a1.4 {sh(.58,1.4):.4f}")
P_(f"  margin left {0.5-sh(.58,1.4):.4f}; a where 0.58 hits 0.5 {afor(.5,.58):.4f}, hits 0.45 {afor(.45,.58):.4f}")
P_(f"  k 0.71 a1.4 {sh(.71,1.4):.4f}; k 0.50 a1.4 {sh(.5,1.4):.4f}; k for 0.40 @a1.4 {kfor(.4,1.4):.4f}, with margin (0.35) {kfor(.35,1.4):.4f}")
P_(f"  a 1.8 share {sh(.58,1.8):.4f}; a1.6 k at 0.5 {kfor(.5,1.6):.4f}, at 0.45 {kfor(.45,1.6):.4f}; bound for k 0.71 to hold 0.45: a<= {afor(.45,.71):.4f}")
P_("  a sweep 0.5-2.0, k 0.58 / k 1:")
for a in (0.5, 0.6, 0.8, 1.0, 1.2, 1.4, 1.6, 1.8, 2.0):
    P_(f"   a {a:.1f}: share {sh(.58,a):.3f} / {sh(1,a):.3f}")
P_(f"  low-gain usefulness: a 0.6, k 0.58 share {sh(.58,.6):.3f} (user keeps {1-sh(.58,.6):.3f}); k1 {sh(1,.6):.3f}")
P_("  table (L = m*L1, arm side), tau_a = share*L:")
for m in (0.5, 0.75, 1.0, 1.25, 1.5, 2.0):
    L = m*L1
    P_(f"   {m}x L {L:.3f}: " + " | ".join(f"k{k} a{a}: {sh(k,a):.3f} ({sh(k,a)*L:.3f})" for a in (1.0, 1.4) for k in (1.0, .71, .58, .5)))
cap_arm_HE = NEED*KHI
P_(f"  HE cap bite mult (cap 7.67 arm): a1 {cap_arm_HE/(sh(.58,1)*L1):.3f}x, a1.4 {cap_arm_HE/(sh(.58,1.4)*L1):.3f}x; L {cap_arm_HE/sh(.58,1):.2f}/{cap_arm_HE/sh(.58,1.4):.2f}")
P_(f"  N3 high 4.81 cup, a1.4: {cap_arm_HE/(sh(.58,1.4)*4.813):.3f}x")
# ---------------- C. limit checks at the RevU lever range ----------------
P_("="*78); P_("C. Limits, no probe, 2x load, k=0.58 (arm assist -> joint = arm/k_lever)")
for a in (1.0, 1.4):
    ta = sh(.58, a)*2*L1
    for kl, nm in ((KHI, "k_hi"), (1.0, "k=1 aligned"), (KLO, "k_lo")):
        tj = ta/kl
        P_(f"  a {a}: arm {ta:.3f} (8 arm {'OK' if ta<=8 else 'OVER'}) | {nm}: joint {tj:.3f} need {'OK' if tj<=NEED else 'OVER'} slip {'OK' if tj<=SLIP else 'OVER'} clamp {'OK' if tj<=CLAMP else 'OVER'}")
P_("  first saturation of the joint envelope 4.838 (load multiple of L1):")
for a in (1.0, 1.4):
    for kl, nm in ((KHI, "k_hi"), (1.0, "k=1"), (KLO, "k_lo")):
        P_(f"   a {a} {nm}: {NEED*kl/(sh(.58,a)*L1):.3f}x")
P_("  If firmware does NOT divide by the lever (commands T_j = k*a*tau_h): kappa_eff = k*a*k_lever")
for kl in (KLO, 1.0, KHI):
    P_(f"   k_lever {kl:.4f}: share a1 {sh(.58*kl,1):.3f}, a1.4 {sh(.58*kl,1.4):.3f}")
P_(f"   k needed for share 0.45 at a1.4 and k_hi: {kfor(.45,1.4*KHI):.4f}")
# ---------------- D. probe overlay ----------------
P_("="*78); P_("D. k=0.58 + probe. Open-loop peak assist = share*L + D, D = 0.2*tau_h0 (Innovator rule) or 0.46 fixed")
def peak(k, a, L, D=None):
    kap = k*a; th0 = L/(1+kap); Dv = 0.2*th0 if D is None else D
    return kap/(1+kap)*L + Dv, Dv
P_(" D1. N3-addendum model, reproduced (L0 4.6 taken as joint, kappa = k, arm = joint*k_hi):")
for k in (0.5, 0.58, 0.75, 1.0):
    pk, Dv = peak(k, 1.0, 2*4.6); P_(f"   k {k}: probe {Dv:.3f}, peak {pk:.3f} joint / {pk*KHI:.2f} arm")
P_(" D2. Same model, a = 1 and 1.4, loads 0.5-2x, L0 4.6 / HE 4.727 / N3 high 4.813:")
for L0 in (4.6, L1, 4.813):
    for a in (1.0, 1.4):
        row = []
        for m in (0.5, 1, 1.5, 2):
            pk, Dv = peak(.58, a, m*L0); pf, _ = peak(.58, a, m*L0, 0.46)
            row.append(f"{m}x {pk:.3f}/{pk*KHI:.2f} (fix {pf:.3f})")
        P_(f"   L0 {L0:.3f} a {a}: " + "; ".join(row))
P_(" D3. Verified reading: L elbow (arm) torque; peak is arm torque; joint = peak/k_lever; felt arm = peak")
res = {}
for L0 in (L1, 4.813):
    for a in (1.0, 1.4):
        for m in (0.5, 1.0, 1.5, 2.0):
            pk, Dv = peak(.58, a, m*L0); pf, _ = peak(.58, a, m*L0, 0.46)
            s = f"   L0 {L0:.3f} a {a} {m}x: probe {Dv:.3f}; peak arm {pk:.3f} (fixed {pf:.3f}) 8arm {'OK' if max(pk,pf)<=8 else 'OVER'}"
            for kl, nm in ((KHI, "k_hi"), (1.0, "k1"), (KLO, "k_lo")):
                tj = max(pk, pf)/kl; s += f" | {nm} j {pk/kl:.3f}/{pf/kl:.3f} {'OK' if tj<=NEED else ('>need' if tj<=SLIP else '>SLIP')}"
            P_(s); res[(round(L0,3), a, m)] = pk
P_(" D4. Exact k at which each limit is first crossed at 2x load (probe rule 0.2 tau_h; fixed 0.46):")
def kcross(lim, a, L, D=None):
    f = lambda k: peak(k, a, L, D)[0] - lim
    if f(1e-6) > 0: return 0.0
    if f(50) < 0: return math.inf
    return brentq(f, 1e-6, 50, xtol=1e-10)
for lab, L0, conv in (("N3-addendum model L0 4.6 (L as joint)", 4.6, "joint"), ("N3-addendum model L0 4.813", 4.813, "joint"),
                      ("verified, HE L1", L1, "arm"), ("verified, N3 high 4.813", 4.813, "arm")):
    for a in (1.0, 1.4):
        out = []
        for D, dn in ((None, "rule"), (0.46, "fix")):
            if conv == "joint":
                lims = [("4.838j", NEED), ("5.148j", SLIP), ("8arm", 8/KHI)]
            else:
                lims = [(f"4.838j@{nm}", NEED*kl) for kl, nm in ((KHI,"khi"),(1.0,"k1"),(KLO,"klo"))] + \
                       [(f"5.148j@{nm}", SLIP*kl) for kl, nm in ((KHI,"khi"),(1.0,"k1"),(KLO,"klo"))] + [("8arm", 8.0)]
            out.append(dn + ": " + ", ".join(f"{n} {kcross(v, a, 2*L0, D):.3f}" for n, v in lims))
        P_(f"   {lab}, a {a}: " + " || ".join(out))
# ---------------- E. nonlinear EMG-torque map: share vs load ----------------
P_("="*78); P_("E. Share vs load under a curved EMG map / rest offset (decoder linear, calibrated at 1x anchor), k 0.58")
def share_nl(k, a, L, c=0.0, b=0.0, th_anchor=1.0):
    # decoded torque d = (tau_h + c*tau_h^2 + b)/(1 + c*th_anchor + b/th_anchor): equals tau_h at the anchor
    norm = 1 + c*th_anchor + b/th_anchor
    f = lambda th: th + k*a*(th + c*th**2 + b)/norm - L
    th = brentq(f, 0, L); return (L-th)/L
for a in (1.0, 1.4):
    th_a = L1/(1+.58*a)
    for lab, c, b in (("linear", 0, 0), ("quad c*th_anchor 0.25", .25/th_a, 0), ("quad 0.5", .5/th_a, 0), ("offset 12.8%", 0, .128*th_a), ("offset 20%", 0, .2*th_a)):
        P_(f"  a {a} {lab:22s}: " + ", ".join(f"{m}x {share_nl(.58, a, m*L1, c, b, th_a):.3f}" for m in (0.5, 1, 2)))
# ---------------- F. B-A15 drop, own integration ----------------
P_("="*78); P_("F. B-A15 drop (RevU L384 EOM, J th'' = k T + T_h - G sin th), e-stop rate 21, STO 148 ms, t_det 0, k_hi")
def drop(T0, Th, k=KHI, r=21.0, sto=0.148, tend=0.4):
    def T(t): return 0.0 if t >= sto else max(T0 - r*t, 0.0)
    bps = sorted({0, sto, min(T0/r, tend), tend}); y = [math.pi/2, 0]; segs = []
    for a_, b_ in zip(bps[:-1], bps[1:]):
        if b_ <= a_: continue
        s = solve_ivp(lambda t, x: [x[1], (k*T(t) + Th - G0*math.sin(x[0]))/J0], (a_, b_), y, method="DOP853", rtol=1e-11, atol=1e-12, dense_output=True)
        segs.append(s); y = s.y[:, -1]
    def d(t): s = next(s for s in segs if s.t[0] <= t <= s.t[-1]+1e-15); return math.degrees(math.pi/2 - s.sol(t)[0])
    t10 = brentq(lambda t: d(t)-10, 1e-6, tend); return d(0.2), t10*1000
for lab, T0, Th in (("clamp, modelled hold", CLAMP, G0 - KHI*CLAMP), ("clamp, relaxed hold 0", CLAMP, 0.0),
                    ("op k1 a1.4", sh(1,1.4)*G0/KHI, G0 - sh(1,1.4)*G0), ("op k0.58 a1.4", sh(.58,1.4)*G0/KHI, G0 - sh(.58,1.4)*G0),
                    ("op k0.58 a1", sh(.58,1)*G0/KHI, G0 - sh(.58,1)*G0)):
    d2, t10 = drop(T0, Th); P_(f"  {lab:22s}: T0 {T0:.3f} hold {Th:.3f} drop200 {d2:.3f} deg t10 {t10:.2f} ms margin {t10-200:.2f}")
d2, t10 = drop(sh(.58,1.4)*G0, G0 - sh(.58,1.4)*G0, k=1.0); P_(f"  op k0.58 a1.4 at k_lever 1 (T0 = arm assist): drop200 {d2:.3f} t10 {t10:.2f}")
