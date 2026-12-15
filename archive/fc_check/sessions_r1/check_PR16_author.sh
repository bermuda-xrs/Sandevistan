#!/bin/bash
# FC PR #16 round 1/3: rerun the author's score + report at head 358acf5 on the raw chunks, in a scratch worktree;
# diff against the committed results/sd_stress/{scored.json,tables.md} and docs summary. SYNTHETIC. Read-only.
set -u
W=/workspace/fc_check/sessions_r1/src_PR16/wt/head; O=/workspace/fc_check/sessions_r1/src_PR16/rerun; mkdir -p $O
cd $W
PYTHONPATH=src python3 scripts/sd_stress.py score --raw /workspace/claude_sessions/9_sd-stress/raw-data --out $O/scored.json --procs 6 2>&1 | tail -n 1
PYTHONPATH=src python3 scripts/sd_stress.py report $O/scored.json --out $O/tables.md > /dev/null 2>&1; echo "report rc $?"
python3 - <<PY
import json
a = json.load(open("$O/scored.json")); b = json.load(open("$W/results/sd_stress/scored.json"))
print("score_head rerun / committed:", a["score_head"], "/", b["score_head"])
a.pop("score_head"); b.pop("score_head")
print("scored.json identical apart from score_head:", a == b)
PY
echo "tables.md diff lines vs committed: $(diff $O/tables.md $W/results/sd_stress/tables.md | grep -c '^[<>]')"
diff $O/tables.md $W/results/sd_stress/tables.md | head -n 6
echo "sha256 manifest check:"; (cd /workspace/claude_sessions/9_sd-stress/raw-data && sha256sum -c --quiet $W/results/sd_stress/raw_manifest.sha256 && echo "40/40 OK")
