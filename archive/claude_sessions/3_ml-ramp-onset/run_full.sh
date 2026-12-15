#!/bin/bash
# resumable: skips finished 25-study shards
export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1
cd /workspace/claude_sessions/3_ml-ramp-onset/frozen; O=/workspace/claude_sessions/3_ml-ramp-onset/out; mkdir -p $O/raw
for a in $(seq 0 25 975); do
  f=$(printf "$O/raw/raw_%04d.npz" $a); [ -s $f ] && continue
  PYTHONPATH=src python3 scripts/ml_ramp_row12_sim.py simulate --studies $a:$((a+25)) --out ${f%.npz}.tmp.npz --procs 6 && mv ${f%.npz}.tmp.npz $f || { echo "FAILED shard $a"; exit 1; }
done
echo ALLDONE
