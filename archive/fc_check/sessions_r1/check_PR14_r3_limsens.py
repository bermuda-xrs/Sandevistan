"""FC round 3, PR #14 @ 6c7069e: own check of the new section 10.4 'sensitivity to the limit' rows (one channel stuck
during the drop, 1 count of noise, n 4000, rows T_h 30 / 15 / 50 / freeze window to T_END; after motion+decel at
38500 / 41500 / 50000) and of the larger clean pools (one channel 16000 at 38500; two channel 24000 at 58000).
Own chain sim2 from check_PR14_r3_faults.py (FC's own round-2 code), new seeds."""
src = open("/workspace/fc_check/sessions_r1/check_PR14_r3_faults.py").read()
exec(src.split('print("== R2-A')[0])
unit = q * fs**2 / 15**2
trf = mk(0.01, 30.0); f = lambda msk: (msk.mean() * 100, cp(int(msk.sum()), msk.size)[0] * 100, cp(int(msk.sum()), msk.size)[1] * 100)
PR = {"T_h 30": (13.05, 15.43, 22.02), "T_h 15": (21.25, 23.85, 32.35), "T_h 50": (12.78, 15.40, 21.73), "window to T_END": (7.47, 9.12, 12.40)}
cases = [("T_h 30", trf, trf[2]), ("T_h 15", mk(0.01, 15.0), None), ("T_h 50", mk(0.01, 50.0), None), ("window to T_END", trf, TEND)]
lo = {a: [] for a in (38500.0, 41500.0, 50000.0)}
print("== stuck during, one channel, 1 count noise, n 4000: after motion + decel limit (FC % (CP 95%) vs PR %) ==")
for j, (lab, t_, hi) in enumerate(cases):
    hi = t_[2] if hi is None else hi
    r = sim2((t_[0], t_[1], hi, t_[3]), 4000, 1300 + j, pivot=False, sig=1.0, jf=dict(kind="stuck")); dr = score(r["peak"])
    out = []
    for i, a in enumerate((38500.0, 41500.0, 50000.0)):
        v = f(~dr & ~(r["mb"] | (r["dec"] > a))); lo[a].append(v[0])
        out.append(f"{int(a)}: {v[0]:.1f}% ({v[1]:.1f}-{v[2]:.1f}) PR {PR[lab][i]:.1f} {'in CI' if v[1] <= PR[lab][i] <= v[2] else 'OUT of FC CI'}")
    print(f"  {lab:16s} | " + " | ".join(out), flush=True)
for a, v in lo.items(): print(f"  range at {int(a)}: {min(v):.1f}-{max(v):.1f}%")
print("== larger clean pools (1 count/channel, four arrest torques) ==")
TR = {Th: mk(0.0, Th) for Th in (15.0, 20.0, 30.0, 50.0)}
d1 = np.concatenate([sim2(TR[Th], 4000, 1400 + i, pivot=False)["dec"] for i, Th in enumerate(TR)])
x = int((d1 > 38500).sum()); print(f"  one channel 16000: max {d1.max():.1f} = {d1.max()/unit:.2f} units; 38500 = {38500/unit:.2f} units; over 38500: {x} (CP upper {cp(x, d1.size)[1]*100:.3f}%); units hist {dict(zip(*np.unique(np.round(d1/unit).astype(int), return_counts=True)))}")
d2 = np.concatenate([sim2(TR[Th], 2000, 1450 + i + 10 * j, k=kv)["dec"] for i, Th in enumerate(TR) for j, kv in enumerate((KLO, 1.0001, KHI))])
x = int((d2 > 58000).sum()); print(f"  two channel 24000: max {d2.max():.1f} = {d2.max()/unit:.2f} units; 58000 = {58000/unit:.2f} units; over 58000: {x} (CP upper {cp(x, d2.size)[1]*100:.3f}%)")
from scipy.stats import fisher_exact
print(f"  PR 2/16000 vs FC one-channel pool: Fisher p = {fisher_exact([[2, 16000-2], [int((d1>38500).sum()), d1.size-int((d1>38500).sum())]])[1]:.3f}")
print(f"  CP check: 2/16000 upper {cp(2,16000)[1]*100:.4f}%; 0/24000 upper {cp(0,24000)[1]*100:.4f}%")
