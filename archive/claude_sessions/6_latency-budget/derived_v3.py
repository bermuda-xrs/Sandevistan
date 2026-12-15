"""REPORT_v2 revision 3 additions (ALL SYNTHETIC / RevC arithmetic; no measurement). Run: python3 -I derived_v3.py
A. Post-window term t_proc + t_comm + 0.35/f_bw at Chen 2019's -3 dB bandwidths, and the RevC-formula total.
B. t50 of a step through MAV window -> pure delay -> 1st-order loop, closed form (root of the response).
C. EMG -> command: 50 % and 90 % points of the MAV ramp, and Farrell & Weir 2008 Table I (overlap, no voting).
"""
import math
from pathlib import Path
TW, TP, TC, GATE, TGT = 100.0, 5.0, 2.0, 68.67, 100.0  # ms, RevC inputs; gate and target only compared against
L = ["# derived_v3.py output (SYNTHETIC model / RevC formula; not measurements)", "", "## A, B",
     "| input | post-window t_proc+t_comm+0.35/f (ms) | total = t_win/2 + that (ms) | vs 68.67 | t50 (ms) |", "|---|---|---|---|---|"]
def t50(tau):
    y = lambda t: 0.0 if t <= 0 else (t - tau * (1 - math.exp(-t / tau))) / TW
    r = lambda t: y(t) - y(t - TW)           # unit step through a TW-long moving average, then the loop
    lo, hi = 0.0, 2000.0
    for _ in range(200):
        m = (lo + hi) / 2
        lo, hi = (m, hi) if r(m) < 0.5 else (lo, m)
    return TP + TC + hi
for name, f in (("RevC 30 Hz", 30.0), ("Chen single SEA, -3 dB 9.8 Hz", 9.8), ("Chen elbow FE, -3 dB 3.9 Hz", 3.9),
                ("Chen single SEA, 45 deg phase margin 9.6 Hz (original input)", 9.6), ("Chen forearm SP 3.7 Hz (original input)", 3.7)):
    post = TP + TC + 350.0 / f
    L.append(f"| {name} | {post:.2f} | {TW/2+post:.2f} | {TW/2+post-GATE:+.2f} | {t50(1000/(2*math.pi*f)):.2f} |")
L += ["", "## C. EMG -> command (window + t_proc + t_comm, no loop)",
      f"- 50 % point of the MAV ramp: {0.5*TW+TP+TC:.2f} ms; 90 % point: {0.9*TW+TP+TC:.2f} ms; margins to 100 ms: {TGT-0.5*TW-TP-TC:.2f} and {TGT-0.9*TW-TP-TC:.2f} ms",
      "- Farrell & Weir 2008 Table I, overlap, no majority voting, Ta = 100 ms, tau = t_proc + t_comm = 7 ms (our mapping):"]
for tn in (0, 5, 10):
    L.append(f"  - Tnew {tn} ms: best {TW/2+TP+TC:.2f}, average {TW/2+tn/2+TP+TC:.2f}, worst {TW/2+tn+TP+TC:.2f} ms")
t = "\n".join(L) + "\n"; print(t)
Path(__file__).with_name("out").joinpath("derived_v3.md").write_text(t)
