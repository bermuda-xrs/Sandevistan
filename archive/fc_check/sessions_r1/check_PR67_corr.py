"""FC: is corr(subject, session j) at the fixed seeding consistent with 0? Own generator (spawn keys as in 524059c)."""
import numpy as np; from scipy import stats
from numpy.random import SeedSequence, default_rng
for nseed in (40, 400):
    so = np.array([default_rng(SeedSequence(k, spawn_key=(s, 0))).normal() for k in range(nseed) for s in range(16)])
    se = np.array([[default_rng(SeedSequence(k, spawn_key=(s, 1 + j, 0))).normal() for j in range(3)] for k in range(nseed) for s in range(16)])
    for j in range(3):
        r, p = stats.pearsonr(so, se[:, j])
        print(f"seeds 0..{nseed-1} n={so.size} corr(subj, sess{j}) {r:+.3f} p={p:.3f}")
    ps = [stats.pearsonr(so, se[:, j])[1] for j in range(3)]
    print(f"   Holm-min p over 3: {min(1, 3*min(ps)):.3f}")
