"""Addendum to check_pr1.py: Seren's points 2, 3, 4, 5, 6 on Sandevistan PR #1."""
import csv, numpy as np
from dataclasses import replace
from emg_onset_lead.sources import SyntheticSource
from emg_onset_lead.harness import Harness
from emg_onset_lead.stats import LeadStats
from emg_onset_lead.detect import EmgOnsetDetector, ImuOnsetDetector, _StreamDetector

# P2: drop 60% of trials (mark lead NaN) -> does PASS still come out?
res = Harness.run(SyntheticSource(true_lead_ms=100, seed=3))
rng = np.random.default_rng(0)
hit = [replace(r, lead_ms=float("nan")) if rng.random() < 0.6 else r for r in res]
s = LeadStats.summarize(hit, n_boot=200)
print("P2 missed", s["pooled"]["n_missed"], "of", len(hit), "-> pass", s["pass"])
# P3: 2 subjects x 1 session -> PASS allowed?
s = LeadStats.summarize(Harness.run(SyntheticSource(n_subjects=2, n_sessions=1, true_lead_ms=100, seed=3)), n_boot=200)
print("P3 shape", s["study"]["actual"], "matches", s["study"]["matches_planned_shape"], "-> pass", s["pass"])
# P4: back-dated lead vs confirmation-time lead on the author's demo CSV
rows = list(csv.DictReader(open("out/trials.csv")))
d = np.array([float(r["detect_lead_ms"]) - float(r["lead_ms"]) for r in rows])
emg_conf = []
for t in list(SyntheticSource(n_subjects=2, n_sessions=1, n_trials=10, seed=0)):
    e = EmgOnsetDetector.run(t.emg, t.fs_emg); emg_conf.append((e.detected_s - e.onset_s) * 1e3)
print("P4 detect_lead - lead mean %.2f ms; EMG confirm minus back-dated onset mean %.2f ms (min %.2f, max %.2f)"
      % (d.mean(), np.mean(emg_conf), np.min(emg_conf), np.max(emg_conf)))
# P5: how often the slope<=0 fallback fires (count calls)
n_fb = {"n": 0, "calls": 0}; orig = _StreamDetector._backdate
def wrap(self, w, c):
    n_fb["calls"] += 1; z = w / (self._thr / self.params.k)
    if z.size < 3 or np.polyfit(np.arange(z.size), z, 1)[0] <= 0: n_fb["n"] += 1
    return orig(self, w, c)
_StreamDetector._backdate = wrap
Harness.run(SyntheticSource(seed=0)); _StreamDetector._backdate = orig
print("P5 fallback fired", n_fb["n"], "of", n_fb["calls"])
# P6: movement starting inside the 1.0 s baseline
base = SyntheticSource(n_subjects=1, n_sessions=1, n_trials=1, seed=0)
t = next(iter(base)); fs = t.fs_imu; ti = np.arange(t.angle_or_imu.size) / fs
for t_move in (1.5, 0.9, 0.6):
    dd = np.clip(ti - t_move, 0, None); ang = 20 + 60 * (1 - (1 + dd / .12) * np.exp(-dd / .12))
    ang = ang + np.random.default_rng(1).normal(0, .3, ti.size)
    r = ImuOnsetDetector.run(ang, fs)
    print("P6 true move %.2f s -> detected onset %s" % (t_move, None if r.onset_s is None else round(r.onset_s, 3)))
s = LeadStats.summarize(Harness.run(SyntheticSource(n_subjects=3, n_sessions=1, n_trials=5, true_lead_ms=120, seed=3)), n_boot=200)
print("P3b shape", s["study"]["actual"], "matches", s["study"]["matches_planned_shape"], "-> pass", s["pass"])
