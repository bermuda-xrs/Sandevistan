cd /workspace/fc_check/pr4
while ! grep -q EXIT pytest_r3.txt 2>/dev/null; do sleep 5; done
for j in fc40 testgrid c150_seeds c150_big smooth shortburst; do python3 fc4_harness.py /tmp/fc_pr4_r3 $j r3/raw/${j}_head.json || echo FAIL $j; done
python3 fc4_r2_bursts.py /tmp/fc_pr4_r3 r3/raw/bursts_r3.json
python3 fc4_r3_testgen.py /tmp/fc_pr4_r3 default > r3/raw/testgen_r3.json
python3 fc4_r2_ebtable.py /tmp/fc_pr4_r3 > r3/analysis_ebtable.txt
python3 fc4_r2_noise.py /tmp/fc_pr4_r3 1.0 250 1 r3/raw/noise_l100_s1.json
python3 fc4_r2_noise.py /tmp/fc_pr4_r3 1.0 250 2 r3/raw/noise_l100_s2.json
python3 fc4_r2_noise.py /tmp/fc_pr4_r3 1.1 100 3 r3/raw/noise_l110_s3.json
python3 fc4_r2_noise.py /tmp/fc_pr4_r3 1.2 50 4 r3/raw/noise_l120_s4.json
python3 fc4_burst2.py /tmp/fc_pr4_r3 > r3/analysis_burst2.txt
python3 fc4_burst3.py /tmp/fc_pr4_r3 > r3/analysis_burst3.txt
python3 fc4_r2_bias.py /tmp/fc_pr4_r3 r3/bias_fc.json > /dev/null
python3 fc4_study.py /tmp/fc_pr4_r3 74.67 10,20,30,40,80,150 40 r3/raw/study_head.json
python3 fc4_study.py /tmp/fc_pr4_base 74.67 20,30 40 r3/raw/study_base_2030.json
echo ALLDONE
