"""FC r2: pure-noise false triggers. Long white-noise streams (baseline 1 s at SD 1, then SD = level),
streamed through EmgOnsetDetector whose commit check is instrumented: every trigger that meets the hold is
logged with (above threshold at commit?, peak/threshold since the hold) and then ALWAYS rejected so the
scan continues. Accepted-at-factor-f = above_at_commit or peak >= f. Usage: <tree> <level> <hours> <seed> <out>"""
import sys, os, json, numpy as np
from multiprocessing import Pool
TREE, LEVEL, HOURS, SEED, OUT = sys.argv[1], float(sys.argv[2]), float(sys.argv[3]), int(sys.argv[4]), sys.argv[5]
sys.path.insert(0, os.path.join(TREE, "src"))
from emg_onset_lead.detect import EmgOnsetDetector, EmgParams
FE = 2000.; SEG_S = 600.0  # 10-minute streams
class Logged(EmgOnsetDetector):
    def __init__(s, *a, **k):
        super().__init__(*a, **k); s.log = []
    def _confirm(s, commit_idx):
        sig = s._signed_history(); base_n = round(s.params.baseline_s*s.fs); rel = commit_idx-base_n
        if 0 <= rel < sig.size:
            seg = sig[s._pending-base_n:rel+1]
            s.log.append((bool(sig[rel] > s._thr), float(seg.max()/s._thr)))
        return False
def stream(k):
    rng = np.random.default_rng([SEED, k]); n = int(SEG_S*FE)
    x = rng.normal(0, 1, n); x[int(FE):] *= LEVEL
    d = Logged(FE, EmgParams())
    for i in range(0, n, 2000): d.process(x[i:i+2000])
    return d.log
if __name__ == "__main__":
    nseg = int(round(HOURS*3600/SEG_S))
    with Pool(8) as p: logs = p.map(stream, range(nseg))
    json.dump(dict(level=LEVEL, seed=SEED, hours_scanned=nseg*(SEG_S-1)/3600, logs=logs), open(OUT, "w")); print("done", nseg)
