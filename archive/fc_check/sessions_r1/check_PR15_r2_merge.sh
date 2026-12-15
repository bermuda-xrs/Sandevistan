#!/bin/bash
# FC PR #15 round 2/3: merge #15 (8210348) and #14 (6c7069e) onto current main in both orders (scratch worktrees only,
# nothing pushed); identical tree check; ruff + full pytest on head and on both merged trees. SYNTHETIC.
set -u
S=/workspace/fc_check/sessions_r1/src_PR15_r2; R=$S/repo; RUFF=/workspace/fc_check/.venv_ruff/bin/ruff; PY=/workspace/venvs/py312/bin/python
cd $R && git fetch -q origin main && MAIN=$(git rev-parse origin/main)
echo "current main: $MAIN ($(git log -1 --format=%s origin/main | cut -c1-70))"
echo "pr15 $(git rev-parse pr15)  pr14 $(git rev-parse pr14)"
echo "merge-base pr15/main: $(git merge-base pr15 origin/main)  pr14/main: $(git merge-base pr14 origin/main)"
for order in "pr15 pr14" "pr14 pr15"; do
  set -- $order; d=$S/merge_$1_$2; git worktree remove --force $d 2>/dev/null; rm -rf $d; git worktree add -q --detach $d $MAIN
  ( cd $d && git -c user.email=fc@x -c user.name=fc merge -q --no-ff --no-edit $1 >/dev/null 2>&1 && echo "$order: merge $1 clean" || echo "$order: merge $1 CONFLICT";
    git -c user.email=fc@x -c user.name=fc merge -q --no-ff --no-edit $2 >/dev/null 2>&1 && echo "$order: merge $2 clean" || { echo "$order: merge $2 CONFLICT"; git diff --name-only --diff-filter=U; };
    echo "$order tree: $(git rev-parse HEAD^{tree})" )
done
echo "trees identical: $([ "$(git -C $S/merge_pr15_pr14 rev-parse HEAD^{tree})" = "$(git -C $S/merge_pr14_pr15 rev-parse HEAD^{tree})" ] && echo yes || echo NO)"
echo "merge-tree #15 alone on main: $(git merge-tree --write-tree $MAIN pr15 >/dev/null 2>&1 && echo clean || echo conflict); #14 alone: $(git merge-tree --write-tree $MAIN pr14 >/dev/null 2>&1 && echo clean || echo conflict)"
echo "files touched by both (vs main): $(comm -12 <(git diff --name-only $MAIN...pr14 | sort) <(git diff --name-only $MAIN...pr15 | sort) | tr '\n' ' ')"
for w in wt_head merge_pr15_pr14 merge_pr14_pr15; do
  echo "== $w: ruff"; (cd $S/$w && $RUFF check . 2>&1 | tail -n 1)
  echo "== $w: pytest (py3.12)"; (cd $S/$w && PYTHONPATH=src $PY -m pytest -q -p no:cacheprovider 2>&1 | tail -n 1)
done
echo "== wt_head: pytest (python3 $(python3 -V 2>&1))"; (cd $S/wt_head && PYTHONPATH=src python3 -m pytest -q -p no:cacheprovider 2>&1 | tail -n 1)
echo "== ruff format --check on head (changed py files)"; (cd $S/wt_head && $RUFF format --check scripts/t10_protocol.py tests/test_t10_guard.py scripts/dataset_rates_check.py scripts/ba15_numcheck.py 2>&1 | tail -n 3)
echo "== same on main"; (cd $S/wt_main && $RUFF format --check scripts/t10_protocol.py tests/test_t10_guard.py scripts/dataset_rates_check.py scripts/ba15_numcheck.py 2>&1 | tail -n 3)
