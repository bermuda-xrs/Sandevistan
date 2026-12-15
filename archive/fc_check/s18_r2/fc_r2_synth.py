import sys; sys.dont_write_bytecode = True
"""FC r2 independent: SYNTHETIC onset table (report section B) using repo sources/Harness unchanged, own stats code."""
import sys, numpy as np
sys.path.insert(0, "/workspace/claude_sessions/18_datasets-drift-onset/repo-main/src")
from emg_onset_lead.harness import Harness
from emg_onset_lead.latency import LatencyConfig
from emg_onset_lead.sources import MinJerkSource, SyntheticSource
lat = LatencyConfig(); gate = lat.required_ms("total"); print("gate", gate)
for cls in (MinJerkSource, SyntheticSource):
    src = cls(n_subjects=13, n_sessions=1, n_trials=10, true_lead_ms=80.0, seed=18)
    res = Harness.run(src, lat)
    lead = np.array([r.lead_ms for r in res]); tl = np.array([r.true_lead_ms for r in res]); ok = np.isfinite(lead)
    q = np.percentile(lead[ok], [5, 25, 50, 75, 95])
    print(cls.__name__, "n valid/total", ok.sum(), len(res), "median %.2f IQR %.2f p5 %.2f p95 %.2f share>=gate %.3f" % (q[2], q[3]-q[1], q[0], q[4], np.mean(lead[ok] >= gate)),
          "err mean %.2f" % np.mean(lead[ok]-tl[ok]), "| realised true lead mean %.2f median %.2f min %.2f max %.2f" % (tl.mean(), np.median(tl), tl.min(), tl.max()))
    # subject-cluster bootstrap CI of median (own seed; compare to report CI)
    subj = np.array([r.subject_id for r in res]); us = np.unique(subj); rng = np.random.default_rng(1); meds = []
    for _ in range(2000):
        pick = rng.choice(us, len(us)); v = np.concatenate([lead[(subj == s) & ok] for s in pick]); meds.append(np.median(v))
    print("  cluster bootstrap 95%% CI median (own seed) %.2f-%.2f" % tuple(np.percentile(meds, [2.5, 97.5])))
