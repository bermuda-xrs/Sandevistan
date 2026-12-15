"""Independent: read the ZIP central directory of GRASP_S<k>.zip on Zenodo via HTTP Range, list member name/CRC32/sizes,
then CRC32 + size of the local files in /workspace/datasets/cemhsey/raw-data. Read-only."""
import urllib.request, struct, zlib, json, os, sys, time
REC = "15077957"
def rng(url, a, b):
    for k in range(4):
        try:
            r = urllib.request.urlopen(urllib.request.Request(url, headers={"Range": f"bytes={a}-{b}", "User-Agent": "FactCheckerBot/1.0 (read-only verification)"}), timeout=120)
            return r.read()
        except Exception as e:
            print("retry", e, file=sys.stderr); time.sleep(5)
    raise RuntimeError(url)
def cd_listing(k, size):
    url = f"https://zenodo.org/api/records/{REC}/files/GRASP_S{k}.zip/content"
    tail = rng(url, size - 65536 - 22, size - 1)
    i = tail.rfind(b"PK\x05\x06"); eocd = tail[i:]
    n, cds, cdo = struct.unpack("<HII", eocd[10:20])[0], struct.unpack("<I", eocd[12:16])[0], struct.unpack("<I", eocd[16:20])[0]
    j = tail.rfind(b"PK\x06\x07")
    if j >= 0:
        z64off = struct.unpack("<Q", tail[j+8:j+16])[0]
        z = rng(url, z64off, z64off + 55)
        n = struct.unpack("<Q", z[32:40])[0]; cds = struct.unpack("<Q", z[40:48])[0]; cdo = struct.unpack("<Q", z[48:56])[0]
    cd = rng(url, cdo, cdo + cds - 1); out = {}; p = 0
    while p < len(cd) and cd[p:p+4] == b"PK\x01\x02":
        crc, cs, us = struct.unpack("<III", cd[p+16:p+28]); fl, xl, cl = struct.unpack("<HHH", cd[p+28:p+34])
        name = cd[p+46:p+46+fl].decode("utf-8", "replace"); x = cd[p+46+fl:p+46+fl+xl]; q = 0
        while q + 4 <= len(x):
            hid, hl = struct.unpack("<HH", x[q:q+4]); d = x[q+4:q+4+hl]
            if hid == 1:
                vals = [struct.unpack("<Q", d[t:t+8])[0] for t in range(0, len(d) - len(d) % 8, 8)]; vi = 0
                if us == 0xFFFFFFFF: us = vals[vi]; vi += 1
                if cs == 0xFFFFFFFF: cs = vals[vi]; vi += 1
            q += 4 + hl
        out[name] = dict(crc=crc, comp=cs, size=us); p += 46 + fl + xl + cl
    return n, out
    return n, out
rec = json.load(open("raw/zenodo_rec_15077957.json")); sizes = {f["key"]: f["size"] for f in rec["files"]}
res = {}
for k in range(1, 7):
    n, lst = cd_listing(k, sizes[f"GRASP_S{k}.zip"]); res[k] = lst; print(f"S{k}: CD entries {n}, parsed {len(lst)}", flush=True)
json.dump(res, open("raw/zenodo_cd_S1-S6_r2.json", "w"))
rows = []
for base in ("/workspace/datasets/cemhsey/raw-data", "/workspace/datasets/cemhsey/raw-data-trial2"):
    for k in range(1, 7):
        byname = {os.path.basename(m): v for m, v in res[k].items()}
        for f in sorted(os.listdir(f"{base}/S{k}")):
            p = f"{base}/S{k}/{f}"; c = 0
            with open(p, "rb") as fh:
                for blk in iter(lambda: fh.read(1 << 22), b""): c = zlib.crc32(blk, c)
            z = byname.get(f); sz = os.path.getsize(p)
            rows.append((os.path.basename(base), f, sz, c, z and z["size"], z and z["crc"], bool(z) and sz == z["size"] and c == z["crc"]))
with open("raw/crc_check_r2.tsv", "w") as fh:
    fh.write("set\tfile\tlocal_size\tlocal_crc\tzenodo_size\tzenodo_crc\tmatch\n")
    for r in rows: fh.write("\t".join(map(str, r)) + "\n")
for s in ("raw-data", "raw-data-trial2"):
    rr = [r for r in rows if r[0] == s]; print(s, "files", len(rr), "match", sum(r[6] for r in rr), "mismatch", [r[1] for r in rr if not r[6]])
