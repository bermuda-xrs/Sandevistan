#!/bin/bash
# Runs ruff + pytest (CI commands) on the main+2-PR intermediate states, sequentially.
cd "$1"; OUT="$2"
for spec in "mt-10-11-12~1 10+11" "mt-10-12-11~1 10+12" "mt-11-12-10~1 11+12"; do
  set -- $spec; d=../wt-pair-$2; rm -rf "$d"; git worktree add -q --detach "$d" "$1"
  ( cd "$d"; export PYTHONPATH=$PWD/src; V=/workspace/venvs/py312/bin
    echo "== main+#${2/+/+#} ref=$1 commit=$(git rev-parse --short HEAD) tree=$(git rev-parse --short HEAD^{tree})"
    $V/ruff check . ; echo ruff_exit=$?
    $V/python -m pytest -q -p no:cacheprovider 2>&1 | tail -1; echo pytest_exit=${PIPESTATUS[0]} )
  git worktree remove --force "$d"
done
echo ALL_DONE
