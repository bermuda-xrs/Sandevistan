"""FC independent check: S-N5 Fitting-trial protocol Rev A (round 1). Own formulas; no HE code imported.
Inputs: Rev V/Rev U values (L_link 183.142 mm, hB 54 mm, e<=100 mm, d_basis 99.121 mm, GB_samp 0.00932), stated protocol numbers."""
import math
import numpy as np, pint
from scipy import stats
from scipy.optimize import brentq
u = pint.UnitRegistry(); Q = u.Quantity
P = print
rng = np.random.default_rng(20261129)
L, hB, DB, GS, DD = 183.142, 54.0, 99.12113800799509, 0.009316, 0.5
need, cap, hard = Q(4.838036, "N*m"), Q(8, "N*m"), Q(10, "N*m")

P("== 1. chi-square SD upper bound")
lim, c = 7.0, 0.95
def fac(df): return math.sqrt(df/stats.chi2.ppf(1-c, df))
def scrit(N): return lim/fac(N-1)
def power(N, sig): return stats.chi2.cdf((N-1)*(scrit(N)/sig)**2, N-1)
P("df65 chi2_lo %.3f factor %.4f s_crit %.3f" % (stats.chi2.ppf(0.05, 65), fac(65), scrit(66)))
Nmin = next(N for N in range(3, 500) if power(N, 4.0) >= 0.8); P("N_min(sigma 4, power .8) %d power %.4f" % (Nmin, power(Nmin, 4.0)))
for N in (10, 13, 20, 30, 66, 100): P(" N %d factor %.4f UB@4 %.3f s_crit %.3f power %.4f" % (N, fac(N-1), 4*fac(N-1), scrit(N), power(N, 4.0)))
for sg in (3, 4, 5, 5.5, 6, 6.5, 7, 8, 10): P(" P(pass|sigma %.1f) %.3g" % (sg, power(66, sg)))
P("sigma at P=0.5: %.3f ; UB at obs 10: %.2f ; 1.96*7 = %.2f" % (brentq(lambda s: power(66, s)-0.5, 4, 9), 10*fac(65), 1.96*7))
P("df 21 (ICC->1, 22 subjects) factor %.4f s_crit %.3f ; df 65 s_crit %.3f" % (fac(21), lim/fac(21), scrit(66)))

P("== 1b. nested design (22 subjects x 3 repeats), true total SD 7.0 mm: actual pass rate of HE rule (nominal 0.05)")
def mc(icc, sT=7.0, ns=22, m=3, R=200000):
    sb, sw = sT*math.sqrt(icc), sT*math.sqrt(1-icc)
    b = rng.normal(0, sb, (R, ns, 1)); w = rng.normal(0, sw, (R, ns, m))
    x = (b+w).reshape(R, -1); s = x.std(axis=1, ddof=1)
    return (s <= scrit(ns*m)).mean(), np.sqrt((s**2).mean())
for icc in (0.0, 0.25, 0.5, 0.75, 0.9, 1.0):
    pr, rms = mc(icc); P(" ICC %.2f pass rate %.4f (x%.1f nominal); rms pooled SD %.3f" % (icc, pr, pr/0.05, rms))
P(" single operator: between-operator variance not sampled (A-T15). Brinckmann 2007: SD 1.0 cm = 4 CPOs x 5 trials on ONE subject")

P("== 1c. event = mean of signed s error over 14 angles (A-T14): attenuation vs per-angle error")
th = np.radians([5, 15, 25, 35, 45, 55, 65, 75, 85, 95, 105, 115, 125, 130])
R = 200000; ex, ey = rng.normal(0, 1, R), rng.normal(0, 1, R)   # isotropic centre error, unit SD per axis, fixed in upper-arm frame
proj = ex[:, None]*np.cos(th)[None, :] + ey[:, None]*np.sin(th)[None, :]   # along-rail component at each flexion angle
P(" SD event-mean %.3f ; RMS of per-angle |proj| max %.3f ; per-angle SD (any one angle) 1.000 ; ratio max/mean-SD %.2f" % (
  proj.mean(1).std(), np.sqrt((np.abs(proj).max(1)**2).mean()), np.sqrt((np.abs(proj).max(1)**2).mean())/proj.mean(1).std()))
P(" -> an observed event-SD of 5.981 mm corresponds to a per-angle worst-case RMS of %.2f mm" % (5.981*np.sqrt((np.abs(proj).max(1)**2).mean())/proj.mean(1).std()))

P("== 2. drift: success-run and limits")
for p_, C in ((0.9, 0.9), (0.95, 0.95)): P(" p %.2f C %.2f n %.2f -> %d" % (p_, C, math.log(1-C)/math.log(p_), math.ceil(math.log(1-C)/math.log(p_))))
for pt in (0.95, 0.90, 0.80): P(" P(0 exceedances in 22 | true in-limit fraction %.2f) = %.4f" % (pt, pt**22))
G = 0.0471
P(" rail-only limit G*d_basis %.3f ; at d 183.14 %.3f ; at 135.24 %.3f ; with 0.0446 %.3f" % (G*DB, G*183.142, G*135.24, 0.0446*DB))
# HE screening: r*sqrt(1+k^2)/d ; physical: grad of k(ex,ey) in iface model
e_ = np.linspace(0, 100, 401)[:, None]; ph = np.radians(np.arange(0, 360, 0.5))[None, :]
EX, EY = e_*np.cos(ph), e_*np.sin(ph); D = np.sqrt(L**2-(hB-EY)**2); K = (EX+D)/D
he = np.sqrt(1+K**2)/D
dkdx = 1/D; dkdy = -EX*(hB-EY)/D**3; phys = np.sqrt(dkdx**2+dkdy**2)
i = np.unravel_index(he.argmax(), he.shape); j = np.unravel_index(phys.argmax(), phys.shape)
P(" HE screening worst sqrt(1+k^2)/d = %.5f /mm at d %.2f k %.4f -> limit %.3f mm" % (he.max(), D[i], K[i], G/he.max()))
P(" physical |grad k| worst = %.5f /mm at d %.2f k %.4f -> limit %.3f mm" % (phys.max(), D[j], K[j], G/phys.max()))
fit = (K >= 1.0) & (e_ <= 31.85)
P(" physical worst in fitted region (k>=1, e<=31.85) %.5f -> limit %.3f mm" % (phys[fit].max(), G/phys[fit].max()))
P(" Brinckmann ~20 mm shift: rail-only dk at d 99.12/183.14 = %.4f/%.4f (both > G); 10 mm at d 175 = %.4f (FC Rev V basis of 0.057)" % (20/DB, 20/183.142, 10/175))
P(" geometry grid: k range %.4f-%.4f d range %.2f-%.2f" % (K.min(), K.max(), D.min(), D.max()))
a = np.unravel_index(K.argmin(), K.shape); b = np.unravel_index(K.argmax(), K.shape)
P(" k_lo point s %.2f d %.2f ; k_hi point s %.2f d %.2f" % (K[a]*D[a], D[a], K[b]*D[b], D[b]))
P(" HE dk_conv 20mm worst-direction at k 1, d 99.12: %.4f ; at d 183.14: %.4f" % (20*math.sqrt(2)/DB, 20*math.sqrt(2)/183.142))

P("== 3. conflict")
P(" 7.0 mm -> dk %.4f ; covered by G %.3f mm ; band for 7.0 %.4f ; +drift linear %.4f ; RSS(7.5/d, drift)+samp %.4f" % (
  7/DB, (G-GS)*DB-DD, (7+DD)/DB+GS, (7+DD)/DB+GS+G, math.hypot((7+DD)/DB, G)+GS))
P(" if 7.0 is an SD: one-sided 95%% bound 1.645*7 = %.2f mm -> band %.4f ; 2-sided %.2f -> band %.4f" % (1.645*7, (1.645*7+DD)/DB+GS, 1.96*7, (1.96*7+DD)/DB+GS))
P(" Rev V FC feasibility threshold delta_s 7.0 mm was a worst-case bound (k_acc,lo 1.0852), not an SD")
P(" Brinckmann SD 10 mm as a worst-case bound (1.645 sigma) %.1f mm -> band %.4f" % (16.45, (16.45+DD)/DB+GS))

P("== 4. loads")
for f in (0.25, 0.5, 1.0, 1.25, 1.5, 1.65, 1.75): P(" %.2f x need = %.3f N*m, %.3f of cap" % (f, f*need.m, f*need.m/8))
P(" tol %.3f ; top+tol %.3f (%.1f%% cap) ; warn %.2f ; cap/need %.4f" % (0.05*need.m, 1.05*need.m, 100*1.05*need.m/8, 0.8*8, 8/need.m))
P(" protocol: 14*2*2*2 = %d contractions, %.1f min, cohort %d" % (112, 112*34/60, 22*112))
P(" resolution: 7/10 %.3f, 3.067/10 %.4f, 7/3 %.3f, 3.067/3 %.3f, torque %.4f" % (0.7, 0.3067, 7/3, 3.067/3, 0.0242))
# MVC vs 8 N*m stop: Askew 1987 (via Shoulder Elbow 2018 SR table): female dom flexion 33.0 (7.8), extension 20.6 (6.0) N*m
for nm, mu, sd in (("F flex", 33.0, 7.8), ("F ext", 20.6, 6.0), ("M flex", 71.1, 15.1), ("M ext", 41.3, 10.7)):
    P(" MVC %s mean %.1f SD %.1f -> P(MVC < 8 N*m) normal approx %.4f ; P(MVC<6.4) %.4f" % (nm, mu, sd, stats.norm.cdf((8-mu)/sd), stats.norm.cdf((6.4-mu)/sd)))
# sudden release indicative: forearm+hand of 80 kg male (Winter: 0.022 M, COM ~0.68 L_fa from elbow incl hand, L_fa 0.269)
m = 0.022*80; r = 0.682*0.269; J = m*r**2*1.3
P(" indicative release: J ~%.3f kg m^2 ; alpha at 4.838 N*m %.0f rad/s^2 ; omega after 0.1 s %.1f rad/s" % (J, need.m/J, need.m/J*0.1))

P("== 5. feasibility quick check")
klo, khi, sl = 0.4137713, 1.5862287, 5.147730
P(" joint need klo %.4f (%.4f x limiter) khi %.4f" % (need.m/klo, need.m/klo/sl, need.m/khi))
P(" 8/khi %.4f 10/khi %.4f span %.4f allowed %.4f / %.4f" % (8/khi, 10/khi, khi/klo, 8/need.m, 10/need.m))
P(" 1.586/0.959 %.5f ; 1.5862/0.959 %.5f vs %.5f ; arm at khi if L=need/klo %.3f" % (1.586/0.959, khi/0.959, 8/need.m, need.m/klo*khi))
P(" with slip band hi/lo %.4f: allowed span 8: %.4f, 10: %.4f" % (5.689596/sl, 8/need.m/(5.689596/sl), 10/need.m/(5.689596/sl)))

P("== 6. md sweep rows re-derived")
def sc(N, lim_=7.0, c_=0.95): return lim_/math.sqrt((N-1)/stats.chi2.ppf(1-c_, N-1))
def pw(N, sig, lim_=7.0, c_=0.95): return stats.chi2.cdf((N-1)*(sc(N, lim_, c_)/sig)**2, N-1)
def nmin(sig=4.0, lim_=7.0, c_=0.95, pwr=0.8):
    for N in range(3, 5000):
        if pw(N, sig, lim_, c_) >= pwr: return N
for cc in (0.90, 0.99): P(" conf %.2f N_min %d s_crit(66) %.3f" % (cc, nmin(c_=cc), sc(66, c_=cc)))
for pp in (0.7, 0.9): P(" power %.1f N_min %d" % (pp, nmin(pwr=pp)))
for sg in (3.0, 5.0, 6.0): P(" sigma %.1f N_min %s power(66) %.4f" % (sg, nmin(sig=sg), pw(66, sg)))
P(" sigma 6: s_crit(138) %.3f ; limit 5: N_min %d power(66) %.4f s_crit(69) %.3f s_crit(66) %.3f ; limit 10: N_min %d s_crit(66) %.3f" % (
  sc(138), nmin(lim_=5.0), pw(66, 4.0, 5.0), sc(69, 5.0), sc(66, 5.0), nmin(lim_=10.0), sc(66, 10.0)))
for n in (44, 88, 110): P(" events %d s_crit %.3f" % (n, sc(n)))
P(" bias CI half-width at sigma 4, N 66: %.3f mm" % (stats.t.ppf(0.975, 65)*4/math.sqrt(66)))
