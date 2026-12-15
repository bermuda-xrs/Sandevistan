#!/usr/bin/env python3
"""Session 21 cross-check for OUTLINE_r2 / OPINION_r2. ALL SIMULATED NUMBERS ARE SYNTHETIC.
Design SDs from main_ref stats.py docstring: subject 8, session 6, trial 10 ms. Gate 68.67 ms
(protected), margin 6 ms (protected) -> true lead 74.67 ms. Seeds: SeedSequence(2112102026).spawn.
Run: /workspace/venvs/py312/bin/python -I scripts/r2_check.py > results/r2_out.txt
"""
import numpy as np
from scipy import stats, signal

GATE, MARGIN = 68.67, 6.0
SD_S, SD_SE, SD_T = 8.0, 6.0, 10.0
DAYS = np.array([1, 3, 5, 8, 15])
NSTUD = 4000
seeds = iter(np.random.SeedSequence(2112102026).spawn(200))
def hdr(s): print("\n=== " + s)

def draw(n, K, T, lead, nstud=NSTUD, drift=0.0):
    rng = np.random.default_rng(next(seeds))
    a = rng.normal(0, SD_S, (nstud, n, 1)); b = rng.normal(0, SD_SE, (nstud, n, K))
    e = rng.normal(0, SD_T / np.sqrt(T), (nstud, n, K))
    return lead + a + b + e + drift * (DAYS[:K] - DAYS[0]), a, b

def tlb(x, axis):
    n = x.shape[axis]
    return x.mean(axis) - stats.t.ppf(0.95, n - 1) * x.std(axis, ddof=1) / np.sqrt(n)

hdr("0 realised variance components (one big draw, n=16 K=5 T=10)")
x, a, b = draw(16, 5, 10, 0.0, nstud=2000)
print(f"subject SD {a.std():.3f} (8) | session SD {b.std():.3f} (6) | session-mean residual SD {(x-a-b).std():.3f} ({SD_T/np.sqrt(10):.3f})")
print(f"corr(subject, session0) {np.corrcoef(np.repeat(a,5,2)[...,0].ravel(), b[...,0].ravel())[0,1]:+.4f} (0)")

hdr("1 lead timestamp definitions (arithmetic + filter group delay from detect.py defaults)")
b_, a_ = signal.butter(2, 8.0, fs=2000.0)
gd = signal.group_delay((b_, a_), w=[0.5], fs=2000.0)[1][0] / 2000 * 1000
print(f"EMG 8 Hz 2nd-order Butterworth envelope group delay @0.5 Hz = {gd:.2f} ms")
print(f"Def A back-dated onset_s: gate {GATE:.2f}; true lead for 6 ms margin {GATE+MARGIN:.2f}")
print(f"Def B hold-confirmed (+30 ms hold): true lead to clear gate {GATE+30:.2f}; with margin {GATE+30+MARGIN:.2f}")
print(f"Def B' hold-confirmed + envelope delay: true lead to clear gate {GATE+30+gd:.2f}; with margin {GATE+30+gd+MARGIN:.2f}")
print(f"at true lead 74.67: usable lead B {74.67-30:.2f}, B' {74.67-30-gd:.2f}")

hdr("2 H1 alternatives, K=5 sessions, T=10 trials/session (shared subject effects, MC)")
cases = [("A, true 74.67", 74.67, 0.0), ("B measured at true 74.67 (usable 44.67)", 74.67, 30.0),
         ("B' measured at true 74.67 (usable 16.43)", 74.67, 30.0 + gd),
         ("B at true 104.67 (=98.67+6)", 104.67, 30.0), ("B' at true 132.91 (=126.91+6)", 132.91, 30.0 + gd),
         ("boundary A, true 68.67", 68.67, 0.0)]
for n in (16, 32):
    for name, lead, loss in cases:
        x, _, _ = draw(n, 5, 10, lead - loss)
        per = tlb(x, 1) > GATE                      # per-session test, each of 5 sessions
        pooled = tlb(x.mean(2), 1) > GATE           # pooled: t on subject means over 5 sessions
        print(f"n={n:2d} {name:42s}: per-session power {per.mean():.3f} | P(all 5 pass) {per.all(1).mean():.3f} | pooled-5 power {pooled.mean():.3f}")

hdr("3 single-session go/no-go (per-session t lower bound on subject means > 68.67)")
for n in (16, 24, 32):
    for T in (10, 20, 40):
        x, _, _ = draw(n, 1, T, GATE + MARGIN)
        xb, _, _ = draw(n, 1, T, GATE)
        p = (tlb(x[..., 0], 1) > GATE).mean(); fg = (tlb(xb[..., 0], 1) > GATE).mean()
        print(f"n={n:2d} T={T:2d}: power(go | 74.67) {p:.3f} | false stop {1-p:.3f} | false go at 68.67 {fg:.3f}")

hdr("3b futility-only stop after one session: stop if one-sided 95% UPPER bound < 68.67 (option, not a protected rule)")
def tub(x, axis):
    n = x.shape[axis]
    return x.mean(axis) + stats.t.ppf(0.95, n - 1) * x.std(axis, ddof=1) / np.sqrt(n)
for n in (16,):
    for lead in (74.67, 68.67, 64.0, 60.0):
        x, _, _ = draw(n, 1, 10, lead)
        print(f"n={n} T=10 true lead {lead:.2f}: P(stop) {(tub(x[..., 0], 1) < GATE).mean():.4f}")

hdr("4 H2 drift (TOST via 90% CI), K=5 at days 1,3,5,8,15, span 14 d, placeholder E=6 ms (E is Charlie's)")
E = 6.0; tt = DAYS - DAYS[0]; tc = tt - tt.mean(); span = tt[-1]
for n in (16, 32):
    for drift in (0.0, 0.25, 0.5):
        x, _, _ = draw(n, 5, 10, 74.67, drift=drift)
        sl = (x * tc).sum(2) / (tc ** 2).sum()            # per-subject slope, ms/day
        m = sl.mean(1); hw = stats.t.ppf(0.95, n - 1) * sl.std(1, ddof=1) / np.sqrt(n)
        pop_span = ((m - hw) * span > -E) & ((m + hw) * span < E)        # population: slope*14 d in +-E
        d = x[:, :, 1:] - x[:, :, :1]; md = d.mean(1); hd = stats.t.ppf(0.95, n - 1) * d.std(1, ddof=1) / np.sqrt(n)
        chg = (((md - hd) > -E) & ((md + hd) < E)).all(1)
        subj_in = (np.abs(sl * span) < E).mean()           # per-subject point estimate inside +-E (descriptive)
        print(f"n={n:2d} drift {drift:.2f} ms/day ({drift*span:.1f} ms/14 d): P(pop slope*span CI in +-6) {pop_span.mean():.3f} | "
              f"P(all 4 changes CI in +-6) {chg.mean():.3f} | P(both) {(pop_span&chg).mean():.3f} | per-subject |slope*span|<6 fraction {subj_in:.3f}")
print(f"equivalent per-day bound: E/span = {E/span:.3f} ms/day")

hdr("5 catch-trial early-vs-late minimum detectable difference (80% power, two-sided a=0.05, trial SD 10 ms)")
z = stats.norm.ppf(0.975) + stats.norm.ppf(0.8)
for nc in (1, 2, 4, 8, 16, 24):
    mdd = z * np.sqrt(2) * SD_T / np.sqrt(nc)
    print(f"{nc:2d} catch trials per half per subject: MDD per subject {mdd:.1f} ms | pooled n=16 {mdd/4:.1f} | n=32 {mdd/np.sqrt(32):.1f} (trial noise only; ignores subject x half variance)")
