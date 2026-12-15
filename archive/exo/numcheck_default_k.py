"""Verify Default_k_proposal_RevB.md against default_k_out.json, and re-derive the key numbers independently.
Every decimal token in the body must match a JSON number to its written precision; integers above 9 must match exactly.
Run: python3 numcheck_default_k.py   Exit 0 on pass, 1 on fail."""
import json, math, re, sys
from pathlib import Path

ROOT = Path("/workspace/exo")
MD = ROOT / "Default_k_proposal_RevB.md"; JS = ROOT / "default_k_out.json"; PY = ROOT / "calc_default_k.py"

def walk(o, acc, keys=False):
    if isinstance(o, dict):
        for k, v in o.items():
            if keys:
                try: acc.append(float(k))
                except (TypeError, ValueError): pass
            walk(v, acc, keys)
    elif isinstance(o, (list, tuple)):
        for v in o: walk(v, acc, keys)
    elif isinstance(o, (int, float)) and not isinstance(o, bool):
        acc.append(float(o))

def ok(x, pool, written):
    if "." in written: tol = 0.5 * 10 ** (-len(written.split(".")[1])) * 1.0001
    else: tol = 1e-6
    return any(abs(abs(p) - x) <= tol + 1e-12 for p in pool)   # signs are written separately (+/-)

def main():
    bad = []
    R = json.loads(JS.read_text()); text = MD.read_text()
    if not text.splitlines()[0].startswith("# Default assist gain k proposal — Rev B — 2026-11-28"): bad.append("header")
    body, _, rest = text.partition("## Appendix: calc script")
    if PY.read_text().strip() not in rest: bad.append("appendix script text differs from calc_default_k.py on disk")
    if "Change log" not in body[:600]: bad.append("change log missing at top")
    if "S-N5 need basis (FC flag)" not in body: bad.append("S-N5 need basis section missing")

    pool = []; walk(R, pool); walk(R, pool, keys=True)
    # cited / literal values written in the prose that are not model outputs
    pool += [2611.03418, 2013.0, 2026.0, 11.0, 28.0, 5.149, 0.40, 0.2, 0.5, 0.25, 0.95, 100.0]
    I = R["inputs"]; K = R["k"]; NB = R["need_basis"]

    # ---- independent re-derivation (formulas only, no shared code) ----
    kh, kl = I["k_hi"], I["k_lo"]; need, slip, clamp = I["T_need"], I["T_slip_lo"], I["T_clamp"]
    L1 = I["L_ref"]; a = I["a_hi"]
    def share(k, aa): return k*aa/(1+k*aa)
    checks = []
    checks.append(("need = 0.5*G*sin(110deg)", 0.5*I["G_design"]*math.sin(math.radians(110)), need, 1e-9))
    checks.append(("clamp = 10/k_hi", 10/kh, clamp, 1e-9))
    checks.append(("k for 0.45 at a 1.4", 0.45/(a*0.55), K["stab_exact"], 1e-12))
    checks.append(("k for 0.5 at a 1.4", 1.0/a, K["bound_exact"], 1e-12))
    def kx(L, lim, lever=1.0, probe=0.2):   # closed form: 2L(kap+p) = lim*lever*(1+kap)
        kap = (lim*lever - 2*L*probe)/(2*L - lim*lever); return kap/a
    checks.append(("probe cross package", kx(L1, slip), K["probe_exact_pkg"], 1e-9))
    checks.append(("probe cross N3 high", kx(I["L_N3_hi_exact"], slip), K["probe_exact_n3"], 1e-9))
    checks.append(("probe cross need", kx(L1, need), K["probe_exact_pkg_need"], 1e-9))
    checks.append(("fixed probe cross slip", ((slip - 0.46)*0 + 0) or None, None, 0))
    checks.pop()
    checks.append(("k_rec", math.floor(min(K["stab_exact"], K["k_probe_exact"])/0.01 + 1e-9)*0.01, K["recommended"], 1e-12))
    checks.append(("fallback exact", 0.45/(a*kh*0.55), K["fallback_exact"], 1e-12))
    checks.append(("lever_min_slip", need/slip, NB["lever_min_slip"], 1e-12))
    checks.append(("lever_min_clamp", need/clamp, NB["lever_min_clamp"], 1e-12))
    for nm, lv in R["levers"].items():
        checks.append((f"joint need {nm}", need/lv, NB["by_lever"][nm]["joint_need"], 1e-12))
        checks.append((f"pass_slip {nm}", float(need/lv <= slip), float(NB["by_lever"][nm]["pass_slip"]), 0))
    kr = f"{K['recommended']:.2f}"
    checks.append(("share k_rec a1.4", share(K["recommended"], a), R["share_unsat"][kr]["1.4"], 1e-12))
    checks.append(("share Rev A k a1.4", share(K["stab"], a), R["share_unsat"][f"{K['stab']:.2f}"]["1.4"], 1e-12))
    checks.append(("uncomp share k_hi a1.4 k0.58", share(0.58*kh, a), R["frame"]["0.58"]["k_hi"]["1.4"], 1e-12))
    for name, got, want, tol in checks:
        if abs(got - want) > tol: bad.append(f"{name}: independent {got} vs json {want}")
    # FC round 1 reproduced values (independent of this script)
    fc = {"k probe slip pkg": (K["probe_exact_pkg"], 0.540, 5e-4), "k probe need pkg": (K["probe_exact_pkg_need"], 0.456, 5e-4),
          "k fixed slip": (K["probe_fixed_slip"], 0.703, 5e-4), "k fixed need": (K["probe_fixed_need"], 0.616, 5e-4),
          "peak k0.58 pkg": (R["probe_peaks"]["package_cup"]["0.58"]["1.4"]["frac"]["joint_peak"], 5.280, 5e-4),
          "peak k0.58 N3hi": (R["probe_peaks"]["N3_cup_hi"]["0.58"]["1.4"]["frac"]["joint_peak"], 5.376, 5e-4),
          "uncomp share a1.4": (R["frame"]["0.58"]["k_hi"]["1.4"], 0.563, 5e-4), "uncomp share a1": (R["frame"]["0.58"]["k_hi"]["1.0"], 0.479, 5e-4),
          "fallback exact": (K["fallback_exact"], 0.368, 5e-4),
          "clamp t10": (R["drop"]["clamp_hold"]["t10"], 208.37, 5e-3), "relaxed t10": (R["drop"]["clamp_relaxed"]["t10"], 201.90, 5e-3),
          "k1 t10": (R["drop"]["op_k1_ahi"]["t10"], 218.0, 5e-2), "k0.58 t10": (R["drop"]["op_krecA_ahi"]["t10"], 223.1, 5e-2),
          "a cross 0.58": (R["a_cross"]["0.58"]["a050"], 1.724, 5e-4), "k=0.71 a045": (R["a_cross"]["0.71"]["a045"], 1.152, 5e-4)}
    for name, (got, want, tol) in fc.items():
        if abs(got - want) > tol: bad.append(f"FC value {name}: {got} vs {want}")
    if not (K["recommended"] == 0.51 and K["stab"] == 0.58 and K["fallback_uncomp"] == 0.36): bad.append("picks changed (0.51 / 0.58 / 0.36 expected)")

    # ---- every number token in the body ----
    b = re.sub(r"`[^`]*`", " ", body)                                   # inline code
    b = re.sub(r"\b[Ll]\.?\s?\d+(?:–\d+)?", " ", b)                       # line refs: L206, l.141, L184–186
    b = re.sub(r"2026-11-28", " ", b)
    missed = []
    for m in re.finditer(r"(?<![\w./])(\d+\.\d+|\d+)(?![\w/])", b):
        s = m.group(1); x = float(s)
        if "." not in s and x <= 9: continue                              # section numbers, list numbers, small integers
        if not ok(x, pool, s): missed.append(s)
    if missed: bad.append(f"body numbers with no json counterpart: {sorted(set(missed))}")

    # share table cells: constant share across loads where unsaturated
    for aa in ("1.0", "1.4"):
        for nm, rows in R["table"][aa].items():
            for r in rows:
                if not r["sat"] and abs(r["share"] - share(K["recommended"], float(aa))) > 1e-9: bad.append(f"share not constant {aa} {nm} {r['mult']}")
    if "**Recommendation: default k = 0.51" not in body: bad.append("recommendation line missing")
    if "no cell saturated" in body.lower() or "no cell is saturated" in body.lower(): bad.append("Rev A 'no cell saturated' claim still present")
    if bad:
        print("FAIL"); [print(" -", x) for x in bad]; return 1
    print("numcheck_default_k OK: Rev B body numbers match default_k_out.json; independent re-derivations and FC round-1 values agree")
    return 0
if __name__ == "__main__": sys.exit(main())
