#!/bin/bash
export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1
cd /workspace/fc_check/powersim_r1
# seeds (tag) 777 for power, 778 for false-pass (independent of power runs; EB paired)
for R in 10 20 30 40 80; do python3 fc_sim.py $R 16 250 778 15 raw/fp_r${R}.npz smooth 8 68.67 || echo FAIL fp $R; done
for R in 10 20; do python3 fc_sim.py $R 48 200 777 15 raw/pw48_r${R}.npz smooth 8 74.67 || echo FAIL pw48 $R; done
for R in 30 40 80; do python3 fc_sim.py $R 16 250 777 15 raw/pw16_r${R}.npz smooth 8 74.67 || echo FAIL pw16 $R; done
for R in 10 20; do python3 fc_sim.py $R 16 150 779 5 raw/fp_snr5_r${R}.npz smooth 8 68.67 || echo FAIL snr5 $R; done
for R in 10 20; do python3 fc_sim.py $R 16 150 780 15 raw/fp_seedB_r${R}.npz smooth 8 68.67 || echo FAIL seedB $R; done
echo ALLDONE
