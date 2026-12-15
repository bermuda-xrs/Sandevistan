"""SYNTHETIC. FC #10 mixed-step probes on the guarded assist_arrived(): which check fires, and the late-minority case."""
import importlib.util, sys
import numpy as np
spec = importlib.util.spec_from_file_location("m", sys.argv[1]); m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
tm, T0 = m.tm, m.T0
for nf, ns, late in ((5, 5, 400), (6, 4, 400), (6, 4, 200), (6, 4, 300), (6, 4, 340)):
    tr = np.array([(tm >= T0 + 0.020) * 1.0] * nf + [(tm >= T0 + late / 1e3) * 1.0] * ns)
    r = m.assist_arrived(tr)
    print(f"{nf}x20 ms + {ns}x{late} ms: t50 {r['t50']:.2f} status {r['status']} {r['reasons']}")
