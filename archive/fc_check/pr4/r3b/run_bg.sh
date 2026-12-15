cd /workspace/fc_check/pr4
T=/tmp/fc_pr4_r3b
(cd $T && PYTHONPATH=src python3 -m pytest -q -rxXs -p no:cacheprovider --durations=15 > /workspace/fc_check/pr4/pytest_r3b.txt 2>&1; echo EXIT $? >> /workspace/fc_check/pr4/pytest_r3b.txt)
for j in fc40 testgrid c150_seeds c150_big smooth shortburst; do python3 fc4_harness.py $T $j r3b/raw/${j}_head.json || echo FAIL $j; done
python3 fc4_r3_peaks.py $T r3b/raw/peaks.json > r3b/analysis_peaks.txt
python3 fc4_r2_bursts.py $T r3b/raw/bursts_r3.json
python3 fc4_r3_testgen.py $T default > r3b/raw/testgen_r3.json
python3 fc4_r2_ebtable.py $T > r3b/analysis_ebtable.txt
python3 fc4_r2_noise.py $T 1.0 250 1 r3b/raw/noise_l100_s1.json
python3 fc4_r2_noise.py $T 1.0 250 2 r3b/raw/noise_l100_s2.json
python3 fc4_r2_noise.py $T 1.1 100 3 r3b/raw/noise_l110_s3.json
python3 fc4_r2_noise.py $T 1.2 50 4 r3b/raw/noise_l120_s4.json
python3 fc4_burst2.py $T > r3b/analysis_burst2.txt
python3 fc4_burst3.py $T > r3b/analysis_burst3.txt
python3 fc4_r2_bias.py $T r3b/bias_fc.json > /dev/null
python3 fc4_study.py $T 74.67 10,20,30,40,80,150 40 r3b/raw/study_head.json
(cd $T && python3 scripts/bias_guard_band.py > /workspace/fc_check/pr4/r3b/author_bias.txt 2>&1)
echo ALLDONE
