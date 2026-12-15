#!/bin/bash
# Author scripts in a scratch copy (git archive 748d3fa). Originals untouched.
cd /workspace/fc_check/sessions_r1/src_S5/repo
R=/workspace/fc_check/sessions_r1/src_S5/rerun
A=/workspace/claude_sessions/5_causal-detectors/out
( python3 research/causal_detectors/run_sim.py trials --out $R/run > ../logs/trials.log 2>&1 ) &
( python3 research/causal_detectors/run_sim.py artefact --out $R/run > ../logs/artefact.log 2>&1;
  python3 research/causal_detectors/run_sim.py equiv --batches 0:4 --out $R/run > ../logs/equiv.log 2>&1 ) &
( for b in 0 1 401 719; do python3 research/causal_detectors/run_sim.py noise --batches $b:$((b+1)) --out $R/run; done > ../logs/noise.log 2>&1 ) &
wait
python3 -m pytest -q research/causal_detectors/test_detectors.py > ../logs/pytest_research.log 2>&1
PYTHONPATH=src python3 -m pytest -q > ../logs/pytest_repo.log 2>&1
# report: author's 720 noise batches + FC-regenerated trials and artefact
mkdir -p $R/rep && ln -sfn $A/noise $R/rep/noise && ln -sfn $R/run/trials $R/rep/trials && ln -sfn $R/run/artefact $R/rep/artefact
python3 research/causal_detectors/run_sim.py report --out $R/rep --results $R/results > ../logs/report.log 2>&1
echo ALLDONE >> ../logs/report.log
