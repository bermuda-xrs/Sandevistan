"""numcheck for SN5_FittingTrial_Protocol_RevA.md. Exit 0 = pass.
Checks: (1) a fresh run of calc_fittrial_RevA.py reproduces fittrial_RevA_out.json exactly;
(2) every manifest entry (number the renderer inserted) re-formats identically from the JSON value;
(3) the numeric tokens in the md (outside the appendix, after removing structural references) equal, in order, the numeric
    tokens of the manifest strings, so no number was typed by hand;
(4) every md numeric token matches some value (or value x 100) in the JSON at its printed precision;
(5) the appendix is byte-identical to calc_fittrial_RevA.py."""
import json, os, re, subprocess, sys, tempfile
from pathlib import Path
ROOT = Path("/workspace/exo")
J = json.loads((ROOT / "fittrial_RevA_out.json").read_text())
MD = (ROOT / "SN5_FittingTrial_Protocol_RevA.md").read_text()
MAN = json.loads((ROOT / "fittrial_RevA_manifest.json").read_text())
SRC = (ROOT / "calc_fittrial_RevA.py").read_text()
fails = []
def fail(m): fails.append(m)

# (1) fresh run
with tempfile.TemporaryDirectory() as td:
    out = Path(td) / "o.json"
    env = dict(os.environ, FITTRIAL_OUT=str(out))
    r = subprocess.run([sys.executable, str(ROOT / "calc_fittrial_RevA.py")], env=env, capture_output=True, text=True, cwd=ROOT)
    if r.returncode: fail("calc script failed: " + r.stderr[-300:])
    elif json.loads(out.read_text()) != J: fail("fresh calc output differs from fittrial_RevA_out.json")

def get(path):
    cur = J
    for part in re.findall(r"[^.\[\]]+|\[\d+\]", path):
        cur = cur[int(part[1:-1])] if part.startswith("[") else cur[part]
    return cur
def fmt(path, f):
    v = get(path)
    if f == "i": return f"{int(round(v))}"
    if f == "s": return v
    if f[0] == "f": return f"{v:.{int(f[1:])}f}"
    if f[0] == "e": return f"{v:.{int(f[1:])}e}"
    if f[0] == "p": return f"{100 * v:.{int(f[1:])}f}"
    raise ValueError(f)

# (2) manifest vs JSON
for m in MAN:
    if fmt(m["path"], m["fmt"]) != m["text"]: fail(f"manifest mismatch {m['path']}: {m['text']}")

# (3)/(4) tokens
main = MD.split("\n## 9. Appendix")[0]
TOK = re.compile(r"(?<![A-Za-z0-9_.])\d+(?:\.\d+)?(?:e[+-]?\d+)?(?![A-Za-z_])")
STRUCT = [r"^#{1,6} .*$", r"^\d+\. ", r"^\*\*5\.\d ", r"\bRev [A-Z]\b", r"2026-11-29", r"2007", r"#21", r"§\d+[a-z]?", r"[Ss]ection \d+[a-z]?",
          r"open risk \d+", r"[Rr]isk \d+", r"steps? \d+(?:–\d+)?", r"\+ 0 = unloaded", r"^\| 0 \| unloaded reference \| 0 \| 0 \|$",
          r"N [−-] 1\b", r"\b1 [−+] ", r"\(1/n_a\)", r"\bN5\b", r"\bF[1-5]\b", r"\(\d\)", r"Quantity \d"]
def strip_struct(s):
    out = []
    for line in s.split("\n"):
        for p in STRUCT: line = re.sub(p, " ", line)
        out.append(line)
    return "\n".join(out)
md_tokens = TOK.findall(strip_struct(main))
man_tokens = []
for m in MAN:
    man_tokens += TOK.findall(m["text"] if m["fmt"] != "s" else strip_struct(m["text"]))
# the manifest string tokens for "s" entries are already embedded in md the same way
if md_tokens != man_tokens:
    import difflib
    sm = difflib.SequenceMatcher(None, md_tokens, man_tokens, autojunk=False)
    for tag, i1, i2, j1, j2 in sm.get_opcodes():
        if tag != "equal": fail(f"token diff {tag}: md {md_tokens[max(i1-2,0):i2+2]} vs manifest {man_tokens[max(j1-2,0):j2+2]}")
leaves = []
def walk(o):
    if isinstance(o, bool): return
    if isinstance(o, (int, float)): leaves.append(float(o))
    elif isinstance(o, dict): [walk(x) for x in o.values()]
    elif isinstance(o, list): [walk(x) for x in o]
walk(J)
# JSON strings built by f-strings in the script (must_verify): their numbers must also be leaves; checked below the same way
def ok_token(t):
    d = len(t.split(".")[1].split("e")[0]) if "." in t else 0
    x = float(t)
    if "e" in t: return any(v != 0 and abs(float(f"{v:.{d}e}") - x) <= 1e-12 * abs(x) for v in leaves)
    return any(round(abs(v), d) == x or round(100 * abs(v), d) == x for v in leaves) or x == 0
for t in md_tokens:
    if not ok_token(t): fail(f"md number {t} not found in JSON at that precision")

# (5) appendix
app = MD.split("\n## 9. Appendix: calc script (full text)")[1]
m = re.search(r"```python\n(.*)\n```", app, re.S)
if not m or m.group(1) != SRC.rstrip("\n"): fail("appendix differs from calc_fittrial_RevA.py")

if fails:
    print("NUMCHECK FAIL"); [print(" -", f) for f in fails[:30]]; sys.exit(1)
print(f"NUMCHECK PASS: fresh calc matches JSON; {len(MAN)} manifest entries; {len(md_tokens)} md numeric tokens in order and found in JSON; appendix identical")
