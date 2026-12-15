"""Safety basis check for D-2 / D-4 (B-A15 human drop model). ALL OUTPUT IS SYNTHETIC (model, no human data).

Re-implements the Rev I+ B9 drop model of /workspace/exo/calc_SN5_benchC_rules.py (drop_g, 0.1 ms Euler) from the
same inputs (calc_SN5 arm model and parameters; benchC_rules_out.json for k_hi, clamp start, rates, STO), validates it
against the Rev M/N/S numbers, then evaluates it at catch times taken from the literature (REPORT.md section 2).
Read-only on /workspace/exo. Writes safety_basis_out.json and prints the same values.
Run: cd /workspace/claude_sessions/7_safety-basis && python3 -E -P safety_basis.py > safety_basis_run.txt
"""
import sys, json, math
from statistics import NormalDist
sys.path.insert(0, "/workspace/exo")
import numpy as np
import calc_SN5 as S                                       # module-level compute(), no file writes

O = json.load(open("/workspace/exo/benchC_rules_out.json"))
k_hi = O["revD"]["k_hi"]
Tb, capB = O["chain_nom"]["T_cl_lim"], O["chain_nom"]["cap"]
T0 = min(Tb, capB, 10.0/k_hi)                              # clamp-basis start (device N*m), D-2 = Option A
rates, sto = O["revM"]["rates"], O["revM"]["sto"]
J, Mr = S.arm_model(S.P, True); G = Mr*S.g                 # inertia kg*m^2, gravity moment at 90 deg N*m
TD = {"estop": 0.0, "comm": S.P["n_miss"]/S.P["f_loop"].m_as("Hz"), "emg": S.P["t_emg_det"].m_as("s")}
dt = 0.1/S.P["f_loop"].m_as("Hz"); b_h = S.P["b_h"].m_as("N*m*s/rad"); dlim = S.P["drop_lim"].m_as("deg")
STO_LO = {"estop": 0.148, "comm": 0.142, "emg": None}      # early STO band edges (Rev N)

def trace(kind, r, s, t_end=0.40, k=k_hi, b=b_h, dt=dt):
    """Same equations as drop_g: arm torque k*T, human hold G - k*T0 constant (b_h), catch = trace cut at t."""
    Th = G - k*T0; th = math.pi/2; w = 0.0; n = int(round(t_end/dt)); out = np.empty((n + 1, 4)); out[0] = (0, 0, 0, 0)
    for i in range(n):
        t = i*dt
        T = T0 if t < TD[kind] else max(T0 - r*(t - TD[kind]), 0.0)
        if s is not None and t >= s: T = 0.0
        a = (k*T + Th - G*math.sin(th) - b*w)/J; w += a*dt; th += w*dt
        out[i + 1] = ((i + 1)*dt, math.degrees(math.pi/2 - th), -math.degrees(w), k*(T0 - T))
    return out                                             # columns: t s, drop deg, drop speed deg/s, arm deficit N*m

def at(tr, t): return float(np.interp(t, tr[:, 0], tr[:, 1]))
def cross10(tr):
    i = int(np.argmax(tr[:, 1] >= dlim)); return float(np.interp(dlim, tr[i-1:i+1, 1], tr[i-1:i+1, 0]))*1000

R = {"SYNTHETIC": True, "inputs": dict(k_hi=k_hi, T0_dev=T0, J=J, G_arm=G, TD=TD, dt=dt, b_h=b_h, drop_lim=dlim, rates=rates, sto=sto)}
corners = {f"{kd}|nominal": (kd, rates[kd], sto[kd]) for kd in rates}
corners.update({f"{kd}|fast+5%_earlySTO": (kd, rates[kd]*1.05, STO_LO[kd]) for kd in ("estop", "comm")})
TR = {c: trace(*v) for c, v in corners.items()}

# 1. validation against the shipped Rev M / Rev S figures (0.1 ms Euler)
R["validation"] = {c: dict(drop_200=at(TR[c], 0.200), drop_210=at(TR[c], 0.210), catch_at_10deg_ms=cross10(TR[c])) for c in TR}
R["validation_ref"] = dict(revM_drop_200={kd: O["revM"]["table"][kd]["drop_clamp_200"] for kd in rates},
                           revM_drop_210={kd: O["revM"]["table"][kd]["drop_clamp_210"] for kd in rates},
                           revM_catch10={kd: O["revM"]["table"][kd]["catch_ms_at_10deg"] for kd in rates},
                           revS_worst_corner_b={k: v for k, v in O["revS"]["catch10_ms"].items() if k.startswith("b|")})

# 2. arm state at human-response milestones (lit: R1 20-45, R2 50-75, R3 75-105, VOL 120-180 ms; Pruszynski 2009)
R["milestones"] = {c: {str(ms): dict(drop_deg=at(TR[c], ms/1000), speed_deg_s=float(np.interp(ms/1000, TR[c][:, 0], TR[c][:, 2])),
                                     arm_deficit_Nm=float(np.interp(ms/1000, TR[c][:, 0], TR[c][:, 3])))
                       for ms in (45, 75, 105, 120, 150, 180, 200)} for c in TR}
# time at which the arm torque deficit first reaches the Pruszynski step sizes 1.25 / 2.5 N*m
R["t_deficit_reaches_ms"] = {c: {str(x): float(TR[c][int(np.argmax(TR[c][:, 3] >= x)), 0]*1000) for x in (1.25, 2.5)} for c in TR}

# 3. literature-anchored catch times (Pruszynski et al. 2009, means +- dispersion, n = 8; '+-' type not stated)
lit = {"reversal_BG1Nm": (193, 16), "reversal_BG3Nm": (170, 22), "maxexc_1.25Nm": (178, 22), "maxexc_2.5Nm": (184, 15)}
R["lit_catch"] = {}
for nm, (m, sd) in lit.items():
    pts = {"mean": m, "mean+1SD": m + sd, "mean+1.645SD": m + 1.645*sd, "mean+2SD": m + 2*sd}
    R["lit_catch"][nm] = {p: dict(catch_ms=v, drop={c: at(TR[c], v/1000) for c in TR}) for p, v in pts.items()}
    # share of catches later than each 10 deg crossing IF catch ~ Normal(m, sd) (normality is an assumption)
    R["lit_catch"][nm]["P_catch_after_10deg_crossing"] = {c: 1 - NormalDist(m, sd).cdf(cross10(TR[c])) for c in TR}

# 4. T09 (torque off <= 200 ms) vs response epochs: device off times at k_hi (Rev M table) vs VOL 120-180 ms
R["T09_off_ms"] = {kd: O["revM"]["table"][kd]["T09_ms"] for kd in rates}

# 5. if Pruszynski's '+-' is SE (not stated; n = 8 subjects), SD = SE*sqrt(8)
R["if_pm_is_SE"] = {}
for nm, (m, se) in lit.items():
    sd = se*math.sqrt(8)
    R["if_pm_is_SE"][nm] = dict(SD=sd, mean_plus_1SD=m + sd, P_catch_after_10deg_crossing={c: 1 - NormalDist(m, sd).cdf(cross10(TR[c])) for c in TR})
# 6. EMG-to-force: voluntary EMG epoch (120-180 ms) + elbow-flexor electromechanical delay (Cavanagh & Komi 1979: 49.5 ecc,
#    53.9 iso, 55.5 ms conc) = earliest window in which voluntary force can start
R["vol_force_onset_ms"] = {"min": 120 + 49.5, "max": 180 + 55.5}
R["drop_at_vol_force_onset"] = {c: {str(t): at(TR[c], t/1000) for t in (120 + 49.5, 180 + 55.5)} for c in TR}
# 7. size of the perturbation vs the literature steps (arm-side torque deficit, max over the trace, vs 2.5 N*m)
R["max_arm_deficit_Nm"] = {c: float(TR[c][:, 3].max()) for c in TR}
R["max_deficit_over_2p5"] = {c: R["max_arm_deficit_Nm"][c]/2.5 for c in TR}

# 8. D-4 switch rule (Rev U row 14): statistic = max over >= 10 trials. Window crossings, 0.01 ms Euler (revU):
#    (b) = min over e-stop/comm, (iv) = min over e-stop/comm. Illustration only: catch ~ Normal(m, sd) i.i.d. per trial
#    (assumption; the paper's dispersion is across subjects, not within).
xb, xiv = O["revU"]["catch10_ms_min_e001"]["b"], O["revU"]["catch10_ms_min_e001"]["iv"]
R["D4_window_ms"] = dict(b=xb, iv=xiv)
R["P_max10_above"] = {nm: {"b": 1 - NormalDist(m, sd).cdf(xb)**10, "iv": 1 - NormalDist(m, sd).cdf(xiv)**10} for nm, (m, sd) in lit.items()}

json.dump(R, open("safety_basis_out.json", "w"), indent=1)
f = lambda x: round(x, 3) if isinstance(x, float) else x
def rnd(o): return {k: rnd(v) for k, v in o.items()} if isinstance(o, dict) else f(o)
print("SYNTHETIC: every number below is model output, not human data")
for k in ("inputs", "validation", "validation_ref", "t_deficit_reaches_ms", "milestones", "lit_catch", "T09_off_ms", "if_pm_is_SE",
          "vol_force_onset_ms", "drop_at_vol_force_onset", "max_arm_deficit_Nm", "max_deficit_over_2p5", "D4_window_ms", "P_max10_above"):
    print(f"== {k}"); print(json.dumps(rnd(R[k]), indent=1))
