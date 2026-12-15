"""FC ROUND 1/3 check of PR #15 (T10 part) at head 2d78cbd: full rerun of check_PR13_r2.py at the new head, my guard extended
independently from the new spec rows (Quiet at T0, Unchanged after T0+550, Crossing holds). ALL SYNTHETIC. Read-only.
A diff scope; B author rerun + hashes + stdout guard claims; C independent chain + my own guard (false-reject on
the 4000 synthetic runs, guard-margin claims); D adversarial probes of assist_arrived(); E noise-only Monte Carlo
(white / random walk / pink); F valid-assist false-reject sweeps (2nd-order overshoot, ramps, heavier noise);
G masking example; H session-14 tail + settle-sweep claims; I mutation of the guard vs tests/test_t10_guard.py."""
import hashlib, importlib.util, json, os, shutil, subprocess, sys
import numpy as np, pint
from scipy import signal, stats

U = pint.UnitRegistry(); Q = U.Quantity
B = "/workspace/claude_sessions/16_r2-minors/fc_reruns"; R = "/workspace/sv-r2minors"; RUNS = f"{B}/out/runs15"
HEAD, OLD = "82103483384e53a8fbc9af99a4e0659a7b8359a5", "0700330"
git = lambda *a: subprocess.run(["git", "-C", R, *a], capture_output=True, text=True, check=True).stdout
sha = lambda p: hashlib.sha256(open(p, "rb").read()).hexdigest()[:16]
R1_HASH = {"t10_criterion.json": "c1b1df8e707856dd", "t10_criterion.md": "b95f1ad8806b534e",
           "t10_protocol.json": "efb6ead5ab4e73a9", "t10_protocol.md": "f7db7f6e5708afbf"}  # round-1 hashes

print("== A. diff scope 0700330..2d78cbd ==")
print("HEAD", git("rev-parse", "HEAD").strip())
print(git("diff", "--stat", OLD, HEAD).strip())
print("docs/t10 changed:", git("diff", "--name-only", OLD, HEAD, "--", "docs/t10").strip() or "none")
print("base..head files:", git("diff", "--name-status", "0700330", HEAD).split())
src = git("show", f"{HEAD}:scripts/t10_protocol.py")
print("file-wide noqa present:", "# ruff: noqa" in src, "| per-line noqa count:", src.count("# noqa: E501"))

print("\n== B. author rerun at head ==")
od = f"{RUNS}/2d78cbd"; os.makedirs(od, exist_ok=True); p = f"{RUNS}/t10_protocol_2d78cbd.py"; open(p, "w").write(src)
out = subprocess.run([sys.executable, p, od], capture_output=True, text=True, check=True).stdout
open(f"{RUNS}/stdout_2d78cbd.txt", "w").write(out)
h = {f: sha(f"{od}/{f}") for f in sorted(os.listdir(od))}
com = {f: sha(f"{R}/docs/t10/{f}") for f in sorted(os.listdir(f"{R}/docs/t10"))}
print("rerun   ", h); print("commit  ", com); print("rerun==committed==round-1:", h == com == R1_HASH)
for l in out.splitlines():
    if l.startswith("guard"): print(" ", l)
s14 = "/workspace/claude_sessions/14_t10-fix/results/t10_protocol_stdout.txt"
if os.path.exists(s14):
    print("stdout == session-14 saved stdout:", open(s14).read() == out)

print("\n== C. independent chain + own guard ==")
FS = 2000.0; T0 = 0.4; N = 2000; SNR = 15.0; LIM = 100.0
t = np.arange(N) / FS
sos = signal.butter(2, [20, 450], btype="bandpass", fs=FS, output="sos")
W, D = 200, 14; a = np.exp(-2 * np.pi * 30.0 / FS)
def mav(x):
    s = signal.lfilter(np.ones(W), [1.0], np.abs(x), axis=1); return s / np.minimum(np.arange(1, N + 1), W)
def my_chain(x):
    e = mav(x); e = np.hstack([np.repeat(e[:, :1], D, 1), e[:, :-D]])
    zi = signal.lfiltic([1 - a], [1, -a], y=[1.0]); return signal.lfilter([1 - a], [1, -a], e, axis=1, zi=zi[0] * e[:, :1])[0]
BA, PL, PA, PB = slice(300, 800), slice(1500, 1900), slice(1500, 1700), slice(1700, 1900)
def my_cross(y, f):
    b = y[:, BA].mean(1); s = y[:, PL].mean(1); th = b + f * (s - b); out = np.full(len(y), np.nan)
    for i in range(len(y)):
        k = np.nonzero(y[i, 800:] >= th[i])[0]
        if k.size: out[i] = k[0] / FS * 1e3
    return out
GUARD_NEW = True
def my_guard(y, floor=0.5, k=10.0, tol=0.15):  # my reading of the spec table, written independently
    b = y[:, BA].mean(1); st = y[:, PL].mean(1) - b; sd = y[:, BA].std(1, ddof=1)
    dr = y[:, PB].mean(1) - y[:, PA].mean(1); t50 = my_cross(y, 0.5)
    # round-2 rows of the spec table (PR #15), my own reading: T0 sample within 10 % of step of base mean;
    # mean of T0+550..600 within 15 % of step of plateau mean; median of 10 ms (20 samples) from first t50
    # crossing >= base + 0.75*0.5*step
    i0 = 800; st0 = y[:, i0] - b; tl = y[:, 1900:].mean(1) - y[:, PL].mean(1); th = b + 0.5 * st
    hold = np.zeros(len(y), bool)
    for i in range(len(y)):
        kk = np.nonzero(y[i, 800:] >= th[i])[0]
        if kk.size: f = 800 + kk[0]; hold[i] = np.median(y[i, f:f + 20]) >= b[i] + 0.375 * st[i]
    ok = (st > k * sd) & (st > floor) & (t50 > 0) & (np.abs(dr) <= tol * np.abs(st)) & (np.abs(st0) <= 0.10 * np.abs(st)) \
         & (np.abs(tl) <= tol * np.abs(st)) & hold
    if not GUARD_NEW: ok = (st > k * sd) & (st > floor) & (t50 > 0) & (np.abs(dr) <= tol * np.abs(st))
    return dict(step=st, sd=sd, drift=dr, t50=t50, valid=ok, passed=ok & (t50 <= LIM), start=st0, tail=tl, hold=hold)
rng = np.random.default_rng(7); env = 1 + (SNR - 1) * (t >= T0)
def gen_noise(K):
    c = signal.sosfilt(sos, rng.standard_normal((K, N + 400)), axis=1)[:, 400:]; return c / c[:, :600].std(1, keepdims=True) * env
def gen_sine(K):
    ph = rng.uniform(0, 2 * np.pi, (K, 1)); return np.sqrt(2) * np.sin(2 * np.pi * 150 * t + ph) * env
ens_all = {}
for sn in (0.02, 0.05):
    for name, M, g in (("single trial, noise carrier", 1, gen_noise), ("mean of 10, noise carrier", 10, gen_noise),
                       ("mean of 20, noise carrier", 20, gen_noise), ("single trial, 150 Hz sine carrier", 1, gen_sine)):
        ys = []
        for _ in range(M):
            y = my_chain(g(1000)); st = (y[:, 1500:].mean(1) - y[:, :800].mean(1)).mean()
            ys.append(y + rng.standard_normal(y.shape) * sn * st)
        if M >= 10: ens_all[f"{name}|{sn}"] = (np.mean(ys, 0), np.array(ys))
spec = importlib.util.spec_from_file_location("t10h", p); T = importlib.util.module_from_spec(spec); spec.loader.exec_module(T)
AA = T.assist_arrived; tm = T.tm
assert np.array_equal(tm, t)
ac = json.load(open(f"{R}/docs/t10/t10_criterion.json"))
for k, (ens, ys) in ens_all.items():
    m = my_guard(ens); g = T.guard(ens)
    r_sd = m["step"] / m["sd"]; dr = np.abs(m["drift"]) / m["step"]
    print(f"{k:32s} mine invalid {int((~m['valid']).sum())}/1000, author invalid {int((~g['valid']).sum())}/1000, "
          f"status agree {bool(np.array_equal(m['valid'], g['valid']) and np.array_equal(m['passed'], g['passed']))}, "
          f"n_pass mine {int(m['passed'].sum())} json {ac[k]['n_pass']} | min step {m['step'].min():.4f} min step/SD {r_sd.min():.1f} "
          f"| |drift|/step mean {dr.mean():.4f} SD {dr.std(ddof=1):.4f} max {dr.max():.4f} | min t50 {np.nanmin(m['t50']):.2f}")
allstep = np.concatenate([my_guard(e)["step"] for e, _ in ens_all.values()])
alld = np.concatenate([np.abs(my_guard(e)["drift"]) / my_guard(e)["step"] for e, _ in ens_all.values()])
print(f"ALL 4000: min step {allstep.min():.4f}, max |drift|/step {alld.max():.4f}; headroom to SETTLE_TOL {0.15 / alld.max():.2f}x")
alls = np.concatenate([np.abs(my_guard(e)["start"]) / my_guard(e)["step"] for e, _ in ens_all.values()])
allt = np.concatenate([np.abs(my_guard(e)["tail"]) / my_guard(e)["step"] for e, _ in ens_all.values()])
for k, (ens, ys) in ens_all.items():
    m = my_guard(ens); print(f"  {k:32s} max |T0 offset|/step {np.max(np.abs(m['start']) / m['step']):.4f}  max |tail|/step {np.max(np.abs(m['tail']) / m['step']):.4f}  hold all {bool(m['hold'].all())}")
print(f"ALL 4000 (new rows): max |T0 offset|/step {alls.max():.4f}, max |tail|/step {allt.max():.4f}")
print(f"P(z>5)={stats.norm.sf(5):.4g}; samples after T0 = {int((t >= T0).sum())}; union bound = {stats.norm.sf(5) * (t >= T0).sum():.4g}")

print("\n== D. adversarial probes of author assist_arrived() at head (my guard alongside) ==")
REPS = 10
def ramp(delay, rise, size=1.0): return size * np.clip((t - T0 - delay / 1e3) / (rise / 1e3), 0, 1)
def step(at_ms, size=1.0): return size * (t >= T0 + at_ms / 1e3)
def rep(tr, sd=0.0, seed=1, reps=REPS): return np.tile(tr, (reps, 1)) + np.random.default_rng(seed).standard_normal((reps, N)) * sd
def true_t50(tr_fine_fn):  # first time (ms after T0) a clean response reaches half its FINAL value, 0.01 ms grid
    tt = np.arange(0, 5, 1e-5); r = tr_fine_fn(tt); fin = r[-1]; return tt[np.argmax(r >= 0.5 * fin)] * 1e3
def probe(label, tr, note=""):
    try:
        r = AA(tr); mg = my_guard(np.asarray(tr, float).mean(0, keepdims=True))
        mine = "PASS" if mg["passed"][0] else ("FAIL" if mg["valid"][0] else "INVALID")
        print(f"{label:66s} {r['status']:7s} t50 {r['t50']:8.2f} step {r['step']:9.4g} SD {r['baseline_sd']:8.3g} "
              f"drift/step {r['plateau_drift'] / r['step'] if r['step'] else float('nan'):+.3f} mine {mine} {note} {r['reasons'] if r['reasons'] else ''}")
        return r
    except Exception as ex:
        print(f"{label:66s} {type(ex).__name__}: {ex}")
probe("zero torque", np.zeros((REPS, N)))
probe("constant offset 3.0, no step", np.full((REPS, N), 3.0))
for sd in (0.001, 0.02, 0.2, 1.0): probe(f"white noise only SD {sd}", rep(np.zeros(N), sd, 1))
probe("reversed step -1 at 20 ms + noise 0.01", -rep(step(20), 0.01))
probe("reversed step -1 at 20 ms, clean", -rep(step(20)))
probe("dip -0.3 at 10 ms then +1 at 40 ms", rep(-0.3 * ((t >= T0 + .01) & (t < T0 + .04)) + step(40), 0.01))
print("-- near the K_NOISE threshold (per-trial noise SD s, ensemble SD ~ s/sqrt(10)); step 1.0 at 20 ms")
for ratio in (8, 9, 9.8, 10.2, 11, 12):
    s = 1.0 / ratio * np.sqrt(REPS); probe(f"  step/ensSD target {ratio}", rep(step(20), s, 3))
print("-- near the 0.5 floor (clean, noise 1e-4)")
for sz in (0.49, 0.5, 0.5000001, 0.51): probe(f"  step size {sz}", rep(step(20, sz), 1e-4))
print("  step 0.2, min_step=0.1 override ->", AA(rep(step(20, 0.2), 1e-4), min_step=0.1)["status"])
print("-- slow ramps (delay/rise ms)")
for dl, rs in ((0, 350), (50, 300), (100, 250), (300, 400), (200, 400), (0, 500), (60, 80)):
    probe(f"  ramp {dl}/{rs} true t50 {dl + rs / 2:.1f}", rep(ramp(dl, rs)))
print("-- overshoot + settle (2nd order, 20 ms delay)")
def so(fn, z):
    sys2 = signal.lti([(2 * np.pi * fn) ** 2], [1, 2 * z * 2 * np.pi * fn, (2 * np.pi * fn) ** 2]); return sys2
for fn, z in ((30, 0.2), (10, 0.3), (5, 0.2), (3, 0.3), (2, 0.2), (2, 0.5), (1.5, 0.1)):
    s2 = so(fn, z); _, yr, _ = signal.lsim(s2, (t >= T0 + 0.02) * 1.0, t)
    tl = np.arange(0, 20, 1e-4); _, yl = signal.step(s2, T=tl); tt50 = 20 + tl[np.argmax(yl >= 0.5)] * 1e3
    probe(f"  fn {fn} Hz zeta {z} (true t50 {tt50:.2f})", rep(yr, 0.01))
print("-- late settling")
probe("  FC r1 slow ramp 300/400", rep(ramp(300, 400)))
probe("  40% at 20 ms + 60% ramp 300..700 (author test)", rep(step(20, .4) + ramp(300, 400, .6), 0.01))
probe("  40% at 20 ms + 60% step at 551 ms, size 1 (floor catches)", rep(step(20, .4) + step(551, .6), 0.01))
for tot_ in (2.0, 10.0):
    for late in (551, 560, 590):
        probe(f"  size {tot_}: 40% at 20 ms + 60% at {late} ms (after plateau window), true t50 {late}", rep(step(20, .4 * tot_) + step(late, .6 * tot_), 0.01 * tot_))
probe("  45% at 20 ms + 55% exp tau 100 ms from 20 ms", rep(step(20, .45) + .55 * (1 - np.exp(-np.clip(t - T0 - .02, 0, None) / .1)) * (t >= T0 + .02), 0.01))
probe("  first-order tau 120 ms, delay 20 (true t50 %.2f)" % (20 + 120 * np.log(2)), rep((1 - np.exp(-np.clip(t - T0 - .02, 0, None) / .12)), 0.0))
print("-- offset / bias")
base = rep(ramp(20, 100), 0.02, 5)
r0 = AA(base)
for off in (5.0, -5.0, 1000.0):
    r = AA(base + off); print(f"  offset {off:+8.1f}: status {r['status']} t50 {r['t50']:.2f} (no offset {r0['t50']:.2f}) equal {r['t50'] == r0['t50']}")
for sl in (0.05, 0.2, 0.5):  # sensor drift slope per s added to a valid assist
    probe(f"  valid ramp 20/100 + linear sensor drift {sl}/s", base + sl * t)
probe("  torque pre-rises 30 ms before T0 (ramp -30/100)", rep(ramp(-30, 100), 0.01))
probe("  single-sample glitch: slow ramp 150/150 (true t50 225) + 1 trial spike 8x at 10 ms",
      (lambda x: (x.__setitem__((0, int((T0 + .01) * FS)), 8.0), x)[1])(rep(ramp(150, 150), 0.01)))
print("-- input validation")
for lab, x in (("empty (0,0)", np.empty((0, 0))), ("empty (10,0)", np.empty((10, 0))), ("1-D", ramp(20, 100)),
               ("9 repeats", rep(ramp(20, 100), reps=9)), ("one NaN", (lambda x: (x.__setitem__((0, 900), np.nan), x)[1])(rep(ramp(20, 100)))),
               ("one +inf", (lambda x: (x.__setitem__((3, 5), np.inf), x)[1])(rep(ramp(20, 100)))),
               ("wrong length N-1", rep(ramp(20, 100))[:, :-1]), ("python list", rep(ramp(20, 100)).tolist()),
               ("3-D", rep(ramp(20, 100))[None])):
    probe(f"  {lab}", x)

print("\n== E. noise-only Monte Carlo (no assist at all): fraction NOT INVALID, fraction PASS ==")
def pink(g, n, k):
    f = np.fft.rfftfreq(n); s = np.where(f > 0, 1 / np.sqrt(np.maximum(f, 1e-12)), 0)
    x = np.fft.irfft((g.standard_normal((k, f.size)) + 1j * g.standard_normal((k, f.size))) * s, n); return x / x.std(1, keepdims=True)
for kind in ("white", "random walk", "pink"):
    for scale in (0.01, 1.0):
        nv = npass = 0; NS = 300
        for seed in range(NS):
            g = np.random.default_rng(1000 + seed)
            if kind == "white": x = g.standard_normal((REPS, N)) * scale
            elif kind == "random walk": x = np.cumsum(g.standard_normal((REPS, N)), 1) * scale
            else: x = pink(g, N, REPS) * scale
            r = AA(x); nv += r["status"] != "INVALID"; npass += r["passed"]
        print(f"  {kind:12s} scale {scale:5}: not-INVALID {nv}/{NS}, PASS {npass}/{NS}")
# common-mode random walk (same drift in every repeat, i.e. sensor drift not averaged out)
nv = npass = 0
for seed in range(1000):
    g = np.random.default_rng(5000 + seed); w = np.cumsum(g.standard_normal(N)) * 0.05
    r = AA(np.tile(w, (REPS, 1)) + g.standard_normal((REPS, N)) * 0.001); nv += r["status"] != "INVALID"; npass += r["passed"]
print(f"  common-mode random walk x0.05 (floor 0.5): not-INVALID {nv}/1000, PASS {npass}/1000")

print("\n== F. valid-assist false-reject sweeps ==")
# 2nd-order responses, delay 20 ms: valid = true t50 <= 100 ms and |y-1| <= 2 % for all t >= T0+350 ms
fr = tot = 0; ex = []
for fn in (1.0, 1.5, 2, 3, 4, 5, 7, 10, 15, 20, 30, 50):
    for z in (0.1, 0.15, 0.2, 0.3, 0.5, 0.7, 1.0, 1.5):
        _, yr, _ = signal.lsim(so(fn, z), (t >= T0 + 0.02) * 1.0, t)
        tt5 = (t[np.argmax(yr >= 0.5)] - T0) * 1e3; settled = np.all(np.abs(yr[t >= T0 + 0.35] - 1) <= 0.02)
        if tt5 <= LIM and settled:
            tot += 1; r = AA(rep(yr, 0.02, 9))
            if r["status"] != "PASS": fr += 1; ex.append((fn, z, r["status"], r["reasons"]))
print(f"  2nd-order settled-by-350ms valid assists: rejected/failed {fr}/{tot}", ex[:5])
fr = tot = 0; ex = []
for dl in range(0, 101, 10):
    for rs in (1, 20, 50, 100, 150, 200, 250, 300, 340):
        if dl + rs <= 350 and dl + rs / 2 <= LIM:
            tot += 1; r = AA(rep(ramp(dl, rs), 0.02, 2))
            if r["status"] != "PASS": fr += 1; ex.append((dl, rs, r["status"], r["reasons"]))
print(f"  linear ramps settled by 350 ms with t50 <= 100: rejected/failed {fr}/{tot}", ex[:5])
# heavier per-trial sensor noise on the synthetic chain (fresh draws), 10 and 20 repeats
for M in (10, 20):
    for sn in (0.05, 0.1, 0.2, 0.3, 0.5):
        rr = np.random.default_rng(77); ys = []
        for _ in range(M):
            c = signal.sosfilt(sos, rr.standard_normal((300, N + 400)), axis=1)[:, 400:]
            y = my_chain(c / c[:, :600].std(1, keepdims=True) * env); stp = (y[:, 1500:].mean(1) - y[:, :800].mean(1)).mean()
            ys.append(y + rr.standard_normal(y.shape) * sn * stp)
        g = T.guard(np.mean(ys, 0)); inv = ~g["valid"]; mgF = my_guard(np.mean(ys, 0))
        why = {}
        for rs_ in np.array(g["reasons"], dtype=object)[inv]:
            for x in rs_: why[x.split(" ")[0] + ("SD" if "SD" in x else "floor" if "floor" in x else "")] = why.get(x.split(" ")[0] + ("SD" if "SD" in x else "floor" if "floor" in x else ""), 0) + 1
        print(f"  synthetic chain M={M} sensor noise {sn:.0%}: INVALID {int(inv.sum())}/300 (mine {int((~mgF['valid']).sum())}, agree {bool(np.array_equal(mgF['valid'], g['valid']))}) {why}")

print("\n== G. masking example (ensemble rule, decision A) at head ==")
for nf, late in ((6, 400), (6, 300), (5, 300), (6, 560), (6, 551), (7, 200)):
    for nz in (0.0, 0.02):
        tr = rep(np.zeros(N), nz, 11) + np.array([step(20)] * nf + [step(late)] * (10 - nf)); r = AA(tr)
        ptr = T.t50(tr); nn = int(np.isnan(ptr).sum()); pt = np.nanmean(ptr)
        print(f"  {nf}x20 ms + {10 - nf}x{late} ms noise {nz}: status {r['status']} ens t50 {r['t50']:.2f} | per-trial t50 mean {pt:.2f} "
              f"(NaN {nn}; per-trial max {np.nanmax(ptr):.2f}) {r['reasons'] or ''}")
    # true per-trial t50 vs each trial's own final value: late trials at their step time
    print(f"     true per-trial t50 mean {(nf * 20 + (10 - nf) * late) / 10:.2f} ms (would pass {(nf * 20 + (10 - nf) * late) / 10 <= LIM})")

print("\n== H. session-14 claims ==")
tau = Q(np.array([80, 156]), "ms"); fc = (1 / (2 * np.pi * tau)).to("Hz"); print("  tau 80..156 ms -> fc", np.round(fc.magnitude, 3), "Hz")
print("  tail.py rerun:", subprocess.run([sys.executable, "/workspace/claude_sessions/14_t10-fix/work/tail.py"], capture_output=True, text=True).stdout.strip())

# ======================= PR #15 additions =======================
from scipy.stats import beta as _beta
def cp(k, n, a=0.05):
    lo = 0.0 if k == 0 else _beta.ppf(a / 2, k, n - k + 1); hi = 1.0 if k == n else _beta.ppf(1 - a / 2, k + 1, n - k); return lo, hi
po = f"{RUNS}/t10_protocol_0700330.py"; open(po, "w").write(git("show", "0700330:scripts/t10_protocol.py"))
spo = importlib.util.spec_from_file_location("t10o", po); TO = importlib.util.module_from_spec(spo); spo.loader.exec_module(TO)
def both(label, tr):
    r = AA(tr); ro = TO.assist_arrived(tr); mg = my_guard(np.asarray(tr, float).mean(0, keepdims=True))
    mine = "PASS" if mg["passed"][0] else ("FAIL" if mg["valid"][0] else "INVALID")
    print(f"{label:70s} head {r['status']:7s} t50 {r['t50']:7.2f} | main {ro['status']:7s} t50 {ro['t50']:7.2f} | mine {mine} | "
          f"T0off/step {r['start_offset'] / r['step'] if r['step'] else np.nan:+.3f} tail/step {r['tail_drift'] / r['step'] if r['step'] else np.nan:+.3f} {[x[:40] for x in r['reasons']]}")
    return r

print("\n== J. PR #15 edge-case probes (head guard vs main guard vs my guard) ==")
print("-- J1 late change (R2 #10)")
for tot_ in (2.0, 10.0):
    for late in (551, 560, 590, 595, 598, 599, 599.5):
        both(f"  size {tot_}: 40% at 20 + 60% at {late} ms", rep(step(20, .4 * tot_) + step(late, .6 * tot_), 0.01 * tot_))
for frac in (0.10, 0.14, 0.15, 0.16, 0.20):
    both(f"  {1 - frac:.2f} at 20 + {frac:.2f} at 560 (clean)", rep(step(20, 1 - frac) + step(560, frac)))
for late in (560, 580, 590, 595, 598):
    both(f"  {0.85:.2f} at 20 + 0.15+ at {late}: late frac 0.30", rep(step(20, 0.7) + step(late, 0.3), 0.01))
print("-- J2 pre-T0 rise / dip (R2 #13); clean-ramp true t50 = delay + rise/2")
for dl in (-30, -20, -15, -12, -10, -8, -5, 0):
    r = both(f"  ramp {dl}/100 (clean true t50 {dl + 50:.1f} ms after T0) noise 0.01", rep(ramp(dl, 100), 0.01))
both("  author test dip -0.3 from -30 to +10 ms on step@20, noise .005", rep(step(20) - 0.3 * ((t >= T0 - .03) & (t < T0 + .01)), 0.005))
print("   clean ramp(-30,100) half-final crossing:", true_t50(lambda tt: np.clip((tt + 0.03) / 0.1, 0, 1)), "ms after T0")
print("-- J3 spikes (R2 #12): burst of L ms (8x step) in 1 of 10 repeats at 10 ms on slow ramp 150/150 (true 225)")
for L in (0.5, 1, 2, 3, 4, 4.5, 5, 6, 8, 10, 15):
    x = rep(ramp(150, 150), 0.01); i0 = int(round((T0 + .01) * FS)); x[0, i0:i0 + max(1, int(round(L / 1e3 * FS)))] = 8.0
    both(f"  burst {L} ms ({max(1, int(round(L / 1e3 * FS)))} samples)", x)
for amp in (8.0, 20.0):
    for nrep in (1, 2, 3, 5):
        x = rep(ramp(150, 150), 0.01); i0 = int(round((T0 + .01) * FS)); x[:nrep, i0] = amp
        both(f"  1-sample spike {amp}x in {nrep} repeats", x)
x = rep(ramp(150, 150), 0.01); x[0, 800 + 20:800 + 60:4] = 8.0; both("  comb: 10 single-sample spikes every 2 ms (10..30 ms) in 1 repeat", x)
print("-- J3b spike on trace already above 37.5 % (stated limit): ramp 40/140 true t50 110 (FAIL), spike at 93 ms")
both("  ramp 40/140 no spike", rep(ramp(40, 140), 0.01))
for at in (80, 93, 95, 100):
    x = rep(ramp(40, 140), 0.01); x[0, int(round((T0 + at / 1e3) * FS))] = 8.0; both(f"  ramp 40/140 + 1-sample spike 8x at {at} ms", x)
print("-- J4 T0-sample impulsive noise on VALID assists (single sample)")
for amp in (0.5, 1.0, 1.1, 2.0):
    x = rep(ramp(20, 50), 0.01); x[0, 800] += amp; both(f"  valid ramp 20/50 + glitch {amp} on T0 sample, 1 repeat", x)
x = rep(ramp(20, 50), 0.01); x[0, 799] += 2.0; both("  valid ramp 20/50 + glitch 2.0 one sample BEFORE T0", x)
x = rep(ramp(20, 50), 0.01); x[0, 801] += 2.0; both("  valid ramp 20/50 + glitch 2.0 one sample AFTER T0", x)
print("-- J5 test seeds claims: random-walk seeds 218 (indep) and 760 (common) under main guard")
g = np.random.default_rng(1000 + 218); xi = np.cumsum(g.standard_normal((REPS, N)), 1); both("  indep RW seed 218", xi)
g = np.random.default_rng(5000 + 760); w = np.cumsum(g.standard_normal(N)) * 0.05; xc = np.tile(w, (REPS, 1)) + g.standard_normal((REPS, N)) * 0.001; both("  common RW seed 760", xc)
print("-- J6 random-walk Monte Carlo, head vs main (claim: indep 5/3000 -> 0/3000; common 7/5000 -> 1/5000)")
for kind, NS, base_seed in (("indep x1.0", 3000, 1000), ("indep x0.01", 3000, 1000), ("common x0.05", 5000, 5000)):
    ph = pm = nh = nm = 0
    for sd_ in range(NS):
        g = np.random.default_rng(base_seed + sd_)
        if kind.startswith("indep"): x = np.cumsum(g.standard_normal((REPS, N)), 1) * (1.0 if "1.0" in kind else 0.01)
        else: w = np.cumsum(g.standard_normal(N)) * 0.05; x = np.tile(w, (REPS, 1)) + g.standard_normal((REPS, N)) * 0.001
        r = AA(x); ro = TO.assist_arrived(x); ph += r["passed"]; pm += ro["passed"]; nh += r["status"] != "INVALID"; nm += ro["status"] != "INVALID"
    print(f"  {kind:13s} N={NS}: PASS head {ph} (CP {cp(ph, NS)[0]:.2e}-{cp(ph, NS)[1]:.2e}) main {pm}; not-INVALID head {nh} main {nm}")
print("-- J7 pink noise and white noise only (head)")
for kind in ("white", "pink"):
    nv = 0
    for sd_ in range(1000):
        g = np.random.default_rng(9000 + sd_); x = g.standard_normal((REPS, N)) if kind == "white" else pink(g, N, REPS)
        nv += AA(x)["status"] != "INVALID"
    print(f"  {kind}: not-INVALID {nv}/1000")
print("-- J8 masking (open user decision) at head")
for nf, late in ((6, 300), (5, 300), (6, 560)):
    tr = np.array([step(20)] * nf + [step(late)] * (10 - nf)) + rep(np.zeros(N), 0.0, 11); both(f"  {nf}x20 + {10 - nf}x{late}", tr)

print("\n== K. NEW claim: false-reject region at 20 % sensor noise (synthetic chain, valid assists) ==")
def chain_batch(rr, M, sn, K=300):
    ys = []
    for _ in range(M):
        c = signal.sosfilt(sos, rr.standard_normal((K, N + 400)), axis=1)[:, 400:]
        y = my_chain(c / c[:, :600].std(1, keepdims=True) * env); stp = (y[:, 1500:].mean(1) - y[:, :800].mean(1)).mean()
        ys.append(y + rr.standard_normal(y.shape) * sn * stp)
    return np.mean(ys, 0)
def reason_key(x):
    return "SD" if "baseline SD" in x else "T0" if "T0 sample" in x else "hold" if "does not hold" in x else "tail" if "T0+550" in x else "settle" if "settled" in x else x.split(" ")[0]
KS = {}
for M in (10, 20):
    for sn in (0.05, 0.10, 0.15, 0.20, 0.25, 0.30):
        tot = invh = invo = invm = 0; why = {}; ratio_inv = []; ratio_all = []
        for seed in (77, 78, 79, 80, 81):
            y = chain_batch(np.random.default_rng(seed), M, sn); g = T.guard(y); go = TO.guard(y); m = my_guard(y)
            tot += len(y); invh += int((~g["valid"]).sum()); invo += int((~go["valid"]).sum()); invm += int((~m["valid"]).sum())
            rs = g["step"] / g["base_sd"]; ratio_all += list(rs); ratio_inv += list(rs[~g["valid"]])
            for rr_ in np.array(g["reasons"], dtype=object)[~g["valid"]]:
                for kk in {reason_key(x) for x in rr_}: why[kk] = why.get(kk, 0) + 1
            if seed == 77: s77 = int((~g["valid"]).sum())
        lo, hi = cp(invh, tot); KS[(M, sn)] = invh / tot
        print(f"  M={M:2d} noise {sn:.0%}: head INVALID {invh}/{tot} = {invh / tot:.3f} [CP95 {lo:.3f}, {hi:.3f}] (seed 77 alone {s77}/300) "
              f"| main {invo}/{tot} | mine {invm}/{tot} | reasons {why} | step/SD all {np.min(ratio_all):.1f}-{np.max(ratio_all):.1f} "
              f"(median {np.median(ratio_all):.1f}), INVALID ones {np.min(ratio_inv) if ratio_inv else np.nan:.1f}-{np.max(ratio_inv) if ratio_inv else np.nan:.1f}")
# analytic check: T0-sample offset ~ N(0, sd_ens) where sd_ens = per-sample ensemble SD at T0 (empirical) -> P(|z| > 0.1*step/sd)
print("  analytic (Gaussian, per-sample SD of the T0 offset measured on 1500 draws):")
for M in (10, 20):
    for sn in (0.10, 0.20, 0.30):
        y = chain_batch(np.random.default_rng(500), M, sn, K=1500); b = y[:, BA].mean(1); st = y[:, PL].mean(1) - b
        z = (y[:, 800] - b) / st; p = 2 * stats.norm.sf(0.10 / z.std(ddof=1))
        print(f"   M={M} noise {sn:.0%}: SD(T0 off/step) {z.std(ddof=1):.4f} -> P(|off|>0.10 step) {p:.4f} (x300 = {p * 300:.1f}); empirical {np.mean(np.abs(z) > 0.10):.4f}")
# CONFIRM_LEVEL 1.0 claim (~16 % INVALID at 10 % noise, M=10)
src_h = git("show", f"{HEAD}:scripts/t10_protocol.py").replace("CONFIRM_LEVEL = 0.75", "CONFIRM_LEVEL = 1.0")
pc = f"{RUNS}/t10_confirm1.py"; open(pc, "w").write(src_h); spc = importlib.util.spec_from_file_location("t10c", pc); TC = importlib.util.module_from_spec(spc); spc.loader.exec_module(TC)
tot = inv = 0
for seed in (77, 78, 79, 80, 81):
    y = chain_batch(np.random.default_rng(seed), 10, 0.10); g = TC.guard(y); tot += len(y); inv += int(sum(any("does not hold" in x for x in r_) for r_ in g["reasons"]))
print(f"  CONFIRM_LEVEL=1.0, M=10, 10 % noise: hold-check INVALID {inv}/{tot} = {inv / tot:.3f} CP {cp(inv, tot)}")
