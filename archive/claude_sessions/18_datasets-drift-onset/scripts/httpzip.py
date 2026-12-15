"""Read members of a remote zip via honest HTTP Range GETs (default Python-urllib UA, no spoofing).
usage: python3 -I httpzip.py list URL OUT.tsv
       python3 -I httpzip.py get URL OUTDIR MEMBER [MEMBER...]
"""
import io, sys, os, zipfile, urllib.request

class HTTPFile(io.RawIOBase):
    def __init__(self, url):
        self.url = url; self.pos = 0; self.nreq = 0
        req = urllib.request.Request(url, headers={"Range": "bytes=0-0"})
        with urllib.request.urlopen(req, timeout=120) as r:
            self.size = int(r.headers["Content-Range"].split("/")[1])
    def seekable(self): return True
    def readable(self): return True
    def tell(self): return self.pos
    def seek(self, off, whence=0):
        self.pos = off if whence == 0 else (self.pos + off if whence == 1 else self.size + off); return self.pos
    def read(self, n=-1):
        if n is None or n < 0: n = self.size - self.pos
        n = min(n, self.size - self.pos)
        if n <= 0: return b""
        req = urllib.request.Request(self.url, headers={"Range": f"bytes={self.pos}-{self.pos+n-1}"})
        with urllib.request.urlopen(req, timeout=60) as r:
            if r.status != 206: raise IOError(f"HTTP {r.status}")
            b = r.read()
        self.nreq += 1; self.pos += len(b); return b
    def readinto(self, buf):
        b = self.read(len(buf)); buf[:len(b)] = b; return len(b)

def open_zip(url):
    return zipfile.ZipFile(io.BufferedReader(HTTPFile(url), buffer_size=8 << 20))

if __name__ == "__main__":
    cmd, url = sys.argv[1], sys.argv[2]
    z = open_zip(url)
    if cmd == "list":
        with open(sys.argv[3], "w") as f:
            for i in z.infolist():
                f.write(f"{i.filename}\t{i.file_size}\t{i.compress_size}\n")
        print(len(z.infolist()), "members")
    elif cmd == "get":
        out = sys.argv[3]; os.makedirs(out, exist_ok=True)
        for m in sys.argv[4:]:
            dst = os.path.join(out, os.path.basename(m))
            if os.path.exists(dst) and os.path.getsize(dst) == z.getinfo(m).file_size:
                print("skip", m); continue
            try:
                with z.open(m) as src, open(dst + ".part", "wb") as d:
                    while True:
                        b = src.read(16 << 20)
                        if not b: break
                        d.write(b)
            except Exception as e:  # log and move on; no retry here
                print("FAIL", m, type(e).__name__, e, flush=True)
                if os.path.exists(dst + ".part"): os.remove(dst + ".part")
                continue
            os.replace(dst + ".part", dst); print("ok", m, os.path.getsize(dst), flush=True)
