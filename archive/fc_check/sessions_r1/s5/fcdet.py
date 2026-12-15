"""FC's own implementation of the S5 live detectors (written from the report's text, not imported)."""
import numpy as np
from scipy import signal
FS = 2000.0
NB = int(1.0 * FS)          # baseline end (1.0 s)
NS = int(0.2 * FS)          # settle (0.2 s)
SOS_BP = signal.butter(2, [20, 450], btype='band', fs=FS, output='sos')
_LP = {}
def lp(fc):
    if fc not in _LP: _LP[fc] = signal.butter(2, fc, btype='low', fs=FS, output='sos')
    return _LP[fc]
def causal(sos, x):
    zi = signal.sosfilt_zi(sos)            # (nsec,2)
    zi = zi[:, None, :] * x[None, :, 0:1]  # init on first sample, per row
    return signal.sosfilt(sos, x, axis=1, zi=zi)[0]
def held(stat, n):
    """value held for n samples = min over the last n samples (n=1: itself)."""
    if n <= 1: return stat
    # sliding-window min via stride tricks
    from numpy.lib.stride_tricks import sliding_window_view
    out = np.full_like(stat, -np.inf)
    out[:, n-1:] = sliding_window_view(stat, n, axis=1).min(axis=2)
    return out
def zbase(f):
    b = f[:, NS:NB]
    return (f - b.mean(1, keepdims=True)) / b.std(1, ddof=1, keepdims=True)
def env(x, fc, hold_ms):
    y = causal(SOS_BP, x)
    z = zbase(causal(lp(fc), np.abs(y)))
    z[:, :NB] = -np.inf
    return held(z, int(round(hold_ms * FS / 1000)))
def tkeo(x, fc, hold_ms):
    y = causal(SOS_BP, x)
    p = np.zeros_like(y); p[:, 2:] = y[:, 1:-1]**2 - y[:, 2:]*y[:, :-2]
    z = zbase(causal(lp(fc), np.abs(p)))
    z[:, :NB] = -np.inf
    return held(z, int(round(hold_ms * FS / 1000)))
def zsc(x):
    y = causal(SOS_BP, x)
    return y / y[:, NS:NB].std(1, ddof=1, keepdims=True)
def rms(x, win_ms):
    z = zsc(x); w = int(round(win_ms * FS / 1000))
    c = np.cumsum(np.pad(z**2, ((0, 0), (1, 0))), axis=1)
    r = np.full(z.shape, -np.inf)
    r[:, w-1:] = np.sqrt(np.clip(c[:, w:] - c[:, :-w], 0, None) / w)
    r[:, :NB + w - 1] = -np.inf          # window wholly post-baseline
    return r
def cusum(x, rho):
    z = zsc(x)[:, NB:]
    l = 0.5 * (1 - rho**-2) * z**2 - np.log(rho)
    # Page: S_n = max(0, S_{n-1} + l_n), S_0 = 0 -- explicit recursion in blocks via cumulative form
    C = np.cumsum(l, axis=1)
    m = np.minimum(np.minimum.accumulate(C, axis=1), 0.0)
    out = np.full((x.shape[0], x.shape[1]), -np.inf); out[:, NB:] = C - m
    return out
def cusum_loop(zrow, rho):   # literal Page recursion, for a unit check
    s = 0.0; out = []
    for v in zrow:
        s = max(0.0, s + 0.5 * (1 - rho**-2) * v * v - np.log(rho)); out.append(s)
    return np.array(out)
def glr(x, win_ms, step=4):
    z = zsc(x)[:, NB:]
    c = np.cumsum(np.pad(z**2, ((0, 0), (1, 0))), axis=1)
    best = np.zeros_like(z)
    for L in range(step, int(round(win_ms * FS / 1000)) + 1, step):
        s = (c[:, L:] - c[:, :-L]) / L
        g = np.where(s > 1, 0.5 * L * (s - 1 - np.log(np.maximum(s, 1e-300))), 0.0)
        best[:, L-1:] = np.maximum(best[:, L-1:], g)
    out = np.full(x.shape, -np.inf); out[:, NB:] = best
    return out
DET = {
    'env8_h30': lambda x: env(x, 8.0, 30), 'env8_h10': lambda x: env(x, 8.0, 10),
    'env20_h10': lambda x: env(x, 20.0, 10), 'env40_h5': lambda x: env(x, 40.0, 5),
    'tkeo20_h10': lambda x: tkeo(x, 20.0, 10), 'tkeo40_h5': lambda x: tkeo(x, 40.0, 5),
    'rms25': lambda x: rms(x, 25), 'rms50': lambda x: rms(x, 50),
    'cusum_r2': lambda x: cusum(x, 2.0), 'cusum_r3': lambda x: cusum(x, 3.0),
    'glr_w50': lambda x: glr(x, 50), 'glr_w100': lambda x: glr(x, 100),
}
def first_cross(stat, h):
    a = stat > h
    i = a.argmax(1)
    return np.where(a.any(1), i, -1)
