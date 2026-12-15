"""SYNTHETIC: harness lead error vs (fs_emg, fs_imu). Run with PYTHONPATH=<worktree>/src."""
import sys, numpy as np
from emg_onset_lead import Harness, SyntheticSource, MinJerkSource
for cls in (SyntheticSource, MinJerkSource):
    for fe, fi in [(2000.0, 150.0), (1000.0, 125.0), (2048.0, 125.0), (1000.0, 150.0), (2048.0, 150.0)]:
        errs, miss, n = [], 0, 0
        for seed in range(4):
            src = cls(n_subjects=4, n_sessions=3, n_trials=6, seed=seed, fs_emg=fe, fs_imu=fi)
            for r in Harness.run(src):
                n += 1
                if np.isfinite(r.lead_ms): errs.append(r.lead_ms - r.true_lead_ms)
                else: miss += 1
        e = np.array(errs)
        print(f"{cls.__name__:16s} fs_emg={fe:6g} fs_imu={fi:5g}: n={n} miss={miss} mean err {e.mean():+.2f} ms "
              f"SD {e.std(ddof=1):.2f} |max| {np.abs(e).max():.1f}", flush=True)
