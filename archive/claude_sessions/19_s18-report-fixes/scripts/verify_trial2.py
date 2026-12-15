"""Verify Trial-2 .mat files against the Zenodo zip central directory (CRC32 + size) read via honest HTTP Range GETs
(httpzip.open_zip: default urllib UA, no spoofing, central directory only, no member data downloaded).
Files come from FC's already-fetched set (/workspace/fc_check/s18_r1/scratch/trial2, read-only). A file is copied into
/workspace/datasets/cemhsey/raw-data-trial2/S<k>/ only if size and CRC32 both match Zenodo's.
usage: python -I verify_trial2.py SRC_DIR DST_DIR OUT.tsv"""
import os, shutil, sys, time, zlib
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import httpzip
src, dst, out = sys.argv[1:4]
rows = []
for k in range(1, 7):
    for attempt in range(3):  # bounded retry (read timeouts seen at Zenodo); no loop beyond 3 tries
        try:
            z = httpzip.open_zip(f"https://zenodo.org/api/records/15077957/files/GRASP_S{k}.zip/content"); break
        except Exception as e:
            print(f"S{k} attempt {attempt + 1} failed: {type(e).__name__} {e}", flush=True)
            if attempt == 2: raise
            time.sleep(20)
    byname = {os.path.basename(i.filename): i for i in z.infolist()}
    print(f"S{k}: {len(byname)} central-directory entries", flush=True)
    for t in (1, 2, 3):
        n = f"S{k}_Day1_Session1_Task{t}_Trial2.mat"; p = os.path.join(src, n); c = 0
        with open(p, "rb") as fh:
            for blk in iter(lambda: fh.read(1 << 22), b""): c = zlib.crc32(blk, c)
        i = byname[n]; ok = (os.path.getsize(p) == i.file_size and c == i.CRC)
        rows.append((n, os.path.getsize(p), f"{c:08x}", i.file_size, f"{i.CRC:08x}", ok))
        if ok:
            os.makedirs(f"{dst}/S{k}", exist_ok=True)
            if not os.path.exists(f"{dst}/S{k}/{n}"): shutil.copy2(p, f"{dst}/S{k}/{n}")
with open(out, "w") as fo:
    fo.write("file\tlocal_size\tlocal_crc32\tzenodo_size\tzenodo_crc32\tmatch\n")
    for r in rows: fo.write("\t".join(map(str, r)) + "\n")
print("files", len(rows), "match", sum(r[5] for r in rows))
