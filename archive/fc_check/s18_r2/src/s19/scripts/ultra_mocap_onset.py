"""ULTRA-MoCap onset analysis (N1/N7): EMG onset vs measured elbow-angle onset, per trial.

Uses the repo detectors UNCHANGED (bermuda-xrs/Sandevistan src/emg_onset_lead: Harness,
EmgOnsetDetector/EmgParams, ImuOnsetDetector/ImuParams on the joint angle, LatencyConfig()).
lead_ms = angle onset - EMG onset (repo convention). Gate = LatencyConfig().required_ms("total")
= 68.67 ms, proportional mode (default). Nothing here changes a protected value.

Input modes
  --data DIR    one .npz per trial with keys: emg (1-D, e.g. biceps), angle (1-D elbow angle, deg),
                fs_emg, fs_angle, subject, session, trial. Producing these from the raw ULTRA-MoCap
                files needs a converter that is NOT written yet: the figshare article (28751156)
                could not be listed or downloaded from this box (HTTP 403 at the load balancer,
                see /workspace/datasets/ultra-mocap/DOWNLOAD_LOG.md). The repo detectors need
                >= 1.0 s of rest at the start of each trial (baseline); trials without it come out
                as baseline_rest_ok=False and count as misses.
  --synthetic {cd,minjerk}   repo SyntheticSource / MinJerkSource with 13 subjects (ULTRA-MoCap's
                subject count) x 1 session x N trials. Every number from this mode is SYNTHETIC
                and only checks that the pipeline runs and recovers a known lead.

Report: n, misses, median, IQR, percentiles, mean/SD, share of trials with lead >= gate, and a
subject-cluster bootstrap 95% CI of the median lead, all compared against 68.67 ms and labelled
as an ESTIMATE (not the PLAN.md pass/fail test, which needs 16x3 subject/session data).

usage: /workspace/venvs/py312/bin/python -I ultra_mocap_onset.py --synthetic minjerk --out DIR [--true-lead-ms 80]
       /workspace/venvs/py312/bin/python -I ultra_mocap_onset.py --data DIR --out DIR
"""
import argparse, glob, json, os, sys

import numpy as np

REPO_SRC = os.environ.get("SANDEVISTAN_SRC",
                          "/workspace/claude_sessions/18_datasets-drift-onset/repo-main/src")
sys.path.insert(0, REPO_SRC)
from emg_onset_lead.harness import Harness  # noqa: E402
from emg_onset_lead.latency import LatencyConfig  # noqa: E402
from emg_onset_lead.sources import MinJerkSource, SyntheticSource, Trial  # noqa: E402


class NpzDirSource:
    def __init__(self, d):
        self.files = sorted(glob.glob(os.path.join(d, "*.npz")))

    def __iter__(self):
        for f in self.files:
            z = np.load(f, allow_pickle=False)
            yield Trial(str(z["subject"]), str(z["session"]), str(z["trial"]), float(z["fs_emg"]),
                        np.asarray(z["emg"], float).ravel(), float(z["fs_angle"]),
                        np.asarray(z["angle"], float).ravel(), {})


def summarize(results, gate, seed=20261201):
    lead = np.array([r.lead_ms for r in results], float)
    subj = np.array([r.subject_id for r in results])
    ok = np.isfinite(lead)
    L, S = lead[ok], subj[ok]
    pct = [5, 10, 25, 50, 75, 90, 95]
    out = dict(n_trials=int(lead.size), n_valid=int(ok.sum()), n_missed=int((~ok).sum()),
               miss_fraction=float((~ok).mean()) if lead.size else float("nan"),
               n_subjects_valid=int(len(set(S))), gate_ms=gate)
    if L.size == 0:
        return out
    q = np.percentile(L, pct)
    out.update({f"p{p}": float(v) for p, v in zip(pct, q)})
    out.update(median=float(q[3]), iqr=float(q[4] - q[2]), mean=float(L.mean()),
               sd=float(L.std(ddof=1)) if L.size > 1 else float("nan"),
               frac_lead_ge_gate=float((L >= gate).mean()), median_minus_gate=float(q[3] - gate))
    # subject-cluster bootstrap of the pooled median
    rng = np.random.default_rng(np.random.SeedSequence(seed))
    us = np.unique(S); groups = [L[S == u] for u in us]
    meds = [np.median(np.concatenate([groups[i] for i in rng.integers(0, len(us), len(us))]))
            for _ in range(2000)]
    lo, hi = np.percentile(meds, [2.5, 97.5])
    out.update(median_ci95_cluster_boot=[float(lo), float(hi)],
               subject_medians={u: float(np.median(g)) for u, g in zip(us, groups)},
               estimate_note="ESTIMATE: pooled-trial median vs 68.67 ms; not the PLAN.md 16x3 gate test.")
    out["median_ci_lower_above_gate"] = bool(lo > gate)
    tl = np.array([r.true_lead_ms for r in results], float)
    if np.isfinite(tl[ok]).all():
        err = L - tl[ok]
        out["lead_error_vs_truth_ms"] = dict(mean=float(err.mean()), median=float(np.median(err)),
                                             sd=float(err.std(ddof=1)))
    return out


def main():
    ap = argparse.ArgumentParser()
    g = ap.add_mutually_exclusive_group(required=True)
    g.add_argument("--data")
    g.add_argument("--synthetic", choices=["cd", "minjerk"])
    ap.add_argument("--out", required=True)
    ap.add_argument("--true-lead-ms", type=float, default=80.0)
    ap.add_argument("--n-trials", type=int, default=10)
    ap.add_argument("--seed", type=int, default=18)
    a = ap.parse_args()
    os.makedirs(a.out, exist_ok=True)
    latency = LatencyConfig()  # defaults: 18.67 + 50 = 68.67 ms, proportional (triggered=False)
    gate = latency.required_ms("total")
    if a.data:
        src, label = NpzDirSource(a.data), "REAL (ULTRA-MoCap npz)"
    else:
        cls = MinJerkSource if a.synthetic == "minjerk" else SyntheticSource
        src = cls(n_subjects=13, n_sessions=1, n_trials=a.n_trials, true_lead_ms=a.true_lead_ms, seed=a.seed)
        label = f"SYNTHETIC ({cls.__name__}, 13x1x{a.n_trials}, true lead {a.true_lead_ms} ms, seed {a.seed})"
    res = Harness.run(src, latency)
    Harness.write_csv(res, os.path.join(a.out, "trials.csv"))
    s = summarize(res, gate)
    s["data_label"] = label
    s["latency_config"] = dict(imu_path_ms=latency.imu_path_ms, emg_extra_ms=latency.emg_extra_ms,
                               triggered=latency.triggered, total_ms=latency.total_ms)
    json.dump(s, open(os.path.join(a.out, "summary.json"), "w"), indent=1)
    print(json.dumps({k: v for k, v in s.items() if k != "subject_medians"}, indent=1))


if __name__ == "__main__":
    main()
