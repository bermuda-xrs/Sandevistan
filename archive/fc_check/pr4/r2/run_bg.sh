cd /workspace/fc_check/pr4
while ! grep -q "done shortburst" r2/harness.log; do sleep 5; done
python3 fc4_r2_bursts.py /tmp/fc_pr4_r2 r2/raw/bursts_r2.json
python3 fc4_r2_bursts.py /tmp/fc_pr4_base r2/raw/bursts_base.json
python3 fc4_r2_noise.py /tmp/fc_pr4_r2 1.0 250 1 r2/raw/noise_l100_s1.json
python3 fc4_r2_noise.py /tmp/fc_pr4_r2 1.0 250 2 r2/raw/noise_l100_s2.json
python3 fc4_r2_noise.py /tmp/fc_pr4_r2 1.1 100 3 r2/raw/noise_l110_s3.json
python3 fc4_r2_noise.py /tmp/fc_pr4_r2 1.2 50 4 r2/raw/noise_l120_s4.json
python3 fc4_burst2.py /tmp/fc_pr4_r2 > r2/analysis_burst2.txt
python3 fc4_burst3.py /tmp/fc_pr4_r2 > r2/analysis_burst3.txt
python3 fc4_study.py /tmp/fc_pr4_r2 74.67 10,40,80,150 40 r2/raw/study_head.json
echo ALLDONE
