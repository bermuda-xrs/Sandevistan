"""FC check of PR #13 (docs/t10-assist-arrived), heads 20d5645 and 14648ba. ALL SYNTHETIC. Read-only.
Sections: A lint-only proof; B author reruns + hashes; C independent reimplementation; D per-trial vs
ensemble t50; E decision-A unit probes of assist_arrived(); F suite/ruff (run separately, see out)."""
import ast, hashlib, json, os, runpy, subprocess, sys, io, contextlib
import numpy as np
from scipy import signal

B = "/workspace/claude_sessions/14_t10-fix/fc_rerun"  # session-14 copy (FC folder untouched)
R = f"{B}/repo"
RUNS = f"{B}/runs"
S6 = "/workspace/claude_sessions/6_latency-budget/t10_protocol.py"
S6OLD = "/workspace/fc_check/sessions_r1/src_S6_v2/author/t10_protocol.py"  # pre-session-10 copy
git = lambda *a: subprocess.run(["git", "-C", R, *a], capture_output=True, text=True, check=True).stdout
sha = lambda p: hashlib.sha256(open(p, "rb").read()).hexdigest()[:16]

print("== A. 20d5645..14648ba lint-only ==")
print(git("diff", "--stat", "20d5645", "14648ba").strip())
src = {h: git("show", f"{h}:scripts/t10_protocol.py") for h in ("20d5645", "14648ba", "88e46e3")}
dumps = {h: ast.dump(ast.parse(s), include_attributes=False) for h, s in src.items()}
print("AST identical (comments/format ignored):", dumps["20d5645"] == dumps["14648ba"])
def norm(code):  # split `import a, b` into sorted single imports, then compare
    t = ast.parse(code); body = []
    for n in t.body:
        if isinstance(n, ast.Import): body += [ast.Import(names=[al]) for al in n.names]
        else: body.append(n)
    imps = sorted((x for x in body if isinstance(x, ast.Import)), key=lambda x: x.names[0].name)
    it = iter(imps); body = [next(it) if isinstance(x, ast.Import) else x for x in body]
    t.body = body; return ast.dump(t)
print("AST identical after normalising import split/order:", norm(src["20d5645"]) == norm(src["14648ba"]))
doc = lambda s: ast.get_docstring(ast.parse(s), clean=False)
print("module docstring identical:", doc(src["20d5645"]) == doc(src["14648ba"]))
print("session-6 t10_protocol.py == 20d5645 script:", open(S6).read() == src["20d5645"])
print("base..head files:", git("diff", "--name-status", "afafe8b", "14648ba").split())

print("\n== B. author reruns ==")
outs = {}
def run(label, script):
    od = f"{RUNS}/{label}"; os.makedirs(od, exist_ok=True)
    subprocess.run([sys.executable, script, od], capture_output=True, text=True, check=True)
    outs[label] = {f: sha(f"{od}/{f}") for f in sorted(os.listdir(od))}
for h in ("20d5645", "14648ba", "88e46e3"):
    p = f"{RUNS}/t10_protocol_{h}.py"; open(p, "w").write(src[h]); run(h, p)
run("session6", S6)
run("s6_pre_session10", S6OLD)
committed = {f: sha(f"{R}/docs/t10/{f}") for f in sorted(os.listdir(f"{R}/docs/t10"))}  # checkout at 88e46e3
eng = {f: sha(f"/tmp/t10chk/{f}") for f in sorted(os.listdir("/tmp/t10chk"))}
for k, v in [*outs.items(), ("committed docs/t10 @88e46e3", committed), ("/tmp/t10chk (Engineer)", eng)]:
    print(f"{k:32s}", v)
for h in ("20d5645",):
    for f in committed:
        assert git("show", f"{h}:docs/t10/{f}") == git("show", f"14648ba:docs/t10/{f}")
print("docs/t10 identical at both heads: True")
same = all(outs[l] == committed for l in ("20d5645", "14648ba", "88e46e3", "session6"))
print("20d5645 == 14648ba == 88e46e3 == session6 == committed:", same)
print("pre-session-10 protocol.md/json == committed:",
      {f: outs["s6_pre_session10"].get(f) == committed[f] for f in ("t10_protocol.md", "t10_protocol.json")})

print("\n== C. independent reimplementation (own chain, same RNG draw order) ==")
FS = 2000.0; T0 = 0.4; N = 2000; SNR = 15.0; LIM = 100.0; GATE = 68.67
t = np.arange(N) / FS
sos = signal.butter(2, [20, 450], btype="bandpass", fs=FS, output="sos")
W = 100 * 2; D = 14  # 100 ms MAV, 7 ms delay at 2 kHz
a = np.exp(-2 * np.pi * 30.0 / FS)
def mav(x):  # causal moving average of |x| with growing window at start
    s = signal.lfilter(np.ones(W), [1.0], np.abs(x), axis=1)
    cnt = np.minimum(np.arange(1, N + 1), W)
    return s / cnt
def my_chain(x):
    e = mav(x)
    e = np.hstack([np.repeat(e[:, :1], D, 1), e[:, :-D]])
    zi = signal.lfiltic([1 - a], [1, -a], y=[1.0])  # steady state y[-1]=x0 (scaled below)
    return signal.lfilter([1 - a], [1, -a], e, axis=1, zi=zi[0] * e[:, :1])[0]
def my_cross(y, f):
    b = y[:, 300:800].mean(1); s = y[:, 1500:1900].mean(1); th = b + f * (s - b)
    out = np.full(len(y), np.nan)
    for i in range(len(y)):
        k = np.nonzero(y[i, 800:] >= th[i])[0]
        if k.size: out[i] = k[0] / FS * 1e3
    return out
rng = np.random.default_rng(7)
env = 1 + (SNR - 1) * (t >= T0)
def gen_noise(K):
    c = signal.sosfilt(sos, rng.standard_normal((K, N + 400)), axis=1)[:, 400:]
    return c / c[:, :600].std(1, keepdims=True) * env
def gen_sine(K):
    ph = rng.uniform(0, 2 * np.pi, (K, 1)); return np.sqrt(2) * np.sin(2 * np.pi * 150 * t + ph) * env
mine_prot, mine_crit, pertrial = {}, {}, {}
for sn in (0.02, 0.05):
    for name, M, g in (("single trial, noise carrier", 1, gen_noise), ("mean of 10, noise carrier", 10, gen_noise),
                       ("mean of 20, noise carrier", 20, gen_noise), ("single trial, 150 Hz sine carrier", 1, gen_sine)):
        ys = []
        for _ in range(M):
            y = my_chain(g(1000))
            st = (y[:, 1500:].mean(1) - y[:, :800].mean(1)).mean()
            ys.append(y + rng.standard_normal(y.shape) * sn * st)
        ens = np.mean(ys, 0); e50 = my_cross(ens, 0.5)
        mine_prot[f"{name}|{sn}"] = (e50.mean(), e50.std(ddof=1), (e50 > GATE).mean())
        if M >= 10:
            c = {k: my_cross(ens, f) for k, f in (("t10", .1), ("t50", .5), ("t90", .9))}
            mine_crit[f"{name}|{sn}"] = c
            pt = np.array([my_cross(y, 0.5) for y in ys])  # (M, runs) per-trial t50
            pertrial[f"{name}|{sn}"] = (np.nanmean(pt, 0), c["t50"], np.isnan(pt).sum())
ap = json.load(open(f"{R}/docs/t10/t10_protocol.json")); ac = json.load(open(f"{R}/docs/t10/t10_criterion.json"))
mx = 0
for k, (m, s, fr) in mine_prot.items():
    A = ap[k]; d = max(abs(m - A["mean"]), abs(s - A["sd"]), abs(fr - A["frac_gt"])); mx = max(mx, d)
    print(f"protocol {k:42s} mine {m:6.2f} {s:5.2f} {fr:.3f} | author {A['mean']:6.2f} {A['sd']:5.2f} {A['frac_gt']:.3f}")
print("max |mine-author| protocol:", mx)
mx = 0
for k, c in mine_crit.items():
    A = ac[k]
    row = [f"{k:30s}"]
    for q in ("t10", "t50", "t90"):
        m, s = np.nanmean(c[q]), np.nanstd(c[q], ddof=1); mx = max(mx, abs(m - A[q]["mean"]), abs(s - A[q]["sd"]))
        row.append(f"{q} {m:6.2f}({s:4.2f}) vs {A[q]['mean']:6.2f}({A[q]['sd']:4.2f})")
    cnt = (int((c["t50"] <= LIM).sum()), int((c["t90"] > LIM).sum()), int((c["t50"] > GATE).sum()))
    row.append(f"pass/t90>100/t50>68.67 mine {cnt} author {(A['n_pass'], A['n_t90_gt_100'], A['n_t50_gt_gate'])}")
    print(" | ".join(row))
print("max |mine-author| criterion:", mx)

print("\n== D. t50 of ensemble mean vs mean of per-trial t50 (same draws) ==")
for k, (pm, e, nn) in pertrial.items():
    d = pm - e
    print(f"{k:30s} ens-mean t50 {np.mean(e):6.2f} | mean per-trial t50 {np.mean(pm):6.2f} | diff mean {d.mean():+.2f} "
          f"SD {d.std(ddof=1):.2f} range [{d.min():+.2f},{d.max():+.2f}] | per-trial NaN {nn} | "
          f"decisions differ @100: {int(((pm <= LIM) != (e <= LIM)).sum())}")

print("\n== E. decision-A probes on author assist_arrived() @88e46e3 ==")
buf = io.StringIO()
with contextlib.redirect_stdout(buf):
    ns = runpy.run_path(f"{RUNS}/t10_protocol_88e46e3.py", run_name="fc", init_globals=None) if not sys.argv.__setitem__(slice(1, None), [f"{RUNS}/probe"]) else None
AA, tm = ns["assist_arrived"], ns["tm"]
def ramp(delay_ms, rise_ms):  # torque 0 -> 1 linear ramp starting delay after T0
    x = np.clip((tm - T0 - delay_ms / 1e3) / (rise_ms / 1e3), 0, 1); return x
def probe(label, tr):
    try: r = AA(tr); print(f"{label:58s} t10 {r['t10']:7.2f} t50 {r['t50']:7.2f} t90 {r['t90']:7.2f} passed {r['passed']} status {r.get('status')} {r.get('reasons')}")
    except ValueError as ex: print(f"{label:58s} ValueError: {ex}")
probe("ramp 20 ms delay, 100 ms rise: t90 >100 must not fail", np.tile(ramp(20, 100), (10, 1)))
probe("ramp 49/100: t50 just <100, t90 139", np.tile(ramp(49, 100), (10, 1)))
k = int(np.argmax((tm - T0) * 1e3 >= 100.0)); print("sample at 100 ms ->", repr((tm[k] - T0) * 1e3))
probe("step exactly at the 100 ms sample (<= boundary)", np.tile((np.arange(tm.size) >= k) * 1.0, (10, 1)))
probe("ramp 52/100: t50 >100", np.tile(ramp(52, 100), (10, 1)))
probe("9 repeats", np.tile(ramp(20, 100), (9, 1)))
probe("NO ASSIST: torque stays exactly 0", np.zeros((10, tm.size)))
g = np.random.default_rng(1)
probe("NO ASSIST: sensor noise only (SD 0.02)", g.standard_normal((10, tm.size)) * 0.02)
probe("WRONG SIGN: torque steps to -1 at 20 ms", -np.tile((tm >= T0 + 0.02) * 1.0, (10, 1)))
probe("SLOW: ramp 300 ms delay, 400 ms rise (true t50 500)", np.tile(ramp(300, 400), (10, 1)))
for nf, ns_ in ((5, 5), (6, 4)):
    tr = np.array([(tm >= T0 + 0.020) * 1.0] * nf + [(tm >= T0 + 0.400) * 1.0] * ns_)
    r = AA(tr); pt = np.nanmean(ns["t50"](tr))
    print(f"mixed steps {nf}x20 ms + {ns_}x400 ms: ensemble t50 {r['t50']:.2f} (passed {r['passed']}) vs mean per-trial t50 {pt:.2f} (would pass {pt <= LIM})")
