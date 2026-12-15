"""Published-variance derivations for the Sandevistan 8/6/10 ms (subject/session/trial) lead design.
Inputs are published summary statistics (cited in REPORT.md); outputs are simple arithmetic transforms
plus an ANALYTIC (noncentral-t) sensitivity of the row-12 gate design to the three SDs (SYNTHETIC design).
Usage: python3 -E -P derive.py (scipy lives in user site-packages, so not -I) > ../out/derive_out.txt
No repo code is touched. Assumptions are printed next to each derived number."""
import numpy as np
from scipy import stats

Z_IQR = 2 * stats.norm.ppf(0.75)  # 1.349: IQR of a normal in SD units
MEAN_LEAD = 74.67  # ms, true lead used for row-12 power (FC powersim r1); gate 68.67
GATE = 68.67

print("=== A. Published values -> SD-scale quantities (arithmetic only) ===")
print(f"normal IQR/SD factor = {Z_IQR:.4f}")
# Dieterich 2017 Table 2: EMGatbeam-motionsup, pooled over trials+subjects
for lab, med, q1, q3 in (("Dieterich2017 computed", 96, 42, 163), ("Dieterich2017 visual", 48, 7, 79)):
    iqr = q3 - q1
    print(f"{lab}: median {med} ms, IQR {iqr} ms -> SD-equivalent (if normal) {iqr / Z_IQR:.1f} ms "
          f"[pooled trial+subject+detector; skew: q3-med {q3 - med}, med-q1 {med - q1}]")
# Eilfort & Filli 2025: all 14 tasks pooled
for lab, med, iqr in (("Eilfort2025 MAS all tasks", 57.3, 41.9), ("Eilfort2025 LAS all tasks", 51.5, 37.1)):
    print(f"{lab}: median {med} ms, IQR {iqr} ms -> SD-equivalent {iqr / Z_IQR:.1f} ms [pooled subject+task(+trial?)]")
# Zhou 1995 SEM -> SD
n, sem, m = 21, 1.18, 38.7
print(f"Zhou1995 MVC knee ext: SEM {sem} x sqrt({n}) = between-subject SD {sem * np.sqrt(n):.2f} ms (mean {m}; CV {sem * np.sqrt(n) / m:.3f})")

print("\n=== B. Hopkins 2007 (gastrocnemius, voluntary 22.8 +/- 8.2 ms, ICC(2,1)=0.972, 4 trials, n=15) -> within-subject trial SD ===")
sd, icc, k = 8.2, 0.972, 4
# (a) 8.2 = SD of subject means of k trials: sd^2 = sb^2 + sw^2/k, sw^2 = sb^2 (1-icc)/icc
sb2 = sd**2 / (1 + (1 - icc) / (icc * k)); sw = np.sqrt(sb2 * (1 - icc) / icc)
print(f"(a) SD is of 4-trial subject means: between-subject SD {np.sqrt(sb2):.2f} ms, within-subject trial SD {sw:.2f} ms")
# (b) 8.2 = SD of single trials: sd^2 = sb^2 + sw^2
sw_b = sd * np.sqrt(1 - icc); print(f"(b) SD is of single trials:        between-subject SD {sd * np.sqrt(icc):.2f} ms, within-subject trial SD {sw_b:.2f} ms")

print("\n=== C. Between-subject SD and CV from voluntary-EMD studies, scaled to the 74.67 ms lead (CV-scaling assumption) ===")
rows = [("Vint2001 elbow flex isometric 0-25% from rest", 83.5, 12.9, 24),
        ("Vint2001 elbow flex 0-50% from rest", 70.3, 10.0, 24),
        ("Vint2001 elbow flex 0-75% from rest", 68.9, 8.7, 24),
        ("NormanKomi1979 biceps conc (EMG->forearm accel)", 41, 13, 10),
        ("NormanKomi1979 biceps ecc slow", 38, 13, 10),
        ("NormanKomi1979 biceps ecc fast", 28, 10, 10),
        ("Hopkins2007 gastroc voluntary", 22.8, 8.2, 15),
        ("Zhou1995 knee ext MVC", 38.7, 1.18 * np.sqrt(21), 21),
        ("Chandra2021 contralat biceps 50%MVC (stroke pts)", 25, 12, 8),
        ("Chandra2021 contralat biceps 30%MVC (stroke pts)", 45, 9, 8),
        ("Lacourpaille2013 biceps EVOKED 50deg", 10.2, 1.4, 10),
        ("Lacourpaille2013 biceps EVOKED 120deg", 17.2, 3.4, 10)]
abs_vol = []
for lab, m, s, n in rows:
    cv = s / m
    # chi-square 95% CI for an SD from n subjects
    lo, hi = s * np.sqrt((n - 1) / stats.chi2.ppf(0.975, n - 1)), s * np.sqrt((n - 1) / stats.chi2.ppf(0.025, n - 1))
    print(f"{lab:52s} mean {m:5.1f} SD {s:5.2f} (95% CI {lo:4.1f}-{hi:4.1f}, n={n}) CV {cv:.3f} -> CV x 74.67 = {cv * MEAN_LEAD:5.1f} ms")
    if "EVOKED" not in lab: abs_vol.append(s)
print(f"Voluntary studies: absolute between-subject SD range {min(abs_vol):.1f}-{max(abs_vol):.1f} ms, median {np.median(abs_vol):.1f} ms")

print("\n=== D. Between-session (day-to-day) components ===")
for cv in (0.031, 0.065):
    print(f"Howatson2009 intra-subject CV {cv:.3f} x {MEAN_LEAD} = {cv * MEAN_LEAD:.2f} ms ; x {GATE} = {cv * GATE:.2f} ms")
print("Almosnino2009 between-day SEM 2.5-4.8 ms (neck, ext/flex/lat-bend) = upper bound on pure session SD "
      "(SEM^2 = sd_sess^2 + sd_trial^2/k_trials)")
for sem_ in (2.5, 4.8):
    for st, kk in ((10, 3), (10, 5)):
        rem = sem_**2 - st**2 / kk
        print(f"  SEM {sem_}: if trial SD {st} ms and {kk} trials/session -> implied session SD "
              f"{np.sqrt(rem):.2f} ms" if rem > 0 else f"  SEM {sem_}: trial SD {st}, {kk} trials -> trial term alone ({np.sqrt(st**2 / kk):.2f}) exceeds SEM: inconsistent, trial SD must be smaller")
print("Lacourpaille2013 JEK biceps EVOKED inter-day CV 6.8-12.5%, SEM <0.79 ms (n=9): lower bound for the non-recruitment part")
print(f"Chandra2021 contralateral: max variation of session means <=18% -> at mean 25/45 ms: <= {0.18 * 25:.1f}/{0.18 * 45:.1f} ms (range, not SD)")

print("\n=== E. ANALYTIC sensitivity of the row-12 gate design (SYNTHETIC design, nct one-sided t on subject means) ===")
print("design 16x3x10; effect = 74.67-68.67 = 6 ms (detector bias ignored); detector error 2.9 ms/trial added as 2.9^2/30 (FC r1 convention)")
def sd_mean(ss, sd_, st, nsess=3, ntr=10, det=2.9):
    return np.sqrt(ss**2 + sd_**2 / nsess + (st**2 + det**2) / (nsess * ntr))
def power(sdm, n, eff=6.0):
    df = n - 1; return stats.nct.sf(stats.t.ppf(0.95, df), df, eff / (sdm / np.sqrt(n)))
def n80(sdm, eff=6.0):
    return next(n for n in range(3, 1000) if power(sdm, n, eff) >= 0.8)
grid = [("current 8/6/10", 8, 6, 10),
        ("recommended 12/4/10", 12, 4, 10),
        ("low 8/2.5/5", 8, 2.5, 5),
        ("high 20/6/20", 20, 6, 20),
        ("subj 5 (Zhou-like)", 5, 4, 10), ("subj 10 (Vint 0-50%)", 10, 4, 10), ("subj 13 (Vint/Norman-Komi)", 13, 4, 10), ("subj 16", 16, 4, 10),
        ("subj 20", 20, 4, 10), ("subj 27 (CV-scaled max)", 27, 4, 10),
        ("sess 2.3 (Howatson lo)", 8, 2.3, 10), ("sess 4.9 (Howatson hi)", 8, 4.9, 10),
        ("trial 1.4 (Hopkins-a)", 8, 6, 1.4), ("trial 20", 8, 6, 20), ("trial 30", 8, 6, 30)]
print(f"{'case':28s} {'SD subj-mean':>12s} {'power n16':>9s} {'n24':>6s} {'n32':>6s} {'n for 0.8':>9s}")
for lab, a, b, c in grid:
    s = sd_mean(a, b, c)
    print(f"{lab:28s} {s:12.2f} {power(s, 16):9.3f} {power(s, 24):6.3f} {power(s, 32):6.3f} {n80(s):9d}")
s0 = sd_mean(8, 6, 10)
print("\nShare of subject-mean variance by level under current 8/6/10 (+det):",
      f"subj {64 / s0**2:.3f}, sess {36 / 3 / s0**2:.3f}, trial+det {(100 + 2.9**2) / 30 / s0**2:.3f}")
print("False pass of a t-bound gate is ~0.05 by construction for any SD (normal, unbiased): SDs move power/required n, not the 5% target.")

print("\n=== F. Almosnino 2009 Table 1 (neck, voluntary MVC, EMD vs force onset; 3-trial means; 2 days 7-8 d apart; n=21) ===")
# (D1 SD, D2 SD, SEM) for Ext, Flex, LLB, RLB rows (protraction excluded, as the authors call it imprecise)
T = [(4.3,6.8,3.4),(3.8,2.7,2.5),(3.7,3.3,2.8),(5.8,6.1,4.0),(4.5,4.5,3.0),(5.5,5.0,3.3),
     (4.8,4.2,4.2),(6.4,5.9,4.2),(4.9,4.4,4.0),(4.6,4.8,3.4),(4.4,5.3,3.6),(5.4,5.0,4.2),
     (4.1,5.5,4.1),(4.9,5.3,3.9),(5.6,4.3,4.0),(6.0,5.8,4.4),(5.8,4.3,3.7),(6.0,6.0,4.2),
     (5.2,3.3,3.8),(4.6,5.3,3.5),(6.5,6.3,4.8),(6.7,5.6,4.1),(6.9,6.1,4.4),(5.2,5.0,3.8)]
T = np.array(T); sdb = np.sqrt((T[:,0]**2 + T[:,1]**2) / 2); sem_ = T[:,2]
print(f"rows={len(T)}; between-subject SD of 3-trial means (pooled D1/D2): median {np.median(sdb):.2f}, range {sdb.min():.2f}-{sdb.max():.2f} ms")
print(f"between-day SEM (of 3-trial means): median {np.median(sem_):.2f}, range {sem_.min():.1f}-{sem_.max():.1f} ms")
print(f"ratio SEM / between-subject SD: median {np.median(sem_ / sdb):.2f}  (our design: sqrt(6^2+10^2/3)/sqrt(8^2+6^2+10^2/3) = {np.sqrt(36+100/3)/np.sqrt(64+36+100/3):.2f}, using 3-trial-mean convention)")
for st in (3, 5, 7):
    r = np.median(sem_)**2 - st**2 / 3
    print(f"  if trial SD = {st} ms: implied pure between-session SD = {np.sqrt(r):.2f} ms" if r > 0 else f"  if trial SD = {st} ms: trial term alone exceeds median SEM")
print(f"  max trial SD consistent with median SEM (sess SD=0): {np.median(sem_) * np.sqrt(3):.2f} ms; with max SEM 4.8: {4.8 * np.sqrt(3):.2f} ms")
