"""FC round 2, PR #13: independent re-derivation of the session-14 settle sweep claims (no author code).
Clean linear ramps (delay 0..500/5, rise 5..800/5) and first-order (delay 0..500/5, tau 2..300/2), 2 kHz,
T0 = 0.4 s, record 1 s; baseline 0.15..0.4 s, plateau T0+0.35..0.55 s halves; true t50 vs final value. SYNTHETIC."""
import numpy as np, pint
U = pint.UnitRegistry()
FS, T0 = 2000.0, 0.4; t = np.arange(2000) / FS
BA, PL, PA, PB = slice(300, 800), slice(1500, 1900), slice(1500, 1700), slice(1700, 1900)
def read(y):
    b = y[BA].mean(); s = y[PL].mean() - b; dr = abs(y[PB].mean() - y[PA].mean()) / s if s > 0 else np.inf
    k = np.nonzero(y[800:] >= b + 0.5 * s)[0]; return (k[0] / FS * 1e3 if k.size else np.nan), dr
rows = []
for d in range(0, 501, 5):
    for r in range(5, 801, 5):
        y = np.clip((t - T0 - d / 1e3) / (r / 1e3), 0, 1); rd, dr = read(y); rows.append(("ramp", d, r, d + r / 2, rd, dr))
    for tau in range(2, 301, 2):
        y = 1 - np.exp(-np.clip(t - T0 - d / 1e3, 0, None) / (tau / 1e3)); rd, dr = read(y)
        rows.append(("exp", d, tau, d + tau * np.log(2), rd, dr))
k = np.array([x[0] for x in rows]); A = np.array([x[1:] for x in rows], float)
for tol in (0.05, 0.15, 0.30):
    for kk in ("ramp", "exp"):
        s = (A[:, 4] <= tol) & (k == kk); fp = s & (A[:, 2] > 100) & (A[:, 3] <= 100)
        print(f"tol {tol:.2f} {kk:4s}: accepted {s.sum()}, false passes {fp.sum()}")
fp = (k == "exp") & (A[:, 4] <= 0.15) & (A[:, 2] > 100) & (A[:, 3] <= 100); F = A[fp]
print(f"exp false passes @0.15: n {fp.sum()}, true {F[:,2].min():.2f}..{F[:,2].max():.2f}, read {F[:,3].min():.2f}..{F[:,3].max():.2f}, "
      f"max early {(F[:,2]-F[:,3]).max():.2f} ms, tau {F[:,1].min():.0f}..{F[:,1].max():.0f}, delay {F[:,0].min():.0f}..{F[:,0].max():.0f}, max drift {F[:,4].max():.4f}")
v = (k == "exp") & (A[:, 4] <= 0.15) & (A[:, 2] <= 200)
print(f"exp accepted, true t50 <= 200: worst |read-true| {np.abs(A[v,3]-A[v,2]).max():.2f} ms")
v = (k == "exp") & (A[:, 4] <= 0.15)
e = A[v, 2] - A[v, 3]; i = np.argmax(e); print(f"exp accepted (any): max early {e[i]:.2f} ms (true {A[v][i,2]:.2f} read {A[v][i,3]:.2f})")
tau = U.Quantity(np.array([80., 156.]), "ms"); print("fc for tau 80/156 ms:", (1 / (2 * np.pi * tau)).to("Hz"))
