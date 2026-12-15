# FC scope check: does merged 504c035 SyntheticSource carry the seed collision, and do PR#4 tests depend on it?
import sys, numpy as np
sys.path.insert(0, sys.argv[1] + "/src")
from emg_onset_lead import SyntheticSource, Harness, PLANNED_SHAPE
from emg_onset_lead.stats import LeadStats
src = SyntheticSource(n_subjects=400, n_sessions=3, n_trials=1, seed=0)
import inspect
subj = []; s0 = []
for s in range(400):
    a = np.random.default_rng([0, s]).normal(0, src.subject_sd_ms)
    subj.append(a)
print("collision [s,i]==[s,i,0]:", np.random.default_rng([0,5]).random()==np.random.default_rng([0,5,0]).random())
for tl in (62.0, 120.0):
    res = Harness.run(SyntheticSource(n_subjects=PLANNED_SHAPE[0], n_sessions=PLANNED_SHAPE[1], n_trials=4, seed=0, true_lead_ms=tl))
    s = LeadStats.summarize(res, n_boot=200)
    print(tl, "pass", s["pass"], "lb", round(s["pooled"]["lower_bound_ms"],3), "mean", round(s["pooled"].get("mean_lead_ms", float('nan')),3))
