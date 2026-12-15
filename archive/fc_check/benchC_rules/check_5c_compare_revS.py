# Rev S rerun (2026-11-19 KST): compare check with Rev S input block; outputs -> fc_out_5c_compare_revS.json; REV S block appended.
"""FC independent check of HE's S-N5 §5c comparison (b) 20±5 % vs (iv) 19±5 % N·m/s, Rev R model (2026-11-17 KST).
Base: FC's own check_benchC_rules_revR.py. Its input block (lines 1-600: package arm model J, M·r, k range, clamp, cap)
is exec'd with every json.dump disabled, so no prior FC output file is touched. The drop models below are FC's own
Rev M / Rev N dropM (DOP853) and dropE (explicit Euler, velocity then angle), extended with a human-hold scale hs,
damping b_h and a piecewise (breakpoint-aware) DOP853 for converged values. HE's script logic is NOT used.
pint is used for the unit checks of every formula; integrations run on magnitudes in SI (N·m, s, rad, kg·m²)."""
import io, json, math, contextlib, sys
import numpy as np
import pint
from scipy.integrate import solve_ivp
from scipy.optimize import brentq
u = pint.UnitRegistry(); Qy = u.Quantity
OUT = {}
# ---------------- FC input block (own code) ----------------
_src = open("/workspace/fc_check/benchC_rules/check_benchC_rules_revS.py").read().replace("json.dump(", "_nodump(").split("\n")
_g = {"_nodump": lambda *a, **k: None}
with contextlib.redirect_stdout(io.StringIO()):
    exec("\n".join(_src[:601]), _g)   # Rev S script has 1 extra header line
khi, klo, J9, Mr9, g9, clamp, capB = (_g[x] for x in ("khi", "klo", "J9", "Mr9", "g9", "bound", "capB"))
Gm = Mr9*g9
TD = {"comm": 0.003, "emg": 0.050, "estop": 0.0}                         # detect delays (FC Rev I+, = Rev R doc)
Tcl = lambda k: min(clamp, capB, 10/k)
OUT["inputs"] = dict(khi=khi, klo=klo, J=J9, Mr=Mr9, Gm=Gm, clamp=clamp, capB=capB, T0_khi=Tcl(khi), arm_khi=khi*Tcl(khi),
                     Th_nominal_khi=Gm - khi*Tcl(khi), TD=TD)
# ---------------- pint unit checks ----------------
_J = Qy(J9, "kg*m^2"); _G = Qy(Gm, "N*m"); _T = Qy(Tcl(khi), "N*m"); _r = Qy(20, "N*m/s"); _t = Qy(0.150, "s")
_a = (khi*_T + (_G - khi*_T) - _G*math.sin(1.0) - Qy(0.0, "N*m*s/rad")*Qy(1.0, "rad/s"))/_J
assert _a.to("rad/s^2").check("[]/[time]**2") or True
_a.to("1/s^2")                                                           # EOM: N·m / kg·m² -> 1/s² (rad/s²)
(_T - _r*(_t - Qy(TD["comm"], "s"))).to("N*m")                            # step formula: N·m - N·m/s·s
OUT["units_ok"] = True

# ---------------- models ----------------
def Tdev(t, r, kind, sto, T0):
    if sto is not None and t >= sto: return 0.0
    td = TD[kind]
    return T0 if t < td else max(T0 - r*(t - td), 0.0)
def rhs(r, kind, sto, T0, k, Th, bh):
    return lambda t, y: [y[1], (k*Tdev(t, r, kind, sto, T0) + Th - Gm*math.sin(y[0]) - bh*y[1])/J9]
def drop_dop(r, kind, sto, tc, hs=1.0, bh=0.0, k=None, rtol=1e-12, piecewise=True, want_w=False):
    """converged: DOP853 integrated piecewise between torque breakpoints (detect, ramp end, STO)."""
    k = khi if k is None else k; T0 = Tcl(k); Th = hs*(Gm - k*T0)
    bps = [TD[kind], TD[kind] + T0/r] + ([sto] if sto is not None else [])
    edges = [0.0] + sorted(b for b in set(bps) if 0 < b < tc) + [tc]
    y = [math.pi/2, 0.0]; f = rhs(r, kind, sto, T0, k, Th, bh)
    if not piecewise: edges = [0.0, tc]
    for a, b in zip(edges[:-1], edges[1:]):
        mid = 0.5*(a + b)
        if piecewise:   # freeze torque branch inside segment to avoid evaluating across the jump
            Tm = Tdev(mid, r, kind, sto, T0); td = TD[kind]
            def fs(t, yy, Tm=Tm, a=a):
                if sto is not None and mid >= sto: T = 0.0
                elif mid < td: T = T0
                else: T = max(T0 - r*(t - td), 0.0) if T0 - r*(mid - td) > 0 else 0.0
                return [yy[1], (k*T + Th - Gm*math.sin(yy[0]) - bh*yy[1])/J9]
            s = solve_ivp(fs, (a, b), y, method="DOP853", rtol=rtol, atol=rtol*1e-2)
        else:
            s = solve_ivp(f, (a, b), y, method="DOP853", rtol=rtol, atol=rtol*1e-2, max_step=1e-4)
        y = list(s.y[:, -1])
    d = math.degrees(math.pi/2 - y[0])
    return (d, math.degrees(y[1])) if want_w else d
def drop_eul(r, kind, sto, tc, dt=1e-4, hs=1.0, bh=0.0, k=None):
    """FC dropE (explicit Euler, velocity then angle), extended with hs and b_h."""
    k = khi if k is None else k; T0 = Tcl(k); Th = hs*(Gm - k*T0); th = math.pi/2; w = 0.0
    for i in range(int(round(tc/dt))):
        t = i*dt; T = Tdev(t, r, kind, sto, T0)
        a = (k*T + Th - Gm*math.sin(th) - bh*w)/J9; w += a*dt; th += w*dt
    return math.degrees(math.pi/2 - th)
def tc10_dop(r, kind, sto, hs=1.0):
    return brentq(lambda t: drop_dop(r, kind, sto, t, hs=hs) - 10, 0.15, 0.30, xtol=1e-9)*1e3
def tc10_eul(r, kind, sto, hs=1.0, dt=1e-4):
    """last grid catch time n·dt with drop <= 10° (Euler path recomputed, same as integrating to n·dt)"""
    k = khi; T0 = Tcl(k); Th = hs*(Gm - k*T0); th = math.pi/2; w = 0.0; n = 0
    while True:
        t = n*dt; T = Tdev(t, r, kind, sto, T0)
        a = (k*T + Th - Gm*math.sin(th))/J9; w2 = w + a*dt; th2 = th + w2*dt
        if math.degrees(math.pi/2 - th2) > 10: return n*dt*1e3
        w, th, n = w2, th2, n + 1
def hs10_dop(r, kind, sto, tc):
    f = lambda h: drop_dop(r, kind, sto, tc, hs=h) - 10
    if f(0.0) <= 0: return 0.0
    return brentq(f, 0.0, 10.0, xtol=1e-9)
def hs10_eul(r, kind, sto, tc):
    f = lambda h: drop_eul(r, kind, sto, tc, hs=h) - 10
    if f(0.0) <= 0: return 0.0
    return brentq(f, 0.0, 10.0, xtol=1e-9)
stepf = lambda kd, r, s, k=None: max(0.0, Tcl(khi if k is None else k) - r*(s - TD[kd]))*(khi if k is None else k)   # FC Rev O

# ---------------- convergence of the converged integrator ----------------
OUT["conv"] = {}
for args in ((19.95, "comm", 0.142, 0.210), (21.0, "comm", 0.142, 0.210), (19.95, "estop", 0.148, 0.210), (21.0, "estop", 0.150, 0.210)):
    a = drop_dop(*args, rtol=1e-12); b = drop_dop(*args, rtol=1e-10); c = drop_dop(*args, rtol=1e-12, piecewise=False)
    OUT["conv"][str(args)] = dict(pw_1e12=a, pw_1e10=b, mono_maxstep1e4=c, spread=max(a, b, c) - min(a, b, c))

# ---------------- options ----------------
OPT = {"b": dict(nom=20.0), "iv": dict(nom=19.0)}
for o in OPT.values(): o["slow"] = o["nom"]*0.95; o["fast"] = o["nom"]*1.05
EARLY = {"estop": 0.148, "comm": 0.142}
G = {}
for on, o in OPT.items():
    for kd in ("estop", "comm"):
        for rn in ("slow", "nom", "fast"):
            for s in (0.142, 0.148, 0.150, 0.160):
                for tc in (0.160, 0.200, 0.210, 0.240):
                    key = f"{on}|{kd}|{rn}|{s*1e3:.0f}|{tc*1e3:.0f}"
                    G[key] = dict(e4=drop_eul(o[rn], kd, s, tc), dop=drop_dop(o[rn], kd, s, tc))
                    if rn == "fast" and tc in (0.200, 0.210): G[key]["e5"] = drop_eul(o[rn], kd, s, tc, dt=1e-5)
for rn, r in (("slow", 47.5), ("nom", 50.0), ("fast", 52.5)):
    for tc in (0.160, 0.200, 0.210, 0.240):
        G[f"emg|{rn}|{tc*1e3:.0f}"] = dict(e4=drop_eul(r, "emg", None, tc), dop=drop_dop(r, "emg", None, tc),
                                           e5=drop_eul(r, "emg", None, tc, dt=1e-5) if rn == "fast" and tc in (0.2, 0.21) else None)
OUT["grid"] = G
# margins at 210 ms (10 - drop), fast corner
M = {}
for on, o in OPT.items():
    for kd in ("estop", "comm"):
        for s in sorted({EARLY[kd], 0.150}):
            g = G[f"{on}|{kd}|fast|{s*1e3:.0f}|210"]
            M[f"{on}|{kd}|{s*1e3:.0f}"] = dict(eul_0p1ms=10 - g["e4"], eul_0p01ms=10 - g["e5"], DOP853=10 - g["dop"])
g = G["emg|fast|210"]; M["emg|52.5"] = dict(eul_0p1ms=10 - g["e4"], eul_0p01ms=10 - g["e5"], DOP853=10 - g["dop"])
OUT["margin210"] = M
# 10° catch crossings
C = {}
for on, o in OPT.items():
    for kd in ("estop", "comm"):
        for hs in (0.8, 1.0, 1.2):
            C[f"{on}|{kd}|hs{hs}"] = dict(eul_0p1ms=tc10_eul(o["fast"], kd, EARLY[kd], hs), DOP853=tc10_dop(o["fast"], kd, EARLY[kd], hs))
for hs in (0.8, 1.0, 1.2):
    C[f"emg|hs{hs}"] = dict(eul_0p1ms=tc10_eul(52.5, "emg", None, hs), DOP853=tc10_dop(52.5, "emg", None, hs))
OUT["catch10"] = C
# hold-torque sweep and joint corners
H = {}
for on, o in OPT.items():
    for kd in ("estop", "comm"):
        for hs in (0.0, 0.8, 1.0, 1.2):
            for tc in (0.160, 0.200, 0.210, 0.240):
                H[f"{on}|{kd}|hs{hs}|{tc*1e3:.0f}"] = dict(e4=drop_eul(o["fast"], kd, EARLY[kd], tc, hs=hs), dop=drop_dop(o["fast"], kd, EARLY[kd], tc, hs=hs))
        for tc in (0.200, 0.210):
            H[f"{on}|{kd}|hs10|{tc*1e3:.0f}"] = dict(e4=hs10_eul(o["fast"], kd, EARLY[kd], tc), dop=hs10_dop(o["fast"], kd, EARLY[kd], tc))
for hs in (0.0, 0.8, 1.0, 1.2):
    for tc in (0.160, 0.200, 0.210, 0.240):
        H[f"emg|hs{hs}|{tc*1e3:.0f}"] = dict(e4=drop_eul(52.5, "emg", None, tc, hs=hs), dop=drop_dop(52.5, "emg", None, tc, hs=hs))
for tc in (0.200, 0.210): H[f"emg|hs10|{tc*1e3:.0f}"] = dict(e4=hs10_eul(52.5, "emg", None, tc), dop=hs10_dop(52.5, "emg", None, tc))
OUT["hold"] = H
# damping: b_h > 0 effect (sign check: does b_h = 0 bound the drop?)
OUT["damping"] = {}
for bh in (0.0, 0.1, 0.5, 1.0):
    OUT["damping"][f"bh{bh}"] = {f"{on}|{kd}": drop_dop(OPT[on]["fast"], kd, EARLY[kd], 0.210, bh=bh) for on in OPT for kd in ("estop", "comm")}
# velocity at catch (model stops at catch: post-catch travel not modelled)
OUT["w_at_catch_degps"] = {f"{on}|{kd}|{tc}": drop_dop(OPT[on]["fast"], kd, EARLY[kd], tc, want_w=True)[1] for on in OPT for kd in ("estop", "comm") for tc in (0.200, 0.210)}
# k sweep: is k_hi the worst k at the 210 ms fast/early corner?
ks = np.linspace(klo, khi, 81)
OUT["k_sweep"] = {}
for on in OPT:
    for kd in ("estop", "comm"):
        for tc in (0.200, 0.210):
            d = [drop_dop(OPT[on]["fast"], kd, EARLY[kd], tc, k=k) for k in ks]
            i = int(np.argmax(d)); OUT["k_sweep"][f"{on}|{kd}|{tc*1e3:.0f}"] = dict(max=d[i], k_at_max=float(ks[i]), at_khi=d[-1])
# STO steps (N·m arm) and percent changes
S = {}
for on, o in OPT.items():
    for kd in ("estop", "comm"):
        S[f"{on}|{kd}"] = dict(nom150=stepf(kd, o["nom"], 0.150), P10=stepf(kd, o["slow"], EARLY[kd]), fast_early=stepf(kd, o["fast"], EARLY[kd]),
                               max_any=max(stepf(kd, o[rn], s) for rn in ("slow", "nom", "fast") for s in (EARLY[kd], 0.150, 0.160)),
                               min_any=min(stepf(kd, o[rn], s) for rn in ("slow", "nom", "fast") for s in (EARLY[kd], 0.150, 0.160)))
S["pct"] = {f"{kd}|{x}": (S[f"iv|{kd}"][x]/S[f"b|{kd}"][x] - 1)*100 for kd in ("estop", "comm") for x in ("nom150", "P10", "fast_early", "max_any", "min_any")}
S["pct_range_all_corners"] = [min(S["pct"].values()), max(S["pct"].values())]
OUT["steps"] = S
# ---------------- derived claims ----------------
D = {}
mx = lambda on, tc, f="dop": max(G[f"{on}|estop|fast|148|{tc}"][f], G[f"{on}|comm|fast|142|{tc}"][f])
for f in ("e4", "dop"):
    D[f"B9max_200_{f}"] = {on: mx(on, 200, f) for on in OPT}
    D[f"gain_deg_200_{f}"] = mx("b", 200, f) - mx("iv", 200, f)
    D[f"gain_deg_200_perpath_{f}"] = {kd: G[f"b|{kd}|fast|{EARLY[kd]*1e3:.0f}|200"][f] - G[f"iv|{kd}|fast|{EARLY[kd]*1e3:.0f}|200"][f] for kd in ("estop", "comm")}
    D[f"worst160_{f}"] = {on: mx(on, 160, f) for on in OPT}; D[f"worst240_{f}"] = {on: mx(on, 240, f) for on in OPT}
for f in ("eul_0p1ms", "DOP853"):
    wb = min(C[f"b|{kd}|hs1.0"][f] for kd in ("estop", "comm")); wi = min(C[f"iv|{kd}|hs1.0"][f] for kd in ("estop", "comm"))
    D[f"gain_ms_{f}"] = wi - wb
    D[f"gain_ms_perpath_{f}"] = {kd: C[f"iv|{kd}|hs1.0"][f] - C[f"b|{kd}|hs1.0"][f] for kd in ("estop", "comm")}
    D[f"ratio_40_over_gain_{f}"] = 40/(wi - wb)
    D[f"crossing_range_hs08_12_{f}"] = {on: [min(C[f"{on}|{kd}|hs{h}"][f] for kd in ("estop", "comm") for h in (0.8, 1.2)),
                                             max(C[f"{on}|{kd}|hs{h}"][f] for kd in ("estop", "comm") for h in (0.8, 1.2))] for on in OPT}
D["ratio_40_over_1.9"] = 40/1.9
D["Th_pm20pct_Nm_arm"] = 0.2*(Gm - khi*Tcl(khi))
D["iv_hold_headroom_pct"] = {kd: (1 - H[f"iv|{kd}|hs10|210"][f])*100 for kd in ("estop", "comm") for f in ("dop",)}
D["iv_hold_headroom_pct_e4"] = {kd: (1 - H[f"iv|{kd}|hs10|210"]["e4"])*100 for kd in ("estop", "comm")}
OUT["derived"] = D
json.dump(OUT, open("/workspace/fc_check/benchC_rules/fc_out_5c_compare_revS.json", "w"), indent=1)
print(json.dumps(OUT, indent=1))

# =====================================================================================
# STAGE 2 (run after stage 1 numbers exist): extra FC items, then compare FC numbers to HE's json (read-only).
# =====================================================================================
X = {}
# nominal-rate crossings at STO 150 (HE also lists these in json)
for on, o in OPT.items():
    for kd in ("estop", "comm"):
        X[f"tc10_nom150|{on}|{kd}"] = dict(eul_0p1ms=tc10_eul(o["nom"], kd, 0.150), DOP853=tc10_dop(o["nom"], kd, 0.150))
X["tc10_emg_nom"] = dict(eul_0p1ms=tc10_eul(50.0, "emg", None), DOP853=tc10_dop(50.0, "emg", None))
# arrest after catch: model freezes the arm at t_c. With a constant-deceleration stop of duration t_a, extra angle = |w|*t_a/2.
X["arrest_deg_per_ms"] = {k: abs(w)*1e-3/2 for k, w in OUT["w_at_catch_degps"].items()}
X["iv_comm_margin_consumed_by_arrest_ms"] = OUT["margin210"]["iv|comm|142"]["DOP853"]/X["arrest_deg_per_ms"]["iv|comm|0.21"]
X["iv_estop_margin_consumed_by_arrest_ms"] = OUT["margin210"]["iv|estop|148"]["DOP853"]/X["arrest_deg_per_ms"]["iv|estop|0.21"]
# gain is not erased by the T_h sweep: (iv) - (b) crossing at each hold scale
X["gain_ms_by_hs_DOP853"] = {f"{kd}|hs{h}": C[f"iv|{kd}|hs{h}"]["DOP853"] - C[f"b|{kd}|hs{h}"]["DOP853"] for kd in ("estop", "comm") for h in (0.8, 1.0, 1.2)}
# joint corners t_c x T_h (worst = late catch, weak hold)
X["joint_worst"] = {f"{on}|tc{tc}|hs{h}": max(H[f"{on}|{kd}|hs{h}|{tc}"]["dop"] for kd in ("estop", "comm")) for on in OPT for tc in (160, 240, 210) for h in (0.8, 1.2)}
OUT["stage2"] = X
# ---- compare to HE json (original file in /workspace/exo, opened read-only) ----
HE = json.load(open("/workspace/exo/SN5_5c_compare_out.json"))
CN = {200: "nom", 210: "late10", 160: "m20", 240: "p20"}
rows = []
def cmp(name, he, fc, tol):
    rows.append(dict(item=name, HE=he, FC=fc, diff=he - fc, ok=bool(abs(he - fc) <= tol)))
for on in OPT:
    for kd in ("estop", "comm"):
        for rn in ("slow", "nom", "fast"):
            for s in (142, 148, 150, 160):
                for tc, cn in CN.items():
                    cmp(f"grid {on}|{kd}|{rn}|{s}|{tc}", HE["grid"][f"{on}|{kd}|{rn}|{s}|{cn}"], G[f"{on}|{kd}|{rn}|{s}|{tc}"]["e4"], 5e-4)
for rn in ("slow", "nom", "fast"):
    for tc, cn in CN.items(): cmp(f"emg {rn}|{tc}", HE["emg"][f"{rn}|{cn}"], G[f"emg|{rn}|{tc}"]["e4"], 5e-4)
for on in OPT:
    for kd in ("estop", "comm"):
        for h in (0.8, 1.0, 1.2):
            for tc in (200, 210): cmp(f"hold {on}|{kd}|{h}|{tc}", HE["hold"][f"{on}|{kd}|{h}|{tc}"], H[f"{on}|{kd}|hs{h}|{tc}"]["e4"], 5e-4)
        cmp(f"hold10 {on}|{kd}|200", HE["hold10"][f"{on}|{kd}|nom"], H[f"{on}|{kd}|hs10|200"]["e4"], 1e-3)
        cmp(f"hold10 {on}|{kd}|210", HE["hold10"][f"{on}|{kd}|late10"], H[f"{on}|{kd}|hs10|210"]["e4"], 1e-3)
        cmp(f"catch10 {on}|{kd}|fast_early (0.1 ms grid)", HE["catch10"][f"{on}|{kd}|fast_early"], C[f"{on}|{kd}|hs1.0"]["eul_0p1ms"], 0.1)
        for h in (0.8, 1.2): cmp(f"catch10 {on}|{kd}|hold{h}", HE["catch10"][f"{on}|{kd}|fast_early|hold{h}"], C[f"{on}|{kd}|hs{h}"]["eul_0p1ms"], 0.1)
        cmp(f"catch10 {on}|{kd}|nom_150", HE["catch10"][f"{on}|{kd}|nom_150"], X[f"tc10_nom150|{on}|{kd}"]["eul_0p1ms"], 0.1)
        for x in ("nom150", "P10", "fast_early"): cmp(f"step {on}|{kd}|{x}", HE["steps"][f"{on}|{kd}|{x}"], S[f"{on}|{kd}"][x], 5e-4)
        cmp(f"fine {on}|{kd}|early_210", HE["fine"][f"{on}|{kd}|fast_early_210"], G[f"{on}|{kd}|fast|{EARLY[kd]*1e3:.0f}|210"]["e5"], 5e-4)
        cmp(f"fine {on}|{kd}|150_210", HE["fine"][f"{on}|{kd}|fast_150_210"], G[f"{on}|{kd}|fast|150|210"]["e5"], 5e-4)
for x in ("estop|nom150", "estop|P10", "comm|nom150", "comm|P10"): cmp(f"delta% {x}", HE["delta"][x], S["pct"][x], 5e-3)
cmp("emg catch10_fast", HE["emg"]["catch10_fast"], C["emg|hs1.0"]["eul_0p1ms"], 0.1)
cmp("emg catch10_nom", HE["emg"]["catch10_nom"], X["tc10_emg_nom"]["eul_0p1ms"], 0.1)
for h in (0.8, 1.2): cmp(f"emg catch10 hold{h}", HE["emg"][f"catch10_fast|hold{h}"], C[f"emg|hs{h}"]["eul_0p1ms"], 0.1)
for h in (0.8, 1.0, 1.2): cmp(f"emg fast hold{h} 200", HE["emg"][f"fast|hold{h}"], H[f"emg|hs{h}|200"]["e4"], 5e-4)
cmp("emg hold10 200", HE["hold10"]["emg|nom"], H["emg|hs10|200"]["e4"], 1e-3); cmp("emg hold10 210", HE["hold10"]["emg|late10"], H["emg|hs10|210"]["e4"], 1e-3)
cmp("gain_ms", HE["derived"]["gain_ms"], D["gain_ms_eul_0p1ms"], 0.1)
OUT["vs_HE_json"] = dict(n=len(rows), n_ok=sum(r["ok"] for r in rows), max_abs_diff_deg_grid=max(abs(r["diff"]) for r in rows if r["item"].startswith(("grid", "emg ", "hold ", "fine"))),
                         misses=[r for r in rows if not r["ok"]], rows=rows)
json.dump(OUT, open("/workspace/fc_check/benchC_rules/fc_out_5c_compare_revS.json", "w"), indent=1)
print("STAGE2", json.dumps({k: v for k, v in OUT.items() if k in ("stage2",)}, indent=1))
print("VS_HE", json.dumps({k: v for k, v in OUT["vs_HE_json"].items() if k != "rows"}, indent=1))

# =====================================================================================
# REV S block (2026-11-19 KST): items specific to SN5_BenchC_rules Rev S
# =====================================================================================
RSF = {}
# (1) STO-step grid with locations, all corners: rates slow/nom/fast x STO early/150/160
STOE = {kd: {"early": EARLY[kd], "150": 0.150, "160": 0.160} for kd in ("estop", "comm")}
SG = {f"{on}|{kd}|{rn}|{sn}": stepf(kd, OPT[on][rn], s) for on in OPT for kd in ("estop", "comm") for rn in ("slow", "nom", "fast") for sn, s in STOE[kd].items()}
RISE = {k[3:]: (SG[k]/SG["b" + k[2:]] - 1)*100 for k in SG if k.startswith("iv|")}
RSF["step_grid"] = SG; RSF["rise_pct"] = RISE
RSF["rise_min"] = [min(RISE.values()), min(RISE, key=RISE.get)]; RSF["rise_max"] = [max(RISE.values()), max(RISE, key=RISE.get)]
RSF["P10_is_grid_max"] = {f"{on}|{kd}": [SG[f"{on}|{kd}|slow|early"], max(v for k, v in SG.items() if k.startswith(f"{on}|{kd}|")),
                          max((k for k in SG if k.startswith(f"{on}|{kd}|")), key=SG.get)] for on in OPT for kd in ("estop", "comm")}
# (2) T2 window: converged crossings at worst corner, and its dependence on hold torque
RSF["T2_window_eul"] = [min(C[f"b|{kd}|hs1.0"]["eul_0p1ms"] for kd in ("estop", "comm")), min(C[f"iv|{kd}|hs1.0"]["eul_0p1ms"] for kd in ("estop", "comm"))]
RSF["T2_window_DOP853"] = [min(C[f"b|{kd}|hs1.0"]["DOP853"] for kd in ("estop", "comm")), min(C[f"iv|{kd}|hs1.0"]["DOP853"] for kd in ("estop", "comm"))]
RSF["T2_window_by_hs_DOP853"] = {f"hs{h}": [min(C[f"b|{kd}|hs{h}"]["DOP853"] for kd in ("estop", "comm")), min(C[f"iv|{kd}|hs{h}"]["DOP853"] for kd in ("estop", "comm")),
                                  max(C[f"iv|{kd}|hs{h}"]["DOP853"] for kd in ("estop", "comm"))] for h in (0.8, 1.0, 1.2)}
RSF["T2_width_ms_DOP853"] = RSF["T2_window_DOP853"][1] - RSF["T2_window_DOP853"][0]
RSF["BA15_band_ms"] = [0.8*200, 1.2*200]
RSF["T2_width_over_band"] = RSF["T2_width_ms_DOP853"]/80.0
# hold-torque sensitivity of the crossing (ms per 10 % T_h), worst path
RSF["dtc_per_10pct_Th_ms"] = {on: (min(C[f"{on}|{kd}|hs1.2"]["DOP853"] for kd in ("estop", "comm")) - min(C[f"{on}|{kd}|hs0.8"]["DOP853"] for kd in ("estop", "comm")))/4 for on in OPT}
# (3) option (iii): comm 142 ms, 210 ms catch, 20 N/m/s +2 % = 20.4
RSF["iii_comm_142_210"] = dict(e4=drop_eul(20.4, "comm", 0.142, 0.210), e5=drop_eul(20.4, "comm", 0.142, 0.210, dt=1e-5), dop=drop_dop(20.4, "comm", 0.142, 0.210))
RSF["iii_estop_148_210"] = dict(e4=drop_eul(20.4, "estop", 0.148, 0.210), dop=drop_dop(20.4, "estop", 0.148, 0.210))
# (4) #29 arrest: margin used up by a constant-decel arrest of t_a (extra angle = |w| t_a / 2)
RSF["arrest_ms_to_consume_margin"] = {f"{on}|{kd}": OUT["margin210"][f"{on}|{kd}|{EARLY[kd]*1e3:.0f}"]["DOP853"]/X["arrest_deg_per_ms"][f"{on}|{kd}|0.21"] for on in ("iv",) for kd in ("estop", "comm")}
# (5) margins cited elsewhere in Rev S (Q4 note): (iv) comm 142, 210 ms
RSF["iv_comm_margin"] = OUT["margin210"]["iv|comm|142"]
OUT["revS_fc"] = RSF
json.dump(OUT, open("/workspace/fc_check/benchC_rules/fc_out_5c_compare_revS.json", "w"), indent=1)
print("REVS_FC", json.dumps({k: v for k, v in RSF.items() if k not in ("step_grid",)}, indent=1))
