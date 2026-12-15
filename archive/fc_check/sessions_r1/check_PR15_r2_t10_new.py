"""FC PR #15 round 2/3 (T10 part) at head 8210348: checks of the NEW fix-round-2 claims, written independently.
N1 my own fresh false-reject sweep (my chain, new seeds 300-304; head vs 0700330 guard), Clopper-Pearson 95 %.
N2 CP recomputed on the author's quoted counts; Fisher author-vs-FC per cell; spec-table / comment / PR-body strings.
N3 probes behind the new doc statements (pre-T0 ramp boundary, -30 ms ramp half-final time, blind span, spike FAIL->PASS,
   T0 glitch). N4 equivalence of the 2 surviving mutants: proof obligations checked by exhaustive structured families +
   random traces, comparing status, t-values AND reasons. SYNTHETIC. Read-only."""
import importlib.util, re, subprocess
import numpy as np
from scipy import signal, stats
B = "/workspace/fc_check/sessions_r1/src_PR15_r2"; R = f"{B}/repo"
git = lambda *a: subprocess.run(["git", "-C", R, *a], capture_output=True, text=True, check=True).stdout
def load_src(src, name):
    p = f"/tmp/fc15r2_{name}.py"; open(p, "w").write(src)
    s = importlib.util.spec_from_file_location(name, p); m = importlib.util.module_from_spec(s); s.loader.exec_module(m); return m
SH = git("show", "8210348:scripts/t10_protocol.py"); H = load_src(SH, "head"); O = load_src(git("show", "0700330:scripts/t10_protocol.py"), "main")
assert git("show", "2d78cbd:scripts/t10_protocol.py").split("def crossing(")[1] == SH.split("def crossing(")[1], "guard code changed"
print("guard/crossing code 2d78cbd == 8210348 (from def crossing on): True")
def cp(k, n):
    return (0.0 if k == 0 else stats.beta.ppf(0.025, k, n - k + 1), 1.0 if k == n else stats.beta.ppf(0.975, k + 1, n - k))
# ---- my own chain (as check_PR15_t10.py section C)
FS = 2000.0; T0 = 0.4; N = 2000; SNR = 15.0; t = np.arange(N) / FS; W, D = 200, 14; a = np.exp(-2 * np.pi * 30.0 / FS)
sos = signal.butter(2, [20, 450], btype="bandpass", fs=FS, output="sos"); env = 1 + (SNR - 1) * (t >= T0)
def my_chain(x):
    s = signal.lfilter(np.ones(W), [1.0], np.abs(x), axis=1) / np.minimum(np.arange(1, N + 1), W)
    e = np.hstack([np.repeat(s[:, :1], D, 1), s[:, :-D]]); zi = signal.lfiltic([1 - a], [1, -a], y=[1.0])
    return signal.lfilter([1 - a], [1, -a], e, axis=1, zi=zi[0] * e[:, :1])[0]
def chain_batch(rr, M, sn, K=300):
    ys = []
    for _ in range(M):
        c = signal.sosfilt(sos, rr.standard_normal((K, N + 400)), axis=1)[:, 400:]
        y = my_chain(c / c[:, :600].std(1, keepdims=True) * env); stp = (y[:, 1500:].mean(1) - y[:, :800].mean(1)).mean()
        ys.append(y + rr.standard_normal(y.shape) * sn * stp)
    return np.mean(ys, 0)
key = lambda x: "T0" if "T0 sample" in x else "hold" if "does not hold" in x else "other"
AUTH = {(10, .05): 0, (10, .10): 1, (10, .15): 54, (10, .20): 187, (10, .25): 406, (10, .30): 746,
        (20, .05): 0, (20, .10): 0, (20, .15): 3, (20, .20): 39, (20, .25): 122, (20, .30): 222}  # results/fix2_false_reject_head.txt
FCR1 = {(10, .05): 0, (10, .10): 1, (10, .15): 65, (10, .20): 198, (10, .25): 402, (10, .30): 703,
        (20, .05): 0, (20, .10): 0, (20, .15): 6, (20, .20): 34, (20, .25): 125, (20, .30): 246}  # check_PR15_t10_out.txt section K
print("\n== N1. FC fresh sweep (seeds 300-304, 5 x 300 runs per cell), head guard vs 0700330 guard")
MINE = {}
for M in (10, 20):
    for sn in (0.05, 0.10, 0.15, 0.20, 0.25, 0.30):
        k = n = ko = 0; why = {"T0": 0, "hold": 0, "other": 0}; mx = 0.0
        for seed in range(300, 305):
            y = chain_batch(np.random.default_rng(seed), M, sn); g = H.guard(y); go = O.guard(y); rat = g["step"] / g["base_sd"]
            n += len(y); k += int((~g["valid"]).sum()); ko += int((~go["valid"]).sum())
            for i, rs in enumerate(g["reasons"]):
                if rs:
                    mx = max(mx, float(rat[i]))
                    for kk in {key(x) for x in rs}: why[kk] += 1
        MINE[(M, sn)] = k; lo, hi = cp(k, n); loo, hio = cp(ko, n)
        fa = stats.fisher_exact([[k, n - k], [AUTH[(M, sn)], 1500 - AUTH[(M, sn)]]])[1]
        print(f"  M={M:2d} {sn:.0%}: head {k}/{n} = {100*k/n:.1f} % [{100*lo:.1f}, {100*hi:.1f}] reasons {why} max step/SD(INVALID) {mx:.1f}"
              f" | before {ko}/{n} = {100*ko/n:.1f} % [{100*loo:.1f}, {100*hio:.1f}] | author {AUTH[(M, sn)]}/1500, Fisher p {fa:.3f} | FC r1 {FCR1[(M, sn)]}/1500")
print("\n== N2. CP 95 % on the author's counts vs the spec table")
md = git("show", "8210348:docs/t10-assist-arrived.md")
row10 = [l for l in md.splitlines() if l.strip().startswith("| 10, now")][0]; row20 = [l for l in md.splitlines() if l.strip().startswith("| 20, now")][0]
print(" ", row10.strip()); print(" ", row20.strip())
for M in (10, 20):
    print(f"  M={M}:", "; ".join(f"{sn:.0%} {AUTH[(M, sn)]}/1500 = {100*AUTH[(M, sn)]/1500:.1f} % ({100*cp(AUTH[(M, sn)], 1500)[0]:.1f}-{100*cp(AUTH[(M, sn)], 1500)[1]:.1f})" for sn in (.10, .15, .20, .25, .30)))
pooled = {c: (AUTH[c] + MINE[c] + FCR1[c]) / 4500 for c in AUTH}
print("  pooled 4500 per cell (author + FC r1 + FC r2):", {f"M{c[0]} {c[1]:.0%}": f"{100*v:.1f} %" for c, v in pooled.items() if v})
for x in (20, 25, 30, 32.1): print(f"  Gaussian T0-only 2*Phi(-0.1*{x}) = {2 * stats.norm.sf(0.1 * x):.4f}")
body = open(f"{B}/pr15_body.md").read()
for s_, src_ in (("step/SD up to 32", md + body), ("up to 31", SH), ("up to 32", SH), ("175 of the 187", md), ("119 of 406", md)):
    print(f"  {s_!r} present: {s_ in src_}")
print("\n== N3. probes of the new doc statements (head assist_arrived, noise-free unless stated)")
tm = H.tm; T = lambda tr: np.tile(tr, (10, 1))
ramp = lambda d, r, s=1.0: s * np.clip((tm - T0 - d / 1e3) / (r / 1e3), 0, 1); stp = lambda at, s=1.0: s * (tm >= T0 + at / 1e3)
print("-- ramp starting D ms before T0 (rise 100 ms): status; offset/step; time the ramp reaches half its final value")
for Dd in (5, 8, 9, 10, 10.5, 11, 12, 15, 20, 30):
    tr = ramp(-Dd, 100); r = H.assist_arrived(T(tr)); half = (tm[np.argmax(tr >= 0.5 * tr[-1])] - T0) * 1e3
    exact = -Dd + 50.0
    print(f"  D={Dd:4}: {r['status']:7s} offset/step {r['start_offset']/r['step']:.4f}  t50 read {r['t50']:.2f}  half-final {half:.2f} ms (continuous {exact:.2f})")
for Dd, rise in ((10, 50), (10, 200), (5, 50), (20, 300)):
    r = H.assist_arrived(T(ramp(-Dd, rise))); print(f"  D={Dd} rise {rise}: {r['status']} offset/step {r['start_offset']/r['step']:.4f}")
print("-- late part L at X ms on a plateau step P (40/60 split = L/P 1.5): first X that PASSES; analytic edge 600 - 0.15*50*P/L")
for P_, L_ in ((0.8, 1.2), (1.0, 1.0), (1.0, 0.6), (1.0, 2.0)):
    xs = np.arange(560, 600, 0.5); st_ = [H.assist_arrived(T(stp(20, P_) + stp(X, L_)))["status"] for X in xs]
    first_pass = next(X for X, s_ in zip(xs, st_) if s_ == "PASS" and all(q == "PASS" for q in st_[list(xs).index(X):]))
    print(f"  P {P_} L {L_} (L/F {L_/(P_+L_):.2f}): PASS from {first_pass} ms (analytic {600 - 0.15 * 50 * P_ / L_:.2f}); moves t50: {L_ > P_}")
print("-- spike x8 in 1 of 10 repeats on ramp 40/140 (true t50 110 ms, FAIL)")
base = H.assist_arrived(T(ramp(40, 140))); print("  no spike:", base["status"], round(base["t50"], 2))
res = []
for X in np.arange(80, 112, 0.5):
    x = T(ramp(40, 140)); x[0, int(round((T0 + X / 1e3) * FS))] = 8.0; r = H.assist_arrived(x); res.append((X, r["status"], r["t50"]))
pas = [X for X, s_, _ in res if s_ == "PASS"]; print(f"  PASS for spike at {min(pas)}-{max(pas)} ms; statuses at 85/87.5/90/100/100.5/105: "
      f"{[(X, s_, round(tt, 1)) for X, s_, tt in res if X in (85, 87.5, 90, 100, 100.5, 105)]}")
print("-- glitch in 1 of 10 repeats at T0 offset o on valid ramp 20/100")
for amp in (0.9, 0.99, 1.0, 1.01, 1.05, 1.5):
    out = []
    for o in (-1, 0, 1):
        x = T(ramp(20, 100)); x[0, int(round(T0 * FS)) + o] = amp; out.append(H.assist_arrived(x)["status"])
    print(f"  amp {amp}: T0-1/T0/T0+1 -> {out}")
print("\n== N4. equivalence of the 2 surviving mutants (status, t-values, reasons)")
MUTS = {"abs(step) removed in settle": ("if not abs(drift[i]) <= SETTLE_TOL * abs(step[i]):", "if not abs(drift[i]) <= SETTLE_TOL * step[i]:"),
        "never-crossing -> held": ("hit[i].any() and np.median", "np.median")}
MM = {k: load_src(SH.replace(a_, b_), f"m{i}") for i, (k, (a_, b_)) in enumerate(MUTS.items())}
# proof obligations, checked numerically on the code paths:
#  (1) abs mutant differs only if step < 0 (abs(step) != step). Then the K_NOISE check (step > 10 * base_sd, base_sd >= 0)
#      already fails -> INVALID in both. So status/valid/passed equal; only the reasons list can differ.
#  (2) never-crossing mutant differs only if hit[i] has no True. crossing() uses the identical thr and hit mask, so t50 is
#      NaN -> 't50 > 0' fails -> INVALID in both. Again only reasons can differ.
src_c = SH.split("def crossing(")[1].split("def t50")[0]; src_cc = SH.split("def crossing_confirmed(")[1].split("def guard")[0]
print("  crossing() and crossing_confirmed() use the same thr/hit expressions:",
      "thr = base + frac * (ss - base)" in src_c and "thr = base + frac * (y[:, PLAT].mean(axis=1) - base)" in src_cc
      and "hit = (y >= thr[:, None]) & (tm >= T0)[None, :]" in src_c and "hit = (y >= thr[:, None]) & (tm >= T0)[None, :]" in src_cc)
g_ = np.random.default_rng(15)
def rnd():
    kind = g_.integers(0, 8); sgn = g_.choice([-1.0, 1.0]); size = 10 ** g_.uniform(-2, 2)
    y = sgn * size * np.clip((tm - T0 - g_.uniform(-0.1, 0.6)) / (10 ** g_.uniform(-3, -0.2)), 0, 1)
    if kind == 1: y = -np.abs(y)
    if kind == 2: y = y + np.cumsum(g_.standard_normal(N)) * size * g_.uniform(0, 0.1)
    if kind == 3: y = np.where(tm >= T0, -size, 0.0)           # never crosses
    if kind == 4: y = np.zeros(N)
    if kind == 5: y = size * np.sin(2 * np.pi * g_.uniform(0.5, 30) * tm)
    if kind == 6: y = y + g_.normal() * size * (tm >= T0 + g_.uniform(0, 0.6))
    return np.tile(y, (10, 1)) + g_.standard_normal((10, N)) * size * g_.uniform(0, 0.5) * (g_.random() < 0.8)
cnt = {k: dict(status=0, tvals=0, reasons=0) for k in MM}; stat = {}; ex = {}
for _ in range(20000):
    x = rnd(); r = H.assist_arrived(x); stat[r["status"]] = stat.get(r["status"], 0) + 1
    for k, m in MM.items():
        q = m.assist_arrived(x)
        cnt[k]["status"] += q["status"] != r["status"] or q["passed"] != r["passed"]
        cnt[k]["tvals"] += not all(np.array_equal(q[f], r[f], equal_nan=True) for f in ("t10", "t50", "t90"))
        if q["reasons"] != r["reasons"]:
            cnt[k]["reasons"] += 1; ex.setdefault(k, (r["status"], r["reasons"], q["reasons"]))
print("  20000 random traces, head statuses:", stat)
for k in MM: print(f"  {k}: status/passed diffs {cnt[k]['status']}, t-value diffs {cnt[k]['tvals']}, reasons diffs {cnt[k]['reasons']}")
for k, (s_, a_, b_) in ex.items(): print(f"   example {k}: status {s_}; head reasons {[z[:45] for z in a_]} | mutant {[z[:45] for z in b_]}")
# direct guard() rows incl. min_step < 0 (abs mutant) and NaN rows
yy = np.vstack([np.where(tm >= T0, -1.0, 0.0), -np.clip((tm - T0 - 0.02) / 0.1, 0, 1), np.zeros(N), np.full(N, np.nan)])
for k, m in MM.items():
    for ms in (0.5, -100.0):
        gh, gm = H.guard(yy, ms), m.guard(yy, ms)
        print(f"  guard() rows [never-crossing, reversed ramp, zeros, NaN], min_step {ms}: valid equal {np.array_equal(gh['valid'], gm['valid'])},"
              f" passed equal {np.array_equal(gh['passed'], gm['passed'])}, reasons equal per row {[a == b for a, b in zip(gh['reasons'], gm['reasons'])]}")
