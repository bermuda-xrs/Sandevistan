"""Decompress all miCOMPRESSED elements of a v5/v7 .mat and dump UTF-16LE / ASCII text runs (MATLAB string objects live in MCOS subsystem)."""
import sys, zlib, struct, re
b = open(sys.argv[1], 'rb').read()
pos, blobs = 128, []
while pos + 8 <= len(b):
    typ, n = struct.unpack('<II', b[pos:pos+8])
    data = b[pos+8:pos+8+n]
    blobs.append(zlib.decompress(data) if typ == 15 else data)
    pos += 8 + n + ((8 - n % 8) % 8 if typ != 15 else 0)
print('elements', len(blobs))
for i, d in enumerate(blobs):
    runs = re.findall(rb'(?:[\x20-\x7e]\x00){3,}', d)
    if runs:
        print(i, len(d), [r.decode('utf-16le') for r in runs][:200])
