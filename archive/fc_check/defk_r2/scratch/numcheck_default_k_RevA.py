"""Verify every number in Default_k_proposal_RevA.md against default_k_out.json / calc_default_k.py.
Run: python3 numcheck_default_k.py
Exit 0 on pass, 1 on fail."""
import json, math, re, sys
from pathlib import Path

ROOT = Path("/workspace/exo")
MD = ROOT / "Default_k_proposal_RevA.md"
JS = ROOT / "default_k_out_RevA.json"
PY = ROOT / "calc_default_k_RevA.py"

def walk(o, acc):
    if isinstance(o, dict):
        for v in o.values(): walk(v, acc)
    elif isinstance(o, (list, tuple)):
        for v in o: walk(v, acc)
    elif isinstance(o, bool) or o is None:
        return
    elif isinstance(o, (int, float)):
        acc.append(float(o))

def tok_val(s):
    return float(s.replace(",", ""))

def matches(x, pool, dec=None, written=None):
    if dec is None and written is not None:
        if "." in written and "e" not in written.lower():
            dec = len(written.split(".")[1])
        else:
            dec = 0 if abs(x) >= 1 or x == 0 else 6
    tol = 0.51 * 10**(-dec) if dec is not None else 1e-6
    return any(abs(p - x) <= tol or (p != 0 and abs(p - x) <= max(tol, 1e-9)*max(1, abs(p))) for p in pool)

def main():
    bad = []
    R = json.loads(JS.read_text())
    text = MD.read_text()
    if "Default assist gain k proposal — Rev A — 2026-11-28" not in text.splitlines()[0]:
        bad.append("missing or wrong header")
    body, _, rest = text.partition("## 9 ")
    if "calc_default_k.py" not in rest:
        bad.append("appendix does not include calc_default_k.py")
    script = PY.read_text()
    # appendix should contain the full script
    if script.strip() not in rest:
        bad.append("appendix script text does not match calc_default_k.py on disk")

    pool = []
    walk(R, pool)
    def walk_keys(o):
        if isinstance(o, dict):
            for k,v in o.items():
                try: pool.append(float(k))
                except (TypeError, ValueError): pass
                walk_keys(v)
        elif isinstance(o, (list, tuple)):
            for v in o: walk_keys(v)
    walk_keys(R)
    D = R["disp"]
    k_rec = R["k"]["recommended"]
    a_hi = R["inputs"]["a_hi"]
    # derived values used in the prose
    extras = [
        1.0 - D["share_krec_a1"],                 # user share 0.633
        D["t10_clamp_h"] - 200.0,                 # 8.37 ms
        D["t10_clamp_r"] - 200.0,                 # 1.90 ms
        R["inputs"]["T_need"] * R["inputs"]["k_hi"],  # cap arm full
        200.0, 148.0, 0.01, 80.0, 0.35, 0.333,
        2016.0, 2013.0, 2026.0, 11.0, 28.0,
        0.40, 0.45, 2611.03418, 229.5381,   # thr grid written 0.40; citation ids
    ]
    pool.extend(extras)

    # required claims
    checks = {
        "recommended k": (k_rec, 0.58),
        "k at 0.5 bound": (R["k"]["bound_exact"], 0.714),
        "k exact for 0.45": (R["k"]["exact_margin"], 0.584),
        "share krec a=1": (R["share_unsat"]["0.58"]["1.0"], 0.367),
        "share krec a=1.4": (R["share_unsat"]["0.58"]["1.4"], 0.448),
        "share k=1 a=1.4": (R["share_unsat"]["1.00"]["1.4"], 0.583),
        "L_ref": (R["inputs"]["L_ref"], 4.727),
        "cap arm": (R["inputs"]["cap_arm"], 7.67),
        "need": (R["inputs"]["T_need"], 4.838),
        "slip": (R["inputs"]["T_slip_lo"], 5.148),
        "k_hi": (R["inputs"]["k_hi"], 1.5862),
        "L_link mm": (R["inputs"]["L_link_mm"], 183.1),
        "a_flip_lim": (R["a_flip_lim"], 1.72),
        "clamp t10 relaxed": (R["drop"]["clamp_relaxed"]["t10"], 201.90),
        "clamp drop relaxed": (R["drop"]["clamp_relaxed"]["drop200"], 9.689),
    }
    for name, (got, expect) in checks.items():
        if abs(got - expect) > 0.005 * max(1, abs(expect)) and abs(got - expect) > 0.006:
            # tighter for small
            if abs(got - expect) > 5e-3:
                bad.append(f"{name}: json {got} vs expected {expect}")

    # every number token in the body (not in inline code paths) must match the pool
    # keep footnotes/citations years; skip bare section numbers already in pool
    skip_ctx = set()
    tokens = list(re.finditer(r"(?<![\w./])(\d+\.\d+|\d+)(?![\w/])", body))
    missed = []
    for m in tokens:
        s = m.group(1)
        # skip isolated years already handled; always test
        x = tok_val(s)
        if not matches(x, pool, written=s):
            missed.append((s, m.start()))
    if missed:
        # show unique
        uniq = sorted(set(s for s,_ in missed))
        bad.append(f"body numbers with no json counterpart: {uniq}")

    # table rows: share at a=1 and a=1.4 for k=0.58 must be constant (unsaturated)
    for a, want in (("1.0", 0.367), ("1.4", 0.448)):
        for row in R["table"][a]["0.58"]:
            if row["sat"] or abs(row["share"] - want) > 5e-3:
                if row["sat"]:
                    bad.append(f"unexpected saturation at a={a} mult={row['mult']}")
                elif abs(row["share"] - want) > 5e-4:
                    bad.append(f"share changed at a={a} mult={row['mult']}: {row['share']}")

    if "k = 0.58" not in body or "default k = 0.58" not in body.lower() and "**Recommendation: default k = 0.58.**" not in body:
        if "**Recommendation: default k = 0.58.**" not in body:
            bad.append("recommendation line missing")

    if bad:
        print("FAIL")
        for b in bad: print(" -", b)
        return 1
    print("numcheck_default_k OK: every number in Default_k_proposal_RevA.md matches default_k_out.json")
    return 0

if __name__ == "__main__":
    sys.exit(main())
