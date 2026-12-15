#!/bin/bash
# FC r2: run session-19 author scripts UNMODIFIED from the scratch copy (src/s19/scripts), outputs to scratch/author_tree only.
set -u
P=/workspace/venvs/py312/bin/python; S=/workspace/fc_check/s18_r2/src/s19/scripts; T=/workspace/fc_check/s18_r2/scratch/author_tree; export PYTHONDONTWRITEBYTECODE=1
cd /tmp
$P -I $S/cemhsey_drift.py --out $T/results/cemhsey > $T/drift_len.out 2> $T/drift_len.err &
$P -I $S/cemhsey_drift.py --force-fs fixed --out $T/results/cemhsey_force201 > $T/drift_fixed.out 2> $T/drift_fixed.err &
wait
cd $T
$P -I $S/force_rate_check.py $T/results/force_rate_check.tsv > $T/results/force_rate_check.txt 2> $T/force_rate_check.err
for d in cemhsey cemhsey_force201; do
  $P -I $S/cemhsey_report_numbers.py results/$d > results/$d/report_numbers.txt
  $P -I $S/cemhsey_force_check.py results/$d > results/$d/force_check.txt
  $P -I $S/cemhsey_s19_analysis.py results/$d > results/$d/s19_stdout.txt
  $P -I $S/cemhsey_sensitivity.py results/$d > results/$d/sens_stdout.txt 2> results/$d/sens_stderr.txt
done
$P -I $S/force_rate_compare.py > results/force_rate_compare.txt
mkdir -p results/ultra-mocap
$P -I $S/ultra_mocap_onset.py --synthetic minjerk --out results/ultra-mocap/synthetic_minjerk > results/ultra-mocap/synthetic_minjerk.log 2>&1
$P -I $S/ultra_mocap_onset.py --synthetic cd --out results/ultra-mocap/synthetic_cd > results/ultra-mocap/synthetic_cd.log 2>&1
$P -I $S/make_synthetic_npz.py results/ultra-mocap/synthetic_npz_in > /dev/null 2>&1
$P -I $S/ultra_mocap_onset.py --data results/ultra-mocap/synthetic_npz_in --out results/ultra-mocap/synthetic_npz_loader > results/ultra-mocap/synthetic_npz_loader.log 2>&1
$P -I $S/synthetic_truth_check.py > results/ultra-mocap/synthetic_truth_check.txt
echo ALLDONE > $T/ALLDONE
