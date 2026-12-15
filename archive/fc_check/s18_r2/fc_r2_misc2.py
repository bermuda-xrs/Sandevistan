import csv, numpy as np, glob, re, json
rows = list(csv.DictReader(open("scratch/author_tree/results/cemhsey/per_day.csv")))
pd_ = lambda kind, s, m="rms_dlog": [float(r[m]) for r in rows if r["kind"] == kind and int(r["subject"]) == s]
print("vs_prev medians S1,S3,S4:", [round(float(np.median(pd_("vs_prev_day", s))), 3) for s in (1, 3, 4)], "vs D1:", [round(float(np.median(pd_("vs_day1", s))), 3) for s in (1, 3, 4)])
for s in (1, 2): print("S%d mmd2 range vsD1 %.3f-%.3f" % (s, min(pd_("vs_day1", s, "mmd2")), max(pd_("vs_day1", s, "mmd2"))))
print("kinds", sorted(set(r["kind"] for r in rows)))
# channel counts: channels good in every file of both sides, for each vs_day1 / vs_prev comparison
rx = re.compile(r"S(\d+)_Day(\d+)_Session(\d+)_Task(\d+)_Trial(\d+)")
G = {}
for p in glob.glob("scratch/feat_len/*.npz") + glob.glob("scratch/feat_trial2_len/*.npz"):
    k = tuple(map(int, rx.search(p).groups())); z = np.load(p); G[k] = z["good"]
n = []
for s in range(1, 7):
    for d in range(2, 12):
        for ref in (1, d - 1):
            ks = [(s, dd, 1, t, 1) for dd in (d, ref) for t in (1, 2, 3) if (s, dd, 1, t, 1) in G and G[(s, dd, 1, t, 1)].sum() > 100]
            n.append(np.all([G[k] for k in ks], 0).sum())
print("channels good in all files of both sides: min %d max %d" % (min(n), max(n)))
