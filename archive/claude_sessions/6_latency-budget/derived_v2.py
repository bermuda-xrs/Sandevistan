"""REPORT_v2 additions. Reads out/latency_chain.json (S6 output, unchanged) and repeats only RevC's own input arithmetic.
EMG-to-command share of the chain = t_win/2 + t_proc + t_comm (no loop). Label: RevC formula, not a measurement."""
import json
c = json.load(open("out/latency_chain.json"))["centroids_ms"]
win, dl, loop = c["MA window t_win/2 (continuous)"], c["t_proc + t_comm (pure delay)"], c["torque loop 1st order 30 Hz (tau)"]
print(f"EMG -> command (window + t_proc + t_comm): {win + dl:.3f} ms; loop centroid on top: {loop:.3f} ms; torque total {win + dl + loop:.3f} ms")
