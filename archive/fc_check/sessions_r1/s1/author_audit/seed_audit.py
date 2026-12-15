"""SYNTHETIC. Addendum (5): does merged 504c035 code use trailing-zero seed lists, and do the PR #4
test bounds depend on between-subject spread? Scratch only (no repo change).
Variants of SyntheticSource (src unchanged; subclasses here):
  buggy   = SyntheticSource as merged (session 0 offset = 0.75 x subject offset)
  offfix  = identical draws except subject/session OFFSETS come from independent spawn-key streams
            (gain, trial jitter, onset, EMG and angle noise are bit-identical to buggy)
  fullfix = every stream from a spawn-key tree (no shared draws with buggy)
Usage: python3 -E -P seed_audit.py <tree>"""
import sys, os, json, numpy as np
TREE = sys.argv[1]; sys.path.insert(0, os.path.join(TREE, "src"))
from emg_onset_lead import Harness, LatencyConfig, LeadStats, SyntheticSource

def ss(seed, *key): return np.random.default_rng(np.random.SeedSequence(seed, spawn_key=key))

class OffFix(SyntheticSource):
    def __iter__(self):
        for s in range(self.n_subjects):
            subj_off = ss(self.seed, s, 0).normal(0, self.subject_sd_ms)
            for k in range(self.n_sessions):
                rng_s = np.random.default_rng([self.seed, s, k])
                rng_s.normal(0, self.session_sd_ms)          # consume, keep gain draw identical
                gain = rng_s.uniform(0.7, 1.3)
                sess_off = ss(self.seed, s, 1 + k, 0).normal(0, self.session_sd_ms)
                for t in range(self.n_trials):
                    yield self._trial(np.random.default_rng([self.seed, s, k, t + 1]), s, k, t,
                                      subj_off + sess_off, gain)

class FullFix(SyntheticSource):
    def __iter__(self):
        for s in range(self.n_subjects):
            subj_off = ss(self.seed, s, 0).normal(0, self.subject_sd_ms)
            for k in range(self.n_sessions):
                rng_s = ss(self.seed, s, 1 + k, 0)
                sess_off = rng_s.normal(0, self.session_sd_ms); gain = rng_s.uniform(0.7, 1.3)
                for t in range(self.n_trials):
                    yield self._trial(ss(self.seed, s, 1 + k, 1 + t), s, k, t, subj_off + sess_off, gain)

V = {"buggy": SyntheticSource, "offfix": OffFix, "fullfix": FullFix}
out = {}
# (a) offsets: realised structure of each variant (no signals needed: read meta of a cheap source)
for name, cls in V.items():
    so, se0, sm = [], [], []
    for seed in range(40):
        src = cls(n_subjects=16, n_sessions=3, n_trials=10, seed=seed, duration_s=0.01, fs_emg=200, fs_imu=150)
        lead = {}
        for tr in src: lead.setdefault(tr.subject_id, []).append(tr.meta["true_lead_ms"] - 80.0)
        sm += [np.mean(v) for v in lead.values()]
    # subject / session-0 offsets directly
    for seed in range(40):
        for s in range(16):
            a = np.random.default_rng([seed, s]).normal(0, 8) if name == "buggy" else ss(seed, s, 0).normal(0, 8)
            b = (np.random.default_rng([seed, s, 0]).normal(0, 6) if name == "buggy"
                 else ss(seed, s, 1, 0).normal(0, 6))
            so.append(a); se0.append(b)
    out[f"{name}_offsets"] = dict(corr_subj_sess0=float(np.corrcoef(so, se0)[0, 1]),
                                  ratio_sess0_over_subj=float(np.median(np.array(se0) / np.array(so))),
                                  sd_subject_mean_true_lead=float(np.std(sm, ddof=1)), n_subjects=len(sm))
print(json.dumps({k: v for k, v in out.items()}, indent=1), flush=True)
# (b) test_recovers_known_lead: 8x3x5 trials, seeds 0-5; bound |mean| < 6 per seed and pooled in (-6,-1.5)
for name, cls in V.items():
    means, pooled = [], []
    for seed in range(6):
        res = Harness.run(cls(n_subjects=8, n_sessions=3, n_trials=5, seed=seed))
        e = np.array([r.lead_ms - r.true_lead_ms for r in res]); means.append(float(e.mean())); pooled += e.tolist()
    out[f"{name}_lead_err"] = dict(seed_means=[round(m, 3) for m in means], pooled_mean=float(np.mean(pooled)),
                                   pass_bound=bool(all(abs(m) < 6 for m in means) and -6 < np.mean(pooled) < -1.5))
    print(name, "lead_err", out[f"{name}_lead_err"], flush=True)
# (c) test_triggered_mode: 4x2x5 seed 0; mean 47.0 +/- 1.5, min > 40
for name, cls in V.items():
    d = LeadStats.summarize(Harness.run(cls(n_subjects=4, n_sessions=2, n_trials=5, seed=0)), LatencyConfig(),
                            n_boot=30)["confirmation_delay_ms"]
    out[f"{name}_delay"] = dict(mean=d["mean"], min=d["min"], max=d["max"],
                                pass_bound=bool(abs(d["mean"] - 47.0) <= 1.5 and d["min"] > 40))
    print(name, "delay", out[f"{name}_delay"], flush=True)
# (d) test_emg_grid stream keys: any collision among reduced keys?
def red(k):
    k = list(k)
    while len(k) > 1 and k[-1] == 0: k.pop()
    return tuple(k)
keys = [(1, r, s) for r in range(6) for s in range(6)] + [(1, 99, r, s) for r in range(6) for s in range(6)]
states = {tuple(np.random.SeedSequence(list(k)).generate_state(4)) for k in keys}
out["grid_keys"] = dict(n_keys=len(keys), n_distinct_states=len(states), n_with_trailing_zero=sum(red(k) != k for k in keys))
print("grid", out["grid_keys"], flush=True)
json.dump(out, open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "seed_audit.json"), "w"), indent=1)
print("AUDITDONE")
