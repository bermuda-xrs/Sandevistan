#!/usr/bin/env python3
"""FC independent check, N1/N7 outline (A) + opinion (B), round 1. SYNTHETIC where simulated.
Run: .venv_fc/bin/python fc_outline_check.py > fc_out.txt
"""
import re, sys, types, warnings
import numpy as np
from scipy import stats, signal
import pint
warnings.filterwarnings("ignore")
import logging
u = pint.UnitRegistry()
ROOT = "/workspace/claude_sessions/20_n1n7-outline"
OUT = open(f"{ROOT}/A_outline/OUTLINE.md").read()
OPN = open(f"{ROOT}/B_opinion/OPINION.md").read()
CMP = open(f"{ROOT}/B_opinion/COMPARISON.md").read()
ABS = open("/workspace/n1n7_precedents/pubmed_abstracts.txt").read()
ss_root = np.random.SeedSequence(20261210)
def hdr(s): print("\n=== " + s)

hdr("1 schedule arithmetic (OUTLINE s1)")
days = np.array([1, 3, 5, 8, 15]); days6 = np.append(days, 22)
gaps = np.diff(days)
print("days", days.tolist(), "span", days[-1]-days[0], "d; >=14:", days[-1]-days[0] >= 14)
print("consecutive gaps", gaps.tolist(), "set", sorted(set(gaps.tolist())), "| outline claims gaps {1,2,3,7}")
print("claimed gaps match:", sorted(set(gaps.tolist())) == [1, 2, 3, 7])
print("gaps from session1", (days[1:]-days[0]).tolist(), "| with day22 span", days6[-1]-days6[0], "d =", (days6[-1]-days6[0])/7, "wk")
print("Akataki: 8 sessions, 2 rest days between -> spacing 3 d, span", 7*3, "d =", 21/7, "wk (if 2-day spacing: span", 14, "d)")

hdr("2 Critique Panel p^n (independence) and sources of p")
for p, cp in [(0.9, .59), (0.8, .33), (0.65, .12), (0.47, .02)]:
    print(f"p={p}: p^5={p**5:.4f} (CP {cp}) round2 match={round(p**5, 2) == cp}")
print("p=0.65/0.47 source: fc_check/pr4/REPORT_pr4_r3.md (40 studies/cell, pre seed-fix); fixed-seed row-12 (sv-followups/docs/row12_power_sim.md): 0.836 @10ms, 0.668 @20ms rise, 16x3x10 STUDY-level")
print("outline mentions 74.67:", "74.67" in OUT, "| mentions 0.65/0.47/0.836/0.668:", any(x in OUT for x in ["0.65", "0.47", "0.836", "0.668"]))
print("outline states trials/block 'to be fixed by simulation' (s4/s7):", "to be fixed by simulation" in OUT)

hdr("3 H1 per-session pass and P(all sessions pass), shared subject effects (MC) vs independence")
# design SDs from project generator (stats.py docstring): subject 8, session 6, trial 10 ms; gate 68.67; margin 6
GATE = 68.67; SD_S, SD_SE, SD_T = 8.0, 6.0, 10.0
def per_session_power_analytic(n, T, margin, sdS=SD_S, sdSe=SD_SE, sdT=SD_T, a=0.05):
    sig = np.sqrt(sdS**2 + sdSe**2 + sdT**2/T); df = n-1
    return stats.nct.sf(stats.t.ppf(1-a, df), df, margin/(sig/np.sqrt(n)))
def mc_all_pass(n, T, margin, K=5, nstud=4000, sdS=SD_S, sdSe=SD_SE, sdT=SD_T, seed=None):
    rng = np.random.default_rng(seed)
    subj = rng.normal(0, sdS, (nstud, n, 1))
    sess = rng.normal(0, sdSe, (nstud, n, K))
    trial_mean = rng.normal(0, sdT/np.sqrt(T), (nstud, n, K))
    x = GATE + margin + subj + sess + trial_mean          # session mean per subject
    m = x.mean(1); s = x.std(1, ddof=1)
    lb = m - stats.t.ppf(0.95, n-1)*s/np.sqrt(n)
    ok = lb > GATE
    return ok.mean(), ok.all(1).mean()
seeds = ss_root.spawn(64); si = 0
rows = []
for n in [8, 16, 24, 32]:
    for T in [10, 20]:
        pa = per_session_power_analytic(n, T, 6.0)
        p1, pall = mc_all_pass(n, T, 6.0, seed=seeds[si]); si += 1
        rows.append((n, T, pa, p1, p1**5, pall))
        print(f"n={n:2d} T={T}: per-session power analytic {pa:.3f} MC {p1:.3f} | indep p^5 {p1**5:.3f} | MC P(all 5 pass) {pall:.3f}")
_, fp_all = mc_all_pass(16, 10, 0.0, seed=seeds[si]); si += 1
p1f, _ = mc_all_pass(16, 10, 0.0, seed=seeds[si]); si += 1
print(f"boundary (true lead 68.67) n=16,T=10: per-session false pass {p1f:.3f}, P(all 5 false-pass) {fp_all:.4f}")

hdr("3b sensitivity sweep, n=16, T=10, K=5 (P all pass)")
for sdS in [4, 8, 12]:
    for sdSe in [3, 6, 9]:
        line = []
        for mg in [3, 6, 9]:
            _, pall = mc_all_pass(16, 10, mg, nstud=2000, sdS=sdS, sdSe=sdSe, seed=seeds[si]); si += 1
            line.append(f"m{mg}:{pall:.2f}")
        print(f"subjSD {sdS} sessSD {sdSe}: " + " ".join(line))

hdr("3c existing gate method (main_ref LeadStats.summarize) on per-session and 5-session inputs")
sys.path.insert(0, "/workspace/main_ref/src")
try:
    from emg_onset_lead.stats import LeadStats, PLANNED_SHAPE
    def mk(nsub, nsess, lead=120.0):
        R = []
        for i in range(nsub):
            for j in range(nsess):
                for t in range(10):
                    R.append(types.SimpleNamespace(subject_id=f"s{i}", session_id=f"d{j}", lead_ms=lead+i*0.3+j*0.1+t*0.05,
                                                   true_lead_ms=lead, emg_confirmation_delay_ms=np.nan))
        return R
    for nsub, nsess in [(16, 1), (16, 3), (16, 5)]:
        r = LeadStats.summarize(mk(nsub, nsess), n_boot=50)
        print(f"PLANNED_SHAPE {PLANNED_SHAPE}; input {nsub}x{nsess} lead~120 ms: pooled pass={r['study'].get('actual')} keys", 
              "| overall passed=", r.get("passed", r.get("pass")), "| matches_planned_shape=", r["study"]["matches_planned_shape"])
except Exception as e:
    print("existing gate import/run failed:", repr(e))

hdr("4 onset timestamp: hold-confirmed usable lead (OUTLINE gives only the 30 ms hold; filter delays from main_ref detect.py)")
def gd_ms(order, fc, fs, f=(0.5, 2, 5)):
    b, a = signal.butter(order, fc, fs=fs)
    w, gd = signal.group_delay((b, a), w=list(f), fs=fs)
    return {fi: round(g/fs*1000, 2) for fi, g in zip(f, gd)}
env = gd_ms(2, 8.0, 2000.0); imu = gd_ms(2, 10.0, 150.0)
print("EMG 8 Hz 2nd-order Butterworth envelope group delay ms @0.5/2/5 Hz:", env)
print("IMU 10 Hz 2nd-order smoothing @150 Hz group delay ms:", imu)
bp = signal.butter(2, [20, 450], btype="band", fs=2000.0)
print("EMG 20-450 Hz band-pass group delay ms @100 Hz:", round(signal.group_delay(bp, w=[100.0], fs=2000.0)[1][0]/2000*1000, 2))
hold = 30.0; d_env = env[0.5]
for L in [74.67, 68.67 + 30.0, 68.67 + 30.0 + d_env]:
    print(f"true lead {L:.2f}: usable if hold-confirmed = L-30 = {L-hold:.2f}; L-30-env_delay({d_env}) = {L-hold-d_env:.2f}; vs gate 68.67 -> short by {68.67-(L-hold-d_env):.2f}")
print("lead needed for hold-confirmed >= 68.67: 68.67+30 =", 68.67+30, "; +env delay =", round(68.67+30+d_env, 2))
print("latency.py: proportional mode required=68.67 (ignores confirmation delay); triggered: 68.67 + measured confirmation delay")
print("outline defines onset timestamp (back-dated / trigger_s / hold-confirmed / confirmation delay):", bool(re.search(r"back-dat|trigger_s|hold-confirm|confirmation delay|onset_s", OUT, re.I)))
print("outline numeric filter delay stated:", bool(re.search(r"group delay|filter delay|\d+(\.\d+)? ?ms (of )?delay", OUT, re.I)))
print("COMPARISON raises timestamp question:", "back-dated threshold crossing" in CMP)

hdr("5 opinion torque arithmetic (pint)")
ramp = 20*u.newton*u.meter/u.second
for dt in [30, 68.67, 74.67]:
    print(f"{dt} ms x 20 N*m/s = {(ramp*dt*u.ms).to(u.newton*u.meter):.3f~P}")
print("as fraction of 10 N*m cap (30 ms):", ((ramp*30*u.ms)/(10*u.newton*u.meter)).to("").m)
print("'20 N' in OPINION:", "20 N" in OPN, "| source: exo/SN5_BenchC_rules_RevU.md = e-stop/comm-loss DOWN-ramp, not an onset up-ramp")

hdr("6 H2 equivalence (TOST via 90% CI) under ZERO true drift, design SDs, E=6 ms")
def h2(n, T, E=6.0, K=5, nstud=3000, drift=0.0, seed=None, sdS=SD_S, sdSe=SD_SE):
    rng = np.random.default_rng(seed)
    x = (rng.normal(0, sdS, (nstud, n, 1)) + rng.normal(0, sdSe, (nstud, n, K))
         + rng.normal(0, SD_T/np.sqrt(T), (nstud, n, K)) + drift*(days[:K]-1))
    d = x[:, :, 1:] - x[:, :, :1]
    m = d.mean(1); s = d.std(1, ddof=1); hw = stats.t.ppf(0.95, n-1)*s/np.sqrt(n)
    ok_changes = ((m-hw) > -E) & ((m+hw) < E)
    # per-subject slope vs days, then population mean slope CI
    tt = days[:K]-days[0]; tc = tt-tt.mean()
    sl = (x*tc).sum(2)/(tc**2).sum(); ms_ = sl.mean(1); ss_ = sl.std(1, ddof=1); hws = stats.t.ppf(0.95, n-1)*ss_/np.sqrt(n)
    ok_slope_ms = ((ms_-hws) > -E) & ((ms_+hws) < E)          # slope (ms/day) vs E in ms -- unit mismatch as written
    span = tt[-1]
    ok_slope_span = ((ms_-hws)*span > -E) & ((ms_+hws)*span < E)  # slope x span vs E
    return ok_changes.all(1).mean(), ok_slope_ms.mean(), ok_slope_span.mean(), (ok_changes.all(1) & ok_slope_span).mean()
for n in [8, 16, 24, 32]:
    a, b, c, dd = h2(n, 10, seed=seeds[si]); si += 1
    print(f"n={n}: P(all 4 changes in +-6) {a:.3f} | P(slope CI in +-6 'ms' as written) {b:.3f} | P(slope*14d in +-6) {c:.3f} | P(H2 both) {dd:.3f}")
a, b, c, dd = h2(16, 10, drift=0.5, seed=seeds[si]); si += 1
print(f"true drift 0.5 ms/day (7 ms over 14 d > E), n=16: slope check as written passes {b:.3f}; slope*span {c:.3f}; changes {a:.3f}")
sdiff = np.sqrt(2*(SD_SE**2 + SD_T**2/10))
print(f"per-subject session change SD = {sdiff:.2f} ms; P(|change|<6) per subject per session = {2*stats.norm.cdf(6/sdiff)-1:.3f}; P(all 4, one subject, indep approx) = {(2*stats.norm.cdf(6/sdiff)-1)**4:.3f}")
print("design ICC across sessions = 8^2/(8^2+6^2) =", 64/100, "| Akataki between-day ICC ~0.80 is EMG AMPLITUDE (isometric), not onset lead")

hdr("7 mixed model recovery (statsmodels MixedLM), one synthetic dataset 16 subj x 5 sess x 3 dons x 10 trials")
import pandas as pd, statsmodels.formula.api as smf
rng = np.random.default_rng(seeds[si]); si += 1
rows = []
for i in range(16):
    a_i = rng.normal(0, 8)
    for j in range(5):
        b_ij = rng.normal(0, 6)
        for k in range(3):
            c = rng.normal(0, 3)
            for t in range(10):
                rows.append((f"s{i}", f"s{i}d{j}", f"s{i}d{j}k{k}", j, 74.67+a_i+b_ij+c+rng.normal(0, 10)))
df = pd.DataFrame(rows, columns=["subj", "sess", "don", "j", "lead"])
import warnings as _w
_w.simplefilter("ignore")
md = smf.mixedlm("lead ~ 1", df, groups="subj", re_formula="1",
                 vc_formula={"sess": "0 + C(sess)", "don": "0 + C(don)"}).fit(reml=True)
print("converged:", md.converged)
print("design SD subj/sess/don/resid = 8/6/3/10; fitted:", "subj", round(float(np.sqrt(md.cov_re.iloc[0, 0])), 2),
      "| vc", dict(zip(md.model.exog_vc.names, np.round(np.sqrt(md.vcomp), 2))), "| resid", round(float(np.sqrt(md.scale)), 2))

hdr("8 catch trials (OPINION idea 3 / COMPARISON): 10-20% of step trials")
for T in [10, 20, 40]:
    for f in [0.10, 0.20]:
        nc = T*f; se = 10/np.sqrt(nc)
        mdd = (stats.norm.ppf(0.975)+stats.norm.ppf(0.8))*np.sqrt(2)*se
        print(f"T={T} step trials/block, {int(f*100)}% catch -> {nc:.0f} catch trials; per-subject early-vs-late MDD (80%/a.05) {mdd:.1f} ms; pooled n=16 {mdd/4:.1f} ms")

hdr("9 citation tagging and quoted numbers vs abstracts")
for pid, name in [(21, "Rainoldi"), (17, "Waris"), (6, "Vidovic"), (3, "Kyranou"), (1, "Lenzi"), (5, "Lobo-Prat")]:
    cites = re.findall(rf"\[P{pid}(?:, abstract only)?\]", OUT)
    print(f"P{pid} {name}: {len(cites)} cites, untagged {sum(c == f'[P{pid}]' for c in cites)}")
OUT_noR2 = OUT.split("## Round 2 changes")[0]
print("Hashemi/Young/Hargrove cited (excluding the Round-2 note):", [n for n in ["Hashemi", "Young", "Hargrove"] if n in OUT_noR2])
print("Missiroli line says NOT a reach precedent:", "Not a reach/tracking precedent" in OUT, "| self-donning lines:", [l.strip()[:70] for l in OUT.splitlines() if "self-donning" in l])
print("Sommer line: UNVERIFIED + not relied on:", bool(re.search(r"Sommer[^\n]*UNVERIFIED[^\n]*nothing in this plan relies", OUT)))
print("Croskery cited:", "Croskery" in OUT, "| Lenzi NEUROExos/1-DOF claimed:", bool(re.search(r"NEUROExos|1-DOF", OUT)), "| Suguru55 used:", "Suguru55" in OUT)
flat = re.sub(r"\s+", " ", ABS)
for q in ["approximately 10% within the same day and 25% between days", "between-day ICC of 0.80", "8 times over 3 weeks with a 2-day rest",
          "ICC>.7", "ICC=.8-.92", "-33% ± 4%", "-31% ± 6%", "seven different performance metrics", "around 1 cm electrode shift",
          "across 5 days", "three day online", "less than 1 min", "sweating", "seven days", "a resting time of 5 minutes may not be sufficient after a contraction at 50% or 70% MVC",
          "fatigue-related increase in EMG root-mean-squared", "learning effect", "discrete position-tracking task", "without requiring any retraining or recalibration",
          "adapt almost instantaneously", "mechanomyogram", "35% and 16% of the models had an R2 > 0.5 and >0.7"]:
    print(f"  abstract contains '{q[:60]}': {q in flat}")
