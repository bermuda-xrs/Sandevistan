"""Dump project arm inputs from calc_SN5 (slow import) for check_PR9.py. FC, SYNTHETIC."""
import sys, json; sys.path.insert(0, "/workspace/exo"); import calc_SN5 as S
J, Mr = S.arm_model(S.P, True)
out = {"J": J, "Mr": Mr}
for k in ("m_fa", "m_h", "m_pay", "J", "Jref", "Mr", "s_mid", "N"):
    v = S.R0.get(k)
    if v is not None: out["R0_" + k] = (v.to_base_units().magnitude if hasattr(v, "to_base_units") else float(v))
for k, v in S.P0.items():
    try: out["P0_" + k] = v.to_base_units().magnitude if hasattr(v, "to_base_units") else float(v)
    except Exception: pass
json.dump(out, open("PR9_inputs.json", "w"), indent=1, default=float)
print("ok", J, Mr)
