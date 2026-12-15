"""SYNTHETIC. Status/passed returned by each mutant for the guard-test inputs (same traces as tests)."""
import importlib.util, sys
from pathlib import Path
import numpy as np
W = Path(sys.argv[1])
for name in sorted(p.name for p in W.iterdir()):
    spec = importlib.util.spec_from_file_location("m", W / name / "scripts" / "t10_protocol.py")
    m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
    tm, T0 = m.tm, m.T0
    ramp = lambda d, r, s=1.0: s * np.clip((tm - T0 - d / 1e3) / (r / 1e3), 0, 1)
    def run(tr, sd=0.0, seed=1):
        return np.tile(tr, (10, 1)) + np.random.default_rng(seed).standard_normal((10, tm.size)) * sd
    cases = {"zero": np.zeros((10, tm.size)), "noise": run(np.zeros(tm.size), 0.02),
             "reversed": -run((tm >= T0 + 0.02) * 1.0, 0.01), "below_floor": run(ramp(20, 50, 0.2), 0.001),
             "buried": run(ramp(20, 1), 0.2 * np.sqrt(10)), "at_T0": run((tm >= T0) * 1.0, 0.001),
             "fc_slow": np.tile(ramp(300, 400), (10, 1)), "two_stage": run(0.4 * (tm >= T0 + 0.02) + ramp(300, 400, 0.6), 0.01)}
    out = []
    for k, x in cases.items():
        r = m.assist_arrived(x); out.append(f"{k}={r['status']}({r['t50']:.1f})")
    print(f"{name:27s} " + " ".join(out))
