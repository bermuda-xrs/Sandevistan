"""FC r2: isolated short-burst detection vs short_burst_peak factor. Own generator (20 ms linear rise to SNR,
back to 1 after dur). Usage: python3 fc4_r2_bursts.py <tree> <out.json>. Synthetic only."""
import sys, os, json, dataclasses, numpy as np
from multiprocessing import Pool
TREE, OUT = sys.argv[1], sys.argv[2]
sys.path.insert(0, os.path.join(TREE, "src"))
from emg_onset_lead.detect import EmgOnsetDetector, EmgParams
FE = 2000.
FACTORS = (1.4, 1.45, 1.5, 1.55, 1.6, 1.7)
HAS = "short_burst_peak" in {f.name for f in dataclasses.fields(EmgParams)}
def cell(a):
    dur, snr, seed, n = a
    rng = np.random.default_rng([seed, int(snr), int(round(dur*1e3)), 4242])
    res = {f: [] for f in (FACTORS if HAS else ("na",))}
    for _ in range(n):
        ton = rng.uniform(1.5, 2.5); t = np.arange(int(4*FE))/FE
        amp = 1 + (snr-1)*np.clip((t-ton)/0.02, 0, 1); amp = np.where(t >= ton+dur, 1.0, amp)
        x = amp*rng.normal(0, 1, t.size)
        for f in res:
            p = EmgParams(short_burst_peak=f) if HAS else EmgParams()
            r = EmgOnsetDetector.run(x, FE, p, chunk=100)
            res[f].append(None if r.onset_s is None else (r.onset_s-ton)*1e3)
    return dict(dur=dur, snr=snr, seed=seed, res={str(k): v for k, v in res.items()})
if __name__ == "__main__":
    jobs = [(d, s, sd, 150) for d in (0.04, 0.06, 0.08, 0.1) for s in (3., 5., 15.) for sd in (1, 2)]
    with Pool(8) as p: out = p.map(cell, jobs)
    json.dump(out, open(OUT, "w")); print("done")
