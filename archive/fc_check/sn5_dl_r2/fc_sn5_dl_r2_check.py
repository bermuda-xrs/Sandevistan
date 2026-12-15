"""FC independent check, S-N5 daily-living Rev B, round 2 of 3. Own formulas from stated inputs (Rev C primitives,
package §0 A1-A26, de Leva 1996 Table 4 read from the primary PDF). No HE code imported. Written and run BEFORE HE scripts."""
import math, json, itertools
import numpy as np, pint
from scipy.optimize import brentq
u = pint.UnitRegistry(); Q = u.Quantity; g = 9.80665
O = {}
def P(*a): print(*a)
def rec(k, v): O[k] = float(v); return v
# ---------------- primitives (Rev C / package A1-A8) ----------------
base = dict(m_body=80.0, f_fa=0.016, f_h=0.006, L_fa=0.27, com_fa=0.430, rg_fa=0.303, hand_off=0.06, rg_h=0.0, L_h=0.0862,
            m_pay=2.0, pay_off=0.08, m_dev=0.30, r_dev=0.12, m_carr=0.04, s_mid=0.175, J_rot=5e-6, N=30,
            assist=0.5, w=180.0, a=1000.0, b_h=0.0)
DEFS = {"human-only": ("limb", "pay"), "without rotor": ("limb", "pay", "dev"), "device + rotor": ("limb", "pay", "dev", "rotor")}
def terms(p):
    mfa, mh = p["f_fa"]*p["m_body"], p["f_h"]*p["m_body"]
    rfa, rh, rp = p["com_fa"]*p["L_fa"], p["L_fa"]+p["hand_off"], p["L_fa"]+p["pay_off"]
    Mr = dict(limb=mfa*rfa+mh*rh, pay=p["m_pay"]*rp, dev=p["m_dev"]*p["r_dev"]+p["m_carr"]*p["s_mid"])
    J = dict(limb=mfa*(rfa**2+(p["rg_fa"]*p["L_fa"])**2)+mh*(rh**2+(p["rg_h"]*p["L_h"])**2), pay=p["m_pay"]*rp**2,
             dev=p["m_dev"]*p["r_dev"]**2+p["m_carr"]*p["s_mid"]**2, rotor=p["J_rot"]*p["N"]**2)
    return Mr, J
def need(p, incl=DEFS["device + rotor"]):
    Mr, J = terms(p)
    MrS = Q(sum(v for k, v in Mr.items() if k in incl), "kg*m"); JS = Q(sum(v for k, v in J.items() if k in incl), "kg*m^2")
    al = Q(p["a"], "deg/s^2").to("rad/s^2"); w = Q(p["w"], "deg/s").to("rad/s")
    Tg = (MrS*Q(g, "m/s^2")).to("N*m"); Ti = (JS*al/u.rad).to("N*m"); Tv = Q(p["b_h"], "N*m*s/rad")*w
    return (p["assist"]*(Tg+Ti+Tv)).m_as("N*m"), MrS.m, JS.m
def nd(incl=DEFS["device + rotor"], **kw): q = dict(base); q.update(kw); return need(q, incl)[0]
# ---------------- 1. three definitions ----------------
CAP, REF = 10.0, 8.0
klo, khi, sl, sh, cl, sp, mg = 1.0, 1.5862287, 5.147730, 5.689596, 6.304261, 1.2246683, 1.05
rb = sh/sl
def mj(th0, D, w_pk, dt=1e-3):
    T = 1.875*D/w_pk; t = np.arange(0, T, dt); x = t/T
    s = 10*x**3-15*x**4+6*x**5; sd = (30*x**2-60*x**3+30*x**4)/T; sdd = (60*x-180*x**2+120*x**3)/T**2
    return T, (th0+D*s, D*sd, D*sdd), (th0+D-D*s, -D*sd, -D*sdd)
def profile(MrT, JT, w_deg=180, a_deg=1000):
    w_, a_ = math.radians(w_deg), math.radians(a_deg); Tm = 5.7735*w_/(1.875*a_); D = w_*Tm/1.875
    best, bth, bP, n = 0, 0, 0, 0
    for s0 in range(5, 131):
        if s0+math.degrees(D) > 130+1e-9: break
        n += 1; _, upp, dnn = mj(math.radians(s0), D, w_)
        for (t_, ww, aa) in (upp, dnn):
            Tc = 0.5*(JT*aa+MrT*g*np.sin(t_)); i = np.argmax(np.abs(Tc))
            if abs(Tc[i]) > best: best, bth = abs(Tc[i]), math.degrees(t_[i])
            bP = max(bP, (Tc*ww).max())
    return best, bth, bP, n, math.degrees(D), Tm
P("== 1. need under three assist definitions")
for nm, inc in DEFS.items():
    n, MrS, JS = need(base, inc); pr = profile(MrS, JS)
    fh, fb = mg*n*rb, mg*n*sp
    P(" %-15s J %.5f Mr %.6f need %.4f | m10 %+.4f SF10 %.4f | m8 %+.4f SF8 %.4f | profile %.4f @%.1f deg (%d starts) | perk hi %.4f bd %.4f (bd<=10 %s)" % (
        nm, JS, MrS, n, CAP-n, CAP/n, REF-n, REF/n, pr[0], pr[1], pr[3], fh, fb, fb <= CAP))
    for k, v in (("need", n), ("m10", CAP-n), ("m8", REF-n), ("SF10", CAP/n), ("prof", pr[0]), ("perk_hi", fh), ("perk_bd", fb), ("J", JS), ("Mr", MrS)):
        rec("%s|%s" % (nm, k), v)
n0 = O["device + rotor|need"]; pr0 = profile(*need(base)[1:][::1])
P(" profile device+rotor: D %.2f deg T %.4f s P %.2f W ; power coincident %.2f W" % (pr0[4], pr0[5], pr0[2], n0*math.radians(180)))
rec("prof_P", pr0[2]); rec("P_coinc", n0*math.radians(180))
# ---------------- 2. anthropometry ----------------
P("== 2. anthropometry (de Leva 1996 Table 4 male, primary PDF: forearm EJC-WJC 268.9 mm, 1.62 %, CM 45.74 %, r_sag 27.6 %; hand WJC-MET3 86.2 mm, 0.61 %, CM 79.00 %, r_sag 62.8 %)")
dl_he = dict(f_fa=0.0162, com_fa=0.4574, rg_fa=0.276, f_h=0.0061)
dl_fcr1 = dict(f_fa=0.0162, com_fa=0.4574, L_fa=0.2689, f_h=0.0061, hand_off=0.068)
dl_full = dict(f_fa=0.0162, com_fa=0.4574, rg_fa=0.276, L_fa=0.2689, f_h=0.0061, hand_off=0.79*0.0862)
dl_full_hJ = dict(dl_full, rg_h=0.628, L_h=0.0862)
dl_HEsegs_L27 = dict(dl_he, hand_off=0.79*0.0862)
for lab, kw in (("HE de Leva (fractions+COM+rg; L 0.27, hand_off 0.06 kept)", dl_he), ("FC r1 de Leva (rg Winter 0.303 kept: FC r1 mixed basis)", dl_fcr1),
                ("full de Leva segs (L 0.2689, hand CM 0.79*86.2 mm, rg .276), hand point mass", dl_full),
                ("full de Leva + hand own inertia r_sag 62.8 %", dl_full_hJ), ("HE + hand CM 68.1 mm, L 0.27", dl_HEsegs_L27)):
    vals = [nd(inc, **kw) for inc in DEFS.values()]
    P(" %-78s HO %.4f WR %.4f DR %.4f" % (lab, *vals)); rec("dl|"+lab[:12], vals[2])
cases = {"base": {}, "deLeva(HE)": dl_he, "pay-2": dict(pay_off=0.06), "pay+2": dict(pay_off=0.10), "L-2": dict(L_fa=0.25), "L+2": dict(L_fa=0.29)}
for nm, inc in DEFS.items():
    v = {c: nd(inc, **kw) for c, kw in cases.items()}
    P(" %-15s " % nm + " ".join("%s %.4f" % (c, x) for c, x in v.items()) + " | spread %.4f-%.4f width %.4f worst m10 %+.4f" % (min(v.values()), max(v.values()), max(v.values())-min(v.values()), CAP-max(v.values())))
    rec(nm+"|spread_lo", min(v.values())); rec(nm+"|spread_hi", max(v.values())); rec(nm+"|m10_worst", CAP-max(v.values()))
P(" own extra: m_body 60/100: %.4f / %.4f ; device 0.6 kg %.4f" % (nd(m_body=60), nd(m_body=100), nd(m_dev=0.6)))
combo = [nd(**dict(pay_off=po, L_fa=L, m_body=mb)) for po, L, mb in itertools.product((0.06, 0.08, 0.10), (0.25, 0.27, 0.29), (60, 80, 100))]
P(" own combo (pay +-2cm x L +-2cm x m_body 60/80/100, joint): min %.4f max %.4f -> m10 %+.4f" % (min(combo), max(combo), CAP-max(combo)))
P(" own combo pay+2,L+2,m100 + deLeva: %.4f" % nd(pay_off=0.10, L_fa=0.29, m_body=100, **dl_he))
rec("combo_max", max(combo))
P(" own: worst combo per-k felt slip-hi %.3f bd %.3f" % (mg*max(combo)*rb, mg*max(combo)*sp))
# ---------------- 3. lever, spans, per-k ----------------
P("== 3. spans / per-k / firmware cap")
lo = mg*n0/klo; hi = lo*rb; bd = lo*sp
P(" low %.4f hi %.4f bd %.4f ; fixed felt hi@khi %.4f bd@khi %.4f ; span needed %.4f" % (lo, hi, bd, hi*khi, bd*khi, khi/klo))
for cap in (REF, CAP):
    a1, a2 = cap/(mg*n0*rb), cap/(mg*n0*sp)
    P(" cap %g: allowed slip-hi %.4f bd %.4f ; klo_min hi %.4f bd %.4f ; need_max fixed %.4f" % (cap, a1, a2, khi/a1, khi/a2, cap/(mg*rb*khi)))
    rec("span_hi_%g" % cap, a1); rec("span_bd_%g" % cap, a2)
fh = mg*n0*rb; dkr = CAP/fh-1
P(" perk felt hi %.4f ; allowed dk/k %.4f ; dk at k=1 %.4f at khi %.4f ; dk .0706 -> k1 %.4f khi %.4f ; ref8 rel %.4f" % (
  fh, dkr, dkr*1, dkr*khi, fh*1.0706, fh*(khi+0.0706)/khi, REF/fh-1))
rec("dk_rel", dkr); rec("dk_khi", dkr*khi); rec("felt_dk0706", fh*1.0706)
P(" perk bd at k_hi joint %.4f vs T3 criterion 6.304 joint (existing clamp) -> T3 per-k would %s" % (bd/khi, "FAIL" if bd/khi > cl else "pass"))
rec("perk_bd_joint_khi", bd/khi)
P(" fw crossover 10/clamp %.4f ; 8/clamp %.4f ; clamp*khi %.6f (tautology: clamp defined = 10/khi)" % (CAP/cl, REF/cl, cl*khi))
for (s, d, lab) in ((100, 100, "s=d=100 k1"), (141.3, 141.3, "s=141.3 k1"), (141.3, 141.3/khi, "s=141.3 khi"), (100, 100/khi, "s=100 khi")):
    k = s/d; P(" lever WC %-12s k %.4f dk %.4f rel %.4f" % (lab, k, (s+3)/(d-0.5)-k, ((s+3)/(d-0.5)-k)/k))
P(" lever RSS s=d=100: %.4f" % math.hypot(3/100, 100*0.5/100**2))
# ---------------- 4. shaft (pint) ----------------
P("== 4. shaft torsion, SF 3, Kts 2, tau_y = 0.577 Sy")
Tsh = max(CAP/klo, bd, cl); rec("Tsh", Tsh)
def shaft(T, Sy, d=13):
    T = Q(T, "N*m"); ty = 0.577*Q(Sy, "MPa"); dreq = ((16*T*3*2/(math.pi*ty))**(1/3)).to("mm")
    tau = (16*T*2/(math.pi*Q(d, "mm")**3)).to("MPa"); return dreq.m, tau.m, (ty/tau).m_as("")
for nm, Sy in (("steel 250 (unsourced)", 250), ("Al 241 (HE)", 241), ("Al 241.3 (35 ksi exact)", 35*6.894757), ("Al 276 typ", 276)):
    dr, t13, sf13 = shaft(Tsh, Sy); _, t14, sf14 = shaft(Tsh, Sy, 14)
    P(" %-24s T %.4f d_req %.4f mm tau13 %.2f SF13 %.4f tau14 %.2f SF14 %.4f" % (nm, Tsh, dr, t13, sf13, t14, sf14))
    rec("sh|%s|dreq" % nm[:9], dr); rec("sh|%s|SF13" % nm[:9], sf13)
Sy_be = brentq(lambda S: shaft(Tsh, S)[2]-3, 100, 400); P(" steel Sy break-even at d13: %.3f MPa" % Sy_be); rec("Sy_be", Sy_be)
for T in (CAP, mg*O["human-only|need"]*sp, mg*O["without rotor|need"]*sp):
    P(" Al 241 at T=%.4f (governs: max(10/klo, bd)) -> SF13 %.4f" % (max(T, CAP), shaft(max(T, CAP), 241)[2]))
P(" Al 241 at T=10 exactly SF13 %.4f ; Al Sy needed at d13 with T=10: %.2f MPa" % (shaft(10, 241)[2], brentq(lambda S: shaft(10, S)[2]-3, 100, 400)))
P(" proof 1.5xT %.4f" % (1.5*Tsh))
# ---------------- 5. drive ----------------
P("== 5. drive")
eta = 0.9*0.95; N = 30; kt = 0.10; R0 = 0.6; a_ = math.radians(1000)
Tj = n0/klo; Tm_pk = Tj/(N*eta)+5e-6*a_*khi*N; Tm_c = 0.5*need(base)[1]*g/klo/(N*eta)
wm = 180*khi*N/360*60; Rh = R0*(1+0.00393*(125-20)); I = Tm_pk/kt
wav = (18-I*Rh)/kt*60/(2*math.pi); der = math.sqrt((125-40)/(125-25))
P(" Tm_pk %.4f SF %.3f ; Tm_c %.4f cont SF %.3f ; rpm %.1f avail %.1f SF %.4f ; stall joint %.2f ; planetary rating hi/(N_cap eta_cap) %.3f" % (
  Tm_pk, 1/Tm_pk, Tm_c, 0.35*der/Tm_c, wm, wav, wav/wm, 1.0*N*eta, hi/(5*0.95)))
rec("spd_SF", wav/wm); rec("Tm_SF", 1/Tm_pk)
# ---------------- 6. break-evens ----------------
P("== 6. break-evens")
P(" assist need<=10 %.4f ; payload %.4f ; accel %.1f ; assist need<=8 %.4f payload %.4f accel %.2f" % (
  CAP/(n0/0.5), brentq(lambda m: nd(m_pay=m)-CAP, 0, 6), brentq(lambda a: nd(a=a)-CAP, 100, 4000),
  REF/(n0/0.5), brentq(lambda m: nd(m_pay=m)-REF, 0, 6), brentq(lambda a: nd(a=a)-REF, 100, 4000)))
P(" fixed10(bd) assist %.4f payload %.4f ; perk10(bd) assist %.4f payload %.4f" % (
  CAP/(2*n0*mg*sp*khi), brentq(lambda m: nd(m_pay=m)*mg*sp*khi-CAP, 0, 5), CAP/(2*n0*mg*sp), brentq(lambda m: nd(m_pay=m)*mg*sp-CAP, 0, 5)))
P(" b_h 0.5: need %.4f perk hi %.4f" % (nd(b_h=0.5), mg*nd(b_h=0.5)*rb))
# ---------------- 7. cuff ----------------
P("== 7. cuff force / pressure (A_eff = 0.15 m x 2 x 0.040 m x f)")
A = Q(0.15, "m")*2*Q(0.040, "m")
for T in (CAP, REF, n0):
    F1, F2 = Q(T, "N*m")/Q(100, "mm"), Q(T, "N*m")/Q(141.3, "mm")
    P(" T %.3f: F100 %.1f N F141.3 %.1f N ; p(0.5) %.1f / %.1f kPa" % (T, F1.m_as("N"), F2.m_as("N"), (F1/(A*0.5)).m_as("kPa"), (F2/(A*0.5)).m_as("kPa")))
for f in (0.25, 0.5, 1.0):
    P(" f %.2f: p10 %.1f / %.1f kPa" % (f, (Q(100, "N")/(A*f)).m_as("kPa"), (Q(10/0.1413, "N")/(A*f)).m_as("kPa")))
P(" A_proj %.1f cm^2 A_eff(0.5) %.1f cm^2" % (A.m_as("cm^2"), (A*0.5).m_as("cm^2")))
# ---------------- 8. other carried ----------------
P("== 8. carried: mass sum %.3f ; hard stop WC %.4f RSS %.4f SF %.3f ; static hold 0.5*Mr*g %.4f vs low slip %.6f -> %.4f" % (
  sum([0.15, 0.12, 0.15, 0.099, 0.099, 0.30, 0.10, 0.06, 0.05, 0.08, 0.05]), math.degrees(0.1825/20), math.degrees(0.1143/20),
  1/math.degrees(0.1825/20), 0.5*need(base)[1]*g, sl, sl-0.5*need(base)[1]*g))
P("old need ratio %.4f (8.0557/4.838)" % (n0/4.838))
# ---------------- 9. own 20-check recount ----------------
P("== 9. own check recount vs governing 10 N*m (HE's 20 definitions, my numbers)")
hold = 0.5*need(base)[1]*g
C = {"need<=10": n0 <= CAP, "lim low>=need k1": sl >= n0, "clamp>=need k1": cl >= n0, "lim low>=hold": sl >= hold,
     "lim hi*khi<=10": sh*khi <= CAP, "clamp*khi<=10": cl*khi <= CAP+1e-9, "fixed hi*khi<=10": hi*khi <= CAP, "fixed bd*khi<=10": bd*khi <= CAP,
     "perk hi<=10": fh <= CAP, "perk bd<=10": mg*n0*sp <= CAP, "lever stack<=guard": (103/99.5-1) <= 0.0471, "motor pk SF>=1.5": 1/Tm_pk >= 1.5,
     "speed SF>=1.2": wav/wm >= 1.2, "cont SF>=1.5": 0.35*der/Tm_c >= 1.5, "stall>hi": N*eta > hi, "steel SF>=3": shaft(Tsh, 250)[2] >= 3,
     "Al241 SF>=3": shaft(Tsh, 241)[2] >= 3, "clearance>=10 (carried 31.79)": 31.79 >= 10, "hard stop<=1": math.degrees(0.1825/20) <= 1, "mass<=1.5": 1.258 <= 1.5}
P(" pass %d of %d ; fails: %s" % (sum(C.values()), len(C), [k for k, v in C.items() if not v]))
rec("n_pass", sum(C.values())); rec("n_chk", len(C))
C8 = {"need<=8": n0 <= REF, "lim hi*khi<=8": sh*khi <= REF, "fixed hi*khi<=8": hi*khi <= REF, "perk hi<=8": fh <= REF}
P(" reference 8: pass %d of %d" % (sum(C8.values()), len(C8)))
json.dump(O, open("/workspace/fc_check/sn5_dl_r2/fc_r2_out.json", "w"), indent=1)
