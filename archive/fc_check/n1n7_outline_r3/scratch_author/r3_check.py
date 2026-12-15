#!/usr/bin/env python3
"""Session 22 (r3) numbers for OUTLINE_r3 / OPINION_r3. ALL SIMULATED NUMBERS ARE SYNTHETIC.
Gaussian variance-components model (no detector error): lead = true + subject + session + don + trial-mean.
Design SDs: subject 8, session 6, trial 10 ms (stats.py docstring); don SD 3 ms (OUTLINE §5d design).
ASSUMPTION (same as FC r2 §3b): one don contributes to each session's lead estimate, so don SD adds in full.
Gate 68.67 ms and 6 ms margin are protected -> Def A true lead 74.67 ms.
Seeds: SeedSequence(2212102026).spawn (no seed lists ending in 0; see exo-failures.md).
Run: /workspace/venvs/py312/bin/python -I scripts/r3_check.py > results/r3_out.txt
"""
import itertools
import numpy as np
from scipy import stats, optimize

GATE, MARGIN, HOLD, ENV = 68.67, 6.0, 30.0, 28.24      # ENV = envelope group delay, r2_out §1 / FC §4
TRUE_A = GATE + MARGIN
SD_S, SD_SE, SD_T, SD_D = 8.0, 6.0, 10.0, 3.0
DAYS = np.array([1, 3, 5, 8, 15])
NSTUD = 20000
seeds = iter(np.random.SeedSequence(2212102026).spawn(400))
def hdr(s): print("\n=== " + s)

def draw(n, K, T, lead, sdS=SD_S, sdSe=SD_SE, sdD=SD_D, sdT=SD_T, drift=0.0, nstud=NSTUD, parts=False):
    rng = np.random.default_rng(next(seeds))
    a = rng.normal(0, sdS, (nstud, n, 1)); b = rng.normal(0, sdSe, (nstud, n, K))
    c = rng.normal(0, sdD, (nstud, n, K)); e = rng.normal(0, sdT / np.sqrt(T), (nstud, n, K))
    x = lead + a + b + c + e + drift * (DAYS[:K] - DAYS[0])
    return (x, a, b, c, e) if parts else x

def tlb(x, axis):
    n = x.shape[axis]; return x.mean(axis) - stats.t.ppf(0.95, n - 1) * x.std(axis, ddof=1) / np.sqrt(n)
def tub(x, axis):
    n = x.shape[axis]; return x.mean(axis) + stats.t.ppf(0.95, n - 1) * x.std(axis, ddof=1) / np.sqrt(n)

def sig1(T=10, sdS=SD_S, sdSe=SD_SE, sdD=SD_D): return np.sqrt(sdS**2 + sdSe**2 + sdD**2 + SD_T**2 / T)
def sigK(K, T=10, sdS=SD_S, sdSe=SD_SE, sdD=SD_D): return np.sqrt(sdS**2 + (sdSe**2 + sdD**2 + SD_T**2 / T) / K)
def tpow(n, sig, delta):
    df = n - 1; return float(stats.nct.sf(stats.t.ppf(0.95, df), df, delta / (sig / np.sqrt(n))))
def nmin(sigfun, target=0.8, delta=MARGIN):
    for n in range(4, 400):
        if tpow(n, sigfun(), delta) >= target: return n
    return None

hdr("0 realised variance components (n=16 K=5 T=10, 2000 studies)")
x, a, b, c, e = draw(16, 5, 10, 0.0, nstud=2000, parts=True)
print(f"subject {a.std():.3f} (8) | session {b.std():.3f} (6) | don {c.std():.3f} (3) | trial-mean {e.std():.3f} ({SD_T/np.sqrt(10):.3f})")
print(f"corr(subject,session0) {np.corrcoef(np.repeat(a,5,2)[...,0].ravel(), b[...,0].ravel())[0,1]:+.4f} | corr(session,don) {np.corrcoef(b.ravel(), c.ravel())[0,1]:+.4f}")

hdr("1 Stage-1 single-session go/no-go, Def A (true 74.67), T=10: analytic nct and MC; don SD 0 vs 3")
for sdD in (0.0, 3.0):
    for n in (16, 20, 21, 22, 24, 26, 32):
        pa = tpow(n, sig1(sdD=sdD), MARGIN)
        pm = (tlb(draw(n, 1, 10, TRUE_A, sdD=sdD)[..., 0], 1) > GATE).mean()
        fg = (tlb(draw(n, 1, 10, GATE, sdD=sdD)[..., 0], 1) > GATE).mean()
        print(f"  don {sdD:.0f} n={n:2d}: analytic {pa:.3f} | MC {pm:.3f} | false stop {1-pm:.3f} | false GO @68.67 {fg:.3f}")
    print(f"  don {sdD:.0f}: smallest n with analytic power >= 0.80: {nmin(lambda: sig1(sdD=sdD))}")
print("Stage-1 under Def B (hold-confirmed): measured lead = true - loss; don 3, T=10")
for n in (16, 24, 32):
    for true, loss, lab in [(TRUE_A, HOLD, "true 74.67, -hold (usable 44.67)"), (TRUE_A, HOLD + ENV, "true 74.67, -hold-env (usable 16.43)"),
                            (GATE + HOLD + MARGIN, HOLD, "true 104.67, -hold"), (GATE + HOLD + ENV + MARGIN, HOLD + ENV, "true 132.91, -hold-env")]:
        print(f"  n={n:2d} {lab:38s}: analytic {tpow(n, sig1(), true - loss - GATE):.3f}")

hdr("2 Stage-1 options (i) and (ii) vs the protected-shape 16x3x10 gate (Gaussian t on subject means), joint MC")
for sdD in (0.0, 3.0):
    for lead in (TRUE_A, GATE):
        x = draw(16, 3, 10, lead, sdD=sdD)
        s1 = tlb(x[..., 0], 1) > GATE           # option (i) screen: session-1 LB > gate
        fut = tub(x[..., 0], 1) < GATE          # option (ii) futility stop: session-1 UB < gate
        g3 = tlb(x.mean(2), 1) > GATE           # protected-shape gate on 3-session subject means
        o1 = s1 & g3; o2 = ~fut & g3
        print(f"  don {sdD:.0f} true {lead:.2f}: P(gate alone) {g3.mean():.3f} | (i) P(screen GO) {s1.mean():.3f}, overall P(GO) {o1.mean():.3f}, "
              f"gate-passers screened out {(g3 & ~s1).mean()/g3.mean():.3f} | (ii) P(stop) {fut.mean():.4f}, overall P(GO) {o2.mean():.3f}, "
              f"gate-passers stopped {(g3 & fut).mean()/g3.mean():.4f}")

hdr("3 H1 over K=5 sessions, T=10, Def A, don 0 vs 3: H1-S single-session power and readings; H1-P pooled")
for sdD in (0.0, 3.0):
    for n in (16, 32):
        x = draw(n, 5, 10, TRUE_A, sdD=sdD); xb = draw(n, 5, 10, GATE, sdD=sdD)
        per, perb = tlb(x, 1) > GATE, tlb(xb, 1) > GATE
        pool, poolb = tlb(x.mean(2), 1) > GATE, tlb(xb.mean(2), 1) > GATE
        print(f"  don {sdD:.0f} n={n}: single-session power {per.mean():.3f} (analytic {tpow(n, sig1(sdD=sdD), MARGIN):.3f}), single-session FP {perb.mean():.3f} | "
              f"'all 5' power {per.all(1).mean():.3f} FP {perb.all(1).mean():.4f} | 'any of 5' power {per.any(1).mean():.3f} FP {perb.any(1).mean():.3f} | "
              f"H1-P power {pool.mean():.3f} (analytic {tpow(n, sigK(5, sdD=sdD), MARGIN):.3f}) FP {poolb.mean():.3f}")

hdr("4 H2 (TOST via 90% CI, E=6 placeholder; E is Charlie's): span CI, all-4-changes, both; days 1,3,5,8,15")
def h2(n, drift=0.0, E=6.0, nstud=8000, **kw):
    x = draw(n, 5, 10, TRUE_A, drift=drift, nstud=nstud, **kw)
    tt = DAYS - DAYS[0]; tc = tt - tt.mean(); span = tt[-1]
    sl = (x * tc).sum(2) / (tc**2).sum(); m = sl.mean(1); hw = stats.t.ppf(0.95, n - 1) * sl.std(1, ddof=1) / np.sqrt(n)
    sp = ((m - hw) * span > -E) & ((m + hw) * span < E)
    d = x[:, :, 1:] - x[:, :, :1]; md = d.mean(1); hd = stats.t.ppf(0.95, n - 1) * d.std(1, ddof=1) / np.sqrt(n)
    ch = (((md - hd) > -E) & ((md + hd) < E)).all(1)
    return sp.mean(), ch.mean(), (sp & ch).mean()
for sdD in (0.0, 3.0):
    for n in (16, 32, 40, 48, 56, 64):
        for drift in ((0.0, 0.25, 0.5) if n in (16, 32) else (0.0,)):
            a_, b_, c_ = h2(n, drift=drift, sdD=sdD)
            print(f"  don {sdD:.0f} n={n:2d} drift {drift:.2f} ms/day: span {a_:.3f} | changes {b_:.3f} | both {c_:.3f}")
a_, b_, c_ = h2(32, drift=6.0/14)
print(f"  boundary check don 3 n=32 drift E/14={6/14:.4f}: span {a_:.3f} (TOST false pass, nominal <=0.05)")

hdr("5 sensitivity (don SD 3 base; one or two SDs changed). Stage-1 = analytic, H2 both = MC 8000")
rows = [("base 8/6/3", {}), ("subject SD 10", {"sdS": 10.0}), ("session SD 9", {"sdSe": 9.0}),
        ("subject 10 + session 9", {"sdS": 10.0, "sdSe": 9.0}), ("don 0 (r2 sims)", {"sdD": 0.0})]
for lab, kw in rows:
    s = lambda n: tpow(n, sig1(**kw), MARGIN)
    p = lambda n: tpow(n, sigK(5, **kw), MARGIN)
    hk = {k: v for k, v in kw.items() if k != "sdS"}
    _, _, hb = h2(32, **hk)  # subject SD cancels within-subject in H2
    print(f"  {lab:24s}: Stage-1 n16 {s(16):.3f} n21 {s(21):.3f} n24 {s(24):.3f} n32 {s(32):.3f} | n for 0.8 {nmin(lambda: sig1(**kw))} | "
          f"H1-P n16 {p(16):.3f} n32 {p(32):.3f} | H2 both n32 {hb:.3f}")
print("Where Stage-1 n=24 drops below 0.80 (analytic root, don 3, others at base):")
f_s = lambda v: tpow(24, sig1(sdS=v), MARGIN) - 0.8
f_e = lambda v: tpow(24, sig1(sdSe=v), MARGIN) - 0.8
f_d = lambda v: tpow(24, sig1(sdD=v), MARGIN) - 0.8
print(f"  subject SD > {optimize.brentq(f_s, 6, 14):.2f} ms (session 6, don 3) | session SD > {optimize.brentq(f_e, 4, 12):.2f} ms (subject 8, don 3) | "
      f"don SD > {optimize.brentq(f_d, 1, 12):.2f} ms (subject 8, session 6)")
print(f"  with don 0: subject SD > {optimize.brentq(lambda v: tpow(24, sig1(sdS=v, sdD=0), MARGIN)-0.8, 6, 14):.2f} | session SD > {optimize.brentq(lambda v: tpow(24, sig1(sdSe=v, sdD=0), MARGIN)-0.8, 4, 12):.2f}")

hdr("6 block order: cyclic 3x3 Latin square vs 6-sequence Williams design (core blocks T/A/R), first-order carryover")
LAT = [("T", "A", "R"), ("A", "R", "T"), ("R", "T", "A")]
WIL = [("T", "A", "R"), ("A", "R", "T"), ("R", "T", "A"), ("R", "A", "T"), ("T", "R", "A"), ("A", "T", "R")]  # t=3 Williams = all 6 permutations
assert sorted(WIL) == sorted(itertools.permutations("TAR"))
def design(seqs, n, K):
    rows = []
    for s in range(n):
        for d in range(K):
            o = seqs[(s * K + d) % len(seqs)]
            for p, blk in enumerate(o): rows.append((blk, p, o[p - 1] if p else None))
    return rows
for name, seqs in [("Latin 3x3 cyclic", LAT), ("Williams 6-seq", WIL)]:
    for n, K in [(6, 1), (16, 1), (16, 5), (32, 5)]:
        rows = design(seqs, n, K)
        pairs = {}
        for blk, p, prev in rows:
            if prev: pairs[(prev, blk)] = pairs.get((prev, blk), 0) + 1
        B = ["T", "A", "R"]
        X = np.array([[1.0] + [1.0*(b == k) for k in B[1:]] + [1.0*(p == q) for q in (1, 2)] + [1.0*(pr == k) for k in B[1:]] for b, p, pr in rows])  # prev=T is the reference level
        print(f"  {name:16s} n={n:2d} K={K}: ordered pairs present {len(pairs)}/6, counts min {min(pairs.values())} max {max(pairs.values())} | "
              f"rank(block+position+carryover) {np.linalg.matrix_rank(X)}/{X.shape[1]}")
print("Carryover precision (rank alone does not separate the designs): SE multiplier of the 'previous block = A' (assist->next) coefficient,")
print("sqrt(diag((X'X)^-1)) x sqrt(N), per unit residual SD, model = block + position + carryover(prev A, prev R; prev T reference). Lower = better.")
for n, K in [(16, 1), (16, 5), (32, 5)]:
    out = []
    for name, seqs in [("Latin", LAT), ("Williams", WIL)]:
        rows = design(seqs, n, K); B = ["T", "A", "R"]
        X = np.array([[1.0] + [1.0*(b == k) for k in B[1:]] + [1.0*(p == q) for q in (1, 2)] + [1.0*(pr == k) for k in B[1:]] for b, p, pr in rows])
        V = np.linalg.inv(X.T @ X); out.append(f"{name} {np.sqrt(V[5, 5] * len(rows)):.2f}")
    print(f"  n={n:2d} K={K}: " + " | ".join(out))
