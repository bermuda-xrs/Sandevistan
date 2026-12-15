"""Why the 96 EMG trials are missed (SYNTHETIC). Output: out/miss_cause.txt"""
import glob, sys
import numpy as np
D = "/workspace/fc_check/sessions_r1/src_S3/author"
sys.path.insert(0, D + "/frozen/scripts")
import ml_ramp_row12_sim as sim
from emg_onset_lead.detect import BaselineRest
fit, ids = (np.concatenate([np.load(f)[k] for f in sorted(glob.glob(D + "/out/raw/raw_*.npz"))]) for k in ("fit", "studies"))
m = np.isnan(fit[..., 0])
print("missed mask identical in all 20 cells:", bool(all(np.array_equal(m[:, 0], m[:, c]) for c in range(20))))
idx = np.argwhere(m[:, 0]); rest = 0
for s, i, j, k in idx:
    d = sim.rng_at(ids[s], i, 1 + j, 1 + k, 1).normal(0, 1, sim.N)
    f = sim.stream_filter(sim.LP, np.abs(sim.stream_filter(sim.BP, d[None])))[0]
    rest += not BaselineRest.at_rest(f, sim.FS, sim.EP.settle_s, sim.EP.baseline_s, sim.EP.rest_ratio)
print("missed trials:", len(idx), "| rejected by the unchanged 1.0 s / 12-SD baseline rest check:", rest)
