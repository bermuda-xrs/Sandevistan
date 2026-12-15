"""S-N5 §5c: option (b) vs option (iv), side by side, on the Rev R model.
Loads calc_SN5_benchC_rules.py (Rev R) into a namespace, then reuses its drop model (drop_g), clamp start (c_clamp), STO step (stp)."""
import runpy, json, math, numpy as np
import pint
U = pint.UnitRegistry(); Q = U.Quantity
N = runpy.run_path("calc_SN5_benchC_rules.py", run_name="revR_model")
drop_g, c_clamp, stp, kH = N["drop_g"], N["c_clamp"], N["stp"], N["kH"]
G_arm, J_I, bI, TD, tr0 = N["G_arm"], N["J_I"], N["bI"], N["TD"], N["tr_I"]
dt0 = N["dtI"]; dlim = N["dlim"]; RQ = N["RQ"]
assert abs(tr0 - 0.200) < 1e-12 and abs(dlim - 10.0) < 1e-12

# ---------- parameter block ----------
OPT = {"b":  {"nom": 20.0, "tol": 0.05},          # D-4 (b): 20 N·m/s ±5 %, both STO paths
       "iv": {"nom": float(N["rIV"]), "tol": 0.05}}  # (iv): 19 N·m/s ±5 %
for o in OPT.values(): o["slow"] = o["nom"]*(1 - o["tol"]); o["fast"] = o["nom"]*(1 + o["tol"])
R_EMG = 50.0                                       # EMG loss rate, same in both options (D-2)
STO_MS = [142.0, 148.0, 150.0, 160.0]              # asked: 142/148/150; 160 = late band edge
BAND = {"estop": (148.0, 160.0), "comm": (142.0, 160.0)}
CATCH = {"nom": 0.200, "late10": 0.210, "m20": 0.160, "p20": 0.240}   # B-A15 catch time and ±20 %
HOLD_SCALE = [0.8, 1.0, 1.2]                       # B-A15 human hold torque ±20 %
k = kH; c0 = c_clamp(kH)

def drop_h(r, kind, sto, tr, hs=1.0, dt=dt0):
    """Same Euler model as drop_g, with the human hold torque scaled by hs (hs = 1 reproduces drop_g)."""
    td = TD[kind]; Ta0 = c0; Th = hs*(G_arm - k*Ta0); th = np.full_like(k, math.pi/2); w = np.zeros_like(k)
    for i in range(int(round(tr/dt))):
        t = i*dt; c = c0 if t < td else np.maximum(c0 - r*(t - td), 0.0); T = c
        if sto is not None and t >= sto: T = np.zeros_like(k)
        a = (k*T + Th - G_arm*np.sin(th) - bI*w)/J_I; w = w + a*dt; th = th + w*dt
    return float(np.degrees(math.pi/2 - th)[0])

def catch_at_10(r, kind, sto, hs=1.0, lo=0.15, hi=0.40, it=30):
    for _ in range(it):
        m = (lo + hi)/2
        if drop_h(r, kind, sto, m, hs) <= dlim: lo = m
        else: hi = m
    return lo

# self-check: drop_h == drop_g at hs = 1
_chk = float(drop_g(kH, 21.0, "comm", c_clamp(kH), sto=0.142, tr=0.21)[0])
assert abs(drop_h(21.0, "comm", 0.142, 0.21) - _chk) < 1e-9, (_chk,)

R = {"opts": OPT, "grid": {}, "emg": {}, "catch10": {}, "hold": {}, "steps": {}, "fine": {}}
for on, o in OPT.items():
    for kd in ("estop", "comm"):
        for rn in ("slow", "nom", "fast"):
            for s in STO_MS:
                for cn, tc in CATCH.items():
                    R["grid"][f"{on}|{kd}|{rn}|{s:.0f}|{cn}"] = drop_h(o[rn], kd, s/1000, tc)
        # catch time at which the drop reaches 10° (worst corner: fast rate, early band edge; and nominal at 150)
        R["catch10"][f"{on}|{kd}|fast_early"] = catch_at_10(o["fast"], kd, BAND[kd][0]/1000)*1000
        R["catch10"][f"{on}|{kd}|nom_150"] = catch_at_10(o["nom"], kd, 0.150)*1000
        for hs in HOLD_SCALE:
            R["hold"][f"{on}|{kd}|{hs}|200"] = drop_h(o["fast"], kd, BAND[kd][0]/1000, 0.200, hs)
            R["hold"][f"{on}|{kd}|{hs}|210"] = drop_h(o["fast"], kd, BAND[kd][0]/1000, 0.210, hs)
        # STO torque step (N·m arm): nominal at 150 ms; P10 limit = slow rate at early edge; fast edge step
        R["steps"][f"{on}|{kd}|nom150"] = float(stp(kd, o["nom"], 0.150))
        R["steps"][f"{on}|{kd}|P10"] = float(stp(kd, o["slow"], BAND[kd][0]/1000))
        R["steps"][f"{on}|{kd}|fast_early"] = float(stp(kd, o["fast"], BAND[kd][0]/1000))
        # 0.01 ms values on the 210 ms worst corner
        R["fine"][f"{on}|{kd}|fast_early_210"] = drop_h(o["fast"], kd, BAND[kd][0]/1000, 0.210, dt=dt0/10)
        R["fine"][f"{on}|{kd}|fast_150_210"] = drop_h(o["fast"], kd, 0.150, 0.210, dt=dt0/10)
# EMG: no STO on the EMG path (D-2 = A); rate 50 ±5 %, same for (b) and (iv)
for rn, r in (("slow", R_EMG*0.95), ("nom", R_EMG), ("fast", R_EMG*1.05)):
    for cn, tc in CATCH.items(): R["emg"][f"{rn}|{cn}"] = drop_h(r, "emg", None, tc)
    for hs in HOLD_SCALE: R["emg"][f"{rn}|hold{hs}"] = drop_h(r, "emg", None, 0.200, hs)
R["emg"]["catch10_fast"] = catch_at_10(R_EMG*1.05, "emg", None)*1000
R["emg"]["catch10_nom"] = catch_at_10(R_EMG, "emg", None)*1000
# derived: (iv) vs (b) changes, cross-check with Rev Q/R values
R["delta"] = {f"{kd}|{x}": (R["steps"][f"iv|{kd}|{x}"]/R["steps"][f"b|{kd}|{x}"] - 1)*100 for kd in ("estop", "comm") for x in ("nom150", "P10")}
R["xcheck"] = {"b_comm_142_210": R["grid"]["b|comm|fast|142|late10"], "revQ_b_comm": RQ["opts"]["b"]["comm_drop210_fast_early"],
               "iv_comm_142_210": R["grid"]["iv|comm|fast|142|late10"], "revQ_iv_comm": RQ["opts"]["iv"]["comm_drop210_fast_early"],
               "iv_comm_fine_margin": 10 - R["fine"]["iv|comm|fast_early_210"]}

# ---------- B-A15 crossing values (one parameter at a time, other held at nominal) ----------
def hold_at_10(r, kind, sto, tr, lo=0.0, hi=3.0, it=30):
    """Hold-torque scale hs at which the drop reaches 10° (drop falls as hs rises). Returns hs_min that still passes."""
    for _ in range(it):
        m = (lo + hi)/2
        if drop_h(r, kind, sto, tr, m) <= dlim: hi = m
        else: lo = m
    return hi
R["hold10"] = {}
for on, o in OPT.items():
    for kd in ("estop", "comm"):
        for cn in ("nom", "late10"):
            R["hold10"][f"{on}|{kd}|{cn}"] = hold_at_10(o["fast"], kd, BAND[kd][0]/1000, CATCH[cn])
        for hs in (0.8, 1.2):
            R["catch10"][f"{on}|{kd}|fast_early|hold{hs}"] = catch_at_10(o["fast"], kd, BAND[kd][0]/1000, hs)*1000
for cn in ("nom", "late10"): R["hold10"][f"emg|{cn}"] = hold_at_10(R_EMG*1.05, "emg", None, CATCH[cn])
for hs in (0.8, 1.2): R["emg"][f"catch10_fast|hold{hs}"] = catch_at_10(R_EMG*1.05, "emg", None, hs)*1000
json.dump(R, open("SN5_5c_compare_out.json", "w"), indent=1)
print("CMP", json.dumps(R, indent=1))
