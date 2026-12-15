"""FC independent check of Innovator 'margin ideas on S-N5 Bench C Rev O' (/workspace/exo/innovator_margin_revO.md).
Baseline = FC's own Rev I-O B9 model (check_benchC_rules_revO.py dropM/tcatch): theta''=(k*T+Th-Gm*sin(theta)-bh*w)/J,
Th=Gm-k*T0-dTh, clamp start T0=min(6.304,capB,10/k), DOP853. Inputs read from FC's fc_out_revO.json (not from Innovator).
Additions (FC, mirroring Innovator's stated assumptions so the two can be diffed, plus variants):
  joint falling speed wj = k*(-theta') (power-conserving linkage ASSUMPTION), damping torque D = b(wj)*wj (device joint),
  device torque = min(A + sat(D), T0). Variants: cap value, no cap, E-trip latch, switch dead time, inductance roll-off.
Does NOT import Innovator's code."""
import json, math
import numpy as np
import pint
from scipy.integrate import solve_ivp
from scipy.optimize import brentq
u = pint.UnitRegistry(); Q = u.Quantity
F = json.load(open("/workspace/fc_check/benchC_rules/fc_out_revO.json"))
a2 = F["a2r1"]
J = a2["B9_inputs"]["J"]; Mr = a2["B9_inputs"]["Mr"]; g = 9.80665; Gm = Mr*g
clamp = F["seize_s175"]["bound"]; capB = F["B_s175"]["cap"]; khi = a2["k_hi"]
klo = [x["k"] for x in a2["T09"]][0]
fwd_slip = a2["prim_fwd_slip"]; bd_slip = a2["prim_bd_slip"]
E_trip = (5.873, 6.113)                      # Rev O 3b actual trip band (joint)
TD = {"estop": 0.0, "comm": 0.003, "emg": 0.050}
STO = {"estop": 0.150, "comm": 0.150, "emg": None}
RATE = {"estop": 20.0, "comm": 20.0, "emg": 50.0}
T0f = lambda k: min(clamp, capB, 10.0/k)
R = {"inputs": dict(J=J, Mr=Mr, Gm=Gm, clamp=clamp, capB=capB, khi=khi, klo=klo, fwd_slip=fwd_slip, bd_slip=bd_slip)}

# ---------------------------------------------------------------- 0. damping derivation (pint)
Kt = Q(0.10, "N*m/A"); Rll = Q(0.60, "ohm"); N = 30; eta_bd = 0.80; Jrot = Q(5e-6, "kg*m^2")   # Package Rev C A10, Shield B1 S21
KeN_doc = (Q(36.65, "V")/Q(700, "deg/s")).to("V*s/rad")            # Shield B1 3.5a
def b_short(Ke_ll_motor, Rll_tot):
    # balanced 3-phase sinusoidal wye, all 3 lines shorted: lambda_ph = Ke_ll/sqrt3 (peak), R_ph = R_ll/2
    lam = Ke_ll_motor/math.sqrt(3); Rph = Rll_tot/2
    return (1.5*lam**2/Rph).to("N*m*s/rad")                           # = Ke_ll^2/R_ll
Ke_ll_A = Q(0.10, "V*s/rad")                                          # basis A: Kt quoted line-line peak (Ke_ll = Kt, SI)
Ke_ll_B = Q(0.10*2/math.sqrt(3), "V*s/rad")                           # basis B: Kt per peak phase amp (Ke_ll = 2/sqrt3 Kt), Rev O 3c table
R["damp"] = dict(KeN_doc=KeN_doc.m, KeN_basisA=(Ke_ll_A*N).m, KeN_basisB=(Ke_ll_B*N).m,
    b_joint_A=(b_short(Ke_ll_A, Rll)*N**2).m, b_joint_B=(b_short(Ke_ll_B, Rll)*N**2).m,
    b_joint_A_etabd=(b_short(Ke_ll_A, Rll)*N**2/eta_bd).m, b_joint_B_etabd=(b_short(Ke_ll_B, Rll)*N**2/eta_bd).m,
    Jrot_reflected=(Jrot*N**2).m, Innovator_BN=(KeN_doc**2/Rll).to("N*m*s/rad").m)
R["damp"]["b_arm_khi_A"] = R["damp"]["b_joint_A"]*khi**2; R["damp"]["b_arm_klo_A"] = R["damp"]["b_joint_A"]*klo**2
# resistor for b_joint 2.0 (basis A): R_ll,total = KeN^2/b
for b in (2.0, 3.7):
    Rtot = ((KeN_doc**2)/Q(b, "N*m*s/rad")).to("ohm")
    R["damp"][f"Rtot_ll_b{b}"] = Rtot.m; R["damp"][f"Rext_ll_b{b}"] = (Rtot-Rll).m; R["damp"][f"Rext_per_phase_wye_b{b}"] = ((Rtot-Rll)/2).m
    R["damp"][f"Rext_ll_b{b}_basisB"] = ((Ke_ll_B*N)**2/Q(b, "N*m*s/rad") - Rll).to("ohm").m
# inductance roll-off: b_eff = b0/(1+(w_e*tau)^2), w_e = p*N*wj, tau = L_ll/R_ll,tot
def rolloff(wj, p, L_mH, Rtot):
    tau = L_mH*1e-3/Rtot; return 1.0/(1.0 + (p*N*wj*tau)**2)
R["rolloff"] = {}
for Rtot, lab in ((0.6, "bare_0.6ohm"), (4.5, "b2_4.5ohm"), (0.6*15/3.7, "b3.7_2.43ohm")):
    rows = {}
    for p in (2, 4, 7):
        for L in (0.1, 0.5, 1.0, 2.0):
            wc = Rtot/(p*N*L*1e-3)                                   # joint rad/s where b halves
            rows[f"p{p}_L{L}"] = dict(corner_joint_degps=math.degrees(wc), corner_arm_degps_khi=math.degrees(wc)/khi,
                                      factor_at_arm60=rolloff(math.radians(60)*khi, p, L, Rtot),
                                      factor_at_arm150=rolloff(math.radians(150)*khi, p, L, Rtot))
    R["rolloff"][lab] = rows

# ---------------------------------------------------------------- sim core
def sim(kind, k=khi, r=None, sto="d", b=0.0, b_from="sto", dcap=fwd_slip[0], tcap=True, dTh=0.0, t_end=0.6,
        etrip=None, dead=0.0, roll=None, rtol=1e-10, mstep=1e-4, want=None, tcap_val=None, etrip_total=False, T0o=None):
    """b_from: 'sto' (Idea 1, e-stop/comm), 'td' (Idea 2, all paths), 'none'. dead: s of zero device torque after STO
    before the short engages (break-before-make). etrip: joint |T| above which E opens (latched, D=0 after)."""
    td = TD[kind]; r = RATE[kind] if r is None else r; ts = STO[kind] if sto == "d" else sto
    T0 = T0f(k) if T0o is None else min(T0o, T0f(k)); Th = Gm - k*T0 - dTh
    state = {"open": False}
    def A(t):
        if ts is not None and t >= ts: return 0.0
        return T0 if t < td else max(T0 - r*(t - td), 0.0)
    def Ddamp(t, w):
        if state["open"] or b == 0.0: return 0.0
        if b_from == "sto":
            if ts is None or t < ts + dead: return 0.0
        elif b_from == "td":
            if t < td: return 0.0
            if ts is not None and ts <= t < ts + dead: return 0.0
        wj = -k*w; bb = b
        if roll is not None: bb = b*rolloff(abs(wj), *roll)
        D = bb*wj
        return D if dcap is None else max(-dcap, min(D, dcap))
    def Tdev(t, w):
        if b_from == "td" and ts is not None and ts <= t < ts + dead: return 0.0
        x = A(t) + Ddamp(t, w)
        if tcap_val is not None: x = A(t) + min(Ddamp(t, w), max(tcap_val - A(t), 0.0))   # primary slips on the damping increment only (pre-fault A untouched)
        return min(x, T0) if tcap else x
    def f(t, y): return [y[1], (k*Tdev(t, y[1]) + Th - Gm*math.sin(y[0]))/J]
    ev_c = lambda t, y: (math.pi/2 - y[0]) - math.radians(10.0); ev_c.terminal = False; ev_c.direction = 1
    bps = sorted(set(x for x in (td, ts, (ts + dead) if ts is not None else None, td + T0/r) if x is not None and 0 < x < t_end))
    segs = [0.0] + bps + [t_end]; y = [math.pi/2, 0.0]; ts_all = []; ys_all = []; tcatch = None; tE = None
    i = 0
    while i < len(segs) - 1:
        a, bnd = segs[i], segs[i+1]
        evs = [ev_c]
        if etrip is not None and not state["open"]:
            tg = td + max(T0 - etrip, 0.0)/r + 1e-6          # guard: clamp-basis start 6.304 is itself above E trip; arm E only after the ramp passes below it
            if etrip_total: ev_e = lambda t, yy: (Tdev(t, yy[1]) - etrip) if t > tg else -1.0
            else: ev_e = lambda t, yy: Ddamp(t, yy[1]) - etrip
            ev_e.terminal = True; ev_e.direction = 1; evs.append(ev_e)
        s = solve_ivp(f, (a, bnd), y, method="DOP853", rtol=rtol, atol=rtol*1e-2, max_step=mstep, events=evs, dense_output=True)
        ts_all.append(s.t); ys_all.append(s.y)
        if tcatch is None and len(s.t_events[0]): tcatch = s.t_events[0][0]
        y = list(s.y[:, -1])
        if etrip is not None and len(evs) > 1 and len(s.t_events[1]):
            tE = s.t_events[1][0]; state["open"] = True; segs = segs[:i+1] + [tE] + [x for x in segs[i+1:] if x > tE]
            segs[i+1] = tE
        i += 1
    T = np.concatenate(ts_all); Y = np.concatenate(ys_all, axis=1)
    def at(tq):
        j = np.searchsorted(T, tq); j = min(max(j, 1), len(T)-1)
        return np.array([np.interp(tq, T, Y[0]), np.interp(tq, T, Y[1])])
    out = dict(catch_ms=None if tcatch is None else tcatch*1e3, tE_ms=None if tE is None else tE*1e3)
    y200 = at(0.2); out["drop200"] = math.degrees(math.pi/2 - y200[0]); out["w200_arm_degps"] = math.degrees(-y200[1])
    out["Tarm200"] = k*Tdev(0.2, y200[1]) if not state["open"] else k*A(0.2)
    if ts is not None and ts < t_end:
        ysto = at(ts); w = ysto[1]
        pre = A(ts - 1e-12) + (Ddamp(ts - 1e-12, w) if b_from == "td" else 0.0); pre = min(pre, T0) if tcap else pre
        # post-STO torque once the short is in (evaluate at ts+dead with the same speed, i.e. ignoring dead-time motion)
        st_open = state["open"]; state["open"] = False
        post = Ddamp(ts + dead + 1e-12, w); state["open"] = st_open
        post = min(post, T0) if tcap else post
        out.update(w_sto_arm_degps=math.degrees(-w), Tarm_pre_sto=k*pre, Tarm_post_sto=k*post,
                   step_down_at_sto=k*(pre - (0.0 if dead > 0 else post)),
                   jump_up_when_short_engages=(k*post if dead > 0 else None))
    if want:
        out["traj"] = (T, Y)
    return out

def catch(kind, **kw): return sim(kind, **kw)["catch_ms"]
def hold_def(kind, tc, **kw):
    f = lambda d: (sim(kind, dTh=d, t_end=max(0.45, tc+0.05), **kw)["catch_ms"] or 1e9) - tc*1e3
    if f(0.0) < 0: return 0.0
    return brentq(f, 0.0, 6.0, xtol=1e-5)
def rfast(kind, S=0.5): return (T0f(khi) - S/khi)/(STO[kind] - TD[kind])
ks = np.linspace(klo, khi, 13)
def worstk(kind, **kw):
    rows = [(float(k), sim(kind, k=float(k), **kw)) for k in ks]
    kc = min(rows, key=lambda x: x[1]["catch_ms"] or 1e9); kd = max(rows, key=lambda x: x[1]["drop200"])
    return dict(catch_ms=kc[1]["catch_ms"], k_catch=kc[0], drop200=kd[1]["drop200"], k_drop=kd[0])
def row(kind, **kw):
    w = worstk(kind, **kw); o = sim(kind, **kw)
    d = dict(drop200_worstk=w["drop200"], k_drop=w["k_drop"], catch_ms_worstk=w["catch_ms"], k_catch=w["k_catch"],
             catch_ms_khi=o["catch_ms"], hold_def_200=hold_def(kind, 0.2, **kw), hold_def_220=hold_def(kind, 0.22, **kw),
             w200_arm_degps=o["w200_arm_degps"], Tarm200=o["Tarm200"])
    for x in ("w_sto_arm_degps", "Tarm_pre_sto", "Tarm_post_sto", "step_down_at_sto", "jump_up_when_short_engages"):
        if x in o: d[x] = o[x]
    return d

import sys
PART = sys.argv[1] if len(sys.argv) > 1 else "main"

def addendum():
    """Run with: python3 check_innovator_margin.py addendum  -> fc_out_innovator_margin_add.json
    (a) worst-over-k hold deficits for Idea 2 (main run evaluated hold at k_hi only; Idea 2 worst catch is at k~1.0)
    (b) physical torque bound on damping: back-driven primary slip 5.704-6.304 (total joint torque) or E trip 5.873-6.113
        (opens all phases = damping lost, 'open wins'), instead of Innovator's 5.148 cap on the damping term."""
    A_ = {}
    kk = [float(x) for x in np.linspace(klo, khi, 13)]
    def hold_worst(kind, tc, **kw):
        vals = []
        for k in kk:
            f = lambda d: (sim(kind, k=k, dTh=d, t_end=max(0.45, tc+0.05), **kw)["catch_ms"] or 1e9) - tc*1e3
            vals.append((0.0 if f(0.0) < 0 else brentq(f, 0.0, 6.0, xtol=1e-5), k))
        m = min(vals); return dict(hold=m[0], k=m[1])
    A_["I2_hold_worstk"] = {}
    for lab, b, fast in (("3.7_r20", 3.7, False), ("3.7_fast", 3.7, True), ("15_fast", 15.0, True)):
        A_["I2_hold_worstk"][lab] = {p: {str(tc): hold_worst(p, tc, b=b, b_from="td", r=(rfast(p) if fast else None)) for tc in (0.2, 0.22)} for p in ("estop", "comm")}
    A_["I1_hold_worstk_b2"] = {p: {str(tc): hold_worst(p, tc, b=2.0, b_from="sto") for tc in (0.2, 0.22)} for p in ("estop", "comm")}
    # physical bounds
    A_["phys"] = {}
    cfgs = (("I1_b2", "estop", dict(b=2.0, b_from="sto")), ("I1_b2", "comm", dict(b=2.0, b_from="sto")),
            ("I2_b3.7_fast", "estop", dict(b=3.7, b_from="td", r=rfast("estop"))), ("I2_b3.7_fast", "comm", dict(b=3.7, b_from="td", r=rfast("comm"))),
            ("I2_b15_fast", "estop", dict(b=15.0, b_from="td", r=rfast("estop"))), ("I2_b15_fast", "comm", dict(b=15.0, b_from="td", r=rfast("comm"))),
            ("I2_b3.7_r50", "emg", dict(b=3.7, b_from="td")))
    for lab, p, kw in cfgs:
        res = {}
        for vn, vk in (("innovator_cap5.148", {}),
                       ("weak_primary_total_cap5.704", dict(dcap=None, tcap_val=bd_slip[0])),
                       ("strong_primary_E_trip5.873", dict(dcap=None, etrip=E_trip[0], etrip_total=True)),
                       ("strong_primary_E_trip6.113", dict(dcap=None, etrip=E_trip[1], etrip_total=True))):
            o = sim(p, **kw, **vk)
            res[vn] = dict(catch_ms=o["catch_ms"], drop200=o["drop200"], tE_ms=o["tE_ms"])
            if "etrip" not in vk:
                res[vn]["catch_worstk"] = worstk(p, **kw, **vk)["catch_ms"]
            else:
                rows = [sim(p, k=k, **kw, **vk) for k in kk]
                res[vn]["drop200_worstk"] = max(x["drop200"] for x in rows); res[vn]["catch_worstk"] = min(x["catch_ms"] or 1e9 for x in rows)
                res[vn]["tE_min_ms"] = min((x["tE_ms"] or 1e9) for x in rows)
        A_["phys"][f"{lab}_{p}"] = res
    json.dump(A_, open("/workspace/fc_check/innovator_margin/fc_out_innovator_margin_add.json", "w"), indent=1, default=lambda o: None if o is None else float(o))
    print(json.dumps(A_, indent=1, default=lambda o: None if o is None else float(o)))
if PART == "addendum":
    addendum(); sys.exit(0)

def addendum2():
    """python3 check_innovator_margin.py addendum2 -> fc_out_innovator_margin_add2.json
    Physical torque bounds on the damping term, applied only to the damping increment, at the clamp start (6.304, Rev O B9 basis)
    and at physically reachable pre-fault starts: 5.403 (drive limit +5 %) and 5.690 (primary forward slip max)."""
    A_ = {}
    kk = [float(x) for x in np.linspace(klo, khi, 13)]
    cfgs = (("I1_b2", "estop", dict(b=2.0, b_from="sto")), ("I1_b2", "comm", dict(b=2.0, b_from="sto")),
            ("I2_b3.7_fast", "estop", dict(b=3.7, b_from="td", r=rfast("estop"))), ("I2_b3.7_fast", "comm", dict(b=3.7, b_from="td", r=rfast("comm"))),
            ("I2_b15_fast", "estop", dict(b=15.0, b_from="td", r=rfast("estop"))), ("I2_b15_fast", "comm", dict(b=15.0, b_from="td", r=rfast("comm"))))
    for T0o in (None, 5.690, 5.403):
        for lab, p, kw in cfgs:
            res = {}
            for vn, vk in (("innovator_cap5.148", {}), ("weak_primary_bd5.704", dict(dcap=None, tcap_val=bd_slip[0])),
                           ("strong_primary_E5.873", dict(dcap=None, etrip=E_trip[0], etrip_total=True))):
                rows = [sim(p, k=k, T0o=T0o, **kw, **vk) for k in kk]
                res[vn] = dict(drop200_worstk=max(x["drop200"] for x in rows), catch_worstk=min(x["catch_ms"] or 1e9 for x in rows),
                               tE_min_ms=min((x["tE_ms"] or 1e9) for x in rows))
            A_[f"T0_{T0o}_{lab}_{p}"] = res
    # no-catch lowering, b 3.7 / 15, k_hi, e-stop, with physical start 5.690 and weak primary
    A_["nocatch_T0_5.690"] = {}
    for b in (3.7, 15.0):
        for vn, vk in (("innov_cap", {}), ("weak_bd5.704", dict(dcap=None, tcap_val=bd_slip[0])), ("E5.873", dict(dcap=None, etrip=E_trip[0], etrip_total=True))):
            o = sim("estop", b=b, b_from="td", r=rfast("estop"), t_end=2.0, want=True, T0o=5.690, **vk); T, Y = o["traj"]
            A_["nocatch_T0_5.690"][f"{b}_{vn}"] = dict(speed_max=float(np.degrees(-Y[1]).max()), drop_2s=float(np.degrees(np.pi/2 - Y[0][-1])), tE=o["tE_ms"])
    json.dump(A_, open("/workspace/fc_check/innovator_margin/fc_out_innovator_margin_add2.json", "w"), indent=1, default=lambda o: None if o is None else float(o))
    print(json.dumps(A_, indent=1, default=lambda o: None if o is None else float(o)))
if PART == "addendum2":
    addendum2(); sys.exit(0)

def extras():
    """python3 check_innovator_margin.py extras -> fc_out_innovator_margin_extras.json"""
    X = {}
    alpha = Q(0.00393, "1/K")                                   # copper resistance tempco at 20 C (annealed Cu, IEC 60028 value 1/254.5)
    for Tc in (0, 40):
        ratio = 1 + (alpha*Q(Tc - 20, "delta_degC")).to("dimensionless").m
        X[f"torque_err_pct_{Tc}C_vs_20C"] = (1/ratio - 1)*100
    X["torque_err_Nm_at_10Nm_arm"] = {k: 10*abs(v)/100 for k, v in X.items() if k.startswith("torque_err_pct")}
    # damping cap vs Rule B: arm torque at k_hi for each physical bound
    X["arm_at_khi"] = dict(innov_cap=fwd_slip[0]*khi, bd_slip_min=bd_slip[0]*khi, bd_slip_max=bd_slip[1]*khi, E_trip_min=E_trip[0]*khi, E_trip_max=E_trip[1]*khi)
    # joint speed where damping reaches 5.148 / E trip for each b
    X["joint_speed_degps_at"] = {str(b): dict(cap5148=math.degrees(fwd_slip[0]/b), E5873=math.degrees(E_trip[0]/b)) for b in (2.0, 3.7, 15.0, 20.0)}
    # seized primary + stuck short on the motor side of E: braking torque at T02 back-drive speed 360 deg/s joint (no clutch slip)
    X["seized_short_joint_Nm_360degps"] = {str(b): b*math.radians(360) for b in (2.0, 15.0, 20.0)}
    # back-EMF vs bus: joint speed where line-line back-EMF reaches bus (bridge diodes conduct under STO) - Rev O 3c: 343.8 deg/s at 18 V
    X["diode_onset_joint_degps"] = {str(V): math.degrees(V/R["damp"]["KeN_basisA"]) for V in (18.0, 21.6, 25.2)}
    X["max_joint_speed_in_B9_window_degps"] = {p: R_main["base"][p]["w200_arm_degps"]*khi for p in ("estop", "comm", "emg")}
    X["drag_power_W_b2_30degps_khi"] = (Q(R_main["drag"]["2.0"]["30"]["uncapped"], "N*m")*Q(30, "deg/s")).to("W").m
    X["E_break_margin_pct_at_bd6.304_basisA"] = (2.458/R_main["brake_current_Apk"]["6.304"]["A"] - 1)*100
    json.dump(X, open("/workspace/fc_check/innovator_margin/fc_out_innovator_margin_extras.json", "w"), indent=1)
    print(json.dumps(X, indent=1))
if PART == "extras":
    R_main = json.load(open("/workspace/fc_check/innovator_margin/fc_out_innovator_margin.json"))
    extras(); sys.exit(0)
# ---------------------------------------------------------------- baseline (must reproduce Rev O)
R["base"] = {p: row(p) for p in ("estop", "comm", "emg")}
R["base_conv"] = {p: dict(catch_tight=sim(p, rtol=1e-12, mstep=2e-5)["catch_ms"], drop200_tight=sim(p, rtol=1e-12, mstep=2e-5)["drop200"]) for p in ("estop", "comm", "emg")}
# ---------------------------------------------------------------- Idea 1
R["I1"] = {}
for b in (2.0, 3.7):
    R["I1"][str(b)] = {p: row(p, b=b, b_from="sto") for p in ("estop", "comm")}
R["I1_conv"] = {p: sim(p, b=2.0, b_from="sto", rtol=1e-12, mstep=2e-5)["catch_ms"] for p in ("estop", "comm")}
R["I1_jump_vs_k_b2"] = {p: {f"{k:.3f}": sim(p, k=float(k), b=2.0, b_from="sto")["step_down_at_sto"] for k in ks[::3]} for p in ("estop", "comm")}
R["I1_b_sweep_khi"] = {p: {str(b): dict(catch=sim(p, b=b, b_from="sto")["catch_ms"], step=sim(p, b=b, b_from="sto")["step_down_at_sto"],
                                       drop200=sim(p, b=b, b_from="sto")["drop200"]) for b in (0.5, 1.0, 1.5, 1.8, 2.0, 2.2, 2.5, 3.0, 3.7, 5.0)} for p in ("estop", "comm")}
# switch dead time (break-before-make)
R["I1_deadtime"] = {p: {str(dd): {kk: v for kk, v in sim(p, b=2.0, b_from="sto", dead=dd/1e3).items() if kk in ("catch_ms", "drop200", "step_down_at_sto", "jump_up_when_short_engages")}
                        for dd in (0.0, 1.0, 2.0, 6.0, 12.0)} for p in ("estop", "comm")}
# variants: cap = back-drive slip min, no total cap, E-trip latch (strong primary: E 5.873 below bd slip max 6.304)
R["I1_variants_estop"] = dict(
    innov=sim("estop", b=2.0, b_from="sto")["catch_ms"],
    cap_bdmin=sim("estop", b=2.0, b_from="sto", dcap=bd_slip[0])["catch_ms"],
    nocap=sim("estop", b=2.0, b_from="sto", dcap=None, tcap=False)["catch_ms"],
    etrip=sim("estop", b=2.0, b_from="sto", dcap=None, etrip=E_trip[0]))
# drag
def drag_arm(b, v_degps, k=khi, cap=fwd_slip[0]):
    D = (Q(b, "N*m*s/rad")*k*Q(v_degps, "deg/s")).to("N*m").m
    return dict(uncapped=k*D, capped_fwdmin=k*min(D, cap), capped_bdmax=k*min(D, bd_slip[1]))
R["drag"] = {str(b): {str(v): drag_arm(b, v) for v in (14.1, 30, 60)} for b in (2.0, 3.7, 15.0)}
R["E_trip_arm_speed_degps"] = {str(b): math.degrees(E_trip[0]/b/khi) for b in (2.0, 3.7, 15.0, 20.0)}
R["arm_speed_for_T09_0p5_degps"] = {str(b): math.degrees(0.5/(b*khi**2)) for b in (2.0, 3.7, 15.0)}

# ---------------------------------------------------------------- Idea 2
R["I2_rfast"] = {p: rfast(p) for p in ("estop", "comm")}
R["I2"] = {}
for b in (3.7, 15.0):
    R["I2"][f"{b}_r20"] = {p: row(p, b=b, b_from="td") for p in ("estop", "comm", "emg")}
    R["I2"][f"{b}_fast"] = {p: row(p, b=b, b_from="td", r=rfast(p)) for p in ("estop", "comm")}
R["I2_conv"] = {p: sim(p, b=15.0, b_from="td", r=rfast(p), rtol=1e-12, mstep=2e-5)["catch_ms"] for p in ("estop", "comm")}
# step at STO over tolerance corners (rate +-5 %, STO band)
band = {"estop": (0.148, 0.150, 0.160), "comm": (0.142, 0.150, 0.160)}
R["I2_step_corners"] = {}
for p in ("estop", "comm"):
    for rf in (0.95, 1.0, 1.05):
        for s_ in band[p]:
            r_ = rfast(p)*rf; R["I2_step_corners"][f"{p}_r{rf}_sto{s_}"] = max(T0f(khi) - r_*(s_ - TD[p]), 0.0)*khi
R["I2_step_worst"] = max(R["I2_step_corners"].values())
R["I2_catch_corners_b15"] = {f"{p}_r{rf}_sto{s_}": sim(p, b=15.0, b_from="td", r=rfast(p)*rf, sto=s_)["catch_ms"] for p in ("estop", "comm") for rf in (0.95, 1.05) for s_ in band[p]}
R["I2_catch_corners_b3.7"] = {f"{p}_r{rf}_sto{s_}": sim(p, b=3.7, b_from="td", r=rfast(p)*rf, sto=s_)["catch_ms"] for p in ("estop", "comm") for rf in (0.95, 1.05) for s_ in band[p]}
# dead time at STO (bridge off before short on): felt step = k*(A+D) at STO
R["I2_deadtime"] = {f"{b}": {p: {str(dd): {kk: v for kk, v in sim(p, b=b, b_from="td", r=rfast(p), dead=dd/1e3).items()
                    if kk in ("catch_ms", "drop200", "step_down_at_sto", "jump_up_when_short_engages", "Tarm_pre_sto")} for dd in (0.0, 1.0, 6.0)} for p in ("estop", "comm")} for b in (3.7, 15.0)}
# single faults: short fails open after STO (voltage-mode damping still in ramp) ; voltage mode lost (no damping at all)
R["I2_fail"] = {}
for p in ("estop", "comm"):
    o1 = worstk(p, b=15.0, b_from="td", r=rfast(p), dead=10.0)      # dead longer than the sim = short never engages
    o2 = worstk(p, r=rfast(p))
    R["I2_fail"][p] = dict(short_open_drop200=o1["drop200"], short_open_catch=o1["catch_ms"],
                           no_damping_drop200=o2["drop200"], no_damping_catch=o2["catch_ms"], k=o2["k_drop"])
# T09 literal: device arm torque at 200 ms (no catch yet) and the 8.6 N*m claim
R["I2_Tarm200"] = {f"{b}": {p: sim(p, b=b, b_from="td", r=(rfast(p) if p != "emg" else None))["Tarm200"] for p in ("estop", "comm", "emg")} for b in (3.7, 15.0)}
R["I2_Tarm200_emg_b3.7_uncapped"] = sim("emg", b=3.7, b_from="td", dcap=None, tcap=False)["Tarm200"]
R["I2_Tarm200_emg_b3.7_capmax_possible"] = khi*fwd_slip[0]
# no-catch lowering (human hold stays Th; arm keeps falling)
def nocatch(b, p="estop", **kw):
    o = sim(p, b=b, b_from="td", r=rfast(p), t_end=2.0, want=True, **kw); T, Y = o["traj"]
    drop = np.degrees(np.pi/2 - Y[0]); w = np.degrees(-Y[1])
    res = dict(tE_ms=o["tE_ms"])
    for dd in (20, 45, 80):
        j = np.argmax(drop >= dd); res[f"speed_at_drop{dd}"] = float(w[j]) if drop[-1] >= dd else None; res[f"t_drop{dd}_ms"] = float(T[j]*1e3) if drop[-1] >= dd else None
    res["speed_max_to_2s"] = float(w.max()); res["drop_2s"] = float(drop[-1])
    return res
R["I2_nocatch"] = {}
for b in (3.7, 15.0):
    R["I2_nocatch"][str(b)] = dict(innov_cap=nocatch(b), bd_cap_min=nocatch(b, dcap=bd_slip[0]), bd_cap_max=nocatch(b, dcap=bd_slip[1]),
                                   etrip=nocatch(b, dcap=None, etrip=E_trip[0]), uncapped=nocatch(b, dcap=None, tcap=False))
R["I2_nocatch_innovator_formula"] = {str(b): math.degrees(10.0/(b*khi**2)) for b in (3.7, 15.0)}
R["deficit_needs_joint_D"] = 10.0/khi   # joint damping torque needed to hold a 10 N*m arm deficit at k_hi
# inductance roll-off on Idea 2 bare winding (b 15): catch with roll-off
R["I2_rolloff_b15_fast"] = {f"p{p}_L{L}": {pp: sim(pp, b=15.0, b_from="td", r=rfast(pp), roll=(p, L, 0.6))["catch_ms"] for pp in ("estop", "comm")} for p in (4, 7) for L in (0.5, 2.0)}
R["I1_rolloff_b2"] = {f"p{p}_L{L}": sim("estop", b=2.0, b_from="sto", roll=(p, L, 4.5))["step_down_at_sto"] for p in (4, 7) for L in (0.5, 2.0)}
# Kt basis B (b 20) and eta_bd (b 25) for Idea 2 bare winding
R["I2_bare_basis"] = {str(b): {p: sim(p, b=b, b_from="td", r=rfast(p))["catch_ms"] for p in ("estop", "comm")} for b in (15.0, 18.75, 20.0, 25.0)}

# ---------------------------------------------------------------- currents, resistor, TVS
def I_pk_from_joint(Tj, basis):
    Tm = Q(Tj, "N*m")/N                                 # eta = 1 (upper bound on current)
    if basis == "A": return (Tm/(Q(math.sqrt(3)/2*0.10, "N*m/A"))).to("A").m
    return (Tm/Kt).to("A").m
R["brake_current_Apk"] = {f"{Tj:.3f}": dict(A=I_pk_from_joint(Tj, "A"), B=I_pk_from_joint(Tj, "B")) for Tj in (fwd_slip[0], E_trip[0], bd_slip[1])}
R["E_break_rating_A"] = 2.458
wj = Q(fwd_slip[0]/2.0, "rad/s"); P = (Q(fwd_slip[0], "N*m")*wj).to("W")
R["I1_resistor"] = dict(joint_speed_at_cap_degps=wj.to("deg/s").m, P_total_at_cap_W=P.m, frac_in_Rext=3.9/4.5, P_Rext_W=P.m*3.9/4.5,
                        PE_full_90deg_J=Gm*1.0)
# failed-shorted switch, drive enabled, drive-side short: bus 25.2 V across R_ext only (no winding) -> current if no OC trip
R["short_drive_side_current_A"] = {"Rext_3.9_ll": 25.2/3.9, "bare_0.05": 25.2/0.05}
# normal-use drag through a stuck short at A6 peak speed 180 deg/s arm
R["stuck_short_drag_arm_180"] = {str(b): drag_arm(b, 180.0) for b in (2.0, 15.0)}

# ---------------------------------------------------------------- wildcard: persistent cue offset d ramped over 10 ms (as Innovator's code)
def sim_cue(kind, d, t_end, k=khi):
    td = TD[kind]; r = RATE[kind]; ts = STO[kind]; T0 = T0f(k); Th = Gm - k*T0
    def Tarm(t):
        if ts is not None and t >= ts: return 0.0
        x = k*T0 if t < td else k*max(T0 - r*(t - td), 0.0) - d*min(1.0, (t - td)/0.01)
        return max(x, 0.0)
    bps = sorted(x for x in (td, td + 0.01, ts) if x is not None and 0 < x < t_end); segs = [0.0] + bps + [t_end]; y = [math.pi/2, 0.0]
    for a, b in zip(segs[:-1], segs[1:]):
        s = solve_ivp(lambda t, yy: [yy[1], (Tarm(t) + Th - Gm*math.sin(yy[0]))/J], (a, b), y, method="DOP853", rtol=1e-10, atol=1e-12, max_step=1e-4); y = list(s.y[:, -1])
    return math.degrees(math.pi/2 - y[0])
R["W"] = {}
for d in (0.5, 1.0):
    R["W"][str(d)] = {}
    for p in ("estop", "comm", "emg"):
        base = sim(p)["drop200"]
        R["W"][str(d)][p] = dict(drop200=sim_cue(p, d, 0.2), breakeven_catch_ms=brentq(lambda t: sim_cue(p, d, t) - base, 0.12, 0.2, xtol=1e-6)*1e3)
# banned list: later STO
R["late_sto"] = {f"{s_}": {p: dict(catch=sim(p, sto=s_)["catch_ms"], step=max(T0f(khi) - 20*(s_ - TD[p]), 0)*khi) for p in ("estop", "comm")} for s_ in (0.160, 0.175, 0.195)}
# sensitivity: catch time & drop vs catch time for main configs
R["sens_catchtime"] = {}
for lab, kw in (("base", {}), ("I1_b2", dict(b=2.0, b_from="sto")), ("I2_b3.7_fast", dict(b=3.7, b_from="td", fast=True)), ("I2_b15_fast", dict(b=15.0, b_from="td", fast=True))):
    kw = dict(kw); fast = kw.pop("fast", False)
    R["sens_catchtime"][lab] = {}
    for tc in (0.18, 0.2, 0.21, 0.22, 0.25, 0.3):
        R["sens_catchtime"][lab][str(tc)] = {p: sim(p, t_end=tc, r=(rfast(p) if fast else None), **kw)["drop200" if False else "drop200"] if False else
                                              math.degrees(math.pi/2) - 0 for p in ()}
        R["sens_catchtime"][lab][str(tc)] = {}
        for p in ("estop", "comm"):
            o = sim(p, t_end=max(tc, 0.2)+1e-9, r=(rfast(p) if fast else None), want=True, **kw); T, Y = o["traj"]
            R["sens_catchtime"][lab][str(tc)][p] = float(np.degrees(np.pi/2 - np.interp(tc, T, Y[0])))
R["sens_k_I1_b2"] = {f"{k:.3f}": sim("estop", k=float(k), b=2.0, b_from="sto")["catch_ms"] for k in ks[::2]}
R["sens_k_I2_b15"] = {f"{k:.3f}": sim("estop", k=float(k), b=15.0, b_from="td", r=rfast("estop"))["catch_ms"] for k in ks[::2]}
R["sens_hold_I1_b2_estop"] = {str(d): sim("estop", b=2.0, b_from="sto", dTh=d)["catch_ms"] for d in (0.0, 0.5, 1.0, 1.5, 2.0)}
R["sens_hold_I2_b15_estop"] = {str(d): sim("estop", b=15.0, b_from="td", r=rfast("estop"), dTh=d)["catch_ms"] for d in (0.0, 1.0, 2.0, 2.5, 3.0)}
json.dump(R, open("/workspace/fc_check/innovator_margin/fc_out_innovator_margin.json", "w"), indent=1, default=lambda o: None if o is None else float(o))
print(json.dumps(R, indent=1, default=lambda o: None if o is None else float(o)))
