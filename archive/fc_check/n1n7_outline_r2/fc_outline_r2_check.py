#!/usr/bin/env python3
"""FC independent check, N1/N7 outline r2 (A = OUTLINE_r2) + opinion r2 (B = OPINION_r2), ROUND 2.
Derived from round-1 fc_outline_check.py (all r1 sections rerun on r2 inputs) plus r2-specific sections.
ALL SIMULATED NUMBERS ARE SYNTHETIC. Seeds: SeedSequence(202612102).spawn (independent of the author's 2112102026).
Run: /workspace/fc_check/n1n7_outline_r1/.venv_fc/bin/python fc_outline_r2_check.py > fc_out.txt
"""
import re, sys, types, warnings, hashlib
import numpy as np
from scipy import stats, signal
import pint
warnings.filterwarnings("ignore")
u = pint.UnitRegistry()
BT = chr(96)
ROOT = "/workspace/claude_sessions/21_n1n7-outline-r2"
OUT = open(f"{ROOT}/A_outline/OUTLINE_r2.md").read()
OPN = open(f"{ROOT}/B_opinion/OPINION_r2.md").read()
CHG = open(f"{ROOT}/CHANGES.md").read()
R2O = open(f"{ROOT}/results/r2_out.txt").read()
ABS = open("/workspace/n1n7_precedents/pubmed_abstracts.txt").read()
DET = open("/workspace/main_ref/src/emg_onset_lead/detect.py").read()
ROW12 = open("/workspace/sv-followups/docs/row12_power_sim.md").read()
ss_root = np.random.SeedSequence(202612102)
seeds = iter(ss_root.spawn(400))
def hdr(s): print("\n=== " + s)
def flat(s): return re.sub(r"\s+", " ", s)
FO, FP, FC_ = flat(OUT), flat(OPN), flat(CHG)

hdr("0 inputs (sha256)")
for f in ["A_outline/OUTLINE_r2.md", "B_opinion/OPINION_r2.md", "CHANGES.md", "scripts/r2_check.py", "results/r2_out.txt"]:
    print(hashlib.sha256(open(f"{ROOT}/{f}", "rb").read()).hexdigest()[:16], f)

hdr("1 schedule arithmetic (OUTLINE_r2 s1b) [r1 row 1-2]")
days = np.array([1, 3, 5, 8, 15])
gaps = np.diff(days)
print("days", days.tolist(), "span", days[-1]-days[0], "d; >=14:", days[-1]-days[0] >= 14)
print("consecutive gaps", gaps.tolist(), "| from session1", (days[1:]-days[0]).tolist(), "| +day22 gap", 22-15)
print("r2 text states 'gaps are 2, 2, 3, 7':", "gaps are 2, 2, 3, 7" in FO, "| 'from session 1: 2, 4, 7, 14':", "from session 1: 2, 4, 7, 14" in FO,
      "| old '1, 2, 3 and 7' still present:", "1, 2, 3 and 7" in FO)

hdr("2 Critique Panel p^5 and the source of p [CP numeric points]")
for p, cp in [(0.9, .59), (0.8, .33), (0.65, .12), (0.47, .02)]:
    print(f"p={p}: p^5={p**5:.4f} (CP {cp}) match={round(p**5, 2) == cp}")
print("row12 doc has 0.836 and 0.668 at 16x3x10:", "209/250 = 0.836" in ROW12 and "167/250 = 0.668" in ROW12, "| 250 studies/cell:", "250 studies per cell" in ROW12)
for tok in ["0.65", "0.47"]:
    ctx = [FO[m.start()-60:m.end()+30] for m in re.finditer(re.escape(tok), FO)]
    print(f"OUTLINE_r2 '{tok}' contexts:", ctx)
print("row12 false pass 0.048/0.024 at 10/20 ms rise (n=16):", "12/250 = 0.048" in ROW12 and "6/250 = 0.024" in ROW12,
      "| mean lead err -0.25 .. -7.96:", "-0.25" in ROW12 and "-7.96" in ROW12)
print("OUTLINE_r2 s5c table header labels the 16x3 false-pass pair as 'n = 16 / 32':", "False pass at true 68.67 (n = 16 / 32)" in FO and "0.048 / 0.024 [row12]" in FO)

GATE = 68.67; MARGIN = 6.0; SD_S, SD_SE, SD_T = 8.0, 6.0, 10.0
def sig_session(T, sdS=SD_S, sdSe=SD_SE, sdT=SD_T, sdD=0.0, ndon=1):
    return np.sqrt(sdS**2 + sdSe**2 + sdD**2/ndon + sdT**2/T)
def sig_pooled(T, K, sdS=SD_S, sdSe=SD_SE, sdT=SD_T, sdD=0.0, ndon=1):
    return np.sqrt(sdS**2 + (sdSe**2 + sdD**2/ndon + sdT**2/T)/K)
def tpow(n, sig, delta, a=0.05):
    df = n-1
    return float(stats.nct.sf(stats.t.ppf(1-a, df), df, delta/(sig/np.sqrt(n))))
def draw(n, K, T, lead, nstud=4000, drift=0.0, sdS=SD_S, sdSe=SD_SE, sdT=SD_T, sdD=0.0, ndon=1):
    rng = np.random.default_rng(next(seeds))
    x = (lead + rng.normal(0, sdS, (nstud, n, 1)) + rng.normal(0, sdSe, (nstud, n, K))
         + rng.normal(0, sdD/np.sqrt(ndon), (nstud, n, K)) + rng.normal(0, sdT/np.sqrt(T), (nstud, n, K))
         + drift*(days[:K]-days[0]))
    return x
def tlb(x, axis):
    n = x.shape[axis]; return x.mean(axis) - stats.t.ppf(0.95, n-1)*x.std(axis, ddof=1)/np.sqrt(n)
def tub(x, axis):
    n = x.shape[axis]; return x.mean(axis) + stats.t.ppf(0.95, n-1)*x.std(axis, ddof=1)/np.sqrt(n)

hdr("3 INDEPENDENT recompute of author headline numbers (analytic nct + own-seed MC), true lead 74.67, SDs 8/6/10")
print("Stage 1 single-session go/no-go (one session, t LB on subject means > 68.67):")
for n in (16, 20, 21, 22, 24, 32):
    for T in (10, 20, 40):
        if n in (20, 21, 22) and T != 10: continue
        pa = tpow(n, sig_session(T), MARGIN)
        x = draw(n, 1, T, GATE+MARGIN); xb = draw(n, 1, T, GATE)
        pm = (tlb(x[..., 0], 1) > GATE).mean(); fg = (tlb(xb[..., 0], 1) > GATE).mean()
        print(f"  n={n:2d} T={T:2d}: analytic {pa:.3f} | MC {pm:.3f} | false stop {1-pm:.3f} | false GO @68.67 {fg:.3f}")
print("H1 at K=5, T=10 (shared subject effects):")
for n in (16, 32):
    x = draw(n, 5, 10, GATE+MARGIN); xb = draw(n, 5, 10, GATE)
    per = tlb(x, 1) > GATE; perb = tlb(xb, 1) > GATE
    pool = tlb(x.mean(2), 1) > GATE; poolb = tlb(xb.mean(2), 1) > GATE
    print(f"  n={n}: H1-S per-session power analytic {tpow(n, sig_session(10), MARGIN):.3f} MC {per.mean():.3f} (= ONE session's power, mean over 5)"
          f" | P(all 5) {per.all(1).mean():.3f} | P(>=1 of 5) {per.any(1).mean():.3f} | indep p^5 {per.mean()**5:.3f}")
    print(f"        H1-P pooled-5 analytic {tpow(n, sig_pooled(10, 5), MARGIN):.3f} MC {pool.mean():.3f} | boundary: per-session FP {perb.mean():.3f}, "
          f"P(all 5 FP) {perb.all(1).mean():.4f}, P(ANY of 5 FP) {perb.any(1).mean():.3f}, pooled FP {poolb.mean():.3f}")
print(f"  Gaussian-only pooled 16x3x10 (no detector error) analytic {tpow(16, sig_pooled(10, 3), MARGIN):.3f} vs row12 detector sim 0.836 (10 ms) / 0.668 (20 ms)")
print("Stage-1 option (i): session-1 screen at n=16 AND protected 16x3 pooled gate (Gaussian model, joint):")
x = draw(16, 3, 10, GATE+MARGIN); xb = draw(16, 3, 10, GATE)
s1 = tlb(x[..., 0], 1) > GATE; g3 = tlb(x.mean(2), 1) > GATE
s1b = tlb(xb[..., 0], 1) > GATE; g3b = tlb(xb.mean(2), 1) > GATE
print(f"  P(screen GO) {s1.mean():.3f} | P(16x3 pass) {g3.mean():.3f} | P(both) = overall power {(s1 & g3).mean():.3f} | P(16x3 pass but screened out) {(g3 & ~s1).mean():.3f} | boundary P(both) {(s1b & g3b).mean():.3f}")
print("Stage-1 option (ii): futility stop after session 1 (UB < 68.67), then 16x3 gate:")
for lead in (74.67, 68.67, 64.0, 60.0):
    x = draw(16, 3, 10, lead)
    st = tub(x[..., 0], 1) < GATE; g3 = tlb(x.mean(2), 1) > GATE
    print(f"  true {lead:.2f}: P(stop) {st.mean():.4f} | overall P(GO) = P(no stop & 16x3 pass) {(~st & g3).mean():.3f}")
print("Def B (hold-confirmed) H1 power, n=16 K=5: usable = true - 30 [- 28.24]")
for true, loss in [(74.67, 30.0), (74.67, 58.24), (104.67, 30.0), (132.91, 58.24)]:
    print(f"  true {true}, loss {loss}: per-session analytic {tpow(16, sig_session(10), true-loss-GATE):.3f} | pooled analytic {tpow(16, sig_pooled(10, 5), true-loss-GATE):.3f}")

hdr("3b sensitivity sweep (analytic for Stage-1 and H1-P; MC for H2). Flip = crosses 0.80 vs the base-case conclusion")
base = dict(sdS=8.0, sdSe=6.0, sdD=0.0, T=10, m=6.0)
def s1p(n, sdS, sdSe, sdD, T, m): return tpow(n, sig_session(T, sdS, sdSe, SD_T, sdD, 1), m)
def h1p(n, sdS, sdSe, sdD, T, m): return tpow(n, sig_pooled(T, 5, sdS, sdSe, SD_T, sdD, 1), m)
print("one-at-a-time (others at base 8/6/0/T10/m6):  Stage1 n16 | Stage1 n24 | H1-P n16 | H1-P n32")
var = [("sdS", [4, 6, 8, 10, 12]), ("sdSe", [3, 6, 9]), ("sdD", [0, 3, 6]), ("T", [5, 10, 40]), ("m", [3, 6, 9])]
for k, vals in var:
    for v in vals:
        p = dict(base); p[k] = v
        r = [s1p(16, **p), s1p(24, **p), h1p(16, **p), h1p(32, **p)]
        print(f"  {k}={v:<4}: " + " | ".join(f"{q:.3f}" for q in r))
def h2(n, E=6.0, drift=0.0, sdSe=SD_SE, sdD=0.0, T=10, nstud=3000):
    x = draw(n, 5, T, 74.67, nstud=nstud, drift=drift, sdSe=sdSe, sdD=sdD)
    tt = days-days[0]; tc = tt-tt.mean(); span = tt[-1]
    sl = (x*tc).sum(2)/(tc**2).sum(); m = sl.mean(1); hw = stats.t.ppf(0.95, n-1)*sl.std(1, ddof=1)/np.sqrt(n)
    ok_ms = ((m-hw) > -E) & ((m+hw) < E)
    ok_span = ((m-hw)*span > -E) & ((m+hw)*span < E)
    d = x[:, :, 1:]-x[:, :, :1]; md = d.mean(1); hd = stats.t.ppf(0.95, n-1)*d.std(1, ddof=1)/np.sqrt(n)
    chg = (((md-hd) > -E) & ((md+hd) < E)).all(1)
    subj = (np.abs(sl*span) < E).mean()
    return ok_ms.mean(), ok_span.mean(), chg.mean(), (ok_span & chg).mean(), subj
print("H2 'both' (span CI and all 4 changes in +-E), n=32, zero drift, MC 1500 studies; subject SD cancels within-subject:")
for k, vals in [("sdSe", [3, 6, 9]), ("sdD", [0, 3]), ("T", [10, 40]), ("E", [3, 6, 9])]:
    for v in vals:
        kw = {"sdSe": 6.0, "sdD": 0.0, "T": 10, "E": 6.0}; kw[k] = v
        _, a, b, c, _ = h2(32, nstud=1500, **kw)
        print(f"  {k}={v}: span {a:.3f} changes {b:.3f} both {c:.3f}")

hdr("3c existing gate (main_ref LeadStats.summarize): default planned vs planned= argument [r1 row 24]")
sys.path.insert(0, "/workspace/main_ref/src")
try:
    from emg_onset_lead.stats import LeadStats, PLANNED_SHAPE
    from emg_onset_lead.latency import LatencyConfig
    import inspect
    print("summarize signature has 'planned':", "planned" in str(inspect.signature(LeadStats.summarize)), "| PLANNED_SHAPE", PLANNED_SHAPE)
    def mk(nsub, nsess, lead=120.0):
        R = []
        for i in range(nsub):
            for j in range(nsess):
                for t in range(10):
                    R.append(types.SimpleNamespace(subject_id=f"s{i}", session_id=f"d{j}", lead_ms=lead+i*0.3+j*0.1+t*0.05,
                                                   true_lead_ms=lead, emg_confirmation_delay_ms=np.nan))
        return R
    for nsub, nsess, pl in [(16, 1, None), (16, 3, None), (16, 5, None), (16, 1, (16, 1)), (16, 5, (16, 5)), (32, 5, (32, 5))]:
        kw = {} if pl is None else {"planned": pl}
        r = LeadStats.summarize(mk(nsub, nsess), n_boot=50, **kw)
        print(f"  input {nsub}x{nsess} planned={pl or 'default'}: passed={r.get('pass')} bound_ok={r['gates']['lower_bound']} matches_planned_shape={r['study']['matches_planned_shape']}")
    lc = LatencyConfig(); lt = LatencyConfig(triggered=True)
    print(f"  latency.py required_ms: proportional {lc.required_ms():.2f} (conf 30 ignored: {lc.required_ms(confirmation_delay_ms=30):.2f}); triggered conf 30 -> {lt.required_ms(confirmation_delay_ms=30):.2f}; conf 58.24 -> {lt.required_ms(confirmation_delay_ms=58.24):.2f}")
except Exception as e:
    print("existing gate import/run failed:", repr(e))

hdr("4 onset timestamp: Def A / Def B arithmetic and filter delays [r1 rows 21, 32]")
def gd_ms(order, fc, fs, f=(0.5, 2, 5)):
    b, a = signal.butter(order, fc, fs=fs)
    w, gd = signal.group_delay((b, a), w=list(f), fs=fs)
    return {fi: round(g/fs*1000, 2) for fi, g in zip(f, gd)}
env = gd_ms(2, 8.0, 2000.0); d_env = env[0.5]
print("EMG 8 Hz 2nd-order Butterworth envelope group delay ms @0.5/2/5 Hz:", env)
hold = 30*u.ms; L = 74.67*u.ms; G = 68.67*u.ms; De = d_env*u.ms; M = 6*u.ms
vals = {"usable B (L-hold)": L-hold, "usable B' (L-hold-env)": L-hold-De, "needed B": G+hold, "needed B'": G+hold+De,
        "needed B +margin": G+hold+M, "needed B' +margin": G+hold+De+M, "extra lead B vs A": hold, "extra lead B' vs A": hold+De}
for k, v in vals.items(): print(f"  {k}: {v.to('ms').m:.2f} ms")
for tok in ["98.67", "126.91", "104.67", "132.91", "44.67", "16.43", "28.24"]:
    print(f"  '{tok}' count OUTLINE/OPINION/CHANGES: {FO.count(tok)}/{FP.count(tok)}/{FC_.count(tok)}")
print("  OUTLINE says 'about 30-58 ms more true lead':", "30–58 ms more true lead" in FO)
print("  detect.py: refine_s 0.1 (EMG):", "refine_s: float = 0.1" in DET, "| trigger_s documented as hold time:", "Time the threshold hold was met" in DET,
      "| onset_s back-dated:", "back-dated" in DET)
print("  OPINION: envelope delay does not shift onset_s:", ("does not shift " + BT + "onset_s") in FP)

hdr("5 B torque arithmetic withdrawn? (pint) [r1 row 35]")
ramp = 20*u.newton*u.meter/u.second
print("r1 arithmetic 30 ms x 20 N*m/s =", f"{(ramp*30*u.ms).to(u.newton*u.meter):.3f~P}")
for name, txt in [("OUTLINE", OUT), ("OPINION", OPN), ("CHANGES", CHG)]:
    hits = [l.strip()[:160] for l in txt.splitlines() if re.search(r"20 N|N·m/s|N\*m/s|0\.6 N", l)]
    print(f"  {name} lines with 20 N / N·m/s: {len(hits)}")
    for h in hits: print("     ", h)

hdr("6 H2: units (pint) and power/false-pass with span-bounded drift [r1 rows 25-26]")
E = 6*u.ms; span = 14*u.day
for dr in [0.25, 0.5]:
    s = dr*u.ms/u.day
    print(f"  slope {s:~P} x span = {(s*span).to('ms'):~P}; > E? {(s*span) > E}")
print(f"  E/span = {(E/span).to('ms/day'):.3f~P}; slope (ms/day) vs E (ms) same dimension? {(1*u.ms/u.day).dimensionality == E.dimensionality}; slope*span vs E: {(1*u.ms/u.day*span).dimensionality == E.dimensionality}")
bnd = 6.0/14
for n in (16, 32):
    for dr in (0.0, 0.25, bnd, 0.5):
        a, b, c, d2, subj = h2(n, drift=dr)
        print(f"  n={n} drift {dr:.4f} ms/day ({dr*14:.2f} ms/14 d): r1 as-written slope-in-ms {a:.3f} | span CI {b:.3f} | changes {c:.3f} | both {d2:.3f} | per-subj |slope*span|<6 {subj:.3f}")
sdiff = np.sqrt(2*(SD_SE**2 + SD_T**2/10))
print(f"  per-subject change SD {sdiff:.2f} ms; P(|change|<6) {2*stats.norm.cdf(6/sdiff)-1:.3f}")

hdr("7 mixed model recovery (statsmodels MixedLM), 3 synthetic datasets 16x5x3 dons x10 trials [r1 row 27]")
import pandas as pd, statsmodels.formula.api as smf
for rep in range(3):
    rng = np.random.default_rng(next(seeds)); rows = []
    for i in range(16):
        a_i = rng.normal(0, 8)
        for j in range(5):
            b_ij = rng.normal(0, 6)
            for k in range(3):
                c = rng.normal(0, 3)
                for t in range(10):
                    rows.append((f"s{i}", f"s{i}d{j}", f"s{i}d{j}k{k}", k*10+t, 74.67+a_i+b_ij+c+rng.normal(0, 10)))
    df = pd.DataFrame(rows, columns=["subj", "sess", "don", "tis", "lead"])
    try:
        md = smf.mixedlm("lead ~ tis", df, groups="subj", re_formula="1",
                         vc_formula={"sess": "0 + C(sess)", "don": "0 + C(don)"}).fit(reml=True)
        print(f"  rep {rep}: converged {md.converged} | subj {np.sqrt(md.cov_re.iloc[0,0]):.2f} | vc", dict(zip(md.model.exog_vc.names, np.round(np.sqrt(md.vcomp), 2))),
              f"| resid {np.sqrt(md.scale):.2f} (design 8/6/3/10)")
    except Exception as e:
        print("  rep", rep, "fit failed", repr(e)[:120])
print("  OUTLINE_r2 states don weakly identified + non-convergence:", "weakly identified" in FO and "did not converge" in FO)

hdr("8 catch trials [r1 row 40]")
z = stats.norm.ppf(0.975)+stats.norm.ppf(0.8)
print("  proposal arithmetic 2 blocks x 40 x 20% =", 2*40*0.2, "per session ->", 2*40*0.2/2, "per half")
for nc in (1, 2, 8, 16):
    mdd = z*np.sqrt(2)*SD_T/np.sqrt(nc)
    print(f"  {nc:2d}/half: per-subject MDD {mdd:.1f} ms | pooled n=16 {mdd/4:.1f} | n=32 {mdd/np.sqrt(32):.1f}")
print("  sensitivity: subject x half SD (adaptation varies by subject), 8 catch/half, pooled n=16:")
for sh in (0, 2, 3, 4, 6):
    print(f"    sd_sxh={sh}: pooled MDD {z*np.sqrt(2*(sh**2 + SD_T**2/8))/4:.1f} ms (vs 6 ms margin)")
print("  T used in H1/Stage-1 sims = 10 trials/session vs catch proposal implying >= 80 assist step trials/session")

hdr("9 citation tagging and quoted numbers vs abstracts")
for pid, name in [(21, "Rainoldi"), (17, "Waris"), (6, "Vidovic"), (3, "Kyranou"), (1, "Lenzi"), (5, "Lobo-Prat")]:
    cites = re.findall(rf"\[P{pid}(?:, abstract only)?(?:; FC row \d+)?\]", OUT + OPN)
    print(f"  P{pid} {name}: {len(cites)} cites (A+B), untagged {sum(c == f'[P{pid}]' for c in cites)}")
print("  Hashemi/Young/Hargrove cited:", [n for n in ["Hashemi", "Young", "Hargrove"] if n in OUT])
print("  Bhat line: offline per-participant + 35%/16%:", bool(re.search(r"Bhat 2026 \[P13\] is \*\*not\*\*", OUT)) and "35% / 16%" in OUT)
print("  Lenzi NEUROExos/1-DOF claimed:", bool(re.search(r"NEUROExos|1-DOF", OUT+OPN)))
fa = flat(ABS)
for q in ["approximately 10% within the same day and 25% between days", "between-day ICC of 0.80", "ICC>.7", "ICC=.8-.92", "-33% ± 4%", "-31% ± 6%",
          "seven different performance metrics", "around 1 cm electrode shift", "less than 1 min", "sweating", "a resting time of 5 minutes may not be sufficient after a contraction at 50% or 70% MVC",
          "fatigue-related increase in EMG root-mean-squared", "learning effect", "discrete position-tracking task", "adapt almost instantaneously",
          "35% and 16% of the models had an R2 > 0.5 and >0.7", "without requiring any retraining or recalibration", "92%", "75%"]:
    print(f"    abstract contains '{q[:60]}': {q in fa}")
print("  MyoPro '18 analysed' matches REV2 row 29:", "18 analysed" in open('/workspace/n1n7_precedents/REV2_corrections.md').read() and "18 analysed" in OUT)

hdr("10 block order: does counterbalancing separate the terms? (design-matrix rank) [r1 row 18]")
lat = [("T", "A", "R"), ("A", "R", "T"), ("R", "T", "A")]
rows = []
for s in range(16):
    for d in range(5):
        order = list(lat[(s+d) % 3]) + ["F", "S", "X"]   # F fresh-ref, S sweat, X fatigue: fixed positions 3-5
        for pos, blk in enumerate(order): rows.append((blk, pos))
blks = ["T", "A", "R", "F", "S", "X"]
D_blk = np.array([[1.0*(b == k) for k in blks] for b, _ in rows])
pos = np.array([p for _, p in rows], float)
D_poscat = np.array([[1.0*(p == k) for k in range(1, 6)] for _, p in rows])
X1 = np.column_stack([D_blk, pos]); X2 = np.column_stack([D_blk, D_poscat])
print(f"  blocks(6)+linear time: rank {np.linalg.matrix_rank(X1)}/{X1.shape[1]} | blocks(6)+categorical position: rank {np.linalg.matrix_rank(X2)}/{X2.shape[1]}")
core = np.isin([b for b, _ in rows], ["T", "A", "R"])
r0 = np.column_stack([D_blk[:, :3], pos])[core]
r0c = np.column_stack([D_blk[:, :3], D_poscat[:, :2]])[core]
print(f"  core blocks + linear time: rank {np.linalg.matrix_rank(r0)}/{r0.shape[1]} | core + categorical position: rank {np.linalg.matrix_rank(r0c)}/{r0c.shape[1]} (re-don separable from time)")
carry = {}
for s in range(3):
    o = lat[s]
    for a_, b_ in zip(o, o[1:]): carry[(a_, b_)] = carry.get((a_, b_), 0) + 1
print("  first-order carryover pairs in a cyclic 3x3 Latin square:", carry, "| all 6 ordered pairs present:", len(carry) == 6)

hdr("11 FAR / matched-FAR (A s5b, B Idea 2) [r1 row 28]")
print("  detect.py 'k=5 gave ~2/1000 baseline false alarms':", "~2/1000 baseline false alarms" in DET, "| 0.016/h -> 0.008/h at 1.5x -> 1.6x:", "0.016/h at 1.5x to 0.008/h at 1.6x" in DET)
print("  OUTLINE quotes them:", "~2/1000" in OUT and "0.016/h → 0.008/h" in OUT, "| r2 FAR unit 'false onsets per minute':", "false onsets per minute" in FO)
print("  matched-FAR target level / FAR range specified:", bool(re.search(r"matched FAR (of|at|=) ?\d|FAR range of \d|per minute ?(=|of) ?\d", FO + FP)))
print("  k swept for each detector incl. IMU (the lead reference moves with k):", "sweeping each detector's k" in FO)

hdr("12 consistency: values used in several places")
for k in ["0.700", "0.853", "0.937", "0.708", "0.935", "0.854", "0.986", "0.404", "0.801", "0.679", "0.783", "0.836", "0.668", "0.429", "9.59", "0.516", "0.938", "0.048"]:
    print(f"  '{k}': OUTLINE {FO.count(k)} | OPINION {FP.count(k)} | CHANGES {FC_.count(k)} | r2_out {R2O.count(k)}")
print("  s1a power table names Def A explicitly:", bool(re.search(r"Power and false-stop rate[^|]*Def A", FO)))

hdr("13 scope: torque/sizing/impulse/arm-model work tagged as a task")
for name, txt in [("OUTLINE", OUT), ("OPINION", OPN)]:
    hits = [l.strip()[:150] for l in txt.splitlines() if re.search(r"impulse|desk sim|arm model|sizing|torque", l, re.I) and re.search(r"can write now", l)]
    print(f"  {name} '[can write now]' lines mentioning torque/sizing/impulse: {len(hits)}")
    for h in hits: print("     ", h)
print("  Idea 1 parked:", "Idea 1: PARKED" in OPN, "| 'No desk sim is proposed':", "No desk sim is proposed" in OPN)
print("  Suguru55 licence NEEDS DECISION stated:", bool(re.search(r"Suguru55[^\n]*NEEDS DECISION", OUT)))
print("  adaptive-baseline claim tagged UNVERIFIED in B:", bool(re.search(r"takes most of[^\n]*UNVERIFIED", OPN)))
print("  EMD 'tens of ms' tagged UNVERIFIED:", bool(re.search(r"tens of ms \[UNVERIFIED\]", OPN)))
print("  '12-SD' occurrences:", [FO[m.start()-50:m.end()+20] for m in re.finditer("12-SD", FO)], [FP[m.start()-50:m.end()+20] for m in re.finditer("12-SD", FP)])

hdr("14 author script rerun in scratch copy (scratch_author/), byte diff vs results/r2_out.txt")
import subprocess, shutil, os
sd = "/workspace/fc_check/n1n7_outline_r2/scratch_author"; os.makedirs(sd, exist_ok=True)
shutil.copy(f"{ROOT}/scripts/r2_check.py", sd)
res = subprocess.run(["/workspace/venvs/py312/bin/python", "-I", "r2_check.py"], cwd=sd, capture_output=True, text=True)
open(f"{sd}/r2_out_rerun.txt", "w").write(res.stdout)
print("  exit", res.returncode, "| identical to author's r2_out.txt:", res.stdout == R2O)
print("  author vs FC (independent seeds/analytic): Stage-1 n16 0.700 vs 0.705/MC above; n24 0.853 vs 0.859; n32 0.937 vs 0.936; H1-S 0.708/0.935 vs 0.705/0.936; H1-P 0.854/0.986 vs 0.849/0.987")
