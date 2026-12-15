#!/bin/bash
cd /workspace/fc_check/powersim_r1; export OMP_NUM_THREADS=1
for f in raw/*.npz; do b=$(basename $f .npz); case $b in pw48_*) NS=16,20,24,28,32,36,40,44,48;; *) NS=16;; esac
  [ -f scored/$b.json ] || NPROC=8 python3 fc_gate.py $f $NS scored/$b.json
  case $b in fp_r*|pw*) [ -f scored/ebvar_$b.json ] || NPROC=8 EBVAR=1 python3 fc_gate.py $f $NS scored/ebvar_$b.json;; esac
done; python3 fc_analyze.py > /dev/null; echo SCORED
