#!/bin/bash
# SYNTHETIC. Restartable: skips chunks that already exist. Raw chunks go to raw-data/ (folders named out/ are wiped on box replacement).
# Same pre-registered design as c818622: N_STUDIES=1000, ids 1000-1999, all CONFIGS, seeds unchanged. Only the output path changed.
export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1
D=/workspace/claude_sessions/9_sd-stress
exec 9>$D/run.lock; flock -n 9 || { echo "already running"; exit 1; }
echo "start $(date '+%F %T')"
time /workspace/venvs/py312/bin/python /workspace/sv-sdstress/scripts/sd_stress.py run --raw $D/raw-data --procs 6
echo "end $(date '+%F %T')"
