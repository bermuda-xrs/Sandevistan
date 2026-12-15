"""FC r2: independent re-estimate of the in-family lead bias and guard band (SyntheticSource 16x3x10, 40 ms
smoothstep, seeds 0-5) with FC's own estimator (own nested-ANOVA code, not scripts/bias_guard_band.py).
Usage: <tree> <out.json>"""
import sys, os, json, numpy as np
from multiprocessing import Pool
from scipy import stats
import pint
TREE, OUT = sys.argv[1], sys.argv[2]
sys.path.insert(0, os.path.join(TREE, "src"))
from emg_onset_lead.sources import SyntheticSource
from emg_onset_lead.harness import Harness
def one(seed):
    res = Harness.run(SyntheticSource(n_subjects=16, n_sessions=3, n_trials=10, seed=seed))
    return [(r.subject_id, r.session_id, r.lead_ms - r.true_lead_ms) for r in res]
def comps(rows):
    import collections
    d = collections.defaultdict(lambda: collections.defaultdict(list)); miss = 0
    for s, ss, e in rows:
        if np.isfinite(e): d[s][ss].append(e)
        else: miss += 1
    S = sorted(d); a = len(S); b = 3
    sess_means = {(s, k): np.mean(v) for s in S for k, v in d[s].items()}
    subj = np.array([np.mean([sess_means[(s, k)] for k in d[s]]) for s in S])
    # balanced nested ANOVA (n per session = 10 when no misses)
    n = stats.hmean([len(v) for s in S for v in d[s].values()])
    within = np.concatenate([np.array(v) - sess_means[(s, k)] for s in S for k, v in d[s].items()])
    N = sum(len(v) for s in S for v in d[s].values())
    msE = (within**2).sum() / (N - a*b)
    msB = n * sum((sess_means[(s, k)] - subj[i])**2 for i, s in enumerate(S) for k in d[s]) / (a*(b-1))
    msA = n*b*((subj - subj.mean())**2).sum() / (a-1)
    vE, vB, vA = msE, max((msB-msE)/n, 0), max((msA-msB)/(n*b), 0)
    u = subj.std(ddof=1)/np.sqrt(a)
    return dict(bias=float(subj.mean()), u=float(u), sd_subj=vA**.5, sd_sess=vB**.5, sd_trial=vE**.5, miss=miss,
                u_new=float(np.sqrt(vA + vB/b + vE/(b*n) + u**2)), sd_subj_means=float(subj.std(ddof=1)))
if __name__ == "__main__":
    with Pool(6) as p: R = p.map(one, range(6))
    C = [comps(r) for r in R]; bias = np.array([c["bias"] for c in C]); us = np.array([c["u"] for c in C]); un = np.array([c["u_new"] for c in C])
    h = stats.t.ppf(.975, 5)*bias.std(ddof=1)/np.sqrt(6)
    ureg = pint.UnitRegistry(); ms = ureg.ms; gate = 18.67*ms + 50*ms
    out = dict(per_seed=C, bias_mean=bias.mean(), bias_sd=bias.std(ddof=1), ci=[bias.mean()-h, bias.mean()+h], u_mean=us.mean(), u_range=[us.min(), us.max()], u_new_mean=un.mean(),
               gates_u={k: (gate + k*us.mean()*ms).m for k in (1, 2, 3)}, gates_unew={k: (gate + k*un.mean()*ms).m for k in (1, 2, 3)},
               pooled_trial_sd=float(np.std([e for r in R for _, _, e in r if np.isfinite(e)], ddof=1)))
    json.dump(out, open(OUT, "w"), indent=1, default=float); print(json.dumps(out, indent=1, default=float))
