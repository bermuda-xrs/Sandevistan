"""HE-1: multi-motor (n motors sharing one elbow joint) vs single motor, Rev A, 2026-11-26.
Every number in multimotor_compare.md comes from this script. Text-level comparison, not a design.
Baseline values are pulled from the current package scripts (calc_revC Rev C motor/drivetrain, benchC_rules_out.json
D-1/D-2, BA15_testplan_out.json drop model). Scaling laws marked ASSUMPTION. Run: python3 calc_multimotor_compare.py"""
import json, math, sys
import pint
from scipy.integrate import solve_ivp
from scipy.optimize import brentq
sys.path.insert(0, "/workspace/exo")
import calc_revC as RC                       # Rev C package (motor, drivetrain, mass and cost items)
u = pint.UnitRegistry(); Q = u.Quantity
BC = json.load(open("/workspace/exo/benchC_rules_out.json")); BA = json.load(open("/workspace/exo/BA15_testplan_out.json"))

# ============================ PARAMETER BLOCK ============================
P = dict(
    # --- baseline, pulled from the package (single motor)
    N_gear=RC.R["N"], eta=RC.R["eta"], eta_back=RC.P["eta_back"],
    J_rot=Q(RC.P["J_rot"].m_as("kg*m^2"), "kg*m^2"), Tm_pk=Q(RC.P["Tm_pk"].m_as("N*m"), "N*m"),
    Tm_cont=Q(RC.P["Tm_cont"].m_as("N*m"), "N*m"), T_fric_m=Q(RC.P["T_fric_m"].m_as("N*m"), "N*m"),
    T_rms_joint=Q(RC.P["T_rms_joint"].m_as("N*m"), "N*m"), a_pk=Q(RC.P["a_pk"].m_as("deg/s^2"), "deg/s^2"),
    fric_comp=RC.P["fric_comp"], Tm_need=Q(RC.R["Tm_need"].m_as("N*m"), "N*m"),
    P_cu_pk=Q(RC.R["P_cu_pk"].m_as("W"), "W"),
    m_items=RC.R["mass_items"], c_items=RC.R["cost_items"],          # kg, cost units (Rev C estimates)
    J_arm=Q(BA["inputs"]["J"], "kg*m^2"),                             # total joint inertia incl. reflected rotor
    G=Q(BA["inputs"]["G"], "N*m"), k=BA["inputs"]["k"], T0=Q(BA["inputs"]["T0_dev"], "N*m"),   # D-1 clamp (device)
    Th_nom=Q(BA["inputs"]["Th_nom"], "N*m"), T_cap_chain=Q(BC["chain_nom"]["cap"], "N*m"),
    rate_b=Q(21.0, "N*m/s"), sto=Q(148, "ms"), margin_ref=BA["worst"]["margin_ms"], t_catch=Q(200, "ms"), drop_lim=10.0,
    # --- ASSUMPTIONS: scaling of one motor with its torque rating T (geometrically similar family)
    p_J=5/3,          # rotor inertia ~ T^p_J  (T ~ D^3, J ~ D^5)                       ASSUMPTION
    beta_m=1.0,       # torque ~ (active mass)^beta_m                                   ASSUMPTION
    f_oh=0.3,         # fraction of motor and gearbox mass that does not shrink (housing, bearings, encoder) ASSUMPTION
    q_Km=5/3,         # motor constant Km^2 ~ T^q_Km                                     ASSUMPTION
    g_fric=0.75,      # motor friction ~ T^g_fric                                        ASSUMPTION
    f_cost=dict(motor=0.6, gearbox=0.6, drive=0.7, encoders=1.0),   # cost fraction that is per-unit fixed  ASSUMPTION
    f_drive_mass=0.5, # fraction of drive-electronics mass fixed per drive               ASSUMPTION
    ns=[1, 2, 3, 4],
    sweep=dict(p_J=[4/3, 5/3, 2.0], beta_m=[1.0, 1.2, 1.4], f_oh=[0.1, 0.3, 0.5], q_Km=[4/3, 5/3, 2.0], g_fric=[0.5, 0.75, 1.0]),
    dSTO_ms=[1.0, 5.0],  # early STO on ONE of n drives (skew)                             ASSUMPTION (values to test)
)
# ==========================================================================
N, eta = P["N_gear"], P["eta"]
a = P["a_pk"].to("rad/s^2").m
def metrics(n, p_J=None, beta_m=None, f_oh=None, q_Km=None, g_fric=None):
    p_J = P["p_J"] if p_J is None else p_J; beta_m = P["beta_m"] if beta_m is None else beta_m
    f_oh = P["f_oh"] if f_oh is None else f_oh; q_Km = P["q_Km"] if q_Km is None else q_Km; g_fric = P["g_fric"] if g_fric is None else g_fric
    s = 1/n                                                          # torque share per motor
    Jref = n*P["J_rot"].m*s**p_J*N**2
    fric = n*P["T_fric_m"].m*s**g_fric*N/P["eta_back"]               # joint-side friction, uncompensated
    felt = fric*(1 - P["fric_comp"]) + Jref*a                        # felt torque, with the package's friction comp
    mi = P["m_items"]; mscale = n*(f_oh + (1 - f_oh)*s**(1/beta_m))
    m_mg = (mi["motor"] + mi["gearbox"])*mscale
    m_dr = mi["drive_emg_amp"]*n*(P["f_drive_mass"] + (1 - P["f_drive_mass"])*s)
    m_cab = mi["cabling"]*n
    dm = (m_mg - mi["motor"] - mi["gearbox"]) + (m_dr - mi["drive_emg_amp"]) + (m_cab - mi["cabling"])
    Pcu = P["P_cu_pk"].m*n**(q_Km - 1)                               # same total torque: n*(T/n)^2/Km_s^2
    cost = sum(P["c_items"][kk]*n*(f + (1 - f)*s) for kk, f in P["f_cost"].items())
    cost1 = sum(P["c_items"][kk] for kk in P["f_cost"])
    Tpk_j = P["Tm_pk"].m*N*eta                                       # total joint peak (all motors), device side
    deg_pk = Tpk_j*(n - 1)/n; deg_cont = P["Tm_cont"].m*N*eta*(n - 1)/n
    T_runaway = P["T0"].m*(n - 1)/n + Tpk_j/n                        # one drive loses its limit, others hold the clamp
    return dict(n=n, Jref=Jref, Jref_pct_arm=Jref/P["J_arm"].m*100, fric=fric, felt=felt, dm=dm, m_total_chg=dm,
                Pcu=Pcu, cost=cost, dcost=cost - cost1, wires_phase=3*n, drives=n,
                deg_pk=deg_pk, deg_pk_ok=deg_pk >= P["T0"].m, deg_cont=deg_cont, deg_cont_ok=deg_cont >= P["T_rms_joint"].m,
                T_runaway=T_runaway, T_runaway_arm=T_runaway*P["k"], fault_count_ratio=n)
R = {"base": metrics(1), "n": {str(n): metrics(n) for n in P["ns"]}}
R["sens_n4"] = {k: {f"{v:.3g}": metrics(4, **{k: v}) for v in vals} for k, vals in P["sweep"].items()}
R["sens_n2"] = {k: {f"{v:.3g}": metrics(2, **{k: v}) for v in vals} for k, vals in P["sweep"].items()}
# --- drop model (same equations as calc_BA15_testplan), worst cell: e-stop +5 %, STO 148 ms, hold 0 or nominal
J, G, k, T0 = P["J_arm"].m, P["G"].m, P["k"], P["T0"].m; r = P["rate_b"].m; sto = P["sto"].m_as("s"); tc = P["t_catch"].m_as("s")
def run(Tfun, Th, bps):
    y = [math.pi/2, 0.0]; segs = []; bps = sorted(set(b for b in bps if 0 <= b <= 0.4) | {0.0, 0.4})
    for a_, b_ in zip(bps[:-1], bps[1:]):
        s_ = solve_ivp(lambda t, x: [x[1], (k*Tfun(t) + Th - G*math.sin(x[0]))/J], (a_, b_), y, method="DOP853", rtol=1e-11, atol=1e-12, dense_output=True)
        segs.append(s_); y = s_.y[:, -1]
    d = lambda t: math.degrees(math.pi/2 - next(s for s in segs if s.t[0] <= t <= s.t[-1] + 1e-15).sol(t)[0])
    x = None if d(0.4) < P["drop_lim"] else brentq(lambda t: d(t) - P["drop_lim"], 1e-6, 0.4, xtol=1e-13)*1e3
    return dict(t10=x, drop200=d(tc), margin=None if x is None else x - tc*1e3)
def ramp(T_start, t):  return max(T_start - r*t, 0.0) if t < sto else 0.0
R["drop"] = {}
for hold_lab, Th in (("h0", 0.0), ("h1", P["Th_nom"].m)):
    R["drop"][hold_lab] = {"ref_normal": run(lambda t: ramp(T0, t), Th, [T0/r, sto])}
    for n in P["ns"][1:]:
        # (a) one of n drives drops out at onset (instant 1/n loss), the rest ramp at the D-2/D-4 e-stop corner rate
        Ta = lambda t, n=n: ramp(T0*(n - 1)/n, t)
        # (b) one of n drives drops out, the rest keep holding (fault not detected)
        Tb = lambda t, n=n: T0*(n - 1)/n
        dd = {"lose1_then_ramp": run(Ta, Th, [T0*(n - 1)/n/r, sto]), "lose1_rest_hold": run(Tb, Th, [])}
        for ds in P["dSTO_ms"]:   # (c) normal ramp, but ONE drive's STO comes ds early
            s1 = sto - ds/1000
            Tc = lambda t, n=n, s1=s1: (ramp(T0, t) if t < s1 else ramp(T0, t)*(n - 1)/n)
            dd[f"sto_skew_{ds:g}ms"] = run(Tc, Th, [T0/r, s1, sto])
        R["drop"][hold_lab][str(n)] = dd
R["params"] = {kk: (v.m if hasattr(v, "m") else v) for kk, v in P.items() if kk not in ("m_items", "c_items")}
json.dump(R, open("/workspace/exo/multimotor_compare_out.json", "w"), indent=1, default=float)
print(json.dumps({k: R[k] for k in ("base", "n", "drop")}, indent=1, default=float))

# ---------------- render multimotor_compare.md (all numbers from R above) ----------------
n1, n2, n3, n4 = (R["n"][s] for s in ("1", "2", "3", "4")); D0, D1 = R["drop"]["h0"], R["drop"]["h1"]
ff = BA["freefall"]["t10"]
def f(x, d=2): return f"{x:.{d}f}"
def rng(key, sub, d=3): vals = [m[sub] for m in R["sens_n4"][key].values()]; return f"{min(vals):.{d}f}–{max(vals):.{d}f}"
rows = [("Reflected rotor inertia (kg·m²)", "Jref", 4), ("  as % of arm inertia", "Jref_pct_arm", 2),
        ("Drivetrain friction at joint, uncomp. (N·m)", "fric", 3), ("Drivetrain felt torque, with comp (N·m)", "felt", 3),
        ("Added arm-borne mass vs 1 motor (kg)", "dm", 3), ("Copper loss at peak torque (W)", "Pcu", 1),
        ("Motor+gear+drive+encoder cost (est., Rev C units)", "cost", 0), ("Drives / phase wires", None, 0),
        ("Peak torque left after 1 motor lost (N·m dev.)", "deg_pk", 2), ("Cont. torque left after 1 motor lost (N·m)", "deg_cont", 2),
        ("Runaway torque, 1 drive loses its limit (N·m dev.)", "T_runaway", 2)]
tab = ["| Item | n = 1 (now) | n = 2 | n = 3 | n = 4 |", "|---|---|---|---|---|"]
for lab, key, d in rows:
    if key is None: tab.append(f"| {lab} | " + " | ".join(f"{m['drives']} / {m['wires_phase']}" for m in (n1, n2, n3, n4)) + " |"); continue
    cells = []
    for m in (n1, n2, n3, n4):
        cells.append("—" if key in ("deg_pk", "deg_cont") and m["n"] == 1 else f(m[key], d))
    tab.append(f"| {lab} | " + " | ".join(cells) + " |")
dr = lambda n, case, h=D0: h[str(n)][case]
md = f"""# Multi-motor vs single-motor elbow comparison — Rev A — 2026-11-26

Text comparison only, no design. n motors share one joint (common output, same {P['N_gear']}:1 gearing, same total torque). Every number is from `calc_multimotor_compare.py` (output `multimotor_compare_out.json`); drop numbers are SYNTHETIC (B-A15 model, worst D-4 cell: e-stop +5 %, STO {f(P['sto'].m,0)} ms). Scaling laws are ASSUMPTIONS: rotor inertia ∝ T^{f(P['p_J'])}, mass ∝ T^(1/{f(P['beta_m'],1)}) with {f(P['f_oh']*100,0)} % fixed overhead, Km² ∝ T^{f(P['q_Km'])}, friction ∝ T^{f(P['g_fric'])}, per-unit cost fractions {P['f_cost']}.

{chr(10).join(tab)}

**Mass and inertia.** Reflected inertia falls ({f(n1['Jref'],4)} → {f(n4['Jref'],4)} kg·m² at n = 4), but it is only {f(n1['Jref_pct_arm'],2)} % of the arm's inertia now, so the arm barely feels it. Arm-borne mass rises {f(n2['dm'],3)}–{f(n4['dm'],3)} kg (n = 4 sweep: {rng('f_oh','dm')} kg over overhead, {rng('beta_m','dm')} kg over mass exponent).

**Torque and speed.** Unchanged by design: same total torque and the same motor speed. Each motor carries less torque but turns at the same speed, so none of them "moves less". Copper loss rises to {f(n4['Pcu'],1)} W at n = 4 (sweep {rng('q_Km','Pcu',1)} W, against {f(n1['Pcu'],1)} W now).

**Backdrivability and transparency.** Net change is about zero and depends on how friction scales: felt torque at n = 4 is {rng('g_fric','felt')} N·m against {f(n1['felt'],3)} N·m now (friction-exponent sweep 0.5–1.0). This is the only sweep that flips better/worse. Not a clear win.

**Redundancy and faults (N5).**
- Losing one drive at fault onset, with the rest ramping down per D-2: the 10° crossing comes at {f(dr(2,'lose1_then_ramp')['t10'],1)} / {f(dr(3,'lose1_then_ramp')['t10'],1)} / {f(dr(4,'lose1_then_ramp')['t10'],1)} ms (n = 2/3/4, relaxed hold), so B9 FAILS. Today the same single-drive loss is a free fall that crosses 10° at {f(ff,1)} ms.
- Same loss with the other drives still holding: n = 4 passes ({f(dr(4,'lose1_rest_hold')['margin'],2)} ms margin); n = 2 and 3 fail ({f(dr(2,'lose1_rest_hold')['t10'],1)} / {f(dr(3,'lose1_rest_hold')['t10'],1)} ms).
- A fail-operational hold (the healthy drives step up to the full {f(P['T0'].m,3)} N·m D-1 clamp) is possible for n ≥ 2 on peak torque. On continuous torque it needs n ≥ 3. Detection and step-up time are not computed.
- STO has to cut every drive. If one drive's STO comes 1 / 5 ms early, the {f(P['margin_ref'],2)} ms B-A15 margin drops to {f(dr(2,'sto_skew_1ms')['margin'],2)} / {f(dr(2,'sto_skew_5ms')['margin'],2)} ms (n = 2).
- The runaway fault is smaller: {f(n1['T_runaway'],2)} → {f(n4['T_runaway'],2)} N·m device side. It is still above the clamp.
- A seized motor still locks the shared joint, and there are n times as many parts that can fail.

**Sync and control.** All the motors share one output, so they need torque sharing rather than position sync. Fighting between motors through gear backlash or compliance: not computed. The shield, the watchdog and the D-2 ramps have to be duplicated per drive and cross-checked.

**Wiring, power, cost.** {n4['drives']} drives and {n4['wires_phase']} phase wires at n = 4. Drivetrain cost is about {f(n4['cost'],0)} against {f(n1['cost'],0)} now (estimate).

**Recommendation.** For transparency, mass, power and cost: no. The inertia gain is negligible, and mass, loss, wiring and cost all go up. For safety it is a partial help only. It shrinks the runaway torque and allows a fail-operational hold, but only with n ≥ 3, fast fault detection and per-drive STO timing. A study is worth it only if Charlie wants single-fault fail-operational hold as a requirement. Otherwise, keep one motor.
"""
open("/workspace/exo/multimotor_compare.md", "w").write(md)
