# FC Rev I extra: STO on all paths (single rate), faster comm detection. Same model as check_benchC_rules_revI.py
import math, json, importlib, sys
from scipy.integrate import solve_ivp
from scipy.optimize import brentq
sys.path.insert(0, "/tmp/authA2_inputs"); S5 = importlib.import_module("calc_SN5")
J, Mr = S5.arm_model(S5.P, True); g = 9.80665; Gm = Mr*g; Tas = 0.5*Gm
clamp = 6.304260074207942; khi = 1.5862289756909156; capB = 7.899
TD = {"comm": 0.003, "emg": 0.05, "estop": 0.0}
def drop(kind, rd, k=khi, T0=None, sto=None, t_end=0.2):
    T0 = min(clamp, capB, 10/k) if T0 is None else T0; td = TD[kind]; Th = Gm - k*T0
    def T(t):
        if sto is not None and t >= sto: return 0.0
        return T0 if t < td else max(T0 - rd*(t - td), 0.0)
    s = solve_ivp(lambda t, y: [y[1], (k*T(t) + Th - Gm*math.sin(y[0]))/J], (0, t_end), [math.pi/2, 0], method="DOP853", rtol=1e-10, atol=1e-12, max_step=1e-4)
    return math.degrees(math.pi/2 - s.y[0, -1])
def rmax(kind, **kw):
    f = lambda r: drop(kind, r, **kw) - 10
    return float("inf") if f(300) <= 0 else brentq(f, 1, 300, xtol=1e-4)
o = {}
o["check_estop40_clamp_khi"] = drop("estop", 40, sto=0.15)
o["emg_sto150_rmax_clamp_khi"] = rmax("emg", sto=0.15)
o["emg_sto150_drop_at_25.63"] = drop("emg", 25.63, sto=0.15)
o["single_rate_all_STO150_allow"] = min(rmax("estop", sto=0.15), rmax("comm", sto=0.15), o["emg_sto150_rmax_clamp_khi"])
o["comm_T09_rmin_tdet0"] = (clamp - 0.5/khi)/0.2
o["emg_drop_sto150_rd0"] = drop("emg", 0.0, sto=0.15)
json.dump(o, open("/workspace/fc_check/benchC_rules/fc_out_revI_extra2.json", "w"), indent=1); print(json.dumps(o, indent=1))
