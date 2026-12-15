"""Verify SN5_BenchC_rules_RevV.md against SN5_RevV_out.json, and re-derive the key numbers independently.
Every decimal token in the body (before §9) must match a JSON number to its written precision; integers above 9 must match exactly.
Also: header, change log, section order, scope statements, appendix script text = calc_SN5_RevV.py on disk, Rev U inputs untouched,
'not computed' only under §8, calc run exit code 0.
Run: python3 numcheck_SN5_RevV.py   Exit 0 on pass, 1 on fail."""
import hashlib, json, math, re, sys
from pathlib import Path
import numpy as np

ROOT = Path("/workspace/exo")
MD = ROOT / "SN5_BenchC_rules_RevV.md"; JS = ROOT / "SN5_RevV_out.json"; PY = ROOT / "calc_SN5_RevV.py"
UNCHANGED = {  # sha256 at the start of Rev V work; Rev U and Rev B inputs must stay byte-identical
    "SN5_BenchC_rules_RevU.md": "3bd24edb040bcef649e5941727d2cbdadd32b529ba66a3dfd5d16d79a38cb5dd",
    "calc_SN5_benchC_rules.py": "d7deb4455f15ae4c5d821d8f890b8ad1b2eb9d21ee29d5b04a217fc3b6f577e3",
    "calc_SN5.py": "1b5224bbbae273fdc1374e4d446222eef3cd8104f03ab2b778852a5bb5763295",
    "calc_default_k.py": "3f0b23c9d7c7b0168c8af9ed209aebfbe6ed973442d9cc898b831e6621ab1ca0",
    "default_k_out.json": "83a792932c303de5d30487e9e73231170491a16baa0a4a74c60bd7227c9bb301",
    "benchC_rules_out.json": "5ea2e228be849111bad43b22ac40169aad6d138488173e841df629668a1f4f23",
}

def walk(o, acc):
    if isinstance(o, dict):
        for k, v in o.items():
            try: acc.append(float(k))
            except (TypeError, ValueError): pass
            walk(v, acc)
    elif isinstance(o, (list, tuple)):
        for v in o: walk(v, acc)
    elif isinstance(o, (int, float)) and not isinstance(o, bool):
        acc.append(float(o))
    elif isinstance(o, str):
        try: acc.append(float(o))
        except ValueError: pass

def ok(x, pool, written):
    tol = 0.5 * 10 ** (-len(written.split(".")[1])) * 1.0001 if "." in written else 1e-6
    return any(abs(abs(p) - x) <= tol + 1e-12 for p in pool)

def main():
    bad = []
    R = json.loads(JS.read_text()); text = MD.read_text()
    if text.splitlines()[0] != "# S-N5 Bench C rules — Rev V — 2026-11-28": bad.append("header")
    body, sep, rest = text.partition("## 9. Appendix: calc script")
    if not sep: bad.append("appendix heading missing")
    if PY.read_text().rstrip() not in rest: bad.append("appendix script text differs from calc_SN5_RevV.py on disk")
    if "Change log (Rev U to Rev V)" not in body[:400]: bad.append("change log not at top")
    heads = ["## 0. Assumptions", "## 1. Requirements", "## 2. Concept", "## 3. Calculations", "## 4. BOM", "## 5. Interfaces and dimensions",
             "## 6. Assembly and test plan", "## 7. Safety", "## 8. Open risks and handoff checklist", "## 9. Appendix"]
    pos = [text.find(h) for h in heads]
    if min(pos) < 0 or pos != sorted(pos): bad.append(f"section order / presence {pos}")
    for must in ("Option 2 (the full-range S-N5 revision) is NOT done", "Levers below 1 are out of scope and must not be fitted",
                 "Levers below 1 must not be fitted", "No part is resized", "Rev U files are unchanged"):
        if must not in body: bad.append(f"missing statement: {must}")
    if re.search(r"[{}]", re.sub(r"`[^`]*`", " ", body)): bad.append("unrendered braces in body")
    s8 = text[text.find("## 8."):text.find("## 9.")]
    for m in re.finditer(r"not computed", body, flags=re.I):
        if not (text.find("## 8.") <= m.start() < text.find("## 9.")): bad.append("'not computed' outside §8")
    if "not computed" not in s8.lower(): bad.append("§8 lacks the not-computed list")
    if (ROOT / "run_RevV.exit").read_text().strip() != "0": bad.append("calc exit code not 0")
    for fn, h in UNCHANGED.items():
        if hashlib.sha256((ROOT / fn).read_bytes()).hexdigest() != h: bad.append(f"input changed: {fn}")

    # ---- independent re-derivation (formulas only; no shared code) ----
    I = R["inputs"]; need, slip, clamp, kh = I["need"], I["slip"], I["clamp"], I["k_hi"]
    C = []
    C.append(("need = 0.5*G*sin110", 0.5 * I["G_design"] * math.sin(math.radians(110)), need, 1e-9))
    C.append(("clamp = 10/k_hi", 10 / kh, clamp, 1e-9))
    C.append(("slip = clamp/spread", clamp / I["spread"], slip, 1e-9))
    C.append(("lever_min limiter", need / slip, R["lever_min"]["limiter"], 1e-12))
    C.append(("lever_min clamp", need / clamp, R["lever_min"]["clamp"], 1e-12))
    for nm, k in (("lever_1", 1.0), ("nominal", I["k_nom"]), ("k_hi", kh)):
        C.append((f"joint need {nm}", need / k, R["need_tab"][nm]["joint_need"], 1e-12))
        C.append((f"lim margin {nm}", slip - need / k, R["need_tab"][nm]["lim_margin"], 1e-12))
        C.append((f"clamp margin {nm}", clamp - need / k, R["need_tab"][nm]["clamp_margin"], 1e-12))
    # probe: worst cell closed form
    kd, a, pf, LN3 = I["k_def"], I["a_set"][1], I["probe_frac"], I["L_N3_high"]
    kap = kd * a; pk = 2 * LN3 * (kap + pf) / (1 + kap)
    C.append(("worst probe peak", pk, R["probe_summary"]["worst_joint_lever_1"], 1e-9))
    C.append(("worst probe min lever", pk / slip, R["probe_summary"]["worst_lever_min"], 1e-12))
    for r in R["probe_rows"]:
        kp = kd * r["a"]; sh = kp / (1 + kp); L = r["mult"] * r["L1"]
        D = pf * (L - sh * L) if r["probe"] == "frac" else I["probe_fixed"]
        C.append((f"probe row {r['ref']} {r['mult']} {r['a']} {r['probe']}", sh * L + D, r["arm_peak"], 1e-9))
    # s_min
    F, sp, st = I["F_pinch"], I["spread"], I["s_tol"]
    C.append(("s_min Rev U", need * sp * kh / F, R["smin"]["RevU_m"], 1e-12))
    C.append(("s_min self-consistent mm", 1e3 * need * sp / F, R["smin"]["sc_mm"], 1e-9))
    C.append(("s_min cons nominal tol", 1e3 * need * sp * kh / (F * I["k_nom"]) / st, R["smin"]["cons_tol_mm"]["nominal"], 1e-9))
    # stack-up
    A = R["acc"]; ds, dd, db = I["ds"], I["dd"], I["d_min_all"]
    C.append(("gb_wc", (ds + dd) / db, A["gb_wc"], 1e-12))
    C.append(("gb_rss", math.sqrt(ds ** 2 + dd ** 2) / db, A["gb_rss"], 1e-12))
    C.append(("gb_samp", A["M2_env"] * math.radians(I["step"] + 2 * I["ang_tol"]) ** 2 / 8, A["gb_samp"], 1e-12))
    C.append(("k_acc_lo", math.ceil((1 + A["gb_wc"] + A["gb_samp"]) * 1000) / 1000, A["k_acc_lo"], 1e-12))
    C.append(("k_acc_hi", math.floor((kh - (ds + kh * dd) / db - A["gb_samp"]) * 1000) / 1000, A["k_acc_hi"], 1e-12))
    C.append(("k_fw at threshold", A["k_acc_lo"] - A["gb_wc"] - A["gb_samp"], R["fw"]["at_threshold"]["k_fw"], 1e-12))
    # independent curvature check on a different grid (0.05 deg), e = e_env
    L_, h_ = I["L_link"], I["hB"]; e = I["e_env"]; ph = np.radians(np.arange(0, 360, 0.05)); hh = ph[1] - ph[0]
    d = np.sqrt(L_ ** 2 - (h_ - e * np.sin(ph)) ** 2); k = (e * np.cos(ph) + d) / d
    M2 = float(np.max(np.abs((np.roll(k, -1) - 2 * k + np.roll(k, 1)) / hh ** 2)))
    if abs(M2 - A["M2_env"]) / A["M2_env"] > 0.01: bad.append(f"max|k''| independent {M2} vs {A['M2_env']}")
    if abs(k.min() - I["k_lo"]) > 2e-3 or abs(k.max() - kh) > 2e-3: bad.append(f"k range at e_env {k.min()} {k.max()} vs Rev U")
    # flips
    r_ = slip / (2 * LN3); C.append(("flip a", (r_ - pf) / (1 - r_) / kd, R["flip"]["a"], 1e-9))
    sh = kap / (1 + kap); C.append(("flip L1x", slip / (2 * (sh + pf * (1 - sh))), R["flip"]["L1x_frac"], 1e-9))
    C.append(("flip probe_frac", (slip - 2 * LN3 * sh) / (2 * LN3 * (1 - sh)), R["flip"]["probe_frac"], 1e-9))
    # B-A15 independence of the need
    ba = R["items"]["BA15_timing"]
    if not (abs(ba["T0"] - clamp) < 1e-12 and abs(ba["Th"] - (I["G_design"] - kh * clamp)) < 1e-9): bad.append("B-A15 start not clamp basis")
    for name, got, want, tol in C:
        if abs(got - want) > tol: bad.append(f"{name}: independent {got} vs json {want}")
    if not R["grid_need"]["lim_all_pass"] or not R["grid_need"]["clamp_all_pass"] or not R["probe_summary"]["all_pass"]: bad.append("a check fails in 1..k_hi")
    if R["meta"]["option2_done"] or R["meta"]["parts_changed"]: bad.append("scope flags")

    # ---- anchored key numbers (pool membership alone can match the wrong JSON value) ----
    f3 = lambda x, n=3: f"{x:.{n}f}"
    PSm, SMm, FWm, FLm = R["probe_summary"], R["smin"], R["fw"], R["flip"]
    anchors = [
        f"every k_m ≥ {f3(A['k_acc_lo'])}**", f"never fit if any k_m < {f3(A['k_acc_lo'])}", f"every k_m ≤ {f3(A['k_acc_hi'])}",
        f"rounded up to **{f3(A['k_acc_lo'])}**", f"rounded down to **{f3(A['k_acc_hi'])}**",
        f"= **{f3(A['gb_wc'],4)}**", f"GB_samp = {f3(A['M2_env'],4)}", f"GB_tot = GB_wc + GB_samp = {f3(FWm['gb_tot'],4)}",
        f"limiter k ≥ N_arm/T_slip = **{f3(R['lever_min']['limiter'],4)}**", f"clamp k ≥ N_arm/T_cl = **{f3(R['lever_min']['clamp'],4)}**",
        f"| 1 | {f3(need)} | {f3(R['need_tab']['lever_1']['lim_margin'])} /", f"joint peak {f3(PSm['worst_joint_lever_1'])} N·m at k = 1",
        f"margin {f3(PSm['worst_margin_lever_1'],4)} N·m", f"Its min lever is **{f3(PSm['worst_lever_min'])}**",
        f"| {f3(SMm['cons_mm']['lever_1'],1)} mm | {f3(SMm['cons_mm']['nominal'],1)} mm | {f3(SMm['cons_mm']['k_hi'],1)} mm |",
        f"| {f3(SMm['sc_mm'],1)} mm | {f3(SMm['sc_mm'],1)} mm | {f3(SMm['sc_mm'],1)} mm | {f3(SMm['sc_tol_mm'],1)} mm (any k) |",
        f"above a = **{f3(FLm['a'])}**", f"fails above **{f3(FLm['mult'])}×**", f"above **{f3(FLm['L1x_frac'])} N·m**",
        f"fails above **{f3(FLm['m_body'],2)} kg**", f"**e ≥ {f3(R['concept']['e_min'],1)} mm**",
        f"{f3(R['items']['BA15_timing']['t10'],2)} ms / {f3(R['items']['BA15_timing']['margin'],2)} ms margin",
    ]
    for an in anchors:
        if an not in body: bad.append(f"anchored number missing: {an}")
    # ---- every number token in the body ----
    pool = []; walk(R, pool)
    b = re.sub(r"`[^`]*`", " ", body)
    b = re.sub(r"\b[Ll]\.?\s?\d+(?:–\d+)?", " ", b)            # line refs: L206, l.141, L184–186
    b = b.replace("2026-11-28", " ")
    missed = []
    for m in re.finditer(r"(?<![\w./])(\d+\.\d+|\d+)(?![\w/])", b):
        s = m.group(1); x = float(s)
        if "." not in s and x <= 9: continue
        if not ok(x, pool, s): missed.append(s)
    if missed: bad.append(f"body numbers with no json counterpart: {sorted(set(missed))}")
    if bad:
        print("FAIL"); [print(" -", x) for x in bad]; return 1
    n = len(re.findall(r"(?<![\w./])(\d+\.\d+|\d+)(?![\w/])", b))
    print(f"numcheck_SN5_RevV OK: {n} body number tokens match SN5_RevV_out.json; {len(C)} independent re-derivations agree; inputs unchanged")
    return 0
if __name__ == "__main__": sys.exit(main())
