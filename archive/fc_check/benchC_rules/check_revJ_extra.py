# FC Rev J extra: hybrid (Option F) and assist (Option D) ceilings vs the command value at fault onset (drive limit WORKING)
import math, json, importlib, sys
import numpy as np
from scipy.integrate import solve_ivp
sys.path.insert(0, "/tmp/authA2_inputs"); S5 = importlib.import_module("calc_SN5")
J, Mr = S5.arm_model(S5.P, True); g = 9.80665; Gm = Mr*g
clamp = 6.304260074207942; khi = 1.5862289756909156; Tdel = 5.402843601895734
TD = {"comm": 0.003, "emg": 0.05, "estop": 0.0}
def drop(kind, rd, Tc0, k=khi, t_end=0.2):
    """Command starts at Tc0 and ramps at rd from t_det; actual = min(cmd, Tdel) (drive limit working)."""
    td = TD[kind]; sto = 0.15 if kind == "estop" else None; Ta0 = min(Tc0, Tdel); Th = Gm - k*Ta0
    def T(t):
        if sto is not None and t >= sto: return 0.0
        c = Tc0 if t < td else max(Tc0 - rd*(t - td), 0.0); return min(c, Tdel)
    s = solve_ivp(lambda t, y: [y[1], (k*T(t) + Th - Gm*math.sin(y[0]))/J], (0, t_end), [math.pi/2, 0], method="DOP853", rtol=1e-10, atol=1e-12, max_step=1e-4)
    return math.degrees(math.pi/2 - s.y[0, -1])
o = {}
cmds = [3.2460, 4.0, 4.5, 5.0, 5.403, 5.6, 5.8, 6.0, 6.2, clamp]
o["F_estop_39.91_vs_cmd"] = {f"{c:.3f}": drop("estop", 39.91, c) for c in cmds}
o["F_comm_41.59_vs_cmd"] = {f"{c:.3f}": drop("comm", 41.59, c) for c in cmds}
o["F_emg_104.7_vs_cmd"] = {f"{c:.3f}": drop("emg", 104.7, c) for c in cmds}
o["D_estop_30.83_vs_cmd"] = {f"{c:.3f}": drop("estop", 30.83, c) for c in cmds}
o["D_comm_32.95_vs_cmd"] = {f"{c:.3f}": drop("comm", 32.95, c) for c in cmds}
o["assist_start_dev_khi"] = 0.5*Gm/khi
json.dump(o, open("/workspace/fc_check/benchC_rules/fc_out_revJ_extra.json", "w"), indent=1); print(json.dumps(o, indent=1))
