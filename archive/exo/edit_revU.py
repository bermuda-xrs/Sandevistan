# Rev T -> Rev U (FC Rev T minor items 8, 11, 14, 2). Reads shipped Rev T, writes Rev U. Own numbers from benchC_rules_out.json; FC figures quoted as FC's.
import json,sys
O=json.load(open('benchC_rules_out.json'));U=O['revU'];T=O['revT']
src=sys.argv[1] if len(sys.argv)>1 else 'SN5_BenchC_rules_RevT.md'
dst=sys.argv[2:] or ['SN5_BenchC_rules.md','SN5_BenchC_rules_RevU.md']
s=open(src).read()
f1=lambda x:f"{x:.1f}";f2=lambda x:f"{x:.2f}"
def rep(a,b):
    global s; assert s.count(a)==1,(a,s.count(a)); s=s.replace(a,b)
c=U['catch10_ms_e001'];w=U['window_e001_ms'];A=T['arrest']
rep("# S-N5 Limiter placement vs Rules A/B: Bench Rev C rules check, Rev T, 2026-11-19\n",
"# S-N5 Limiter placement vs Rules A/B: Bench Rev C rules check, Rev U, 2026-11-19\n\n"
"*Change log (Rev T to Rev U, FC Rev T minor items 8, 11, 14, 2; text only, no design-rate change, no Rev T number changed):*\n"
"1. Row 8: the T2 recompute uses 0.01 ms Euler (new script block `revU`) or converged, not 0.1 ms Euler. Own 0.01 ms window added.\n"
"2. Row 14: if the worst catch is above the (iv) crossing, B9 FAILS and the case escalates.\n"
"3. Rows 2 and 11: arrest figures given as ranges, not \"well under 1 ms\"; the crossings are stated as instant-catch values.\n")
rep("(iv) 210.4 / 210.1 ms (0.1 ms Euler); FC converged:",
f"(iv) 210.4 / 210.1 ms (0.1 ms Euler); 0.01 ms Euler: {f2(c['b|estop'])} / {f2(c['b|comm'])} and {f2(c['iv|estop'])} / {f2(c['iv|comm'])} ms; FC converged:")
rep("The window is not fixed: recompute both crossings with this script from the measured hold torque T_h",
f"0.01 ms Euler (`revU`): {f2(w['lo'])}–{f2(w['hi'])} ms, width {f2(U['window_e001_width_ms'])} ms. "
"The crossings are instant-catch values: the arm is taken as stopped at the catch time. The window is not fixed: recompute both crossings at 0.01 ms Euler or converged (not 0.1 ms Euler, which sits up to about one timing-resolution step early) from the measured hold torque T_h")
rep("Measured quantity: catch time from drop onset to arrest complete (arm speed zero), so the arrest time is included.",
"Measured quantity: catch time from drop onset to arrest complete (arm speed zero), so the arrest time is included; against instant-catch crossings this overstates the drop by about ω·t_arrest/2, which is on the safe side.")
rep("so (iv) does not help there.",
"so (iv) does not help there. If the measured maximum is above the recomputed (iv) crossing, both options exceed 10°: B9 FAILS, neither (b) nor (iv) is acceptable, and the case escalates to Charlie (via Seren) for a new design decision.")
rep("(iv)'s 210 ms margins are fragile: they are used up by well under 1 ms of arrest time. Own figures",
f"(iv)'s 210 ms margins are fragile: they are used up by under 1 ms of arrest time ({f2(A['iv|comm']['arrest_ms_lin_decel'])}–0.33 ms comm, {f2(A['iv|estop']['arrest_ms_lin_decel'])}–0.90 ms e-stop; own 0.1 ms Euler to FC converged). Own figures")
rep("(worst catch to 10°: (b) 208.2 ms, (iv) 210.1 ms, 0.1 ms Euler; FC converged 208.31 / 210.17 ms; window recomputed from measured T_h;",
f"(worst catch to 10°, instant catch: (b) 208.2 ms, (iv) 210.1 ms, 0.1 ms Euler; {f2(U['catch10_ms_min_e001']['b'])} / {f2(U['catch10_ms_min_e001']['iv'])} ms, 0.01 ms Euler; FC converged 208.31 / 210.17 ms; window recomputed at 0.01 ms Euler or converged from measured T_h; above the (iv) crossing B9 FAILS and escalates;")
rep("Rev D–T blocks at end","Rev D–U blocks at end")
rep("(`revD`–`revT`), log `run_revT.txt` (script output only; exit code in `run_revT.exit`, 0)","(`revD`–`revU`), log `run_revU.txt` (script output only; exit code in `run_revU.exit`, 0)")
rep("`_revT_bak.py`. Edit scripts:","`_revT_bak.py`, `_revU_bak.py`. Edit scripts:")
rep("`edit_revT.py` (Rev S to Rev T, `python3 edit_revT.py SN5_BenchC_rules_RevS.md out.md`).",
"`edit_revT.py` (Rev S to Rev T, `python3 edit_revT.py SN5_BenchC_rules_RevS.md out.md`), `edit_revU.py` (Rev T to Rev U, `python3 edit_revU.py SN5_BenchC_rules_RevT.md out.md`).")
for d in dst: open(d,'w').write(s)
print('ok')
