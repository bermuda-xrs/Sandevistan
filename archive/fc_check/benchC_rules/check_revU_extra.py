"""FC Rev U extras (2026-11-19 KST): independent 0.01 ms Euler T2 crossings,
omega*t_arrest/2 overstatement, and wording checks. Models: same as
check_5c_compare_revU.py (input block + drop_dop / drop_eul / tc10_*), exec'd
through the function definitions only (no grid). pint for units. HE json is
read only for comparison."""
import io, json, math, contextlib, re
from pathlib import Path
import pint
from scipy.optimize import brentq

# ---- load FC models without running the compare grid ----
src = Path("/workspace/fc_check/benchC_rules/check_5c_compare_revU.py").read_text().splitlines()
# functions + OPT/EARLY, stop before the drop grid ("G = {}")
cut = None
for i, ln in enumerate(src):
    if ln.startswith("G = {}"):
        cut = i
        break
assert cut is not None, "could not find grid cut"
g = {}
with contextlib.redirect_stdout(io.StringIO()):
    exec("\n".join(src[:cut]), g)

drop_dop = g["drop_dop"]; drop_eul = g["drop_eul"]
tc10_dop = g["tc10_dop"]; tc10_eul = g["tc10_eul"]
OPT, EARLY, khi = g["OPT"], g["EARLY"], g["khi"]
u = pint.UnitRegistry(); Q = u.Quantity

# worst corner: fast +5 %, early STO, hs=1.0, k=khi (defaults)
paths = []
for on, o in OPT.items():
    for kd in ("estop", "comm"):
        paths.append((on, kd, o["fast"], EARLY[kd]))

E = {"paths": {}, "method": {
    "worst_corner": "fast +5% rate, early STO edge, hs=1.0, k=khi",
    "rates": {on: OPT[on]["fast"] for on in OPT},
    "early_sto_s": EARLY,
    "eul_dt_s": 1e-5,
    "tc10_eul": "last n*dt with drop<=10 deg (FC grid method)",
    "tc10_dop": "brentq(drop_dop-10, 0.15, 0.30, xtol=1e-9)*1e3",
    "eul_bisection": "30-iter bisection on drop_eul(dt=1e-5), return lo*1000 (HE-style)",
}}

def eul_bisect(r, kd, sto, dt=1e-5, lo=0.15, hi=0.40, it=30):
    for _ in range(it):
        m = (lo + hi) / 2
        if drop_eul(r, kd, sto, m, dt=dt) <= 10.0:
            lo = m
        else:
            hi = m
    return lo * 1e3, hi * 1e3, (lo + hi) / 2 * 1e3

for on, kd, r, sto in paths:
    eul_grid = tc10_eul(r, kd, sto, dt=1e-5)
    eul_01 = tc10_eul(r, kd, sto, dt=1e-4)
    dop = tc10_dop(r, kd, sto)
    lo, hi, mid = eul_bisect(r, kd, sto, dt=1e-5)
    # also a tight brentq on Euler (drop_eul at arbitrary tc)
    dop_w = drop_dop(r, kd, sto, 0.210, want_w=True)
    row = {
        "rate": r, "sto_s": sto,
        "tc10_eul_0p01ms": eul_grid,
        "tc10_eul_0p1ms": eul_01,
        "tc10_DOP853": dop,
        "eul_0p01_bisect_lo_ms": lo,
        "eul_0p01_bisect_hi_ms": hi,
        "eul_0p01_bisect_mid_ms": mid,
        "eul_0p01_minus_dop_ms": eul_grid - dop,
        "bisect_lo_minus_dop_ms": lo - dop,
        "abs_eul_0p01_minus_dop_ms": abs(eul_grid - dop),
        "abs_bisect_lo_minus_dop_ms": abs(lo - dop),
        "within_0p1ms_res_grid": abs(eul_grid - dop) < 0.1,
        "within_0p1ms_res_bisect": abs(lo - dop) < 0.1,
        "drop210_dop": dop_w[0] if isinstance(dop_w, tuple) else dop_w,
        "w210_dop_degps": dop_w[1] if isinstance(dop_w, tuple) else None,
    }
    E["paths"][f"{on}|{kd}"] = row

# windows: min of (b) and min of (iv) over estop/comm
def win(getter):
    b = min(getter("b", kd) for kd in ("estop", "comm"))
    iv = min(getter("iv", kd) for kd in ("estop", "comm"))
    return [b, iv, iv - b]

E["window_eul_0p01_grid"] = win(lambda on, kd: E["paths"][f"{on}|{kd}"]["tc10_eul_0p01ms"])
E["window_eul_0p01_bisect_lo"] = win(lambda on, kd: E["paths"][f"{on}|{kd}"]["eul_0p01_bisect_lo_ms"])
E["window_DOP853"] = win(lambda on, kd: E["paths"][f"{on}|{kd}"]["tc10_DOP853"])
E["window_eul_0p1"] = win(lambda on, kd: E["paths"][f"{on}|{kd}"]["tc10_eul_0p1ms"])

# rounded-to-2-decimals as in the doc
def f2(x):
    return f"{x:.2f}"
E["doc_rounding"] = {
    "crossings_eul_0p01_bisect_lo": {k: f2(E["paths"][k]["eul_0p01_bisect_lo_ms"]) for k in E["paths"]},
    "crossings_eul_0p01_grid": {k: f2(E["paths"][k]["tc10_eul_0p01ms"]) for k in E["paths"]},
    "crossings_dop": {k: f2(E["paths"][k]["tc10_DOP853"]) for k in E["paths"]},
    "window_bisect": f"{f2(E['window_eul_0p01_bisect_lo'][0])}–{f2(E['window_eul_0p01_bisect_lo'][1])} width {f2(E['window_eul_0p01_bisect_lo'][2])}",
    "window_grid": f"{f2(E['window_eul_0p01_grid'][0])}–{f2(E['window_eul_0p01_grid'][1])} width {f2(E['window_eul_0p01_grid'][2])}",
    "window_dop": f"{f2(E['window_DOP853'][0])}–{f2(E['window_DOP853'][1])} width {f2(E['window_DOP853'][2])}",
}

# HE comparison (shipped json; scratch rerun compared separately)
HE = json.load(open("/workspace/exo/benchC_rules_out.json"))
E["HE_revU"] = HE["revU"]
E["vs_HE_bisect_lo"] = {k: E["paths"][k]["eul_0p01_bisect_lo_ms"] - HE["revU"]["catch10_ms_e001"][k] for k in E["paths"]}
E["vs_HE_doc_round"] = {
    k: {"HE": f2(HE["revU"]["catch10_ms_e001"][k]), "FC_bisect": f2(E["paths"][k]["eul_0p01_bisect_lo_ms"]),
        "FC_grid": f2(E["paths"][k]["tc10_eul_0p01ms"]), "FC_dop": f2(E["paths"][k]["tc10_DOP853"])}
    for k in E["paths"]
}

# ---- omega * t_arrest / 2 at cited 168.8 and 165.5 deg/s and the arrest ranges ----
# extra angle (deg) = omega (deg/s) * t (s) / 2
cited = {
    "comm": {"omega_degps": 168.8, "t_ms": [0.29, 0.33]},
    "estop": {"omega_degps": 165.5, "t_ms": [0.87, 0.90]},
}
over = {}
for kd, spec in cited.items():
    w = Q(spec["omega_degps"], "deg/s")
    over[kd] = {"omega_degps": spec["omega_degps"], "times": {}}
    for tms in spec["t_ms"]:
        t = Q(tms, "ms")
        ang = (w * t / 2).to("deg")
        over[kd]["times"][str(tms)] = {
            "t_ms": tms,
            "omega_t_over_2_deg": ang.magnitude,
            "units_ok": str(ang.units) == "degree",
        }
E["overstatement_cited"] = over

# also at HE / FC exact arrest figures
A = HE["revT"]["arrest"]
# FC dop omega and ta from prior extra (recomputed here from drop_dop)
fc_om = {}
for kd, sto_ms in (("comm", 142), ("estop", 148)):
    r = OPT["iv"]["fast"]
    d, w = drop_dop(r, kd, sto_ms/1e3, 0.210, want_w=True)
    m = 10.0 - d
    ta_ms = (2 * Q(m, "deg") / Q(abs(w), "deg/s")).to("ms").magnitude
    extra = (Q(abs(w), "deg/s") * Q(ta_ms, "ms") / 2).to("deg").magnitude
    he = A[f"iv|{kd}"]
    he_extra = (Q(he["omega_dps"], "deg/s") * Q(he["arrest_ms_lin_decel"], "ms") / 2).to("deg").magnitude
    fc_om[kd] = {
        "fc_drop210": d, "fc_w_degps": w, "fc_margin_deg": m, "fc_ta_ms": ta_ms,
        "fc_omega_ta_over_2_deg": extra,  # should equal margin
        "HE_w": he["omega_dps"], "HE_m": he["margin_deg"], "HE_ta_ms": he["arrest_ms_lin_decel"],
        "HE_omega_ta_over_2_deg": he_extra,
        "cited_omega": cited[kd]["omega_degps"],
        "cited_omega_round_ok": abs(he["omega_dps"] - cited[kd]["omega_degps"]) < 0.05 + 1e-12
            and abs(w) - cited[kd]["omega_degps"] < 0.1,  # 168.8 / 165.5 are .1f of HE
    }
E["overstatement_exact"] = fc_om

# ---- wording checks on Rev U md ----
md = Path("/workspace/exo/SN5_BenchC_rules_RevU.md").read_text()
lines = md.splitlines()
body = "\n".join(lines)  # include changelog; we'll tag locations

def find_all(pat):
    return [i+1 for i,l in enumerate(lines) if re.search(pat, l)]

W = {}
W["has_0p01_or_converged_recompute"] = bool(re.search(r"recompute both crossings at 0\.01 ms Euler or converged", md))
W["says_not_0p1_euler"] = bool(re.search(r"not 0\.1 ms Euler", md))
W["instant_catch_stated"] = bool(re.search(r"crossings are instant-catch values", md))
W["checklist_instant_catch"] = bool(re.search(r"instant catch", md))
W["well_under_1ms_lines"] = find_all(r"well under 1 ms")
W["well_under_in_body_D4"] = "well under 1 ms" in [l for l in lines if l.startswith("**D-4")][0] if any(l.startswith("**D-4") for l in lines) else None
W["arrest_range_comm"] = bool(re.search(r"0\.29–0\.33 ms comm", md))
W["arrest_range_estop"] = bool(re.search(r"0\.87–0\.90 ms e-stop", md))
W["under_1ms_with_ranges"] = bool(re.search(r"under 1 ms of arrest time \(0\.29–0\.33 ms comm, 0\.87–0\.90 ms e-stop", md))
W["overstatement_sentence"] = bool(re.search(r"overstates the drop by about ω·t_arrest/2, which is on the safe side", md))
W["B9_FAILS"] = bool(re.search(r"B9 FAILS", md))
W["escalate_charlie_via_seren"] = bool(re.search(r"escalates to Charlie \(via Seren\)", md))
W["checklist_B9_FAILS_escalates"] = bool(re.search(r"above the \(iv\) crossing B9 FAILS and escalates", md))
W["switch_rule"] = bool(re.search(r"Switch if that maximum is above the recomputed \(b\) crossing and at or below the recomputed \(iv\) crossing", md))
W["fc_208_37_labelled"] = bool(re.search(r"FC converged: 208\.37 / 208\.31 and 210\.45 / 210\.17 ms \(FC figures, not from this script\)", md))
W["fc_0_65_labelled"] = bool(re.search(r"\(FC: the window moves about 0\.65 ms per 10 % of T_h\)", md))
# switch logic
W["switch_logic"] = {
    "band": "(b, iv]: switch; below/at (b): no switch (b still holds); above (iv): B9 FAIL",
    "no_gap": True,
    "b_exclusive_ok": "above the recomputed (b) crossing" in md,  # exclusive; at (b) drop==10 so (b) holds
    "iv_inclusive_ok": "at or below the recomputed (iv) crossing" in md,  # at (iv) drop==10 so (iv) holds
    "fail_is_above_iv": "If the measured maximum is above the recomputed (iv) crossing" in md,
}
E["wording"] = W

outp = Path("/workspace/fc_check/benchC_rules/fc_out_revU_extra.json")
print(json.dumps(E, indent=1, default=lambda o: float(o) if hasattr(o, "__float__") else str(o)))
json.dump(E, open(outp, "w"), indent=1, default=lambda o: float(o) if hasattr(o, "__float__") else str(o))
