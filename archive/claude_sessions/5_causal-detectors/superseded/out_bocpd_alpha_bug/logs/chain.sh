#!/bin/bash
# Keeps this study at 2 processes: each lane waits for its noise job, then runs the next stage.
cd /workspace/sv-s5
P=research/causal_detectors/run_sim.py
L=research/causal_detectors/out/logs
lane() {
  pid=$1; shift
  while kill -0 $pid 2>/dev/null; do sleep 20; done
  for stage in "$@"; do python3 $P $stage >> $L/chain_$pid.log 2>&1; done
}
lane $(pgrep -f "run_sim.py noise --batches 0:30") "prod --batches 0:30" "trials" &
lane $(pgrep -f "run_sim.py noise --batches 30:60") "prod --batches 30:60" &
wait
echo CHAINDONE >> $L/chain_done.log
