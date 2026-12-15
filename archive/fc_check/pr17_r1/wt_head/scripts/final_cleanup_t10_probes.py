"""Probes behind the PR #15 round-2 wording nits (final cleanup). ALL SYNTHETIC noise-free torque traces.

Runs the committed guard (scripts/t10_protocol.py) on hand-made traces and prints the boundaries that
docs/t10-assist-arrived.md and the comments in t10_protocol.py quote:
  nit 11: pre-T0 ramp boundary, for rise 50 / 100 / 200 ms
  nit 12: blind span at the end of the record, for late changes of 0.5 / 0.6 / 1.0 / 1.5 x the plateau
  nit 13: spike FAIL -> PASS window on ramp 40/140 (true t50 110 ms)
Output: results/final_cleanup/t10_probes.txt (`python scripts/final_cleanup_t10_probes.py`).
"""
# ruff: noqa: E501

import importlib.util
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parents[1]
_spec = importlib.util.spec_from_file_location("t10_protocol", ROOT / "scripts" / "t10_protocol.py")
t10 = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(t10)
tm, T0, REPS = t10.tm, t10.T0, 10


def ramp(delay_ms, rise_ms, size=1.0):
    return size * np.clip((tm - T0 - delay_ms / 1e3) / (rise_ms / 1e3), 0, 1)


def clean(trace):
    return np.tile(trace, (REPS, 1))


def step_at(ms, size=1.0):
    return size * (tm >= T0 + ms / 1e3)


def main():
    print("# nit 11: ramp starting D ms before T0 (clean, noise-free), by rise time")
    for rise in (50, 100, 200):
        for d in (5, 9.5, 10, 10.5, 11, 12):
            r = t10.assist_arrived(clean(ramp(-d, rise)))
            print(
                f"rise {rise:3d} ms  D {d:4.1f} ms  status {r['status']:7s}  "
                f"T0 offset {r['start_offset'] / r['step']:.4f} of the step"
            )
    print(
        "\n# nit 12: late change of size L (x the plateau P = 1) added at time t (ms after T0); first PASS time"
    )
    for L in (0.5, 0.6, 1.0, 1.5):
        first = None
        for t in np.arange(540.0, 600.0, 0.5):
            r = t10.assist_arrived(clean(step_at(20) + step_at(t, L)))
            if r["status"] == "PASS":
                first = t
                break
        span = None if first is None else 600.0 - first
        print(
            f"L/P {L:3.1f}: INVALID before, PASS from {first} ms  (blind span {span} ms; 7.5 P/L = {7.5 / L:.2f} ms)"
        )
    print(
        "\n# nit 13: ramp 40/140 (true t50 110 ms) plus one spike (8 x step, 1 sample, 1 of 10 repeats) at s ms"
    )
    base = t10.assist_arrived(clean(ramp(40, 140)))
    print(f"no spike: {base['status']}  t50 {base['t50']}")
    rows = []
    for s in np.arange(70.0, 115.0, 0.5):
        x = clean(ramp(40, 140))
        x[0, int(round((T0 + s / 1e3) * t10.FS))] = 8.0
        r = t10.assist_arrived(x)
        rows.append((s, r["status"], r["t50"]))
    passes = [s for s, st, _ in rows if st == "PASS"]
    print(f"spike times reading PASS: {min(passes)} to {max(passes)} ms ({len(passes)} grid points)")
    for s, st, t50 in rows:
        if s in (85.0, 87.0, 87.5, 90.0, 100.0, 100.5, 110.0):
            print(f"  spike at {s:5.1f} ms: {st}  t50 {t50}")


if __name__ == "__main__":
    main()
