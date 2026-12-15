"""numcheck for SN5_DailyLiving_Package_RevB.md.
1. Reruns the calc script and confirms the JSON it writes is identical to the JSON on disk.
2. Re-renders the package from that JSON and confirms the .md on disk is byte-identical.
3. Scans every number in sections 0-8 and confirms each one equals a JSON value (formatted at 0-6 decimals,
   also x100 for fractions/percent and x1e6 for the rotor inertia), or is on a short explicit whitelist.
4. Confirms the appendix holds the full calc script verbatim.
Exit code 0 only if all four pass."""
import json, re, subprocess, sys, hashlib
from pathlib import Path
ROOT = Path("/workspace/exo")
JS = ROOT / "SN5_DailyLiving_RevB_out.json"; MD = ROOT / "SN5_DailyLiving_Package_RevB.md"
before = JS.read_bytes()
subprocess.run([sys.executable, str(ROOT / "calc_SN5_DailyLiving_RevB.py")], check=True, cwd=ROOT, capture_output=True)
after = JS.read_bytes()
ok1 = before == after
print("1 calc rerun -> identical JSON:", ok1, hashlib.sha256(after).hexdigest()[:12])
sys.path.insert(0, str(ROOT)); import render_SN5_DailyLiving_RevB_md as RM
md = MD.read_text(); ok2 = RM.build() == md
print("2 re-render == md on disk:", ok2)
O = json.loads(after)
vals = set()
def walk(x):
    if isinstance(x, bool): return
    if isinstance(x, (int, float)):
        for m in (x, abs(x), x*100, abs(x)*100, x*1e6):
            for d in range(7): vals.add(f"{m:.{d}f}")
    elif isinstance(x, dict): [walk(y) for y in x.values()]
    elif isinstance(x, (list, tuple)): [walk(y) for y in x]
walk(O)
WHITE = {"16", "0.577", "3", "286", "2026", "12", "02", "11", "28", "6061"}   # formula constants d=(16 T SF Kts/(pi*0.577 Sy))^(1/3), ISO 286, dates, alloy designation 6061-T6
body = md.split("## 9 Appendix")[0]
bad = []
for ln_no, line in enumerate(body.splitlines(), 1):
    s = re.sub(r"\d{4}-\d{2}-\d{2}", " ", line)
    s = re.sub(r"^#+ \d+(\.\d+)?", " ", s)                 # section numbers
    s = re.sub(r"^\| \d+ \|", "| |", s)                     # row index column
    s = re.sub(r"\(\d+\)", " ", s)                          # assembly step numbers
    s = re.sub(r"§[\d.]+", " ", s); s = re.sub(r"#\d+", " ", s)   # section refs and FC row refs are labels, not computed numbers
    for m in re.finditer(r"(?<![A-Za-z0-9_.\-^/])-?\d+(?:,\d{3})*(?:\.\d+)?(?![A-Za-z0-9_])", s):
        t = m.group(0).replace(",", "")
        if t.startswith("-"): t = t[1:]
        if t in vals or t in WHITE: continue
        bad.append((ln_no, t, line[:110]))
ok3 = not bad
print("3 every number in sections 0-8 traces to the JSON:", ok3, f"({len(bad)} untraced)")
for b in bad[:40]: print("   untraced", b)
code = (ROOT / "calc_SN5_DailyLiving_RevB.py").read_text().rstrip("\n")
ok4 = ("```python\n" + code + "\n```") in md
print("4 appendix == full calc script:", ok4)
print("NUMCHECK", "PASS" if all((ok1, ok2, ok3, ok4)) else "FAIL")
sys.exit(0 if all((ok1, ok2, ok3, ok4)) else 1)
