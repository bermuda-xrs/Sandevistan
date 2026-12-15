"""FC round 3 (rerun of round-2 code) add-on: clean-trial false-INVALID rate of the 'just above clean max' decel limits (lattice of 1-ms
second differences: q*fs^2/W^2 per unit). Own code (sim2 from check_PR14_r3_faults.py)."""
src = open("/workspace/fc_check/sessions_r1/check_PR14_r3_faults.py").read()
exec(src.split('print("== R2-A')[0])
unit = q * fs**2 / 15**2
print(f"decel lattice unit {unit:.4f} deg/s^2; PR 38452.148 = {38452.1484375/unit:.4f} units; PR 57678.22 = {57678.22265625/unit:.4f} units; FC 41199 = {41199/unit:.3f}")
TR = {Th: mk(0.0, Th) for Th in (15.0, 20.0, 30.0, 50.0)}
d1 = np.concatenate([sim2(TR[Th], 4000, 900 + i, pivot=False)["dec"] for i, Th in enumerate(TR)])
for lim in (38500.0, 41500.0, 50000.0):
    x = int((d1 > lim).sum()); print(f"  one channel, 1 count, 16000 clean: flagged at {lim:.0f}: {x}/{d1.size} = {x/d1.size*100:.3f}% CI {cp(x,d1.size)[0]*100:.3f}-{cp(x,d1.size)[1]*100:.3f}%; P(>=1 of 59) {1-(1-x/d1.size)**59:.3f}")
d2 = np.concatenate([sim2(TR[Th], 2000, 950 + i + 10 * j, k=kv)["dec"] for i, Th in enumerate(TR) for j, kv in enumerate((KLO, 1.0001, KHI))])
for lim in (55000.0, 58000.0):
    x = int((d2 > lim).sum()); print(f"  two channel, 24000 clean: flagged at {lim:.0f}: {x}/{d2.size} = {x/d2.size*100:.3f}% CI {cp(x,d2.size)[0]*100:.3f}-{cp(x,d2.size)[1]*100:.3f}%")
