"""SYNTHETIC. Parse the coloured-noise block of FC check_S5_out.txt into a markdown table. Usage: python3 -I"""
import re
b = open("/workspace/fc_check/sessions_r1/check_S5_out.txt").read().split("-- coloured noise")[1].split("-- linear ramps")[0]
fa = dict(re.findall(r"FA at author \(white-calibrated\) h (\w+)\s*: ([\d.e-]+)/min", b))
pt, sv = {}, {}
for snr, p, rest in re.findall(r"SNR (\d+): prod trig ([\d.]+); (.*)", b):
    pt[snr] = p; sv[snr] = dict(re.findall(r"(\w+) save ([\d.]+)", rest))
print("| Detector | FA/min at the white-noise threshold | Saving vs the hold after recalibration, SNR 3 / 5 / 15 (ms) |\n|---|---|---|")
for d in fa:
    s = " / ".join(sv[k][d] for k in ("3", "5", "15")) if d in sv["3"] else "reference: trigger at " + " / ".join(pt[k] for k in ("3", "5", "15")) + " ms"
    print(f"| {d} | {fa[d]} | {s} |")
f = [float(fa[d]) / float(fa["env8_h30"]) for d in ("rms25", "rms50", "cusum_r2", "cusum_r3", "glr_w50", "glr_w100", "bocpd")]
print(f"\nmodel-based FA / production FA at white thresholds: {min(f):.0f}-{max(f):.0f}x")
fast = [float(sv[k][d]) for k in sv for d in ("rms25", "rms50", "cusum_r2", "cusum_r3", "glr_w50", "glr_w100")]
print(f"CUSUM/GLR/RMS saving range over SNR: {min(fast)}-{max(fast)} ms; all detectors {min(float(v) for k in sv for v in sv[k].values())}-{max(float(v) for k in sv for v in sv[k].values())} ms")
w = re.findall(r"saving vs trigger \(report means\) \w+\s+([\d.]+) / ([\d.]+) / ([\d.]+)", open("/workspace/fc_check/sessions_r1/check_S5_out.txt").read())
v = [float(x) for r in w for x in r]; print(f"white noise, report means: {min(v)}-{max(v)} ms over {len(w)} detectors")
