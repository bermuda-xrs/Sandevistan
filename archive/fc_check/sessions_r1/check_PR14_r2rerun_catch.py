"""FC add-on: catch-time (arrest complete) readout errors, own code: argmax rule and W-sample speed-zero rule
(speed must first exceed 20 deg/s, as the doc's method), 17 bits, 15 kHz, PR #9 latency/skew, 200 trials per point."""
import numpy as np
main = open("/workspace/fc_check/sessions_r1/check_PR14_r2rerun.py").read()
exec(main.split("# ---------------------------------------------------------------- D.")[0])
def readout(tt, dd, tc, n, seed, sigma=0.0, W=15):
    rng = np.random.default_rng(np.random.SeedSequence(seed)); npts = int(round((TEND - TB0) * fs))
    ph = rng.uniform(0, 1 / fs, n); ts = TB0 + ph[:, None] + np.arange(npts)[None, :] / fs
    ang = -np.interp(ts - lat, tt, dd, left=0, right=dd[-1]) + (rng.normal(0, sigma, ts.shape) if sigma else 0)
    mt = rng.uniform(0, q, (n, 1)); v = np.floor((ang + mt) / q) * q
    tm = ts - rng.uniform(-skew_max, skew_max, n)[:, None]
    dm = np.floor(mt / q) * q - v if not sigma else (v * ((tm >= -0.05) & (tm < 0))).sum(1, keepdims=True) / ((tm >= -0.05) & (tm < 0)).sum(1, keepdims=True) - v
    dp = np.where(tm >= 0, dm, -np.inf); pk = dp.max(1, keepdims=True)
    targ = tm[np.arange(n), np.argmax(dp >= pk, 1)]
    vel = (dm[:, W:] - dm[:, :-W]) * fs / W; tv = 0.5 * (tm[:, W:] + tm[:, :-W])
    moving = np.maximum.accumulate(vel, 1) > 20.0; stop = moving & (vel <= 0) & (tv > 0)
    tsz = np.where(stop.any(1), tv[np.arange(n), np.argmax(stop, 1)], np.nan)
    return (targ - tc) * 1e3, (tsz - tc) * 1e3
for Th in (15.0, 50.0):
    ton = brentq(lambda x: peak_of(x, Th) - 10.0, 0.05, 0.30, xtol=1e-12); tt, dd, tc, pk = traj(ton, Th)
    a0, s0 = readout(tt, dd, tc, 200, 1); a1, s1 = readout(tt, dd, tc, 200, 2, sigma=q)
    print(f"T_h {Th:.0f}: argmax err {a0.min():+.2f}..{a0.max():+.2f} ms; W15 speed-zero {np.nanmin(s0):+.2f}..{np.nanmax(s0):+.2f}; "
          f"1 count noise: argmax {a1.min():+.2f}..{a1.max():+.2f}, W15 {np.nanmin(s1):+.2f}..{np.nanmax(s1):+.2f}")
