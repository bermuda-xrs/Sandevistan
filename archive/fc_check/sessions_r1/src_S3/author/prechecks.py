"""Saved versions of the pre-run checks (SYNTHETIC). Output: out/prechecks.txt"""
import glob, importlib.util, sys
import numpy as np
D = "/workspace/fc_check/sessions_r1/src_S3/author"
sys.path.insert(0, D + "/frozen/scripts")
import ml_ramp_row12_sim as sim
from ml_ramp_onset import MlRamp
sp = importlib.util.spec_from_file_location("ref", "/workspace/sv-powersim/scripts/row12_power_sim.py")
ref = importlib.util.module_from_spec(sp); sp.loader.exec_module(ref)
a, b = sim.draw_design(0), ref.draw_design(0, 16)
print("design draws identical to row12_power_sim.py, study 0:", all(np.array_equal(a[k], b[k]) for k in a))
off = ref.offsets(b); mx = 0
for k in range(48):
    i, j, t = k % 16, k % 3, k % 10
    ton, L = b["ton"][i, j, t], 74.67 + off[i, j, t]
    r = (ref.detect_imu(ref.angle_signal(0, i, j, t, ton, L)).onset_s - (ton + L / 1e3)) * 1e3
    mx = max(mx, abs(r - sim.imu_error_ms(sim.rng_at(0, i, 1 + j, 1 + t, 2).normal(0, .3, 600), ton + L / 1e3)))
print("max |IMU error difference| vs row12_power_sim.py, 48 trials (ms):", mx)
bad = n = 0
for k in range(24):
    i, j, t = k % 16, k % 3, k % 10
    x = sim.emg_rows(sim.rng_at(0, i, 1 + j, 1 + t, 1).normal(0, 1, sim.N), a["ton"][i, j, t], a["gain"][i, j])
    f = sim.stream_filter(sim.LP, np.abs(sim.stream_filter(sim.BP, x)))
    for q, tr in enumerate(sim.triggers(x, None, f)):
        n += 1; bad += tr != sim.slow_trigger(x[q])
print("batch trigger vs EmgOnsetDetector mismatches:", bad, "of", n)
imu = np.concatenate([np.load(f)["imu"] for f in sorted(glob.glob(D + "/out/raw/raw_*.npz"))])
big = imu[np.abs(imu) > 100]
print("IMU errors beyond 100 ms:", big.size, "of", imu.size, "| negative (early):", int((big < 0).sum()), "| range %.0f..%.0f ms" % (big.min(), big.max()))
rng, fs, m = np.random.default_rng(1), 2000.0, 1000
t = np.arange(m) / fs; M = MlRamp(fs, m)
for R in (.01, .04, .08):
    for G in (3, 5):
        z = rng.normal(size=(400, m)) * (1 + (G - 1) * np.clip((t - .35) / R, 0, 1))
        t0, Rh, Gh, _ = M.fit(z); e = (t0 + .1 * Rh - .35 - .1 * R) * 1e3
        print("linear ramp, rise %d ms, gain %d: P=0.10 crossing error %+.2f ms, SD %.2f ms (400 fits)" % (R * 1e3, G, e.mean(), e.std()))
