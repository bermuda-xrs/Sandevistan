"""Differences quoted in REPORT.md, computed from out/latency_chain.json (SYNTHETIC)."""
import json
d = json.load(open("out/latency_chain.json"))
s = {k.split(" ")[0]: v for k, v in d["det_step"].items()}
c = d["centroids_ms"]
cent = c["MA window t_win/2 (continuous)"] + c["t_proc + t_comm (pure delay)"] + c["torque loop 1st order 30 Hz (tau)"]
print(f"RMS vs MAV t50 (S2 - S0): {s['S2']['0.5'] - s['S0']['0.5']:+.2f} ms")
print(f"5 ms update t50 (S3 - S0): {s['S3']['0.5'] - s['S0']['0.5']:+.2f} ms")
print(f"10 ms update t50 (S4 - S0): {s['S4']['0.5'] - s['S0']['0.5']:+.2f} ms")
print(f"AAF t50 (S0 - S0b): {s['S0']['0.5'] - s['S0b']['0.5']:+.2f} ms")
print(f"68.67 - centroid sum (no AAF): {68.67 - cent:+.3f} ms")
print(f"68.67 - S0b t50: {68.67 - s['S0b']['0.5']:+.2f} ms")
