"""Scratch review check: PR #9 (906a14a) docs/ba15-testplan.md vs HE calc_BA15_testplan.py / BA15_testplan_out.json.
Every value printed is computed here or read from HE's JSON. SYNTHETIC model numbers."""
import json, math, re, sys
import numpy as np
from scipy.stats import binom, beta, norm
sys.path.insert(0, "/workspace/exo")
R = json.load(open("/workspace/exo/BA15_testplan_out.json"))
md = open("/workspace/fc_check/sessions_r1/src_PR15_r2/wt_head/docs/ba15-testplan.md").read()
import importlib.util
spec = importlib.util.spec_from_file_location("he", "/workspace/exo/calc_BA15_testplan.py")
# reuse HE's model functions without rewriting the JSON: exec the module text up to section 3
src = open("/workspace/exo/calc_BA15_testplan.py").read()
head = src[:src.index("# ---- 3. cells")]
ns = {}; exec(head, ns)
solve, cross, Th0, tc = ns["solve"], ns["cross"], ns["Th0"], ns["tc"]
C = R["cells"]
out = {}
def t10(path, r, sto, Th): d, v = solve(path, r, sto, Th); x = cross(d); return x*1e3, d, v, x
# window and governing cells
iv_e, iv_c = C["iv|estop|+5%|148|0.0"]["t10"], C["iv|comm|+5%|142|0.0"]["t10"]
out["win_lo"] = R["window"]["0.0"]["lo"]; out["win_hi"] = R["window"]["0.0"]["hi"]; out["win_width"] = R["window"]["0.0"]["width"]
out["iv_estop_h0"] = iv_e; out["iv_comm_h0"] = iv_c
out["earliest_comm_h0"] = min(v["t10"] for k, v in C.items() if v["path"] == "comm" and v["opt"] == "b" and v["hold_frac"] == 0.0)
out["earliest_emg_h0"] = min(v["t10"] for k, v in C.items() if v["path"] == "emg" and v["hold_frac"] == 0.0)
W = C["b|estop|+5%|148|0.0"]
out.update(gov_margin=W["margin_ms"], gov_drop200=W["drop200"], gov_w10=W["w10"], gov_t_stop=W["t_stop"], gov_w_stop=W["w_stop"])
# slopes at the governing cell, one-sided +1 % (as the draft words it) and central (HE JSON)
base = W["t10"]
dG, *_ = t10("estop", 21.0, 148, 0.0) if False else (None,)
d, _ = solve("estop", 21.0, 148, 0.0, G=ns["G0"]*1.01); out["dG_plus1pct"] = cross(d)*1e3 - base
d, _ = solve("estop", 21.0, 148, 0.0, J=ns["J0"]*1.01); out["dJ_plus1pct"] = cross(d)*1e3 - base
d, _ = solve("estop", 21.21, 148, 0.0); out["d_rate_plus1pct"] = cross(d)*1e3 - base
d, _ = solve("estop", 21.0, 147, 0.0); out["d_sto_minus1ms"] = cross(d)*1e3 - base
out["slope_JSON"] = R["slope"]
out["angle_unc_at_0p1ms"] = 0.1e-3*W["w10"]
# meas / rig values HE requires
out["meas"] = {k: R["meas"][k] for k in ("budget_ms", "f_s_min_kHz", "f_s_kHz", "sample_period_max_ms", "trigger_jitter_max_ms",
             "release_skew_max_ms", "enc_latency_max_ms", "angle_res_max_deg", "enc_bits", "enc_res_deg", "sum_used_ms",
             "net_torque_acc_Nm", "G_tol_pct", "J_tol_pct", "hold_unc_subject_Nm", "hold_unc_over_Th")}
out["pf"] = R["pf"]; out["energy"] = R["energy"]; out["freefall"] = R["freefall"]
out["n_cells"] = R["n_cells"]; out["dummy_drops"] = R["stat"]["dummy_drops"]; out["dummy_hours"] = R["stat"]["dummy_hours"]
out["flip_points"] = R["flip_points"]
# sample sizes
out["n_allow_5pct"] = R["stat"]["n_allow"]["0.05"]; out["subjects"] = R["stat"]["subjects"]
out["cp_1_in_59"] = float(beta.ppf(0.95, 2, 58)); out["cp_2_in_59"] = float(beta.ppf(0.95, 3, 57))
out["P0in59"] = {p: float(binom.pmf(0, 59, p)) for p in (0.20, 0.33)}
mu = R["stat"]["FC_mean"]
out["FC_mean"] = mu; out["P_fc_h1"] = R["stat"]["P_fc_h1_range"]
out["P_catch_after_b_edge"] = float(norm.sf(out["win_lo"], mu, 16)); out["P_catch_after_iv_edge"] = float(norm.sf(out["win_hi"], mu, 16))
mu0 = 193 + (170 - 193)/2*(0 - 1); out["mu_h0_extrap"] = mu0
out["P_h0_b"] = float(norm.sf(out["win_lo"], mu0, 16)); out["P_h0_iv"] = float(norm.sf(out["win_hi"], mu0, 16))
out["mean_for_5pct_at_b"] = out["win_lo"] - norm.isf(0.05)*16
out["tenth_window"] = out["win_width"]/10
print(json.dumps(out, indent=1, default=float))
# ---- extract every number in the draft (outside code spans / reference list) and test against HE JSON + values above
flat = []
def walk(o):
    if isinstance(o, dict): [walk(v) for v in o.values()]
    elif isinstance(o, (list, tuple)): [walk(v) for v in o]
    elif isinstance(o, bool): pass
    elif isinstance(o, (int, float)): flat.append(float(o))
walk(R); walk(out)
body = md.split("## References")[0]
body = re.sub(r"`[^`]*`", " ", body)
toks = re.findall(r"(?<![\w.\-/#§])\d[\d,]*(?:\.\d+)?(?:e-?\d+)?", body)
vals = np.array(flat); hit = miss = 0; misses = []
for tk in toks:
    s = tk.replace(",", ""); x = float(s)
    dec = len(s.split(".")[1]) if "." in s and "e" not in s else 0
    if "e" in s: ok = np.any(np.isclose(vals, x, rtol=0.05)) or np.any(np.isclose(vals*100, x, rtol=0.05))
    else:
        tol = 0.5*10**(-dec) + 1e-9
        ok = np.any(np.abs(np.abs(vals) - x) <= tol) or np.any(np.abs(np.abs(vals)*100 - x) <= tol)
    hit += ok; miss += (not ok)
    if not ok: misses.append(tk)
print(f"\nnumber tokens in draft body: {len(toks)}; match an HE-script value at shown precision: {hit}; no HE counterpart: {miss}")
from collections import Counter
print("no-HE-counterpart tokens (count):", dict(Counter(misses)))
