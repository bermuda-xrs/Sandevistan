"""FC round-2 (v2) rerun of S6 check, unchanged model inputs (v2 states no new inputs). FC independent check of S6 latency budget. Closed-form / quadrature chain responses (no lsim),
own Monte Carlo (FIR carrier), pint budget arithmetic. SYNTHETIC."""
import numpy as np, pint
from scipy import signal, optimize, integrate
U = pint.UnitRegistry(); Q = U.Quantity
P = print
T = 100.0; D = 7.0  # ms
tau = 1e3/(2*np.pi*30)
# ---- A. centroids ----
z, p, k = signal.butter(4, 2*np.pi*500, analog=True, output='zpk')
aaf = float(np.sum((-1/p).real))*1e3   # DC group delay (s->ms)
def wn_for(fbw, zeta):
    w = optimize.brentq(lambda wn: abs(wn**2/complex(wn**2-(2*np.pi*fbw)**2, 2*zeta*wn*2*np.pi*fbw))-1/np.sqrt(2), 1, 1e4)
    return w
wn = wn_for(30, 0.7)
P("A: MA 50.000; taps", (200-1)/2/2000*1e3, "; tau30 %.3f; 2nd-order centroid %.3f; AAF DC %.3f" % (tau, 2*0.7/wn*1e3, aaf))
P("   ln9*tau %.3f vs 0.35/30 %.3f; centroid sum %.3f; +AAF %.3f; 68.67-sum %.3f" % (np.log(9)*tau, 350/30, 50+D+tau, 50+D+tau+aaf, 68.67-(50+D+tau)))
# ---- B. step responses: MAV of an amplitude step = ramp over T ----
def g1(u, ta):  # ramp-response integral of first-order lag (unit-slope ramp)
    u = np.maximum(u, 0); return u - ta*(1-np.exp(-u/ta))
def y_first(t, ta, delay):
    tp = t - delay; return (g1(tp, ta) - g1(tp-T, ta))/T
def cross(f, frac, lo=0, hi=2000):
    return optimize.brentq(lambda t: f(t)-frac, lo, hi, xtol=1e-9)
def report(name, f):
    r = [cross(f, x) for x in (0.1, 0.5, 0.632, 0.9)]
    P(f"B {name:34s} t10 {r[0]:7.2f} t50 {r[1]:7.2f} t63 {r[2]:7.2f} t90 {r[3]:7.2f}")
    return r
res = {}
res['S0'] = report("S0 (AAF as delay)", lambda t: y_first(t, tau, D+aaf))
res['S0b'] = report("S0b no AAF", lambda t: y_first(t, tau, D))
# 2nd order: step response h2, ramp-response by quadrature
zeta = 0.7; w = wn/1e3; wd = w*np.sqrt(1-zeta**2)
def step2(u): u = np.maximum(u, 0); return 1 - np.exp(-zeta*w*u)*(np.cos(wd*u) + zeta/np.sqrt(1-zeta**2)*np.sin(wd*u))
def g2(u): return integrate.quad(step2, 0, u)[0] if u > 0 else 0.0
res['S1'] = report("S1 2nd-order", lambda t: (g2(t-D-aaf) - g2(t-D-aaf-T))/T)
# RMS envelope of a 0->1 step: sqrt(clip(u/T)) then first-order lag (quadrature convolution)
def env_rms(u): return np.sqrt(np.clip(u/T, 0, 1))
def y_rms(t):
    tp = t - D - aaf
    if tp <= 0: return 0.0
    return integrate.quad(lambda s: env_rms(tp-s)*np.exp(-s/tau)/tau, 0, tp, limit=200)[0]
res['S2'] = report("S2 RMS", y_rms)
# ZOH output update: fine-grid numeric (independent of author's index method)
dt = 0.01; tt = np.arange(0, 1500, dt)
def zoh_t50(upd, fr=(0.1, 0.5, 0.9)):
    acc = []
    for ph in np.linspace(0, upd, 50, endpoint=False):
        e = np.clip(tt/T, 0, 1)
        hold = np.floor((tt-ph)/upd)*upd + ph; hold = np.clip(hold, 0, None)
        eh = np.interp(hold, tt, e)
        x = np.interp(tt-(D+aaf), tt, eh, left=0)
        y = signal.lfilter([1-np.exp(-dt/tau)], [1, -np.exp(-dt/tau)], x)
        acc.append([tt[np.argmax(y >= f)] for f in fr])
    return np.mean(acc, axis=0)
for u in (5, 10):
    r = zoh_t50(u); P(f"B S{2+u//5} update {u} ms: t10 {r[0]:.2f} t50 {r[1]:.2f} t90 {r[2]:.2f}  (t50 - S0 = {r[1]-res['S0'][1]:+.2f})")
for lab, dd in (("S5 pure 27", 27), ("S6 pure 32", 32)):
    P(f"B {lab}: t10/t50/t90 = {10+5+dd+aaf:.2f} / {50+5+dd+aaf:.2f} / {90+5+dd+aaf:.2f}")
for lab, fb in (("S7 9.6 Hz", 9.6), ("S7' 9.8 Hz (-3 dB, Chen)", 9.8), ("S8 3.7 Hz (SP DOF)", 3.7), ("S8' 3.9 Hz (FE DOF, Chen)", 3.9)):
    report(lab, lambda t, fb=fb: y_first(t, 1e3/(2*np.pi*fb), D+aaf))
P(f"derived: RMS-MAV {res['S2'][1]-res['S0'][1]:+.2f}; AAF {res['S0'][1]-res['S0b'][1]:+.2f}; 68.67-S0b t50 {68.67-res['S0b'][1]:+.2f}")
# ---- B2 ramps ----
for R in (10, 40, 80, 150):
    for shape in ("linear", "smooth"):
        def a(u, R=R, shape=shape):
            x = np.clip(u/R, 0, 1); return x if shape == "linear" else 3*x*x-2*x**3
        def mav(u): return integrate.quad(a, max(u-T, 0), max(u, 0), limit=200)[0]/T if u > 0 else 0.0
        uu = np.arange(0, 600, 0.05); m = np.array([mav(x) for x in uu])
        x = np.interp(uu-(D+aaf), uu, m, left=0)
        y = signal.lfilter([1-np.exp(-0.05/tau)], [1, -np.exp(-0.05/tau)], x)
        c = [uu[np.argmax(y >= f)] for f in (0.1, 0.5, 0.9)]
        a50 = optimize.brentq(lambda u: a(u)-0.5, 0, R)
        P(f"B2 rise {R:3d} {shape:6s} t10 {c[0]:7.2f} t50 {c[1]:7.2f} t90 {c[2]:7.2f} t50-a50 {c[1]-a50:6.2f}")
# ---- budget (pint) ----
ms = U.ms
def budget(tp, tc, fbw=None, extra=Q(0, 'ms')):
    loop = (0.35/Q(fbw, 'Hz')).to('ms') if fbw else Q(0, 'ms')
    return (Q(100, 'ms')/2 + Q(tp, 'ms') + Q(tc, 'ms') + loop + extra).to('ms')
for lab, args in (("RevC", (5, 2, 30)), ("SEA 9.6", (5, 2, 9.6)), ("SEA 9.8 (-3dB)", (5, 2, 9.8)), ("exo 3.7", (5, 2, 3.7)), ("exo FE 3.9", (5, 2, 3.9)),
                  ("Beck 27", (5, 27, None)), ("Beck 32", (5, 32, None)), ("An 40", (40, 2, 30))):
    b = budget(*args); P(f"budget {lab:16s} {b:~.2f}  vs 68.67 {b.magnitude-68.67:+.2f}  vs 100 {b.magnitude-100:+.2f}")
# ---- C. own Monte Carlo (FIR carrier, different RNG and filter) ----
FS = 2000; rng = np.random.default_rng(424242)
tm = np.arange(2000)/FS; T0 = 0.4
fir = signal.firwin(101, [20, 450], pass_zero=False, fs=FS)
al = np.exp(-1/(FS*tau/1e3)); n = 200; d = 14
def chain(emg):
    k = np.ones(n)/n
    env = signal.lfilter(k, [1], np.abs(emg), axis=1)
    env = np.concatenate([np.repeat(env[:, :1], d, 1), env[:, :-d]], 1)
    return signal.lfilter([1-al], [1, -al], env, axis=1)
def carrier(N, kind):
    if kind == "noise":
        c = signal.lfilter(fir, [1], rng.standard_normal((N, tm.size+400)), axis=1)[:, 400:]
    else:
        c = np.sqrt(2)*np.sin(2*np.pi*150*tm[None, :] + rng.uniform(0, 2*np.pi, (N, 1)))
    return c/c[:, :600].std(axis=1, keepdims=True)
amp = 1 + 14*(tm >= T0)
def crossings(y, fr):
    base = y[:, 300:800].mean(1); ss = y[:, 1500:1900].mean(1)
    out = []
    for f in fr:
        thr = base + f*(ss-base); hit = (y >= thr[:, None]) & (tm >= T0)[None, :]
        out.append((tm[hit.argmax(1)]-T0)*1e3)
    return out
def run(M, kind, sn, N=2000, fr=(0.5,)):
    ys = []
    for _ in range(M):
        y = chain(carrier(N, kind)*amp); step = (y[:, 1500:].mean() - y[:, :800].mean())
        ys.append(y + rng.standard_normal(y.shape)*sn*step)
    return crossings(np.mean(ys, 0), fr)
r = run(1, "noise", 0.01, fr=(0.1, 0.5, 0.9))
P("C single trial SNR15 1%%: t10 %.2f (%.2f)  t50 %.2f (%.2f)  t90 %.2f (%.2f) p97.5 %.1f" % (r[0].mean(), r[0].std(ddof=1), r[1].mean(), r[1].std(ddof=1), r[2].mean(), r[2].std(ddof=1), np.percentile(r[2], 97.5)))
for sn in (0.0, 0.05):
    r = run(1, "noise", sn, fr=(0.1,)); P(f"C2 sensor {sn:.0%}: t10 mean {r[0].mean():.2f}")
for sn in (0.02, 0.05):
    for M, kind in ((1, "noise"), (10, "noise"), (20, "noise"), (1, "sine")):
        e = run(M, kind, sn, N=1000)[0]
        P(f"T10 {kind:5s} M={M:2d} sensor {sn:.0%}: t50 {e.mean():.2f} SD {e.std(ddof=1):.2f} frac>68.67 {(e > 68.67).mean():.3f}")
# ======== v2 additions (round 2) ========
import re, hashlib, pathlib
S6 = pathlib.Path("/workspace/claude_sessions/6_latency-budget"); FC = pathlib.Path("/workspace/fc_check/sessions_r1")
# D. v2's new derived number: EMG->command share = t_win/2 + t_proc + t_comm (pint), and Farrell&Weir 2008 Table I average D (overlap, no vote) = Ta/2 + Tnew/2 + tau
e2c = (Q(100, 'ms')/2 + Q(5, 'ms') + Q(2, 'ms')).to('ms'); P(f"D v2 EMG->command {e2c:~.3f}; + loop centroid {tau:.3f} = {e2c.magnitude+tau:.3f}; 100 - EMG->command {100-e2c.magnitude:.3f}")
for tn in (0, 5, 10):
    P(f"D FW2008 overlap/no-vote with Tnew={tn}: avg {(Q(100,'ms')/2+Q(tn,'ms')/2+Q(7,'ms')).to('ms'):~.2f}  worst {(Q(100,'ms')/2+Q(tn,'ms')+Q(7,'ms')).to('ms'):~.2f}")
# E. numbers: every numeric token in v1 must still be in v2; list v2-only tokens
num = re.compile(r"(?<![\w.])[-−+]?\d+(?:\.\d+)?")
v1 = (S6/"REPORT.md").read_text(); v2 = (S6/"REPORT_v2.md").read_text()
n1, n2 = set(num.findall(v1)), set(num.findall(v2))
P("E v1 numbers missing from v2:", sorted(n1 - n2)); P("E v2-only numbers:", sorted(n2 - n1, key=lambda s: float(s.replace('−', '-'))))
# F. quotes v2 attributes to sources (verbatim substring search in FC's own copies)
src = {"F07": FC/"src_S6/farrell2007_pmc.txt", "FW08": FC/"src_S6_v2/sources/farrell_weir_2008.txt", "Chen": FC/"src_S6/chen2019_pmc.txt",
       "An": FC/"src_S6/an.txt", "Smith": FC/"src_S6/smith2011_pmc.txt", "Beck": FC/"src_S6/beck2023_pmc.txt"}
txt = {k: re.sub(r"\s+", " ", v.read_text()) for k, v in src.items()}
checks = [("F07", "the maximum amount of time that can be used by the controller for data collection and analysis"), ("F07", "90% of the population (mean + 1.282 SD) would show a change of less than three blocks when a delay of 99.8 ms (which we round up to 100 ms)"),
          ("F07", "123 ms controller delay (which we round up to 125 ms)"), ("F07", "three block change can be obtained with a delay of 138 ms"), ("F07", "produced with a delay of 173 ms"),
          ("F07", "suggests that any delay will decrease the Box and Block Test score"), ("F07", "our controller delay (time from EMG development to motor drive signal) is only 1 ms"),
          ("F07", "artificially added to the myo-pulse controller"), ("F07", "any combination of the variables that are eliminated by using the myo-pulse controller (e.g., EMG signal collection, analog filter time constant)"),
          ("F07", "may be higher for larger inertia components such as prosthetic elbows"), ("F07", "a change of three blocks is a clinically significant change"),
          ("FW08", "the controller delay or ‘D’) is less than 100 ms"), ("FW08", "without proportional control"), ("FW08", "keep the worst-case controller delay below the 100 ms"),
          ("Chen", "−3 dB magnitude crossover frequency was 3.94±0.01 Hz"), ("Chen", "3.68 ± 0.09 Hz"), ("Chen", "−3 dB magnitude crossover frequency is 9.8 Hz"), ("Chen", "45 degree phase margin crossover frequency is 9.6 Hz"),
          ("Chen", "torque rise time of approximately 0.1 s"), ("Chen", "in line with the 3-4 Hz bandwidth reported by other arm exoskeletons"),
          ("An", "no effect of Task (p = 0.234), Delay (p = 0.126)"), ("An", "did not identify a consistent group-level preference"), ("An", "We did not detect task-dependent differences in the delay response"),
          ("Smith", "artificially induced controller delays for a myopulse-based control system"), ("Smith", "agrees well with the optimal delay of 100–125 ms")]
for k, q in checks: P(f"F {k:5s} {'FOUND' if q in txt[k] else 'MISSING'}: {q[:70]}")
# G. author outputs: hashes of S6/out vs FC scratch rerun (round 2) and round-1 rerun
for f in sorted((S6/"out").iterdir()):
    h = lambda p: hashlib.sha256(p.read_bytes()).hexdigest()[:12] if p.exists() else "absent"
    P(f"G {f.name:22s} author {h(f)}  rerun_v2 {h(FC/'src_S6_v2/author/out'/f.name)}  rerun_r1 {h(FC/'reruns/S6/out'/f.name)}")
# H. v2 verdict (b) quotes "H2 value (43.46 ms)" from the 9.6 Hz input; post-window term with Chen -3 dB values
for fb in (9.6, 9.8, 3.7, 3.9): P(f"H post-window term at {fb} Hz: {(Q(5,'ms')+Q(2,'ms')+(0.35/Q(fb,'Hz')).to('ms')):~.2f}")
# I. EMG->command 90% point for a proportional MAV step (ramp over t_win, + t_proc + t_comm)
P(f"I EMG->command t90 (MAV ramp) {(0.9*Q(100,'ms')+Q(5,'ms')+Q(2,'ms')).to('ms'):~.2f}")
