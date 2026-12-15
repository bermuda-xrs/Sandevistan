"""FC ROUND 2/3 check of PR #13 at head 88e46e36 (extends check_PR13.py). ALL SYNTHETIC. Read-only.
A diff scope; B author rerun + hashes + stdout guard claims; C independent chain + my own guard (false-reject on
the 4000 synthetic runs, guard-margin claims); D adversarial probes of assist_arrived(); E noise-only Monte Carlo
(white / random walk / pink); F valid-assist false-reject sweeps (2nd-order overshoot, ramps, heavier noise);
G masking example; H session-14 tail + settle-sweep claims; I mutation of the guard vs tests/test_t10_guard.py."""
import hashlib, importlib.util, json, os, shutil, subprocess, sys
import numpy as np, pint
from scipy import signal, stats

U = pint.UnitRegistry(); Q = U.Quantity
B = "/workspace/claude_sessions/16_r2-minors/fc_reruns"; R = "/workspace/sv-r2minors"; RUNS = f"{B}/out"
HEAD, OLD = "82103483384e53a8fbc9af99a4e0659a7b8359a5", "origin/main"
git = lambda *a: subprocess.run(["git", "-C", R, *a], capture_output=True, text=True, check=True).stdout
sha = lambda p: hashlib.sha256(open(p, "rb").read()).hexdigest()[:16]
R1_HASH = {"t10_criterion.json": "c1b1df8e707856dd", "t10_criterion.md": "b95f1ad8806b534e",
           "t10_protocol.json": "efb6ead5ab4e73a9", "t10_protocol.md": "f7db7f6e5708afbf"}  # round-1 hashes

print("== A. diff scope 14648ba..88e46e36 ==")
print("HEAD", git("rev-parse", "HEAD").strip())
print(git("diff", "--stat", OLD, HEAD).strip())
print("docs/t10 changed:", git("diff", "--name-only", OLD, HEAD, "--", "docs/t10").strip() or "none")
print("base..head files:", git("diff", "--name-status", "afafe8b", HEAD).split())
src = git("show", f"{HEAD}:scripts/t10_protocol.py")
print("file-wide noqa present:", "# ruff: noqa" in src, "| per-line noqa count:", src.count("# noqa: E501"))

print("\n== B. author rerun at head ==")
od = f"{RUNS}/88e46e3"; os.makedirs(od, exist_ok=True); p = f"{RUNS}/t10_protocol_88e46e3.py"; open(p, "w").write(src)
out = subprocess.run([sys.executable, p, od], capture_output=True, text=True, check=True).stdout
open(f"{RUNS}/stdout_88e46e3.txt", "w").write(out)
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
def my_guard(y, floor=0.5, k=10.0, tol=0.15):  # my reading of the spec table, written independently
    b = y[:, BA].mean(1); st = y[:, PL].mean(1) - b; sd = y[:, BA].std(1, ddof=1)
    dr = y[:, PB].mean(1) - y[:, PA].mean(1); t50 = my_cross(y, 0.5)
    ok = (st > k * sd) & (st > floor) & (t50 > 0) & (np.abs(dr) <= tol * np.abs(st))
    return dict(step=st, sd=sd, drift=dr, t50=t50, valid=ok, passed=ok & (t50 <= LIM))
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
        g = T.guard(np.mean(ys, 0)); inv = ~g["valid"]
        why = {}
        for rs_ in np.array(g["reasons"], dtype=object)[inv]:
            for x in rs_: why[x.split(" ")[0] + ("SD" if "SD" in x else "floor" if "floor" in x else "")] = why.get(x.split(" ")[0] + ("SD" if "SD" in x else "floor" if "floor" in x else ""), 0) + 1
        print(f"  synthetic chain M={M} sensor noise {sn:.0%}: INVALID {int(inv.sum())}/300 {why}")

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
