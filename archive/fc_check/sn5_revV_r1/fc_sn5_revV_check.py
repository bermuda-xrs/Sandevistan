"""FC independent check, S-N5 Rev V round 1. Own formulas; inputs from Rev U / default-k Rev B JSON copies in src_he/.
No HE Rev V code imported."""
import json, math
import numpy as np, pint
from scipy.optimize import brentq
u = pint.UnitRegistry(); Q = u.Quantity
SRC = "/workspace/fc_check/sn5_revV_r1/src_he/"
RU = json.load(open(SRC+"benchC_rules_out.json")); RB = json.load(open(SRC+"default_k_out.json"))
I = RB["inputs"]
def P(*a): print(*a)
N = Q(I["T_need"], "N*m"); TS = Q(I["T_slip_lo"], "N*m"); TC = Q(I["T_clamp"], "N*m")
KHI = I["k_hi"]; P("inputs need %.6f slip %.6f clamp %.6f k_hi %.6f" % (N.m, TS.m, TC.m, KHI))
P("== 3a")
for k in (1.0, 1.266, KHI):
    nj = N/k
    P("k %.4f Nj %.4f lim %.4f (%.1f%%) clamp %.4f (%.1f%%) arm lim %.4f arm cl %.4f (to10 %.4f)" % (
        k, nj.m, (TS-nj).m, 100*(TS/nj-1).m, (TC-nj).m, 100*(TC/nj-1).m, (TS*k).m, (TC*k).m, 10-(TC*k).m))
P("min lever limiter %.4f clamp %.4f ; arm slip>8 above k %.4f" % ((N/TS).m, (N/TC).m, 8/TS.m))
kg = np.linspace(1, KHI, 1001); P("grid min lim margin %.4f clamp %.4f, max clamp arm %.4f" % ((TS.m-N.m/kg).min(), (TC.m-N.m/kg).min(), (TC.m*kg).max()))
P("== 3b probe (k_def 0.51)")
kd = 0.51; slip = TS.m
def sh(a): x = kd*a; return x/(1+x)
def peak(L, a, frac=0.2, fixed=None):
    s = sh(a); ta = s*L; return ta + (fixed if fixed is not None else frac*(L-ta))
Lp, L3 = I["L_ref"], I["L_N3_hi_exact"]
for nm, L1 in (("pkg", Lp), ("N3", L3)):
    for m in (1, 2):
        for a in (1.0, 1.4):
            for pr in ("frac", "fixed"):
                pk = peak(m*L1, a, fixed=0.46 if pr == "fixed" else None)
                P("%s %dx a%.1f %-5s share %.3f arm %.4f joint %.3f/%.3f/%.3f margin %.4f minlev %.4f" % (
                    nm, m, a, pr, sh(a), pk, pk, pk/1.266, pk/KHI, slip-pk, pk/slip))
P("== flips (N3 high 2x a1.4 frac at k=1)")
fa = brentq(lambda a: peak(2*L3, a)-slip, 1, 3); P("a flip %.4f" % fa)
P("load mult flip %.4f" % brentq(lambda m: peak(m*L3, 1.4)-slip, 1, 3))
P("1x load flip %.4f" % brentq(lambda L: peak(2*L, 1.4)-slip, 3, 6))
P("probe frac flip %.4f" % brentq(lambda f: peak(2*L3, 1.4, frac=f)-slip, 0, 1))
P("fixed probe flip %.4f" % brentq(lambda D: peak(2*L3, 1.4, fixed=D)-slip, 0, 3))
L1f = brentq(lambda L: peak(2*L, 1.4)-slip, 3, 6)
P("body mass flip %.3f kg (L = G_fah*m/80 + G_cup)" % (80*(L1f-I["G_cup"])/I["G_fah"]))
for a in (1.5, 2.0): P("a %.1f minlev %.4f" % (a, peak(2*L3, a)/slip))
P("2.5x minlev %.4f ; probe .25 minlev %.4f ; 90kg minlev %.4f" % (peak(2.5*L3, 1.4)/slip, peak(2*L3, 1.4, 0.25)/slip,
  peak(2*(I["G_fah"]*90/80+I["G_cup"]), 1.4)/slip))
P("need +10%% minlev %.4f ; slip -10%% minlev %.4f ; need flip %+.2f%% ; slip flip %+.2f%%" % (1.1*N.m/slip, N.m/(0.9*slip), 100*(slip/N.m-1), 100*(N.m/slip-1)))
LdL = 4.828  # FC r1 de Leva 1996 male + 0.5 kg cup 1x load (defk_r1 fc output)
P("de Leva+cup 1x load 4.828: peak %.4f vs slip %.4f -> minlev %.4f" % (peak(2*LdL, 1.4), slip, peak(2*LdL, 1.4)/slip))
P("== 3c s_min")
sp, F = I["spread"], 70.0
for k in (1, 1.266, KHI):
    c = N.m/k*sp*KHI/F*1000; P("k %.4f cons %.2f /0.95 %.2f ; selfcons %.2f /0.95 %.2f" % (k, c, c/0.95, N.m*sp/F*1000, N.m*sp/F*1000/0.95))
stop = RU["revD"]["stop_mm"]; c1 = N.m*sp*KHI/F*1000
P("stop %.4f; margin cons k1 %.4f mm; over selfcons %.2f; tol flip cons %.4f selfcons %.4f; at .94 %.2f / %.2f" % (
  stop, stop-c1/0.95, stop-N.m*sp/F*1000/0.95, c1/stop, N.m*sp/F*1000/stop, c1/0.94, N.m*sp/F*1000/0.94))
P("== 3d")
for g in RU["revB"]["geom_sens"]:
    if not g["fwd_PASS"]: P("L207 fL %.2f fh %.2f fwd %.4f -> fail k<%.4f; margins k1/1.266/khi %+.1f/%+.1f/%+.1f %%" % (
        g["fL"], g["fh"], g["fwd_min"], N.m/g["fwd_min"], *[100*(g["fwd_min"]/(N.m/k)-1) for k in (1, 1.266, KHI)]))
P("L208 s122 %.4f s100 %.4f" % (N.m/RU["revB"]["cons_s122_fwd_min"], N.m/RU["revB"]["cons_s100_fwd_min"]))
pl = RU["revB"]["placement"]
for kk, v in pl.items(): P("L212 %s Tcl_needed %.4f -> min lever %.4f" % (kk, v["T_cl_needed"], v["T_cl_needed"]/TC.m))
E = RU["revD"]["E"]; P("L241 E margin k1/1.266/khi %.4f %.4f %.4f" % tuple(E["act_min"]-N.m/k for k in (1, 1.266, KHI)))
fw = RU["revF"]["fwd_at_I_from_clamp"]; P("L378 short below k %.4f / %.4f" % (N.m/fw[0], N.m/fw[2]))
G = I["G_design"]; P("B9 0.5G %.5f vs slip %.5f diff %.5f" % (G/2, slip, G/2-slip))
P("== 3e/3f/3g measurement")
ds, dd, db = 3.0, 0.5, RU["revD"]["d_min_all_mm"]
gwc = (ds+dd)/db; grss = math.hypot(ds, dd)/db; ghi = (ds+KHI*dd)/db
P("d_basis %.3f GBwc %.5f rss %.5f GBhi %.5f" % (db, gwc, grss, ghi))
L_ = RB["inputs"]["L_link_mm"]; hB = 54.0
P("L_link %.3f hB %.1f; physical d_min over 100mm disc %.3f" % (L_, hB, math.sqrt(L_**2-(hB+100)**2)))
def kfun(e, psi):
    ey = e*np.sin(psi); d = np.sqrt(L_**2-(hB-ey)**2); s = e*np.cos(psi)+d; return s/d, s, d
# max |k''| analytic-numeric over disc
psi = np.radians(np.arange(0, 360, 0.05))
def kpp_max(emax):
    best = 0
    for e in np.linspace(0, emax, 201):
        k, _, _ = kfun(e, psi); h = psi[1]-psi[0]
        kpp = (np.roll(k, -1)-2*k+np.roll(k, 1))/h**2; best = max(best, np.abs(kpp).max())
    return best
ecap = RU["revD"]["e_cap_no_stop_mm"]
M100, Mcap = kpp_max(100.0), kpp_max(ecap); P("max|k''| e<=100 %.4f ; e<=%.2f %.4f" % (M100, ecap, Mcap))
gs = M100*math.radians(14)**2/8; P("GB_samp %.5f ; with cap value %.5f" % (gs, Mcap*math.radians(14)**2/8))
klo = 1+gwc+gs; khiacc = KHI-ghi-gs; P("k_acc lo %.5f hi %.5f ; GB_tot %.5f ; k_fw at 1.045 %.4f cap %.4f ; at 1.266 %.4f cap %.3f" % (
   klo, khiacc, gwc+gs, 1.045-(gwc+gs), slip*(1.045-(gwc+gs)), 1.266-(gwc+gs), slip*(1.266-(gwc+gs))))
# k_fw general lower bound check: true >= (s-ds)/(d+dd) = k - (ds + k dd)/(d+dd)
worst = 0
for d in np.linspace(db, L_, 300):
    for km in np.linspace(1.045, 1.538, 300):
        if km*d < stop+ds or km*d > 250-ds: continue
        worst = max(worst, (ds+km*dd)/(d+dd))
P("max needed stack-up GB for k_fw bound over admissible (d,k_m) %.5f vs used GBwc %.5f -> shortfall %.5f" % (worst, gwc, worst-gwc))
P("low-edge at exactly true=1 needs k_m >= 1+(ds+dd)/d_m: worst d_m with s>=144.3 & k_m~1.045 -> d_m>=%.1f, GB %.4f" % ((stop+ds)/1.045, (ds+dd)/((stop+ds)/1.045)))
P("s pass band %.1f - %.1f" % (stop+ds, 250-ds))
# dense inter-sample dip
samp = np.radians([5, 15, 25, 35, 45, 55, 65, 75, 85, 95, 105, 115, 125, 130]); thf = np.radians(np.arange(5, 130.0001, 0.1))
def dip(emax, jit=0.0, rng=None):
    w = 0
    for e in np.linspace(1, emax, 60):
        for p0 in np.radians(np.arange(0, 360, 1.0)):
            kt = kfun(e, p0+thf)[0].min()
            sm = samp.copy()
            if jit: sm[1:-1] += np.radians(rng.uniform(-jit, jit, len(sm)-2))
            ks = kfun(e, p0+sm)[0].min(); w = max(w, ks-kt)
    return w
rng = np.random.default_rng(1)
P("worst dense inter-sample dip: e<=100 no jitter %.5f ; e<=%.1f %.5f ; e<=100 jitter ±2deg %.5f" % (dip(100), ecap, dip(ecap), dip(100, 2.0, rng)))
# worst-case adversarial ±2: spacing 14 deg max -> bound check with spacing 14 directly
P("== §2 fitting window (true k in [klo_acc, 1.538], s in [stop,250], theta 5..130 1deg, phi 0.5deg)")
th1 = np.radians(np.arange(5, 130.0001, 1.0)); ph = np.radians(np.arange(0, 360, 0.5))
def sector(e, lo=1.045, hi=1.538):
    k, s, d = kfun(e, ph[:, None]+th1[None, :])
    ok = ((k >= lo) & (k <= hi) & (s >= stop) & (s <= 250)).all(axis=1); return ok.sum()*0.5
es = np.arange(0, 100.01, 0.5); secs = np.array([sector(e) for e in es])
P("min e with nonempty sector %.1f ; sector at cap %.2f mm = %.1f deg ; max sector %.1f at e %.1f ; none above %.1f" % (
  es[secs > 0].min(), ecap, sector(ecap), secs.max(), es[secs.argmax()], es[secs > 0].max()))
P("e=0 k range", kfun(0.0, ph)[0].min(), kfun(0.0, ph)[0].max(), " ; halfplane sector 180-125 = 55")
for dsx in (5.0, 10.0, 20.0):
    lo = 1+(dsx+dd)/db+gs; hi = KHI-(dsx+KHI*dd)/db-gs; s2 = np.array([sector(e, lo, hi) for e in es])
    P("ds %.0f mm: k_acc lo %.4f hi %.4f ; min e %s ; sector at cap %.1f deg ; max sector %.1f" % (
      dsx, lo, hi, es[s2 > 0].min() if (s2 > 0).any() else "none", sector(ecap, lo, hi), s2.max()))
# axis shift sensitivity: Brinckmann 2007 ~20 mm CR shift under biceps/triceps activation
P("Delta k per 10/20 mm along-rail axis shift at d 175: %.4f / %.4f ; at d 99.12: %.4f / %.4f" % (10/175, 20/175, 10/db, 20/db))
P("== 3g frame + tolerance")
for a in (1.0, 1.4):
    x = kd*a*KHI/1.0; P("k_fw=1 true k_hi a %.1f share %.4f" % (a, x/(1+x)))
P("+5%% torque %.4f ; F3 E bound %.4f ; arm at 1.538 nominal %.3f +5%% %.3f ; true-k upper (1.538+%.4f) +5%% %.3f" % (
  slip*1.05, slip*1.05*1.02, slip*1.538, slip*1.05*1.538, ghi, slip*1.05*(1.538+ghi)))
P("drive-limited forward max (Rev U L377) 5.403 ; slip hi %.3f ; arm at slip hi x k_hi %.3f" % (I["T_slip_hi"], I["T_slip_hi"]*KHI))
P("== 3h")
uw = 0.01+0.02+ds/stop; P("u_wc %.4f rss %.4f ; 1+u %.4f vs 1/(1-u) %.4f ; exact mult %.4f ; agree %.4f ; F*dmax %.3f" % (
  uw, math.sqrt(0.01**2+0.02**2+(ds/stop)**2), 1+uw, 1/(1-uw), 1.01*(1+ds/stop)/0.98, uw+gwc, 20*L_/1000))
P("== 3i δs sweep")
for dsx in (0.5, 10.0): P("ds %.1f k_acc_lo %.4f" % (dsx, 1+(dsx+dd)/db+gs))
P("nominal 1.266 fit fails above ds %.2f mm" % (brentq(lambda x: 1+(x+dd)/db+gs-1.266, 0, 100)))
for st in (5, 25): P("step %d GBsamp %.4f k_acc %.4f" % (st, M100*math.radians(st+4)**2/8, 1+gwc+M100*math.radians(st+4)**2/8))
P("d basis 135.2: k_acc %.4f" % (1+(ds+dd)/135.2+gs))
P("== feasibility break: largest ds with nonempty sector at e<=cap")
f = lambda x: sector(ecap, 1+(x+dd)/db+gs, KHI-(x+KHI*dd)/db-gs)
lo_, hi_ = 3.0, 10.0
for _ in range(30):
    mid = (lo_+hi_)/2
    if f(mid) > 0: lo_ = mid
    else: hi_ = mid
P("sector at cap vanishes at ds ~ %.2f mm (k_acc_lo %.4f)" % (lo_, 1+(lo_+dd)/db+gs))
P("ds 7.5: k_acc_lo %.4f sector at cap %.1f" % (1+(7.5+dd)/db+gs, f(7.5)))
