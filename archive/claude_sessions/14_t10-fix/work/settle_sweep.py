"""SYNTHETIC. Settle-tolerance sweep for the T10 guard: for deterministic linear-ramp and first-order
(exponential) torque responses, relate the plateau drift/step to the t50 read error vs the true t50.
Also the distribution of |drift|/step on the normal synthetic chain runs (needs the stdout-free guard)."""
import importlib.util, sys
import numpy as np
spec = importlib.util.spec_from_file_location("t10", sys.argv[1]); m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
tm, T0 = m.tm, m.T0
rows = []
for d in np.arange(0, 501, 5):
    for r in np.arange(5, 801, 5):
        y = np.clip((tm - T0 - d / 1e3) / (r / 1e3), 0, 1)[None]
        g = m.guard(y, min_step=0.0)
        true = d + r / 2
        rows.append(("ramp", d, r, true, g["t50"][0], abs(g["drift"][0]) / g["step"][0] if g["step"][0] > 0 else np.inf))
    for tau in np.arange(2, 301, 2):
        y = (1 - np.exp(-np.clip(tm - T0 - d / 1e3, 0, None) / (tau / 1e3)))[None]
        g = m.guard(y, min_step=0.0)
        true = d + tau * np.log(2)
        rows.append(("exp", d, tau, true, g["t50"][0], abs(g["drift"][0]) / g["step"][0] if g["step"][0] > 0 else np.inf))
kind = np.array([x[0] for x in rows]); A = np.array([x[1:] for x in rows], float)
err = A[:, 3] - A[:, 2]  # measured - true (ms); negative = reads early
for tol in (0.05, 0.10, 0.15, 0.20, 0.25, 0.30):
    ok = A[:, 4] <= tol
    for k in ("ramp", "exp"):
        s = ok & (kind == k)
        e = err[s]
        # only cases with true t50 near/above the limit matter for a false pass
        crit = s & (A[:, 2] > 100) & (A[:, 3] <= 100)
        print(f"tol {tol:.2f} {k:4s}: accepted {s.sum():5d}, worst early read {e.min():8.2f} ms "
              f"(true {A[s][np.argmin(e), 2]:.1f}, read {A[s][np.argmin(e), 3]:.1f}), false passes (true>100, read<=100): {crit.sum()}")
# FC slow ramp
y = np.clip((tm - T0 - 0.3) / 0.4, 0, 1)[None]; g = m.guard(y, 0.0)
print(f"FC slow ramp 300/400: t50 {g['t50'][0]:.2f}, drift/step {g['drift'][0] / g['step'][0]:.4f}")
fp = (kind == "exp") & (A[:, 2] > 100) & (A[:, 3] <= 100)
print(f"exp false passes (any tol): n {fp.sum()}, true t50 range {A[fp, 2].min():.2f}..{A[fp, 2].max():.2f} ms, "
      f"read {A[fp, 3].min():.2f}..{A[fp, 3].max():.2f}, max early {(-err[fp]).max():.2f} ms, max drift/step {A[fp, 4].max():.4f}, "
      f"tau range {A[fp, 1].min():.0f}..{A[fp, 1].max():.0f} ms, delay range {A[fp, 0].min():.0f}..{A[fp, 0].max():.0f}")
for k in ("ramp", "exp"):
    s = (kind == k) & (A[:, 2] <= 200)
    print(f"{k}: true t50 <= 200 ms: worst |read - true| among drift/step <= 0.15: {np.abs(err[s & (A[:, 4] <= 0.15)]).max():.2f} ms")
