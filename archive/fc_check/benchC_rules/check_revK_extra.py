# FC Rev K extra: drive limit lost with the PRIMARY LIMITER WORKING -> forward joint torque capped by primary slip max 5.690
import math, json, importlib, sys
from scipy.integrate import solve_ivp
from scipy.optimize import brentq
sys.path.insert(0, "/tmp/authA2_inputs"); S5 = importlib.import_module("calc_SN5")
J, Mr = S5.arm_model(S5.P, True); g = 9.80665; Gm = Mr*g
khi = 1.5862289756909156; S_max = 5.690; S_min = 5.148
TD = {"comm": 0.003, "emg": 0.05, "estop": 0.0}
def drop(kind, rd, T0, k=khi, sto=None):
    td = TD[kind]; sto = 0.15 if (kind == "estop" and sto is None) else sto; Th = Gm - k*T0
    def T(t):
        if sto is not None and t >= sto: return 0.0
        return T0 if t < td else max(T0 - rd*(t - td), 0.0)
    s = solve_ivp(lambda t, y: [y[1], (k*T(t) + Th - Gm*math.sin(y[0]))/J], (0, 0.2), [math.pi/2, 0], method="DOP853", rtol=1e-10, atol=1e-12, max_step=1e-4)
    return math.degrees(math.pi/2 - s.y[0, -1])
def rmax(kind, T0, sto=None):
    f = lambda r: drop(kind, r, T0, sto=sto) - 10
    return float("inf") if f(300) <= 0 else brentq(f, 1, 300, xtol=1e-4)
o = {"start": S_max, "arm_khi": S_max*khi}
o["ceil_slipmax"] = {"estop": rmax("estop", S_max), "comm": rmax("comm", S_max), "comm_sto": rmax("comm", S_max, sto=0.15), "emg": rmax("emg", S_max)}
o["B_lost_slipcap"] = {"estop_26.64": drop("estop", 26.64, S_max), "comm_28.82": drop("comm", 28.82, S_max), "emg_76.69": drop("emg", 76.69, S_max)}
o["D_lost_slipcap"] = {"estop_30.83": drop("estop", 30.83, S_max), "comm_32.95": drop("comm", 32.95, S_max)}
json.dump(o, open("/workspace/fc_check/benchC_rules/fc_out_revK_extra.json", "w"), indent=1); print(json.dumps(o, indent=1))
