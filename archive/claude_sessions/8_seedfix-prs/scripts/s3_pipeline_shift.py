"""SYNTHETIC. Summarise FC check_S3_diag_out.txt: full pipeline minus unfiltered MlRamp, per cell. Usage: python3 -I"""
import re, statistics as st
L = open("/workspace/fc_check/sessions_r1/check_S3_diag_out.txt").read().splitlines()
d = []
for l in L:
    m = re.match(r"(\w+)\s+(\d+) SNR (\d) \| ([+-][\d.]+) .*\| ([+-][\d.]+)", l)
    if m: d.append((m[1], int(m[2]), int(m[3]), float(m[4]) - float(m[5])))
for s, r, q, v in d: print(f"{s:6s} {r:2d} SNR {q}: {v:+.2f} ms")
v = [x[3] for x in d]; print(f"n {len(v)} range {min(v):+.2f}..{max(v):+.2f} median {st.median(v):+.3f}")
