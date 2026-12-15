#!/bin/bash
# FC PR #16 round 2/3: merge #16 (fed38af) into main (0700330), then with open PR #14 (6c7069e) and PR #15 (8210348)
# in all 6 orders; full suite + ruff on head and on the triple merge. Scratch worktrees only; nothing pushed. SYNTHETIC.
set -u
S=/workspace/fc_check/sessions_r1/src_PR16_r2; R=$S; W=/workspace/fc_check/sessions_r1/src_PR16_r2_wt
RUFF=/workspace/fc_check/.venv_ruff/bin/ruff
cd $R; mkdir -p $W
echo "main now: $(git -C /workspace/sv-sdstress rev-parse --short origin/main)"
declare -A H=([pr16]=fed38af [pr14]=6c7069e [pr15]=8210348)
echo "main fast merge-tree #16 alone: $(git merge-tree --write-tree 0700330 fed38af >/dev/null 2>&1 && echo clean || echo conflict)"
echo "is main an ancestor of #16 head: $(git merge-base --is-ancestor 0700330 fed38af && echo yes || echo no)"
for a in pr14 pr15; do
  echo "files touched by both #16 and #$a: $(comm -12 <(git diff --name-only 0700330 fed38af | sort) <(git diff --name-only 0700330 ${H[$a]} | sort) | tr '\n' ' ')"
done
trees=()
for order in "pr16 pr14 pr15" "pr16 pr15 pr14" "pr14 pr16 pr15" "pr14 pr15 pr16" "pr15 pr16 pr14" "pr15 pr14 pr16"; do
  d=$W/m_${order// /_}; git worktree remove --force $d 2>/dev/null; rm -rf $d; git worktree add -q --detach $d 0700330
  st=""
  for b in $order; do
    (cd $d && git -c user.email=fc@x -c user.name=fc merge -q --no-edit ${H[$b]} >/dev/null 2>&1) && st+="$b:clean " || { st+="$b:CONFLICT "; (cd $d; git diff --name-only --diff-filter=U); }
  done
  t=$(cd $d && git rev-parse HEAD^{tree}); trees+=($t); echo "$order -> $st tree $t"
done
echo "distinct merged trees: $(printf '%s\n' "${trees[@]}" | sort -u | wc -l)"
d=$W/head; git worktree remove --force $d 2>/dev/null; rm -rf $d; git worktree add -q --detach $d fed38af
echo "== ruff head"; (cd $d && $RUFF check . 2>&1 | tail -n 1)
echo "== pytest head fed38af"; (cd $d && PYTHONPATH=src python3 -m pytest -q -p no:cacheprovider 2>&1 | tail -n 2)
echo "== pytest head, new test file only"; (cd $d && PYTHONPATH=src python3 -m pytest -q -p no:cacheprovider tests/test_sd_stress.py 2>&1 | tail -n 1)
m=$W/m_pr16_pr14_pr15
echo "== ruff merged #16+#14+#15"; (cd $m && $RUFF check . 2>&1 | tail -n 1)
echo "== pytest merged #16+#14+#15"; (cd $m && PYTHONPATH=src python3 -m pytest -q -p no:cacheprovider 2>&1 | tail -n 2)
