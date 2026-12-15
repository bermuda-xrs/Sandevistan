"""Number check: every decimal number in a line range of the .md must equal some JSON value rounded
to the shown decimals (also tried x1000 for ms). Usage: numcheck_benchC.py md json [start_line end_line]"""
import json, re, sys
md, js = sys.argv[1], sys.argv[2]
lines = open(md).read().split("\n")
a = int(sys.argv[3]) if len(sys.argv) > 3 else 1; b = int(sys.argv[4]) if len(sys.argv) > 4 else len(lines)
O = json.load(open(js)); vals = []
def walk(o):
    if isinstance(o, dict):
        for k, v in o.items():
            try: vals.append(float(k))
            except ValueError: pass
            walk(v)
    elif isinstance(o, list):
        for v in o: walk(v)
    elif isinstance(o, (int, float)) and not isinstance(o, bool): vals.append(float(o))
walk(O)
cand = set()
for v in vals:
    for m in (v, v*1000, v*100, -v):
        for d in range(0, 6): cand.add(f"{round(m, d):.{d}f}")
# script input literals (parameters set in calc_SN5_benchC_rules.py) count as script values
src = open("/workspace/exo/calc_SN5_benchC_rules.py").read()
cand |= set(re.findall(r"(?<![\w.])\d+\.\d+(?![\w.])", src))
# cited values, labelled "cited" in the .md (not computed here)
CITED = {"69.5": "Rev C e_cap (cited)", "116.6": "SN5_Shield_RevB1.md 3.5a (cited)"}
cand |= set(CITED)
miss = []
for i in range(a - 1, b):
    for s in re.findall(r"(?<![\w.])\d+\.\d+(?![\w.])", lines[i]):
        if s not in cand: miss.append((i + 1, s))
for m in miss: print("MISS L%d %s" % m)
print(f"lines {a}-{b}: {len(miss)} misses")
