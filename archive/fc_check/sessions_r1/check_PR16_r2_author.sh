#!/bin/bash
# FC PR #16 round 2/3: rerun the author's score + report + sensitivity at head fed38af on the stored raw chunks, in a
# scratch copy (src_PR16_r2/rerun); diff against the committed results; confirm the sim was not rerun. SYNTHETIC. Read-only.
set -u
W=/workspace/fc_check/sessions_r1/src_PR16_r2; O=$W/rerun; RAW=/workspace/claude_sessions/9_sd-stress/raw-data; mkdir -p $O
cd $W
echo "head: $(git rev-parse HEAD)"; echo "fast-forward of 358acf5: $(git merge-base --is-ancestor 358acf5 HEAD && echo yes || echo no)"
echo "commits 358acf5..HEAD: $(git rev-list --count 358acf5..HEAD) ($(git log --format=%h 358acf5..HEAD | tr '\n' ' '))"
echo "files changed 358acf5..HEAD: $(git diff --name-only 358acf5 HEAD | tr '\n' ' ')"
echo "scored.json / raw_manifest changed since 358acf5: $(git diff --quiet 358acf5 HEAD -- results/sd_stress/scored.json results/sd_stress/raw_manifest.sha256 && echo no || echo YES)"
echo "simulation code (simulate_subject, scaled_design, cmd_run, score_cell, score_true, subjects_needed, gate_blocks, subject_stats, load) changed since c818622:"
python3 - <<PY
import ast, subprocess
def funcs(rev):
    t = ast.parse(subprocess.run(["git", "show", f"{rev}:scripts/sd_stress.py"], capture_output=True, text=True, cwd="$W").stdout)
    return {n.name: ast.dump(n) for n in t.body if isinstance(n, ast.FunctionDef)}
a, b = funcs("c818622"), funcs("HEAD")
for f in ("simulate_subject", "scaled_design", "_onset", "cmd_run", "subject_stats", "gate_blocks", "gate_summarize", "fit_probit",
          "crossing", "nct_n", "sweep", "subjects_needed", "load", "score_cell", "score_true", "realised", "cmd_score"):
    print(f"  {f}: {'unchanged' if a.get(f) == b.get(f) else 'CHANGED'}")
print("  functions added since c818622:", sorted(set(b) - set(a)))
PY
echo "raw chunks vs committed manifest:"; (cd $RAW && sha256sum -c --quiet $W/results/sd_stress/raw_manifest.sha256 && echo "  40/40 OK")
echo "raw chunk mtimes: $(ls -l --time-style=+%F_%T $RAW | awk 'NR>1{print $6}' | sort -u | tr '\n' ' ')"
PYTHONPATH=src python3 scripts/sd_stress.py score --raw $RAW --out $O/scored.json --procs 6 2>&1 | tail -n 1
PYTHONPATH=src python3 scripts/sd_stress.py report $O/scored.json --out $O/tables.md > /dev/null 2>&1; echo "report rc $?"
PYTHONPATH=src python3 scripts/sd_stress.py sensitivity --raw $RAW --out $O/sensitivity.md --procs 6 > /dev/null 2>&1; echo "sensitivity rc $?"
python3 - <<PY
import json
a = json.load(open("$O/scored.json")); b = json.load(open("$W/results/sd_stress/scored.json"))
print("score_head rerun / committed:", a["score_head"], "/", b["score_head"])
a.pop("score_head"); b.pop("score_head"); print("scored.json identical apart from score_head:", a == b)
PY
for f in tables.md sensitivity.md; do echo "$f diff lines vs committed: $(diff $O/$f $W/results/sd_stress/$f | grep -c '^[<>]')"; done
echo "committed tables.md vs round-1 committed: added lines $(git diff 358acf5 HEAD -- results/sd_stress/tables.md | grep -c '^+[^+]'), removed $(git diff 358acf5 HEAD -- results/sd_stress/tables.md | grep -c '^-[^-]')"
