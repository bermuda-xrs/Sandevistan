"""B-A15 arm-drop / catch bench test plan, Rev A, 2026-11-23. Every number in BA15_bench_test_plan.md comes from here.
Drop model = Rev I+ B9 model (exo/calc_SN5_benchC_rules.py drop_g; same equations as S7 safety_basis.py and FC check_S7.py):
  J*th'' = k*T(t) + T_h - G*sin(th),  th(0) = 90 deg, th'(0) = 0, drop = 90 deg - th, instant catch = trajectory read at t_c.
Solved converged (solve_ivp DOP853, piecewise at every torque breakpoint) with a 0.01 ms Euler cross-check.
ALL MODEL NUMBERS ARE SYNTHETIC (model output, not bench or human data). Run: python3 calc_BA15_testplan.py
Writes BA15_testplan_out.json. Read-only on every other file (reads benchC_rules_out.json only to cross-check inputs)."""
import json, math
import numpy as np
import pint
from scipy.integrate import solve_ivp
from scipy.optimize import brentq
from scipy.stats import beta, binom, norm

u = pint.UnitRegistry(); Q = u.Quantity

# =============================== PARAMETER BLOCK (every input and assumption) ===============================
P = dict(
    # --- arm + device model (calc_revC / calc_SN5 parameter values, Rev C package; human values are model inputs, not data)
    m_body=Q(80, "kg"), f_forearm=0.016, f_hand=0.006,            # A1, A2 (calc_revC)
    L_fa=Q(0.27, "m"), com_fa=0.430, rg_fa=0.303, hand_off=Q(0.06, "m"),
    m_pay=Q(2.0, "kg"), pay_off=Q(0.08, "m"),                      # A4 payload in hand
    m_dev_fa=Q(0.30, "kg"), r_dev_fa=Q(0.12, "m"),                 # device mass on forearm side
    m_carr=Q(0.04, "kg"), s_mid=Q(175, "mm"),                      # carriage at mid rail
    J_rot=Q(0.5e-5, "kg*m^2"), N_gear=30,                          # rotor, N_pl 6 x N_cap 5
    g=Q(9.80665, "m/s^2"),
    # --- device fault response (Rev U: D-1, D-2 = Option A, D-4 = option (b), (iv) named backup)
    k_hi=1.5862286754583168,                                       # felt/device torque ratio at k_hi (benchC_rules_out revD)
    T0_dev=Q(6.304261267443454, "N*m"),                            # D-1 clamp, device side (chain_nom T_cl_lim)
    T_cap_dev=Q(7.898894154818326, "N*m"),                         # device chain cap (chain_nom cap): runaway fault case
    rate_nom=dict(estop=20.0, comm=20.0, emg=50.0),                # D-2 N*m/s
    rate_iv=19.0,                                                  # (iv) backup nominal, e-stop and comm
    rate_tol=0.05,                                                 # D-2/D-4 +-5 %
    t_det=dict(estop=Q(0, "ms"), comm=Q(3, "ms"), emg=Q(50, "ms")),  # detection delay (3 missed 1 kHz packets; EMG window)
    sto_band=dict(estop=[148, 150, 160], comm=[142, 150, 160], emg=[None]),  # STO from onset, ms (Rev U P9)
    t_end=Q(0.40, "s"),
    # --- acceptance criterion and catch model
    drop_lim=Q(10, "deg"),                                         # B9 limit (S11; no human-safety source, S7 2.3)
    t_catch=Q(200, "ms"),                                          # B-A15 catch (UNVERIFIED)
    hold_fracs=[0.0, 0.5, 1.0],                                    # T_h as fraction of G - k*T0 (0 = relaxed, FC #16)
    # --- reference values quoted from other documents (checked against, not used as inputs)
    ref_revU_window=(208.3149997983128, 210.16499991528693),       # Rev U 0.01 ms Euler window (b, iv)
    ref_revU_b_estop=208.36499994620684,
    ref_FC_hold0_x10=dict(estop_nom=204.39, comm_nom=206.28, emg_nom=208.09, estop_b=201.90, comm_b=201.96),  # FC #16
    ref_FC_mean_catch=201.1, ref_FC_P=(0.199, 0.326), ref_S7_P=(0.021, 0.169),  # FC #12; S7 2.2 (± read as SD)
    ref_P10=(5.540, 5.811), ref_D4_drop200=(8.674, 8.659),
    # --- PRU09 data used by FC's extrapolation (S7 2.2, FC #12): reversal 193 +- 16 ms at 1 N*m BG, 170 +- 22 at 3 N*m
    pru_t1=193.0, pru_sd1=16.0, pru_bg1=1.0, pru_t3=170.0, pru_bg3=3.0,
    # --- measurement budget (ASSUMPTIONS)
    budget_frac=0.10,           # total timing uncertainty <= 1/10 of the smallest margin (Rev U row-8 rule, reused)
    alloc=dict(sample=0.40, trigger=0.10, release=0.20, angle=0.10, enc_lat=0.10, spare=0.10),  # shares of the budget
    tol_model=Q(0.5, "ms"),     # dummy model-agreement tolerance on t10 (assumption, about 1/4 of the ~2 ms margin)
    input_share=0.25,           # each of 4 model inputs (net pre-onset torque, J, G, k) may use 1/4 of tol_model
    # --- rig geometry and safety (ASSUMPTIONS)
    th_stop=Q(15, "deg"),       # passive arrest-stop engagement, drop from 90 deg
    th_stroke=Q(10, "deg"),     # absorber stroke beyond engagement
    th_up=Q(15, "deg"),         # upper (flexion) runaway stop above 90 deg
    r_stopc=Q(0.20, "m"),       # radius of stop contact on the dummy
    r_drum=Q(20, "mm"),         # hold-emulator drum radius
    r_tip_extra=Q(0.05, "m"),   # payload half-length beyond its COM
    clr=Q(25, "mm"),            # radial clearance to guard
    trip_frac=1.10,             # rig torque trip at 1.10 x k*T0 at the arm
    r_latch=Q(0.20, "m"),       # start latch / load-cell contact radius on the dummy
    range_fac=2.0,              # load-cell range = 2 x max static latch load
    t_rise_lc=Q(1.0, "ms"),     # load-cell 10-90 % rise time (ramp and STO timing in latched tests)
    G_subj_unc=0.05,            # human phase: subject arm+payload gravity moment known to +-5 % (assumption)
    human_cond=["e-stop nom", "comm nom", "EMG nom", "e-stop D-4 corner", "comm D-4 corner"], human_holds=["normal", "relaxed"],
    C_bus=Q(100, "uF"), V_ch=Q(60, "V"),   # calc_SN5 S27 bus cap and chopper threshold (stored electrical energy)
    abs_profile=1.5,            # real absorber peak / ideal constant-force torque (assumption)
    # --- statistics (ASSUMPTIONS where marked)
    conf=0.95, alpha=0.05, power=0.80,
    p_targets=[0.05, 0.02, 0.01],          # candidate P(drop > 10 deg) bounds (target not set by the project)
    p_target=0.05,                         # plan default (assumption; Charlie to set)
    k_allow=[0, 1, 2, 3],
    discrim=dict(edges=(0.17, 0.20), mids=(0.095, 0.265)),   # S7 band 2-17 % vs FC band 20-33 %
    n_min_cell=10,                         # Rev U row 14: >= 10 trials per subject and condition
    s_dummy=Q(0.15, "ms"), E_dummy=Q(0.1, "ms"),   # assumed dummy trial-to-trial SD of t10, wanted precision of mean
    E_catch=Q(2.0, "ms"),                  # wanted precision of mean human catch time (about the margin)
    icc=[0.0, 0.2, 0.5],                   # within-subject correlation of drop outcomes (assumption sweep)
    t_trial=Q(1.0, "min"),                 # dummy reset time per drop (assumption)
    # --- sensitivity sweeps (multipliers / values)
    sw_J=[0.8, 0.9, 1.0, 1.1, 1.2], sw_mass=[0.8, 0.9, 1.0, 1.1, 1.2], sw_k=[0.98, 1.0, 1.02],
    sw_hold=[0.0, 0.25, 0.5, 0.75, 1.0, 1.5], sw_catch=[180, 190, 195, 200, 202, 205, 208, 210, 215, 220],
    sw_lat=[0.0, 0.5, 1.0, 1.5, 2.0, 3.0], sw_T0=[0.98, 0.99, 1.0, 1.01, 1.02],
    t_table_ms=[0, 20, 40, 60, 80, 100, 120, 140, 160, 180, 190, 195, 200, 202, 205, 208, 210, 215, 220],
    euler_dts=[Q(1, "ms"), Q(0.1, "ms"), Q(0.01, "ms")],
)
# ================================================================================================================
R = {"SYNTHETIC": True}
deg = math.degrees; rad = math.radians

# ---- 1. arm model (pint) and check against the Rev U inputs
def arm(mass_scale=1.0):
    m_fa = P["f_forearm"]*P["m_body"]*mass_scale; m_h = P["f_hand"]*P["m_body"]*mass_scale; m_p = P["m_pay"]*mass_scale
    r_fa = P["com_fa"]*P["L_fa"]; r_h = P["L_fa"] + P["hand_off"]; r_p = P["L_fa"] + P["pay_off"]
    J_h = (m_fa*(r_fa**2 + (P["rg_fa"]*P["L_fa"])**2) + m_h*r_h**2 + m_p*r_p**2).to("kg*m^2")
    Mr_h = (m_fa*r_fa + m_h*r_h + m_p*r_p).to("kg*m")
    J_d = (P["m_dev_fa"]*P["r_dev_fa"]**2 + P["m_carr"]*P["s_mid"]**2 + P["J_rot"]*P["N_gear"]**2).to("kg*m^2")
    Mr_d = (P["m_dev_fa"]*P["r_dev_fa"] + P["m_carr"]*P["s_mid"]).to("kg*m")
    return dict(J_h=J_h, Mr_h=Mr_h, m_h_tot=(m_fa + m_h + m_p).to("kg"), J_d=J_d, Mr_d=Mr_d,
                J=(J_h + J_d).to("kg*m^2"), Mr=(Mr_h + Mr_d).to("kg*m"), G=((Mr_h + Mr_d)*P["g"]).to("N*m"))
A = arm()
J0 = A["J"].m_as("kg*m^2"); G0 = A["G"].m_as("N*m"); k0 = P["k_hi"]; T00 = P["T0_dev"].m_as("N*m")
kT0 = k0*T00; Th0 = G0 - kT0
O = json.load(open("/workspace/exo/benchC_rules_out.json"))
R["inputs"] = dict(J=J0, G=G0, Mr=A["Mr"].m_as("kg*m"), k=k0, T0_dev=T00, kT0=kT0, Th_nom=Th0,
                   J_h=A["J_h"].m_as("kg*m^2"), Mr_h=A["Mr_h"].m_as("kg*m"), m_h_tot=A["m_h_tot"].m_as("kg"),
                   J_d=A["J_d"].m_as("kg*m^2"), Mr_d=A["Mr_d"].m_as("kg*m"),
                   check_k=abs(O["revD"]["k_hi"] - k0) < 1e-12, check_T0=abs(O["chain_nom"]["T_cl_lim"] - T00) < 1e-9,
                   check_J=abs(J0 - 0.333137270208) < 1e-9, drop_lim=P["drop_lim"].m_as("deg"), t_catch=P["t_catch"].m_as("ms"))
dlim = P["drop_lim"].m_as("deg"); tc = P["t_catch"].m_as("s")

# ---- 2. drop model (converged)
def torque_fn(td, r, sto, T0):
    def T(t):
        if sto is not None and t >= sto: return 0.0
        return T0 if t < td else max(T0 - r*(t - td), 0.0)
    return T
def solve(path, r, sto_ms, Th, J=None, G=None, k=None, T0=None, step_loss=False, extra_T=0.0, tend=None):
    """Returns (drop_deg(t), speed_deg_s(t)) for t in s. step_loss: device torque lost at t = 0 (rig fault case)."""
    J = J0 if J is None else J; G = G0 if G is None else G; k = k0 if k is None else k; T0 = T00 if T0 is None else T0
    tend = P["t_end"].m_as("s") if tend is None else tend
    td = P["t_det"][path].m_as("s"); sto = None if sto_ms is None else sto_ms/1000
    T = (lambda t: 0.0) if step_loss else torque_fn(td, r, sto, T0)
    bps = sorted({0.0, tend} | ({td, td + T0/r} if not step_loss else set()) | ({sto} if sto else set()))
    bps = [b for b in bps if b <= tend]; y = [math.pi/2, 0.0]; segs = []
    for a, b in zip(bps[:-1], bps[1:]):
        if b <= a: continue
        f = lambda t, x: [x[1], (k*T(t) + Th + extra_T - G*math.sin(x[0]))/J]
        s = solve_ivp(f, (a, b), y, method="DOP853", rtol=1e-11, atol=1e-12, dense_output=True); segs.append(s); y = s.y[:, -1]
    def pick(t): return next(s for s in segs if s.t[0] <= t <= s.t[-1] + 1e-15)
    return (lambda t: deg(math.pi/2 - pick(t).sol(t)[0])), (lambda t: -deg(pick(t).sol(t)[1]))
def cross(d, ang=dlim, lo=0.0, hi=None):
    hi = P["t_end"].m_as("s") if hi is None else hi
    if d(hi) < ang: return None
    return brentq(lambda t: d(t) - ang, lo + 1e-9, hi, xtol=1e-13)

# ---- 3. cells: option x path x rate x STO x hold
cells = []
for path in ("estop", "comm", "emg"):
    rn = P["rate_nom"][path]
    for lab, r in (("-5%", rn*(1 - P["rate_tol"])), ("nom", rn), ("+5%", rn*(1 + P["rate_tol"]))):
        for sto in P["sto_band"][path]: cells.append(("b", path, lab, r, sto))
for path in ("estop", "comm"):
    rn = P["rate_iv"]
    for lab, r in (("-5%", rn*(1 - P["rate_tol"])), ("nom", rn), ("+5%", rn*(1 + P["rate_tol"]))):
        for sto in P["sto_band"][path]: cells.append(("iv", path, lab, r, sto))
th_stop = P["th_stop"].m_as("deg")
C = {}
for (opt, path, lab, r, sto) in cells:
    for hf in P["hold_fracs"]:
        d, v = solve(path, r, sto, hf*Th0); x = cross(d); xs = cross(d, th_stop)
        cid = f"{opt}|{path}|{lab}|{sto}|{hf}"
        C[cid] = dict(opt=opt, path=path, rate_lab=lab, rate=r, sto=sto, hold_frac=hf, hold=hf*Th0,
                      t10=x*1e3, drop200=d(tc), w200=v(tc), w10=v(x), margin_ms=x*1e3 - tc*1e3, margin_deg=dlim - d(tc),
                      t_stop=xs*1e3, w_stop=v(xs), pass200=d(tc) <= dlim)
R["cells"] = C
R["n_cells"] = len(C); R["n_cell_types"] = len(cells)
worst = min(C, key=lambda c: C[c]["margin_ms"]); R["worst_cell"] = worst; R["worst"] = C[worst]
R["all_pass_200"] = all(c["pass200"] for c in C.values())
for hf in P["hold_fracs"]:
    sub = {c: v for c, v in C.items() if v["hold_frac"] == hf}
    w = min(sub, key=lambda c: sub[c]["margin_ms"]); R[f"worst_h{hf}"] = dict(cell=w, **sub[w])
R["w10_min"] = min(c["w10"] for c in C.values()); R["w10_max"] = max(c["w10"] for c in C.values())
R["w_stop_max"] = max(c["w_stop"] for c in C.values()); R["t_stop_min"] = min(c["t_stop"] for c in C.values())
# D-4 T2 windows per hold: lo = min(b fast corner at early STO), hi = min(iv fast corner at early STO)
R["window"] = {}
for hf in P["hold_fracs"]:
    lo = min(C[f"b|estop|+5%|148|{hf}"]["t10"], C[f"b|comm|+5%|142|{hf}"]["t10"])
    hi = min(C[f"iv|estop|+5%|148|{hf}"]["t10"], C[f"iv|comm|+5%|142|{hf}"]["t10"])
    R["window"][str(hf)] = dict(lo=lo, hi=hi, width=hi - lo)
R["window_vs_revU"] = dict(lo=R["window"]["1.0"]["lo"] - P["ref_revU_window"][0], hi=R["window"]["1.0"]["hi"] - P["ref_revU_window"][1])
# FC #16 cross-check (hold 0)
fcmap = dict(estop_nom="b|estop|nom|150|0.0", comm_nom="b|comm|nom|150|0.0", emg_nom="b|emg|nom|None|0.0",
             estop_b="b|estop|+5%|148|0.0", comm_b="b|comm|+5%|142|0.0")
R["vs_FC16"] = {k: C[c]["t10"] - P["ref_FC_hold0_x10"][k] for k, c in fcmap.items()}
R["vs_FC16_maxabs"] = max(abs(x) for x in R["vs_FC16"].values())
R["dwin_dhold_ms_per_10pct"] = (R["window"]["1.0"]["lo"] - R["window"]["0.5"]["lo"])/5   # 50 % step -> per 10 %

# ---- 4. drop motion at time steps (key cells)
KEY = {"estop_nom_h1": ("estop", 20.0, 150, 1.0), "estop_b_h0": ("estop", 21.0, 148, 0.0),
       "comm_b_h0": ("comm", 21.0, 142, 0.0), "emg_+5_h0": ("emg", 52.5, None, 0.0)}
R["traj"] = {}
for kname, (path, r, sto, hf) in KEY.items():
    d, v = solve(path, r, sto, hf*Th0)
    R["traj"][kname] = {str(t): dict(drop=d(t/1000), speed=v(t/1000)) for t in P["t_table_ms"]}

# ---- 5. Euler step sweep (vectorised) vs converged, and vs Rev U 0.01 ms Euler
def euler_t10(specs, dt):
    """Same Euler scheme as drop_g (velocity then angle). Crossing interpolated linearly inside the step; ms."""
    n = len(specs); r = np.array([s[1] for s in specs]); td = np.array([P["t_det"][s[0]].m_as("s") for s in specs])
    sto = np.array([np.inf if s[2] is None else s[2]/1000 for s in specs]); Th = np.array([s[3]*Th0 for s in specs])
    th = np.full(n, math.pi/2); w = np.zeros(n); prev = np.zeros(n); out = np.full(n, np.nan)
    for i in range(int(round(0.25/dt))):
        t = i*dt; T = np.where(t < td, T00, np.maximum(T00 - r*(t - td), 0.0)); T = np.where(t >= sto, 0.0, T)
        a = (k0*T + Th - G0*np.sin(th))/J0; w = w + a*dt; th = th + w*dt; dr = np.degrees(math.pi/2 - th)
        hit = np.isnan(out) & (dr >= dlim)
        out[hit] = t + dt*(dlim - prev[hit])/(dr[hit] - prev[hit])    # state dr is at t + dt, prev at t
        prev = dr
    return out*1e3
ESP = [("estop", 21.0, 148, 1.0), ("comm", 21.0, 142, 1.0), ("estop", 21.0, 148, 0.0), ("comm", 21.0, 142, 0.0), ("emg", 50.0, None, 1.0)]
ESN = ["b|estop|+5%|148|1.0", "b|comm|+5%|142|1.0", "b|estop|+5%|148|0.0", "b|comm|+5%|142|0.0", "b|emg|nom|None|1.0"]
R["euler"] = {}
for dt in P["euler_dts"]:
    e = euler_t10(ESP, dt.m_as("s"))
    R["euler"][f"{dt.m_as('ms'):g}"] = {n_: dict(t10=float(x), err=float(x - C[n_]["t10"])) for n_, x in zip(ESN, e)}
R["euler_vs_revU_b_estop"] = R["euler"]["0.01"]["b|estop|+5%|148|1.0"]["t10"] - P["ref_revU_b_estop"]

# ---- 6. sensitivity sweeps (B9 at the 200 ms catch, nominal-rate and worst D-4 corner, hold 1.0 and 0)
SW_CELLS = {"estop_nom": ("estop", 20.0, 150), "estop_b": ("estop", 21.0, 148), "comm_b": ("comm", 21.0, 142), "emg_nom": ("emg", 50.0, None)}
def b9(cell, hf, J=None, G=None, k=None, T0=None, Th_abs=None, mass=None):
    path, r, sto = SW_CELLS[cell]
    if mass is not None:
        Am = arm(mass); J = Am["J"].m_as("kg*m^2"); G = Am["G"].m_as("N*m")
    Gx = G0 if G is None else G; kx = k0 if k is None else k; Tx = T00 if T0 is None else T0
    Th = (hf*(Gx - kx*Tx)) if Th_abs is None else Th_abs
    d, _ = solve(path, r, sto, Th, J=J, G=G, k=k, T0=T0, tend=0.30); x = cross(d, hi=0.30)
    return dict(drop200=d(tc), t10=None if x is None else x*1e3, passes=d(tc) <= dlim)
SW = {}
for cell in SW_CELLS:
    for hf in (1.0, 0.0):
        key = f"{cell}|h{hf}"; s = {}
        s["J"] = {str(m): b9(cell, hf, J=J0*m) for m in P["sw_J"]}
        s["mass_BA15hold"] = {str(m): b9(cell, hf, mass=m) for m in P["sw_mass"]}          # hold = hf*(G' - kT0)
        s["dummy_mass_err_fixedhold"] = {str(m): b9(cell, hf, J=arm(m)["J"].m_as("kg*m^2"), G=arm(m)["G"].m_as("N*m"), Th_abs=hf*Th0)
                                         for m in P["sw_mass"]}                                 # hold fixed at hf*Th0
        s["k"] = {str(m): b9(cell, hf, k=k0*m) for m in P["sw_k"]}
        s["T0_dev_fixedhold"] = {str(m): b9(cell, hf, T0=T00*m, Th_abs=hf*Th0) for m in P["sw_T0"]}
        SW[key] = s
    SW[f"{cell}|hold"] = {str(h): b9(cell, h) for h in P["sw_hold"]}
R["sweep"] = SW
# flips: every sweep point whose pass/fail differs from the base case
flips = []
for key, s in SW.items():
    if key.endswith("|hold"):
        base = s["1.0"]["passes"]
        flips += [dict(sweep=key, value=v, drop200=x["drop200"]) for v, x in s.items() if x["passes"] != base]
        continue
    for name, pts in s.items():
        base = pts["1.0"]["passes"]
        flips += [dict(sweep=f"{key}|{name}", value=v, drop200=x["drop200"]) for v, x in pts.items() if x["passes"] != base]
R["flips"] = flips; R["n_flips"] = len(flips)
# bisection flip points (value at which drop(200 ms) = 10 deg)
def flip(fun, lo, hi):
    flo, fhi = fun(lo), fun(hi)
    return None if flo*fhi > 0 else brentq(fun, lo, hi, xtol=1e-7)
FP = {}
for cell in ("estop_b", "comm_b", "estop_nom"):
    for hf in (1.0, 0.0):
        FP[f"{cell}|h{hf}"] = dict(
            J_mult=flip(lambda m: b9(cell, hf, J=J0*m)["drop200"] - dlim, 0.3, 1.0),
            mass_mult_BA15hold=flip(lambda m: b9(cell, hf, mass=m)["drop200"] - dlim, 0.3, 1.0),
            dummy_mass_mult_fixedhold=flip(lambda m: b9(cell, hf, J=arm(m)["J"].m_as("kg*m^2"), G=arm(m)["G"].m_as("N*m"), Th_abs=hf*Th0)["drop200"] - dlim, 1.0, 1.3),
            hold_deficit_Nm=flip(lambda dh: b9(cell, hf, Th_abs=hf*Th0 - dh)["drop200"] - dlim, 0.0, 2.0),
            T0_mult_fixedhold=flip(lambda m: b9(cell, hf, T0=T00*m, Th_abs=hf*Th0)["drop200"] - dlim, 0.9, 1.0),
            k_mult=flip(lambda m: b9(cell, hf, k=k0*m)["drop200"] - dlim, 0.9, 1.0))
R["flip_points"] = FP
# catch-latency sweep: drop at catch time t_c, all key cells, hold 1 and 0 (flip = t10)
R["catch_sweep"] = {}
for cell, (path, r, sto) in SW_CELLS.items():
    for hf in (1.0, 0.0):
        d, _ = solve(path, r, sto, hf*Th0)
        R["catch_sweep"][f"{cell}|h{hf}"] = {str(t): d(t/1000) for t in P["sw_catch"]}
# sensor latency: measured t10 = true + lat; a lag makes a failing case read as passing when lat > margin
R["lat_sweep"] = {str(L): dict(worst_true_margin=R["worst"]["margin_ms"], reads_margin=R["worst"]["margin_ms"] + L,
                               hides_fail_if_true_margin_below=L) for L in P["sw_lat"]}
R["lat_flip_ms"] = R["worst"]["margin_ms"]   # a timing error of this size moves the worst cell across 200 ms
# local slopes for the budget (worst cell, central differences)
wc = R["worst"]; wpath, wr, wsto = wc["path"], wc["rate"], wc["sto"]
def t10_of(**kw):
    d, _ = solve(wpath, wr, wsto, kw.pop("Th", wc["hold"]), tend=0.30, **kw); return cross(d, hi=0.30)*1e3
h = 1e-3
R["slope"] = dict(
    dt10_dTh_ms_per_Nm=(t10_of(Th=wc["hold"] + h) - t10_of(Th=wc["hold"] - h))/(2*h),
    dt10_dJ_ms_per_pct=(t10_of(J=J0*1.01) - t10_of(J=J0*0.99))/2,
    dt10_dG_ms_per_pct=(t10_of(G=G0*1.01) - t10_of(G=G0*0.99))/2,
    dt10_dk_ms_per_pct=(t10_of(k=k0*1.01) - t10_of(k=k0*0.99))/2)

# ---- 7. measurement requirements
mmin = R["worst"]["margin_ms"]; B = P["budget_frac"]*mmin
al = P["alloc"]
R["meas"] = dict(margin_min_ms=mmin, budget_ms=B,
                 sample_period_max_ms=al["sample"]*B, f_s_min_kHz=1/(al["sample"]*B),
                 trigger_jitter_max_ms=al["trigger"]*B, release_skew_max_ms=al["release"]*B,
                 enc_latency_max_ms=al["enc_lat"]*B, spare_ms=al["spare"]*B,
                 angle_res_max_deg=R["w10_min"]*al["angle"]*B/1000, w10_min=R["w10_min"])
R["meas"]["counts_per_rev_min"] = 360/R["meas"]["angle_res_max_deg"]
R["meas"]["enc_bits"] = math.ceil(math.log2(R["meas"]["counts_per_rev_min"]))
R["meas"]["enc_counts"] = 2**R["meas"]["enc_bits"]; R["meas"]["enc_res_deg"] = 360/R["meas"]["enc_counts"]
R["meas"]["angle_res_time_ms"] = R["meas"]["enc_res_deg"]/R["w10_min"]*1000
R["meas"]["f_s_kHz"] = math.ceil(R["meas"]["f_s_min_kHz"]/5)*5      # rounded up to a 5 kHz step
R["meas"]["sample_period_ms"] = 1/R["meas"]["f_s_kHz"]
R["meas"]["sum_used_ms"] = (R["meas"]["sample_period_ms"] + R["meas"]["trigger_jitter_max_ms"] + R["meas"]["release_skew_max_ms"]
                            + R["meas"]["enc_latency_max_ms"] + R["meas"]["angle_res_time_ms"])
R["meas"]["sum_ok"] = R["meas"]["sum_used_ms"] <= B
R["meas"]["angle_range_deg"] = P["th_stop"].m_as("deg") + P["th_stroke"].m_as("deg") + P["th_up"].m_as("deg")
R["meas"]["bw_enc_min_Hz"] = 0.35/(al["enc_lat"]*B/1000)           # first-order rise-time rule, t_r <= enc latency share
# model-input accuracies (dummy model agreement)
ti = P["tol_model"].m_as("ms")*P["input_share"]
R["meas"]["net_torque_acc_Nm"] = ti/abs(R["slope"]["dt10_dTh_ms_per_Nm"])
R["meas"]["J_tol_pct"] = ti/abs(R["slope"]["dt10_dJ_ms_per_pct"])
R["meas"]["G_tol_pct"] = ti/abs(R["slope"]["dt10_dG_ms_per_pct"])
R["meas"]["k_tol_pct"] = ti/abs(R["slope"]["dt10_dk_ms_per_pct"])
R["meas"]["input_share_ms"] = ti
R["meas"]["net_torque_acc_pct_of_kT0"] = R["meas"]["net_torque_acc_Nm"]/kT0*100
lc_max_T = max(G0, k0*P["T_cap_dev"].m_as("N*m") + Th0 - G0)       # latch load: device off (hold 0) or runaway up
R["meas"]["lc_range_N"] = P["range_fac"]*lc_max_T/P["r_latch"].m_as("m")
R["meas"]["lc_acc_N"] = R["meas"]["net_torque_acc_Nm"]/P["r_latch"].m_as("m")
R["meas"]["lc_acc_pct_FS"] = R["meas"]["lc_acc_N"]/R["meas"]["lc_range_N"]*100
R["meas"]["lc_bw_Hz"] = 0.35/P["t_rise_lc"].m_as("s")
R["meas"]["lc_max_T"] = lc_max_T
# human phase: hold torque accuracy needed to place the T2 window to 1/10 of its width, vs what is achievable
wwidth = R["window"]["1.0"]["width"]
R["meas"]["hold_acc_T2_Nm"] = 0.1*wwidth/abs(R["slope"]["dt10_dTh_ms_per_Nm"])
R["meas"]["hold_unc_subject_Nm"] = P["G_subj_unc"]*A["G"].m_as("N*m")*A["Mr_h"].m_as("kg*m")/A["Mr"].m_as("kg*m")
R["meas"]["T2_window_shift_ms"] = R["meas"]["hold_unc_subject_Nm"]*abs(R["slope"]["dt10_dTh_ms_per_Nm"])
R["meas"]["hold_unc_over_Th"] = R["meas"]["hold_unc_subject_Nm"]/Th0

# pass/fail thresholds for the dummy matrix (measured values, every trial)
Ut = R["meas"]["sum_used_ms"]; w200max = max(c["w200"] for c in C.values())
R["pf"] = dict(U_t_ms=Ut, t10_min_pass_ms=tc*1e3 + Ut, w200_max=w200max,
               ang_unc_deg=R["meas"]["enc_res_deg"] + w200max*(Ut - R["meas"]["angle_res_time_ms"])/1000)
R["pf"]["drop200_max_pass_deg"] = dlim - R["pf"]["ang_unc_deg"]
R["pf"]["worst_drop200"] = max(c["drop200"] for c in C.values())
R["pf"]["worst_margin_after_unc_ms"] = R["worst"]["margin_ms"] - Ut
R["pf"]["worst_margin_deg"] = min(c["margin_deg"] for c in C.values())

# ---- 8. rig: dummy forearm, hold emulator, stops, energies
Jh = A["J_h"].m_as("kg*m^2"); Mrh = A["Mr_h"].m_as("kg*m")
R["dummy"] = dict(J_target=Jh, Mr_target=Mrh, G_target=Mrh*P["g"].m_as("m/s^2"), r_eq=Jh/Mrh, m_eq=Mrh**2/Jh,
                  m_human_model=A["m_h_tot"].m_as("kg"),
                  period_s=2*math.pi*math.sqrt(J0/(A["Mr"].m_as("kg*m")*P["g"].m_as("m/s^2"))),   # small swing, whole joint, hanging
                  period_dummy_alone_s=2*math.pi*math.sqrt(Jh/(Mrh*P["g"].m_as("m/s^2"))))
R["dummy"]["period_tol_pct"] = R["meas"]["J_tol_pct"]/2     # T ~ sqrt(J): dT/T = dJ/J / 2
Fh = (Q(Th0, "N*m")/P["r_drum"]).to("N"); mh = (Fh/P["g"]).to("kg")
R["hold_emul"] = dict(F_N=Fh.m, m_kg=mh.m, J_add=(mh*P["r_drum"]**2).to("kg*m^2").m,
                      J_add_pct=(mh*P["r_drum"]**2).to("kg*m^2").m/J0*100,
                      m_half_kg=mh.m*0.5, mass_acc_g=(Q(R["meas"]["net_torque_acc_Nm"], "N*m")/P["r_drum"]/P["g"]).to("g").m)
R["hold_emul"]["rope_travel_mm"] = (P["r_drum"]*(P["th_stop"] + P["th_stroke"]).to("rad").m).to("mm").m
ths, thk, thu = [P[x].to("rad").m for x in ("th_stop", "th_stroke", "th_up")]
kcap = k0*P["T_cap_dev"].m_as("N*m")
def energies():
    E = {}
    E["freefall_at_stop_J"] = G0*math.sin(ths)                         # torque lost at t = 0, hold 0
    E["freefall_total_J"] = G0*math.sin(ths + thk)
    E["drive_ext_total_J"] = G0*math.sin(ths + thk) + kcap*(ths + thk) # device drives extension at its cap (sign fault)
    E["drive_ext_at_stop_J"] = G0*math.sin(ths) + kcap*ths
    E["runaway_up_J"] = (kcap + Th0)*thu - G0*math.sin(thu)            # device drives flexion at cap, hold emulator adds
    E["w_freefall_stop"] = deg(math.sqrt(2*E["freefall_at_stop_J"]/J0))
    E["w_drive_ext_stop"] = deg(math.sqrt(2*E["drive_ext_at_stop_J"]/J0))
    E["w_runaway_up"] = deg(math.sqrt(2*max(E["runaway_up_J"], 0)/J0))
    E["T_abs_ideal_Nm"] = E["drive_ext_total_J"]/thk
    E["T_abs_peak_Nm"] = E["T_abs_ideal_Nm"]*P["abs_profile"]
    E["F_abs_peak_N"] = E["T_abs_peak_Nm"]/P["r_stopc"].m_as("m")
    E["T_up_ideal_Nm"] = E["runaway_up_J"]/thk + kcap + Th0             # up stop: same stroke, device still driving
    E["F_up_peak_N"] = E["T_up_ideal_Nm"]*P["abs_profile"]/P["r_stopc"].m_as("m")
    E["E_bus_J"] = (0.5*P["C_bus"]*P["V_ch"]**2).to("J").m
    E["KE_at_catch_worst_J"] = 0.5*J0*rad(R["worst"]["w200"])**2
    E["KE_at_stop_fault_J"] = 0.5*J0*rad(R["w_stop_max"])**2
    E["kcap"] = kcap; E["trip_Nm"] = P["trip_frac"]*kT0
    return E
R["energy"] = energies()
# step-loss free fall timing (rig fault): time to 10 deg and to the stop
dff, vff = solve("estop", 20.0, None, 0.0, step_loss=True)
R["freefall"] = dict(t10=cross(dff)*1e3, t_stop=cross(dff, th_stop)*1e3, w_stop=vff(cross(dff, th_stop)))
geo = dict(r_pay=(P["L_fa"] + P["pay_off"]).m_as("m"))
geo["r_tip"] = geo["r_pay"] + P["r_tip_extra"].m_as("m"); geo["r_guard"] = geo["r_tip"] + P["clr"].m_as("m")
geo["ang_start"] = 90.0; geo["ang_stop"] = 90.0 - P["th_stop"].m_as("deg")
geo["ang_bottom"] = geo["ang_stop"] - P["th_stroke"].m_as("deg"); geo["ang_up"] = 90.0 + P["th_up"].m_as("deg")
geo["ang_up_bottom"] = geo["ang_up"] + P["th_stroke"].m_as("deg")
geo["tip_drop_10_mm"] = geo["r_tip"]*math.sin(rad(dlim))*1000
geo["tip_arc_sweep_mm"] = geo["r_tip"]*rad(geo["ang_up_bottom"] - geo["ang_bottom"])*1000
geo["ang_10"] = 90.0 - dlim; geo["dev_lo"] = 5.0; geo["dev_hi"] = 130.0          # device hard stops (calc_SN5 rom_hard)
geo["stop_gap_deg"] = P["th_stop"].m_as("deg") - dlim
geo["stop_gap_ms_worst"] = R["t_stop_min"] - R["worst"]["t10"]
R["geo"] = geo

# ---- 9. statistics
cf, al_, pw = P["conf"], P["alpha"], P["power"]
def n_zero(p): return math.ceil(math.log(1 - cf)/math.log(1 - p))
def cp_up(k, n): return 1.0 if k >= n else float(beta.ppf(cf, k + 1, n - k))
def n_allow(p, k):
    n = k + 1
    while cp_up(k, n) > p: n += 1
    return n
R["stat"] = {"n_zero": {str(p): n_zero(p) for p in P["p_targets"]},
             "n_allow": {str(p): {str(k): n_allow(p, k) for k in P["k_allow"]} for p in P["p_targets"]}}
def n_discrim(p_lo, p_hi):
    """Smallest n: reject H0 p >= p_hi when X <= c, size <= alpha, power >= pw at p_lo (exact binomial)."""
    for n in range(10, 40000):
        c = int(binom.ppf(al_, n, p_hi))
        while c >= 0 and binom.cdf(c, n, p_hi) > al_: c -= 1
        if c >= 0 and binom.cdf(c, n, p_lo) >= pw:
            return dict(n=n, c=c, size=float(binom.cdf(c, n, p_hi)), power=float(binom.cdf(c, n, p_lo)))
def n_discrim_up(p_lo, p_hi):
    """Smallest n: reject H0 p <= p_lo when X >= c, size <= alpha, power >= pw at p_hi."""
    for n in range(10, 40000):
        c = int(binom.isf(al_, n, p_lo)) + 1
        while c > 0 and binom.sf(c - 2, n, p_lo) <= al_: c -= 1
        if binom.sf(c - 1, n, p_lo) <= al_ and binom.sf(c - 1, n, p_hi) >= pw:
            return dict(n=n, c=c, size=float(binom.sf(c - 1, n, p_lo)), power=float(binom.sf(c - 1, n, p_hi)))
R["stat"]["discrim"] = {k: dict(lower=n_discrim(*v), upper=n_discrim_up(*v)) for k, v in P["discrim"].items()}
z = norm.ppf(1 - al_/2)
R["stat"]["z"] = z
R["stat"]["n_dummy"] = max(P["n_min_cell"], math.ceil((z*P["s_dummy"].m_as("ms")/P["E_dummy"].m_as("ms"))**2))
R["stat"]["n_dummy_formula"] = (z*P["s_dummy"].m_as("ms")/P["E_dummy"].m_as("ms"))**2
R["stat"]["dummy_drops"] = R["stat"]["n_dummy"]*R["n_cells"]
R["stat"]["dummy_hours"] = (R["stat"]["dummy_drops"]*P["t_trial"]).to("h").m
R["stat"]["n_catch_mean"] = math.ceil((z*P["pru_sd1"]/P["E_catch"].m_as("ms"))**2)
# FC's extrapolation (recomputed from PRU09 numbers) and expected human outcomes per cell
slope = (P["pru_t3"] - P["pru_t1"])/(P["pru_bg3"] - P["pru_bg1"])
mu = P["pru_t1"] + slope*(Th0 - P["pru_bg1"])
R["stat"]["FC_slope"] = slope; R["stat"]["FC_mean"] = mu
R["stat"]["P_fc"] = {c: float(norm.sf(v["t10"], mu, P["pru_sd1"])) for c, v in C.items()}
nomcells = ["b|estop|nom|150|1.0", "b|comm|nom|150|1.0", "b|emg|nom|None|1.0", "b|estop|+5%|148|1.0", "b|comm|+5%|142|1.0"]
R["stat"]["P_fc_h1_range"] = (min(R["stat"]["P_fc"][c] for c in nomcells), max(R["stat"]["P_fc"][c] for c in nomcells))
h0cells = [c.replace("|1.0", "|0.0") for c in nomcells]
R["stat"]["P_fc_h0_range"] = (min(R["stat"]["P_fc"][c] for c in h0cells), max(R["stat"]["P_fc"][c] for c in h0cells))
R["stat"]["P_fc_worst"] = max(R["stat"]["P_fc"].values())
R["stat"]["P_stop_engage_fc"] = float(norm.sf(R["t_stop_min"], mu, P["pru_sd1"]))
R["stat"]["exp_trials_to_first_fail"] = 1/R["stat"]["P_fc_h1_range"][0]
R["stat"]["P_pass_zero_plan_fc"] = (1 - R["stat"]["P_fc_h1_range"][0])**n_zero(P["p_target"])
# clustering: subjects needed for n_zero effective trials, m trials per subject per condition
m = P["n_min_cell"]; n0 = n_zero(P["p_target"])
R["stat"]["subjects"] = {str(i): math.ceil(n0*(1 + (m - 1)*i)/m) for i in P["icc"]}
R["stat"]["n0_target"] = n0
# CP upper bounds at the planned size, for k observed failures
R["stat"]["cp_at_n0"] = {str(k): cp_up(k, n0) for k in P["k_allow"]}
# human-phase conditions and totals
R["human"] = dict(n_cond=len(P["human_cond"])*len(P["human_holds"]), n_paths_cond=len(P["human_cond"]), n_holds=len(P["human_holds"]))
R["human"]["trials_per_subject"] = R["human"]["n_cond"]*m
R["human"]["total_trials_icc"] = {k: v*R["human"]["trials_per_subject"] for k, v in R["stat"]["subjects"].items()}
R["human"]["subjects_icc0"] = R["stat"]["subjects"]["0.0"]

R["params"] = {k: (v.m if hasattr(v, "m") else v) for k, v in P.items() if not isinstance(v, (dict, list, tuple))}
R["params_misc"] = dict(rate_tol_pct=P["rate_tol"]*100, conf_pct=P["conf"]*100, power_pct=P["power"]*100, alpha=P["alpha"],
                        p_target_pct=P["p_target"]*100, budget_pct=P["budget_frac"]*100, rate_iv=P["rate_iv"],
                        rates=P["rate_nom"], sto=P["sto_band"], ref_FC_P=P["ref_FC_P"], ref_S7_P=P["ref_S7_P"],
                        ref_FC_mean_catch=P["ref_FC_mean_catch"], ref_P10=P["ref_P10"], ref_D4_drop200=P["ref_D4_drop200"],
                        ref_revU_window=P["ref_revU_window"], ref_FC16=P["ref_FC_hold0_x10"], alloc=P["alloc"],
                        sw_J=P["sw_J"], sw_mass=P["sw_mass"], sw_k=P["sw_k"], sw_hold=P["sw_hold"], sw_catch=P["sw_catch"],
                        sw_lat=P["sw_lat"], sw_T0=P["sw_T0"], p_targets=P["p_targets"], icc=P["icc"],
                        pru=(P["pru_t1"], P["pru_sd1"], P["pru_t3"]), t_det_comm=3.0, t_det_emg=50.0,
                        euler_dts_ms=[1.0, 0.1, 0.01], G_subj_unc_pct=P["G_subj_unc"]*100, sto_max=160.0,
                        T_resid=0.5, dev_rom=(5.0, 130.0), hold_fracs_pct=[x*100 for x in P["hold_fracs"]],
                        P_fc_h1_pct=[x*100 for x in R["stat"]["P_fc_h1_range"]], P_fc_h0_pct=[x*100 for x in R["stat"]["P_fc_h0_range"]],
                        ref_FC_P_pct=[x*100 for x in P["ref_FC_P"]], ref_S7_P_pct=[x*100 for x in P["ref_S7_P"]],
                        discrim_pct={k: [x*100 for x in v] for k, v in P["discrim"].items()}, p_targets_pct=[x*100 for x in P["p_targets"]],
                        P_fc_worst_pct=R["stat"]["P_fc_worst"]*100, P_stop_fc_pct=R["stat"]["P_stop_engage_fc"]*100,
                        alloc_pct={k: v*100 for k, v in P["alloc"].items()}, trip_pct=(P["trip_frac"] - 1)*100,
                        input_share_pct=P["input_share"]*100, abs_profile=P["abs_profile"], r_latch=P["r_latch"].m_as("m"),
                        human_cond=P["human_cond"], human_holds=P["human_holds"])
json.dump(R, open("/workspace/claude_sessions/11_ba15-testplan/rerun/BA15_testplan_out_rerun.json", "w"), indent=1, default=lambda o: o if not isinstance(o, np.generic) else o.item())
print("worst", worst, R["worst"]["t10"], R["worst"]["margin_ms"]); print("meas", R["meas"]); print("stat", {k: R["stat"][k] for k in ("n_zero", "n_allow", "discrim", "n_dummy", "subjects")})
print("window", R["window"], R["window_vs_revU"]); print("vsFC16", R["vs_FC16"]); print("euler", R["euler"]); print("flips", R["n_flips"]); print("FP", FP)
print("energy", R["energy"]); print("freefall", R["freefall"]); print("Pfc", R["stat"]["P_fc_h1_range"], R["stat"]["P_fc_h0_range"], mu)
