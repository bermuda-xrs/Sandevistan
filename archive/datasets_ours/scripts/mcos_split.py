"""Split MATLAB string-array payloads: uint64 [1, ndims, dims..., len_1..len_n, utf16 chars...]. Prints arrays whose text contains argv[2]."""
import sys, zlib, struct, re
b = open(sys.argv[1], 'rb').read(); key = sys.argv[2].encode('utf-16le')
pos, blobs = 128, []
while pos + 8 <= len(b):
    typ, n = struct.unpack('<II', b[pos:pos+8]); data = b[pos+8:pos+8+n]
    blobs.append(zlib.decompress(data) if typ == 15 else data); pos += 8 + n
d = blobs[-1]; seen = set()
for m in re.finditer(re.escape(key), d):
    # walk back over text to its start (8-byte aligned), then read header uint64s backwards
    t0 = m.start()
    while t0 >= 2 and 0x20 <= d[t0-2] <= 0x7e and d[t0-1] == 0: t0 -= 2
    t0 -= t0 % 8
    for hdr_n in range(4, 40):  # try header sizes
        h0 = t0 - 8*hdr_n
        if h0 < 0: break
        u = struct.unpack(f'<{hdr_n}Q', d[h0:t0])
        if u[0] == 1 and u[1] == 2 and u[2]*u[3] == hdr_n - 4:
            lens = u[4:]; txt = d[t0:t0+2*sum(lens)].decode('utf-16le'); out=[]; i=0
            for L in lens: out.append(txt[i:i+L]); i += L
            if tuple(out) not in seen:
                seen.add(tuple(out)); print(f'dims={u[2]}x{u[3]}', out)
            break
