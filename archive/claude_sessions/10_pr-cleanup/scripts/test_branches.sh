#!/bin/bash
P=/tmp/venv-ci-3.12/bin; O=/workspace/claude_sessions/10_pr-cleanup/out
for d in s2 s3 s5; do
  W=/workspace/sv-$d
  ( cd $W; $P/ruff check . > $O/branch_$d.log 2>&1; PYTHONPATH=src $P/python -m pytest -q -p no:cacheprovider >> $O/branch_$d.log 2>&1
    [ $d = s5 ] && PYTHONPATH=src $P/python -m pytest -q -p no:cacheprovider research/causal_detectors >> $O/branch_$d.log 2>&1 )
done; echo done > $O/branches_done.txt
