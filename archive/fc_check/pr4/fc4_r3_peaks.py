"""FC r3: envelope peak / threshold (baseline-removed) between hold and commit for isolated 20 ms-rise bursts,
with confirmation forced (short_burst_peak=0). Own generator; one default_rng(1) stream per cell (FC choice) and
also default_rng([1,snr,ms]). 60 trials. Usage: <tree> <out.json>. Factor-independence check: also run at 1.5/1.6."""
import sys, os, json, numpy as np
from multiprocessing import Pool
TREE, OUT = sys.argv[1], sys.argv[2]
sys.path.insert(0, os.path.join(TREE, "src"))
from emg_onset_lead import detect as D
FE = 2000.
def cell(a):
    snr, dur, mode, fac = a
    rec = []
    orig = D.EmgOnsetDetector._confirm
    def conf(self, commit_idx):
        sig = self._signed_history(); base_n = round(self.params.baseline_s*self.fs); rel = commit_idx-base_n
        if 0 <= rel < sig.size:
            seg = sig[self._pending-base_n:rel+1]
            rec.append(float(seg.max())/self._thr if seg.size else float('nan'))
        return orig(self, commit_idx)
    D.EmgOnsetDetector._confirm = conf
    rng = np.random.default_rng(1) if mode == "rng1" else np.random.default_rng([1, int(snr), int(round(dur*1e3))])
    P = D.EmgParams(short_burst_peak=fac); peaks = []; det = 0
    for _ in range(60):
        ton = rng.uniform(1.5, 2.5); t = np.arange(int(4*FE))/FE
        amp = 1+(snr-1)*np.clip((t-ton)/0.02, 0, 1); amp = np.where(t >= ton+dur, 1.0, amp)
        rec.clear(); r = D.EmgOnsetDetector.run(amp*rng.normal(0, 1, t.size), FE, P, chunk=100)
        ok = r.onset_s is not None and abs(r.onset_s-ton) < 0.2; det += ok
        # peak of the confirm call that produced the kept onset (last call) if any
        if ok and rec: peaks.append(rec[-1])
    return dict(snr=snr, dur=dur, mode=mode, fac=fac, det=det, n_peaks=len(peaks),
                min=float(np.min(peaks)) if peaks else None, med=float(np.median(peaks)) if peaks else None)
if __name__ == "__main__":
    jobs = [(s, d, m, f) for s in (3., 5., 15., 30.) for d in (0.04, 0.06, 0.08) for m in ("rng1", "split") for f in (0.0, 1.5, 1.6)]
    with Pool(8) as p: out = p.map(cell, jobs)
    json.dump(out, open(OUT, "w"), indent=0)
    for o in out:
        if o["fac"] == 0.0: print(o)
