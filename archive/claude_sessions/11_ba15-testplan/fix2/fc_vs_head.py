"""Compare FC's printed PR #9 round-1 values (check_PR9_rerun.txt, check_PR9_add_rerun.txt) with the new head's
docs/ba15_numbers.json. Report-only; SYNTHETIC model values."""
import json, re
R = json.load(open("/workspace/sv-ba15/docs/ba15_numbers.json"))
a = open("check_PR9_add_rerun.txt").read(); m = open("check_PR9_rerun.txt").read()
f, st, hw = R["syn"]["feas"], R["stat"], R["syn"]["hw"]
def num(pat, txt): return float(re.search(pat, txt).group(1))
risk = {r["icc"]: r for r in st["alt_risk"]}
pairs = {
 "sup p0.2": (num(r"p 0.2: sup .*?: ([\d.e-]+) at", a), f["sup_any_m"]["lo"]["P"], 4e-3),
 "sup p0.33": (num(r"p 0.33: sup .*?: ([\d.e-]+) at", a), f["sup_any_m"]["hi"]["P"], 4e-3),
 "tabulated p0.2": (num(r"tabulated options only: ([\d.e-]+)", a), f["max_pass"], 2e-3),
 "33x10 ICC0.6 worst": (num(r"true ICC 0.6: false-pass worst ([\d.]+)", a), risk[0.6]["worst"], 1e-3),
 "33x10 ICC0.6 bb": (num(r"true ICC 0.6: false-pass worst [\d.]+, beta-binomial ([\d.]+)", a), risk[0.6]["bb"], 3e-3),
 "33x10 ICC0.8 worst": (num(r"true ICC 0.8: false-pass worst ([\d.]+)", a), risk[0.8]["worst"], 1e-3),
 "33x10 ICC0.8 bb": (num(r"true ICC 0.8: false-pass worst [\d.]+, beta-binomial ([\d.]+)", a), risk[0.8]["bb"], 1e-3),
 "33x10 ICC1.0": (num(r"true ICC 1.0: false-pass worst ([\d.]+)", a), risk[1.0]["worst"], 1e-3),
 "59x1": (num(r"59x1: false pass ([\d.]+)", a), st["chosen"]["false_pass_max"], 1e-4),
 "contact nominal (earliest cell)": (num(r"nominal-hold mean 201.08\) = ([\d.]+)", a), f["contact"]["nominal hold"]["p_contact_first15"], 2e-3),
 "contact zero hold (earliest cell)": (num(r"zero-hold mean 204.50\) = ([\d.]+)", a), f["contact"]["zero hold"]["p_contact_first15"], 2e-3),
 "encoder bw kHz": (num(r"\(0.35/t_r\): ([\d.]+) kHz", a), hw["budget"]["bw_enc_khz"], 3e-3),
 "undersized best p0.2": (num(r"at p=0.20: best case ([\d.]+)", m), f["undersized_best"], 1e-3),
 "first m DE fails": (num(r"first m where DE sizing fails .*?: (\d+)", m), st["deff_ok_to_m"] + 1, 0),
}
bad = {k: v for k, v in pairs.items() if abs(v[0] - v[1]) > v[2] * max(abs(v[1]), 1)}
for k, (fc, mine, tol) in pairs.items(): print(f"{k:36s} FC {fc:.6g}  head {mine:.6g}  {'OK' if k not in bad else 'MISMATCH'}")
print("ALL MATCH" if not bad else f"MISMATCHES: {list(bad)}")
