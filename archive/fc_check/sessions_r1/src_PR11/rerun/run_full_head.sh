#!/bin/bash
# FC rerun of the S3 kill sim with PR #11 head 126e56d code (scratch); resumable.
export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1
cd /workspace/fc_check/sessions_r1/src_PR11/repo; O=/workspace/fc_check/sessions_r1/src_PR11/rerun/out
for a in $(seq 0 25 975); do
  f=$(printf "$O/raw/raw_%04d.npz" $a); [ -s $f ] && continue
  PYTHONPATH=src python3 scripts/ml_ramp_row12_sim.py simulate --studies $a:$((a+25)) --out ${f%.npz}.tmp.npz --procs 6 && mv ${f%.npz}.tmp.npz $f || { echo "FAILED shard $a"; exit 1; }
  echo "done $a $(date +%T)"
done
echo ALLDONE
