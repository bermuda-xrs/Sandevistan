"""FC check, N1/N7 decision recommendations (a)-(g), round 1. Read-only on sources.
Run: PYTHONDONTWRITEBYTECODE=1 PYTHONPATH=/workspace/main_ref/src /workspace/fc_check/n1n7_outline_r1/.venv_fc/bin/python fc_decisions_check.py
"""
import sys, inspect, math
sys.dont_write_bytecode = True
import numpy as np
from scipy import stats as sps
import pint
from dataclasses import replace
from emg_onset_lead.stats import LeadStats, PLANNED_SHAPE
from emg_onset_lead.sources import SyntheticSource
from emg_onset_lead.harness import Harness
import emg_onset_lead.stats as S
import emg_onset_lead.cli as _cli

ureg = pint.UnitRegistry()
GATE = 68.67
MARGIN = 6.0
print("== 0. constants ==")
print("PLANNED_SHAPE", PLANNED_SHAPE)
print("IMU 150 Hz period ms", (1 / (150 * ureg.hertz)).to("ms").magnitude)
print("EMG 2000 Hz period ms", (1 / (2000 * ureg.hertz)).to("ms").magnitude)

print("\n== 1. planned=(22,1): direct LeadStats.summarize on SyntheticSource (detector in loop) ==")
cache = {}
def get(nsub, nses, lead, seed=0):
    k = (nsub, nses, lead, seed)
    if k not in cache:
        cache[k] = Harness.run(SyntheticSource(nsub, nses, 10, true_lead_ms=lead, seed=seed))
    return cache[k]
def show(label, res, **kw):
    s = LeadStats.summarize(res, n_boot=500, **kw)
    p = s["pooled"]
    print("%-56s planned=%s actual=%s shape_ok=%s LB=%.2f miss=%.3f pass=%s" % (
        label, s["study"]["planned"], s["study"]["actual"], s["study"]["matches_planned_shape"],
        p["lower_bound_ms"], p["miss_fraction"], s["pass"]))
    return s
for lead in (120.0, 74.67, 90.0):
    r = get(22, 1, lead)
    show("22x1 lead %g, default planned" % lead, r)
    show("22x1 lead %g, planned=(22,1)" % lead, r, planned=(22, 1))
show("16x3 lead 120, default", get(16, 3, 120.0))
show("22x2 lead 120, planned=(22,1)", get(22, 2, 120.0), planned=(22, 1))
show("21x1 lead 120, planned=(22,1)", get(21, 1, 120.0), planned=(22, 1))
show("23x1 lead 120, planned=(22,1)", get(23, 1, 120.0), planned=(22, 1))
show("22x1 lead 68.67 (boundary), planned=(22,1)", get(22, 1, GATE), planned=(22, 1))
show("22x1 lead 60, planned=(22,1)", get(22, 1, 60.0), planned=(22, 1))
r = get(22, 1, 120.0)
def force_miss(res, n):
    idx = set(np.linspace(0, len(res) - 1, n).round().astype(int).tolist())
    return [replace(x, lead_ms=float("nan")) if i in idx else x for i, x in enumerate(res)]
print("22x1 trials:", len(r))
for n in (11, 22, 23, 44):
    show("22x1 lead 120, %d trials forced missed, planned=(22,1)" % n, force_miss(r, n), planned=(22, 1))
print("labels with planned=(22,1):", LeadStats.summarize(r, n_boot=500, planned=(22, 1))["study"]["planned"])
file_lines = open(S.__file__).read().splitlines()
for ln in range(190, 196):
    print("stats.py:%d: %s" % (ln, file_lines[ln - 1].strip()))
cl = open(_cli.__file__).read().splitlines()
for ln in range(75, 79):
    print("cli.py:%d: %s" % (ln, cl[ln - 1].strip()))

print("\n== 2. Clopper-Pearson one-sided lower bound, n=1000, alpha 0.05 ==")
n = 1000
lbs = np.array([sps.beta.ppf(0.05, k, n - k + 1) if k > 0 else 0.0 for k in range(0, 101)])
kmax = int(np.where(lbs <= 0.05)[0].max())
print("largest k with LB<=0.05: %d (%.3f), LB=%.5f; k=%d LB=%.5f" % (kmax, kmax / n, lbs[kmax], kmax + 1, lbs[kmax + 1]))
for k in (50, 60, 63, 64, 65):
    print("  k=%d: LB=%.5f" % (k, lbs[k]))
print("If true false-pass rate = 0.05: P(rule declares valid) = P(k<=%d) = %.4f; P(k>=65) = %.4f" % (kmax, sps.binom.cdf(kmax, n, 0.05), sps.binom.sf(64, n, 0.05)))
for ptrue in (0.06, 0.064, 0.07):
    print("  true rate %.3f: P(declared valid) = %.4f" % (ptrue, sps.binom.cdf(kmax, n, ptrue)))

print("\n== 3. fixed-order (gatekeeping) Stage 2 FWER ==")
M = 2_000_000
rng = np.random.default_rng(2612152026)
z = sps.norm.ppf(0.95)
def sim(mu1, mu2, rho, label):
    a = rng.normal(mu1, 1, M)
    b = rho * (a - mu1) + math.sqrt(1 - rho * rho) * rng.normal(0, 1, M) + mu2
    t1 = a > z
    t2 = b > z
    both = t1 & t2
    p = both.mean(); se = math.sqrt(p * (1 - p) / M)
    print("%-60s rho=%+.2f P(test1 reject)=%.4f P(both reject)=%.5f SE=%.5f" % (label, rho, t1.mean(), p, se))
for rho in (0.0, 0.5, 0.9, -0.5):
    sim(0, 0, rho, "global null: both on boundary")
for rho in (0.0, 0.5, 0.9):
    sim(-3, 0, rho, "H01 false (end moderately above gate), H02 true")
for rho in (0.0, 0.5, 0.9):
    sim(6, 0, rho, "H01 false (end far above gate), H02 true boundary")
for rho in (0.0, 0.5, 0.9):
    sim(0, 6, rho, "H01 true boundary, H02 false")
sim(-6, 0, 0.5, "H01 true (end far below gate), H02 true")

print("\n== 4. (d) self-paced: 1 - row12 power at true lead 74.67 ==")
for rise, pw in {10: 0.836, 20: 0.668, 30: 0.400, 40: 0.236, 80: 0.012}.items():
    print("rise %3d ms: power %.3f; P(not LB-pass) = %.3f (= veto + inconclusive)" % (rise, pw, 1 - pw))
for rise, fp in {10: 0.048, 20: 0.024}.items():
    print("rise %3d ms: row12 false pass at true lead 68.67 = %.3f" % (rise, fp))

print("\n== 5. visits ==")
print("16x3 =", 16 * 3, "; 22x1 =", 22, "; 40x5 =", 40 * 5)

print("\n== 6. subject/session SD -> required n, single session, trial SD 10, 10 trials, design lead 74.67 ==")
def req_n(subj_sd, sess_sd, trial_sd=10.0, trials=10, target=0.8):
    sd = math.sqrt(subj_sd**2 + sess_sd**2 + trial_sd**2 / trials)
    def power(nn):
        df = nn - 1
        nc = MARGIN / (sd / math.sqrt(nn))
        return 1 - sps.nct.cdf(sps.t.ppf(0.95, df), df, nc)
    nn = 2
    while power(nn) < target:
        nn += 1
    return nn, sd, power(nn), power(22)
for a_, b_ in ((8, 6), (10, 6), (8, 9), (10, 9)):
    nn, sd, pw, p22 = req_n(a_, b_)
    print("subject SD %d, session SD %d: SD of subject mean %.3f; n for power 0.8 = %d (power %.3f); power at n=22 = %.3f" % (a_, b_, sd, nn, pw, p22))

print("\n== 6b. same, with don SD 3 added (r3 sensitivity base 8/6/3) ==")
for a_, b_ in ((8, 6), (10, 6), (8, 9), (10, 9)):
    sd = math.sqrt(a_**2 + b_**2 + 3.0**2 + 10.0**2 / 10)
    def power(nn, sd=sd):
        return 1 - sps.nct.cdf(sps.t.ppf(0.95, nn - 1), nn - 1, MARGIN / (sd / math.sqrt(nn)))
    nn = 2
    while power(nn) < 0.8:
        nn += 1
    print("subject SD %d, session SD %d, don SD 3: SD %.3f; n for power 0.8 = %d; power at n=22 = %.4f" % (a_, b_, sd, nn, power(22)))

print("\n== 3b. fixed-order, sign-corrected partial null: H01 false = end-of-span well above gate ==")
for mu in (2, 3, 4):
    for rho in (0.0, 0.5, 0.9):
        sim(mu, 0, rho, "H01 false (end above gate, mu=+%d), H02 true boundary" % mu)

print("\n== 2b. CP bound convention ==")
for a in (0.05, 0.025):
    lb = np.array([sps.beta.ppf(a, k, n - k + 1) for k in range(1, 101)])
    km = int(np.where(lb <= 0.05)[0].max()) + 1
    print("lower end of %s: largest k with LB<=0.05 is %d (%.3f), LB=%.5f; k=%d LB=%.5f" % (
        "one-sided 95% CP bound (alpha .05)" if a == 0.05 else "two-sided 95% CP interval (alpha .025)", km, km / n, lb[km - 1], km + 1, lb[km]))

print("\n== 7. SNR 3 vs k=6: miss fraction of the protected detector on SyntheticSource (smoothstep bursts), 16x3x10, seed 0, true lead 74.67 ==")
for snr in (15.0, 5.0, 3.0):
    res = Harness.run(SyntheticSource(16, 3, 10, true_lead_ms=74.67, seed=0, emg_snr=snr))
    miss = sum(1 for x in res if not np.isfinite(x.lead_ms)) / len(res)
    leads = [x.lead_ms - x.true_lead_ms for x in res if np.isfinite(x.lead_ms)]
    print("emg_snr %4.1f: miss fraction %.3f (%d trials); mean detected lead error %.2f ms" % (snr, miss, len(res), float(np.mean(leads)) if leads else float("nan")))

print("\n== 4b. (d) Gaussian approximation of the self-paced veto at true lead 74.67, 16x3, subject-mean SD from SDs 8/6/3, 10 trials, NO detector bias ==")
# subject mean = mean of 3 session means; veto if UB < 68.67 i.e. mean + t*se < 68.67. Detector bias and miss-based veto not modelled.
sd_subj = math.sqrt(8.0**2 + 6.0**2 / 3 + 3.0**2 / 3 + 10.0**2 / 30)
Mg = 200000
g = np.random.default_rng(7)
tc = sps.t.ppf(0.95, 15)
for bias in (0.0, -3.0, -8.0):
    sm = 74.67 + bias + g.normal(0, sd_subj, (Mg, 16))
    mean = sm.mean(1); se = sm.std(1, ddof=1) / 4
    lb = mean - tc * se; ub = mean + tc * se
    p_go = (lb > GATE).mean(); p_veto = (ub < GATE).mean(); p_inc = 1 - p_go - p_veto
    print("bias %+.0f ms: P(LB pass)=%.4f P(veto UB<68.67)=%.5f P(inconclusive)=%.4f; P(GO incl. best-case)=%.4f" % (bias, p_go, p_veto, p_inc, p_go + p_inc))
print("subject-mean SD used: %.3f" % sd_subj)

print("\n== 4c. (d) same Gaussian approximation at the boundary true lead 68.67: false GO if inconclusive counts as GO ==")
for bias in (0.0, -3.0, -8.0):
    sm = 68.67 + bias + g.normal(0, sd_subj, (Mg, 16))
    mean = sm.mean(1); se = sm.std(1, ddof=1) / 4
    lb = mean - tc * se; ub = mean + tc * se
    p_fp = (lb > GATE).mean(); p_veto = (ub < GATE).mean(); p_inc = 1 - p_fp - p_veto
    print("bias %+.0f ms: P(LB pass = false pass)=%.4f P(veto)=%.4f P(inconclusive)=%.4f; P(GO incl. best-case)=%.4f" % (bias, p_fp, p_veto, p_inc, p_fp + p_inc))
