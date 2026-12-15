"""Write repo MinJerkSource trials (13x1x10, true lead 80 ms, seed 18) as npz files in the
--data format of ultra_mocap_onset.py, to test that loader. All outputs SYNTHETIC.
usage: python -I make_synthetic_npz.py OUTDIR"""
import os, sys
import numpy as np
sys.path.insert(0, "/workspace/claude_sessions/18_datasets-drift-onset/repo-main/src")
from emg_onset_lead.sources import MinJerkSource
out = sys.argv[1]; os.makedirs(out, exist_ok=True)
for t in MinJerkSource(n_subjects=13, n_sessions=1, n_trials=10, true_lead_ms=80.0, seed=18):
    np.savez(os.path.join(out, f"{t.subject_id}_{t.session_id}_{t.trial_id}.npz"), emg=t.emg, angle=t.angle_or_imu,
             fs_emg=t.fs_emg, fs_angle=t.fs_imu, subject=t.subject_id, session=t.session_id, trial=t.trial_id)
