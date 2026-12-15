"""FC diagnostic for S3 (run AFTER check_S3.py). System under test = author's frozen b175d36 pipeline,
imported read-only from the FC scratch copy. Question: does the early bias come from the burst shape
(author's claim) or from the band-pass + whitener + energy-delay pipeline? Test: run the author's full
EMG path (sim.emg_fit: repo trigger, band-pass, AR whitener, MlRamp, delay subtraction) on a LINEAR ramp,
where the model is exact, and on the two report shapes; and run author MlRamp on unfiltered white noise."""
import sys, numpy as np
from multiprocessing import Pool
S = "/workspace/fc_check/sessions_r1/src_S3/author/frozen"
sys.path[:0] = [S + "/scripts", S + "/src"]
import ml_ramp_row12_sim as sim
from ml_ramp_onset import MlRamp
P10 = 0.10
def burst(shape, t, t0, R):
    if shape == "lin": return np.clip((t - t0) / R, 0, 1)
    return sim.burst(shape, t, t0, R)
def qc(shape): return 0.10 if shape == "lin" else sim.q_cross(shape, P10)
def job(a):
    shape, r, snr, seed, m = a; g = np.random.default_rng(seed); R = r / 1e3; out_full, out_raw = [], []
    M = MlRamp(sim.FS, 1000)
    for _ in range(m):
        ton = g.uniform(1.5, 2.5); noise = g.normal(0, 1, sim.N)
        start = ton - qc(shape) * R
        x = (1 + (snr - 1) * burst(shape, sim.TE, start, R)) * noise
        est = sim.emg_fit(x[None])[0]
        out_full.append((est[0] + P10 * est[1] - ton) * 1e3 if np.isfinite(est[0]) else np.nan)
        # author MlRamp on the UNFILTERED signal, fixed 0.5 s window with the crossing at 0.35 s, no delay
        i0 = int(round((ton - 0.35) * sim.FS)); z = x[i0:i0 + 1000]
        t0, Rh, Gh, _ = M.fit(z[None]); out_raw.append(((t0[0] + P10 * Rh[0]) - (ton - i0 / sim.FS)) * 1e3)
    return shape, r, snr, out_full, out_raw
if __name__ == "__main__":
    cells = [(s, r, q) for s in ("lin", "exp", "smooth") for r in (10, 40, 80) for q in (3, 5)]
    jobs = [(s, r, q, 900 + 31 * i + j, 100) for i, (s, r, q) in enumerate(cells) for j in range(4)]
    with Pool(6) as p: res = p.map(job, jobs)
    agg = {}
    for s, r, q, f, w in res:
        a = agg.setdefault((s, r, q), ([], [])); a[0].extend(f); a[1].extend(w)
    print("400 trials/cell, gain fixed at SNR, white N(0,1) noise x envelope, author code")
    print("cell | author FULL pipeline 10%-crossing error mean ± SE (ms) | author MlRamp on unfiltered signal, mean ± SE")
    for k in cells:
        f = np.array(agg[k][0]); f = f[np.isfinite(f)]; w = np.array(agg[k][1])
        print(f"{k[0]:6s} {k[1]:2d} SNR {k[2]} | {f.mean():+.2f} ± {f.std(ddof=1)/np.sqrt(f.size):.2f} (n={f.size}) | {w.mean():+.2f} ± {w.std(ddof=1)/np.sqrt(w.size):.2f}")
