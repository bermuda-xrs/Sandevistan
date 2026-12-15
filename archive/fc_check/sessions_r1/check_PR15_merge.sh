#!/bin/bash
# FC PR #15 round 1/3: merge #15 (2d78cbd) with main (0700330) and with PR #14 (38b65ed) in both orders; full suite + ruff
# on head and on the merged tree. Scratch worktrees only; nothing pushed. SYNTHETIC.
set -u
R=/workspace/fc_check/sessions_r1/src_PR15/repo; S=/workspace/fc_check/sessions_r1/src_PR15
RUFF=/workspace/fc_check/.venv_ruff/bin/ruff
cd $R
for order in "pr15 pr14" "pr14 pr15"; do
  set -- $order; d=$S/merge_$1_$2; rm -rf $d; git worktree remove --force $d 2>/dev/null; git worktree add -q --detach $d 0700330
  ( cd $d && git -c user.email=fc@x -c user.name=fc merge -q --no-edit $1 >/dev/null 2>&1 && echo "$order: merge $1 clean" || echo "$order: merge $1 CONFLICT";
    git -c user.email=fc@x -c user.name=fc merge -q --no-edit $2 >/dev/null 2>&1 && echo "$order: merge $2 clean" || { echo "$order: merge $2 CONFLICT"; git diff --name-only --diff-filter=U; };
    echo "$order tree: $(git rev-parse HEAD^{tree})" )
done
echo "main fast-forward/merge-tree #15 alone: $(git merge-tree --write-tree 0700330 pr15 >/dev/null 2>&1 && echo clean || echo conflict)"
echo "files touched by both #14 and #15: $(comm -12 <(git diff --name-only 0700330 pr14 | sort) <(git diff --name-only 0700330 pr15 | sort) | tr '\n' ' ')"
echo "== ruff head"; (cd $S/wt_head && $RUFF check . 2>&1 | tail -n 2; $RUFF format --check scripts/t10_protocol.py tests/test_t10_guard.py scripts/dataset_rates_check.py tests/test_synthetic_source_seeds.py 2>&1 | tail -n 2)
echo "== pytest head"; (cd $S/wt_head && PYTHONPATH=src python3 -m pytest -q -p no:cacheprovider 2>&1 | tail -n 3)
echo "== pytest merged (pr15 then pr14)"; (cd $S/merge_pr15_pr14 && PYTHONPATH=src python3 -m pytest -q -p no:cacheprovider 2>&1 | tail -n 3; $RUFF check . 2>&1 | tail -n 1)
