"""Shared rise-time estimators (used on REAL HS02 data and on SYNTHETIC calibration bursts).

Envelope: band-pass 20-450 Hz (Butterworth order 2, zero-phase) -> full-wave rectify ->
low-pass at cutoff fc (Butterworth order 2, zero-phase).  Same chain as FC's fc_sim.rise1090
(/workspace/fc_check/powersim_r1/REPORT_powersim_r1.md appendix), except that the plateau
("top") is the median over a short post-onset window instead of the last 1 s of a 4 s trial.
"""
import numpy as np
from numpy.lib.stride_tricks import sliding_window_view as swv
from scipy import signal
from scipy.optimize import brentq

_ss = lambda r, y: 3 * r * r - 2 * r**3 - y
FRAC_SMOOTH = brentq(_ss, 0, 1, args=(0.9,)) - brentq(_ss, 0, 1, args=(0.1,))  # 0.60840
FRAC_LIN = 0.8
FRAC_EXP = np.log(9.0)  # 10-90% span of 1-exp(-t/tau) is tau*ln 9
SHAPES = ("smoothstep", "exponential", "linear")


def bandpass(x, fs):
    sos = signal.butter(2, [20.0, min(450.0, 0.45 * fs)], btype="bandpass", fs=fs, output="sos")
    return signal.sosfiltfilt(sos, x)


def envelope(bp, fs, fc):
    return signal.sosfiltfilt(signal.butter(2, fc, btype="lowpass", fs=fs, output="sos"), np.abs(bp))


def coarse_onset(bp, fs, bwin, search_from, k=6.0, hold_s=0.03, fc=10.0):
    """First sample >= search_from where the fc-Hz envelope stays above mean+k*SD(baseline) for hold_s."""
    e = envelope(bp, fs, fc)
    b = e[bwin[0]:bwin[1]]
    thr = b.mean() + k * b.std(ddof=1)
    above = e > thr
    h = max(1, round(hold_s * fs))
    run = np.convolve(above.astype(int), np.ones(h, int), "valid") == h  # run[i]: above for i..i+h-1
    idx = np.nonzero(run[search_from:])[0]
    return None if idx.size == 0 else int(search_from + idx[0])


def rise1090(env, bwin, i_cross, fs, top_s=0.2, pre_s=0.1, lo_back_s=0.4):
    """10-90% rise (ms) of env: base = median over bwin, top = median over [i_cross, i_cross+top_s].
    90% point = first sample >= i_cross-pre_s with env >= hi; 10% point = last sample before it with
    env <= lo, not earlier than i_cross-lo_back_s.  Returns (rise_ms, i10, i90, base, top)."""
    base = float(np.median(env[bwin[0]:bwin[1]]))
    top = float(np.median(env[i_cross:i_cross + round(top_s * fs)]))
    if not top > base:
        return np.nan, None, None, base, top
    lo, hi = base + 0.1 * (top - base), base + 0.9 * (top - base)
    s0 = max(0, i_cross - round(pre_s * fs))
    a = np.nonzero(env[s0:] >= hi)[0]
    if a.size == 0:
        return np.nan, None, None, base, top
    j = s0 + int(a[0])
    l0 = max(0, i_cross - round(lo_back_s * fs))
    b = np.nonzero(env[l0:j] <= lo)[0]
    if b.size == 0:
        return np.nan, None, j, base, top
    i = l0 + int(b[-1])
    return (j - i) / fs * 1e3, i, j, base, top


def unit_shape(shape, u_s, span_s):
    """Normalised rise 0->1 vs time u_s (s) from onset, parametrised by its 10-90% span (s)."""
    u = np.asarray(u_s, float)
    if shape == "smoothstep":
        r = np.clip(u / (span_s / FRAC_SMOOTH), 0, 1); return r * r * (3 - 2 * r)
    if shape == "linear":
        return np.clip(u / (span_s / FRAC_LIN), 0, 1)
    if shape == "exponential":
        tau = span_s / FRAC_EXP; return np.where(u > 0, 1 - np.exp(-np.clip(u, 0, None) / tau), 0.0)
    raise ValueError(shape)


def fit_envelope(env, fs, fc, w0, w1, t0_lo, t0_hi, spans_s, filter_aware=True):
    """Least-squares fit env[w0:w1] ~ b + A * F(shape(t - t0; span)), A > 0, for each shape.
    F = the same zero-phase fc low-pass (filter-aware) or identity.  Grid over onset t0 (sample
    indices t0_lo..t0_hi) and 10-90% span; b, A solved linearly.  Returns {shape: dict}."""
    y = env[w0:w1].astype(float); L = y.size
    sos = signal.butter(2, fc, btype="lowpass", fs=fs, output="sos")
    pad = L + 2 * round(0.5 * fs)
    # template time axis: onset at index `lead`; slices give every t0 shift
    lead = (t0_hi - w0) + round(0.5 * fs)
    sst = float(np.sum((y - y.mean()) ** 2))
    out = {}
    for sh in SHAPES:
        best = (np.inf, None, None, None, None)
        for sp in spans_s:
            tt = (np.arange(pad + (t0_hi - t0_lo)) - lead) / fs
            m = unit_shape(sh, tt, sp)
            if filter_aware:
                m = signal.sosfiltfilt(sos, m)
            # window for onset t0: template index lead corresponds to sample t0 -> slice start = lead - (t0 - w0)
            starts = lead - (np.arange(t0_lo, t0_hi + 1) - w0)
            X = swv(m, L)[starts]  # (n_t0, L)
            xm = X.mean(1, keepdims=True); Xc = X - xm; yc = y - y.mean()
            sxx = (Xc**2).sum(1); sxy = Xc @ yc
            A = np.where(sxx > 0, sxy / np.where(sxx > 0, sxx, 1), 0.0)
            sse = sst - np.where(sxx > 0, sxy**2 / np.where(sxx > 0, sxx, 1), 0.0)
            sse = np.where(A > 0, sse, sst)
            k = int(np.argmin(sse))
            if sse[k] < best[0]:
                b = y.mean() - A[k] * xm[k, 0]
                best = (float(sse[k]), float(sp), int(t0_lo + k), float(A[k]), float(b))
        sse, sp, t0, A, b = best
        out[sh] = dict(sse=sse, r2=1 - sse / sst if sst > 0 else np.nan, span_ms=sp * 1e3, t0=t0, A=A, b=b,
                       full_rise_ms=sp * 1e3 / {"smoothstep": FRAC_SMOOTH, "linear": FRAC_LIN,
                                                "exponential": FRAC_EXP}[sh] if sp else np.nan,
                       n=L)
    return out


def fit_ml(bp, fs, sd0, w0, w1, t0_lo, t0_hi, spans_s, gains, block=2):
    """Filter-free ML fit on the band-passed signal: x ~ N(0, (sd0*a(t))^2), a = 1 + (G-1)*shape.
    Grid over t0 (block steps), span, G.  Returns {shape: dict(loglik, span_ms, t0, G)}."""
    z = bp[w0:w1] / sd0; n = z.size // block
    e = (z[:n * block] ** 2).reshape(n, block).sum(1)
    nt0 = (t0_hi - t0_lo) // block + 1
    k0 = (t0_lo - w0) // block
    out = {}
    for sh in SHAPES:
        best = (-np.inf, None, None, None)
        for sp in spans_s:
            # a for each candidate onset block c: blocks before c are 1
            uc = (np.arange(n)[None, :] - (k0 + np.arange(nt0))[:, None] + 0.5) * block / fs  # (nt0, n)
            shp = unit_shape(sh, uc, sp)
            for G in gains:
                a2 = (1 + (G - 1) * shp) ** 2
                ll = -0.5 * (block * np.log(a2) + e[None, :] / a2).sum(1)
                k = int(np.argmax(ll))
                if ll[k] > best[0]:
                    best = (float(ll[k]), float(sp), int(t0_lo + k * block), float(G))
        ll0 = float(-0.5 * e.sum())  # no-burst model
        out[sh] = dict(loglik=best[0] - ll0, span_ms=best[1] * 1e3, t0=best[2], G=best[3], n=n)
    return out
