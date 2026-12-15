"""SYNTHETIC. README (3cbc1d7, lines 56-57): '150 ms / SNR 3 per-trial SD is 24 ms without the wait and 14 ms with it
(200 trials)'. FC v1 sweep: refine_s=0 -> SD 13.39 (bias +37.10). Reconcile: which estimator runs at 'no wait'?"""
import sys, numpy as np
sys.path[:0] = ['/workspace/fc_check/sessions_r1/src_S5/repo_3cbc1d7/src', '/workspace/fc_check/sessions_r1/src_S5/repo/tests']
from emg_onset_lead import EmgOnsetDetector, EmgParams, ImuOnsetDetector
from fc_synthetic import fc_trial
FS = 2000.0
def run(gen, rf, n=200):
    e, lead = [], []
    for i in range(n):
        rng = np.random.default_rng([gen, 150, 3, i])
        t_on, tm, emg, ang, fe, fi = fc_trial(rng, 75.0, 0.15, 3.0)
        r = EmgOnsetDetector.run(emg, FS, EmgParams(refine_s=rf), chunk=100)
        if r.onset_s is None: continue
        e.append((r.onset_s - t_on) * 1e3)
        im = ImuOnsetDetector.run(ang, fi, chunk=max(1, round(0.05 * fi)))
        if im.onset_s is not None: lead.append((im.onset_s - r.onset_s) * 1e3 - 75.0)
    e, lead = np.array(e), np.array(lead)
    return e.size, e.mean(), e.std(ddof=1), lead.mean(), lead.std(ddof=1)
print('estimator at refine_s=0: line-fit fallback (detect.py: `if self._refine_n <= 0: self._finish(self._backdate(...))`)')
print('refine_s | estimator | n | onset err mean | onset err SD | lead err mean | lead err SD   (fc_trial 150 ms, SNR 3, 200 trials)')
for gen in (1, 2):
    for rf, lab in ((0.0, 'line fit at hold'), (0.0005, 'RampOnset, 1 sample after hold'), (0.01, 'RampOnset +10 ms'),
                    (0.025, 'RampOnset +25 ms'), (0.05, 'RampOnset +50 ms'), (0.1, 'RampOnset +100 ms (production)')):
        n, m, s, lm, ls = run(gen, rf)
        print(f'gen{gen} {rf:7.4f} | {lab:32s} | {n} | {m:+7.2f} | {s:6.2f} | {lm:+7.2f} | {ls:6.2f}')
