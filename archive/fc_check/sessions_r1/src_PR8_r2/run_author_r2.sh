#!/bin/bash
# FC PR #8 round 2: author scripts + suite in scratch copies (git archive of e8c52e22). Read-only on repo.
H=/workspace/fc_check/sessions_r1/src_PR8_r2; PY=/workspace/fc_check/sessions_r1/src_PR8/venv312/bin/python
RUFF=/workspace/fc_check/sessions_r1/src_PR8/venv312/bin/ruff
mkdir -p $H/author_rerun $H/logs
for d in suite muthead mutr1tests mutafafe spread; do rm -rf /tmp/fc8r2_$d; mkdir -p /tmp/fc8r2_$d; git -C $H/repo archive e8c52e22 | tar -x -C /tmp/fc8r2_$d; done
git -C $H/repo show e1792cb:tests/test_synthetic_source_seeds.py > /tmp/fc8r2_mutr1tests/tests/test_synthetic_source_seeds.py
git -C $H/repo show afafe8b:tests/test_synthetic_source_seeds.py > /tmp/fc8r2_mutafafe/tests/test_synthetic_source_seeds.py
(cd /tmp/fc8r2_suite && $RUFF check . > $H/logs/ruff_r2.log 2>&1; echo "exit $?" >> $H/logs/ruff_r2.log)
(cd /tmp/fc8r2_suite && s=$(date +%s); PYTHONPATH=src $PY -m pytest -q -p no:cacheprovider > $H/logs/pytest_r2.log 2>&1; echo "exit $? wall $(( $(date +%s)-s )) s" >> $H/logs/pytest_r2.log) &
for d in muthead mutr1tests mutafafe; do
 (cd /tmp/fc8r2_$d && s=$(date +%s); $PY scripts/mutate_synthetic_source.py --out $H/author_rerun/mut_$d.md > $H/author_rerun/mut_$d.log 2>&1; echo "exit $? wall $(( $(date +%s)-s )) s" >> $H/author_rerun/mut_$d.log) &
done
(cd /tmp/fc8r2_spread && $PY scripts/synthetic_source_spread.py --out $H/author_rerun/spread_r2.md > $H/author_rerun/spread_r2.log 2>&1; echo "exit $?" >> $H/author_rerun/spread_r2.log) &
wait
echo ALL DONE
