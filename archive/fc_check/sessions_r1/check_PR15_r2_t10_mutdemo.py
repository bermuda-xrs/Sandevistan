"""FC PR #15 round 2/3: status-flip demos for the survivors of FC's 34 additional mutants (check_PR15_r2_t10_mut_more.py).
A survivor is shown non-equivalent if one plausible noise-free input gives a different status than the head guard. SYNTHETIC."""
import importlib.util, re, numpy as np
B = "/workspace/fc_check/sessions_r1/src_PR15_r2"; SRC = open(f"{B}/wt_head/scripts/t10_protocol.py").read()
exec(re.search(r"MUT = \{.*?\n\}", open("/workspace/fc_check/sessions_r1/check_PR15_r2_t10_mut_more.py").read(), re.S).group(0))
def mod(src, n):
    p = f"/tmp/fc15r2_demo_{n}.py"; open(p, "w").write(src); s = importlib.util.spec_from_file_location(n, p); m = importlib.util.module_from_spec(s); s.loader.exec_module(m); return m
H = mod(SRC, "h"); tm, T0, FS = H.tm, H.T0, H.FS; N = tm.size
T = lambda tr: np.tile(np.asarray(tr, float), (10, 1))
ramp = lambda d, r, s=1.0: s * np.clip((tm - T0 - d / 1e3) / (r / 1e3), 0, 1); st = lambda a, s=1.0: s * (tm >= T0 + a / 1e3)
def shelf(v):
    tr = 1.0 * (tm >= T0 + 0.1) + v * ((tm >= T0 + 0.01) & (tm < T0 + 0.1)); tr = np.asarray(tr, float); tr[int(round((T0 + 0.01) * FS))] = 0.8; return T(tr)
def burst(ms, amp=8.0):
    x = T(ramp(150, 150)); i = int(round((T0 + 0.01) * FS)); x[0, i:i + int(round(ms * FS / 1e3))] = amp; return x
def glitch(amp, o=0, base=0.0):
    x = T(ramp(20, 100) + base); x[0, int(round(T0 * FS)) + o] = base + amp; return x
def noisy(ratio):  # clean step at 20 ms + white noise so that step/baseline SD is about `ratio`
    g = np.random.default_rng(3); x = T(st(20)); return x + g.standard_normal(x.shape) * np.sqrt(10) / ratio
def spike_base(base):
    x = T(ramp(150, 150) + base); x[0, int(round((T0 + 0.01) * FS))] = base + 8.0; return x
def pre_spike():
    x = T(ramp(20, 100)); x[0, int(round((T0 - 0.1) * FS))] = 8.0; return x
def tdrift(h2, tail):
    return T(st(20) + h2 * (tm >= T0 + 0.45) + (tail - h2) * (tm >= T0 + 0.55))
def t50_at(ms):  # clean ramp whose t50 on the sample grid is exactly `ms`
    return T(st(ms))
PROBES = {
    "X QUIET_TOL 0.10 -> 0.09": [("ramp -9.5/100 (offset 0.093)", T(ramp(-9.5, 100)))],
    "X QUIET_TOL 0.10 -> 0.11": [("ramp -10.5/100 (offset 0.103)", T(ramp(-10.5, 100)))],
    "X quiet <= -> <": [("glitch 1.0 x step at T0 (offset exactly 0.1)", glitch(1.0))],
    "X quiet tol x plateau level": [("ramp -30/100 on baseline 5.0", T(ramp(-30, 100) + 5.0))],
    "X tail tol 0.15 -> 0.13": [("tail 0.14 off the plateau", tdrift(0.0, 0.14))],
    "X tail <= -> <": [("40 % at 20 + 60 % at 595 ms (tail exactly 0.15 x step)", T(st(20, .8) + st(595, 1.2)))],
    "X tail vs baseline-step": [("tail 0.16 off", tdrift(0.0, 0.16)), ("tail 0.14 off", tdrift(0.0, 0.14))],
    "X tail vs PLAT_A mean": [("halves 0/+0.14, tail +0.17 (head 0.10, mutant 0.17 vs 0.16)", tdrift(0.14, 0.17))],
    "X TAIL drops last 10 samples": [("plateau 1, late +10 at 597 ms", T(st(20) + st(597, 10.0)))],
    "X settle-halves tol 0.15 -> 0.10": [("plateau halves differ by 0.12", tdrift(0.12, 0.12))],
    "X CONFIRM_LEVEL 0.75 -> 0.70": [("shelf 0.36", shelf(0.36))],
    "X CONFIRM_LEVEL 0.75 -> 0.65": [("shelf 0.33", shelf(0.33))],
    "X CONFIRM_MS 10 -> 9": [("burst 4.5 ms", burst(4.5))],
    "X level ignores base": [("1-sample spike on a slow ramp, baseline 5.0", spike_base(5.0))],
    "X hold hit ignores T0": [("8x glitch 100 ms before T0 in 1 repeat, valid ramp", pre_spike())],
    "X hold uses thr from PLAT_B": [("shelf 0.41 + halves 0/+0.14", T(np.where(tm < T0 + 0.1, shelf(0.41)[0], 0) + (tm >= T0 + 0.1) * (1.0 + 0.14 * (tm >= T0 + 0.45))))],
    "X K_NOISE 10 -> 12": [("step/SD about 11", noisy(11.0))],
    "X K_NOISE 10 -> 8": [("step/SD about 9", noisy(9.0))],
    "X MIN_STEP 0.5 -> 0.6": [("step 0.55", T(st(20, 0.55)))],
    "X base_sd ddof 1 -> 0": [("step/SD 10.005 (ddof 1)", None)],
    "X step from PLAT_B": [("plateau halves 0.46/0.53 (mean 0.495 < floor)", T(0.46 * st(20) + 0.07 * (tm >= T0 + 0.45)))],
    "X pass <= -> <": [("t50 on the 100 ms sample", t50_at(100.0)), ("t50 on 99.5 ms", t50_at(99.5))],
    "X T10_PASS_MS 100 -> 100.5": [("t50 100.5 ms", t50_at(100.4))],
}
for name, (a, b) in MUT.items():
    if name not in PROBES: continue
    m = mod(SRC.replace(a, b), "m" + re.sub(r"\W", "_", name))
    for lab, x in PROBES[name]:
        if x is None:  # ddof: baseline +-1 alternating (ddof-1 SD = sqrt(n/(n-1))), plateau set to 10.0005 x that SD
            nb = H.BASE.stop - H.BASE.start; y = np.zeros(N); y[H.BASE] = np.where(np.arange(nb) % 2, 1.0, -1.0)
            sd1 = y[H.BASE].std(ddof=1); y[H.BASE.stop:] = np.where(tm[H.BASE.stop:] >= T0 + 0.02, 9.999 * sd1, 0.0)
            rh, rm = H.guard(y[None]), m.guard(y[None])
            print(f"{name:34s} {'step/SD(ddof1) 9.999, ddof0 ratio ' + format(9.999 * sd1 / y[H.BASE].std(), '.4f'):58s} head valid {bool(rh['valid'][0])} | mutant valid {bool(rm['valid'][0])}  FLIP {bool(rh['valid'][0]) != bool(rm['valid'][0])}")
            continue
        rh, rm = H.assist_arrived(x), m.assist_arrived(x)
        print(f"{name:34s} {lab:58s} head {rh['status']:7s} t50 {rh['t50']:6.1f} | mutant {rm['status']:7s} t50 {rm['t50']:6.1f}  FLIP {rh['status'] != rm['status']}")
