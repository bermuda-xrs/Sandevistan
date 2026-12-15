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
