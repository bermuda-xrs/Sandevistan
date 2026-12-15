# Rev S -> Rev T (FC Rev S delta #11, #12, #20, #13). Reads the shipped Rev S, writes Rev T. All own numbers from benchC_rules_out.json; FC figures are quoted as FC's.
import json,sys
O=json.load(open('benchC_rules_out.json'));T=O['revT'];RS=O['revS']
src=sys.argv[1] if len(sys.argv)>1 else 'SN5_BenchC_rules_RevS.md'
dst=sys.argv[2:] or ['SN5_BenchC_rules.md','SN5_BenchC_rules_RevT.md']
s=open(src).read()
f1=lambda x:f"{x:.1f}";f2=lambda x:f"{x:.2f}";f3=lambda x:f"{x:.3f}"
def rep(a,b):
    global s; assert s.count(a)==1,(a,s.count(a)); s=s.replace(a,b)
A=T['arrest'];ac,ae=A['iv|comm'],A['iv|estop']
lo,hi=T['window_ms']['lo'],T['window_ms']['hi']
rep("# S-N5 Limiter placement vs Rules A/B: Bench Rev C rules check, Rev S, 2026-11-19\n",
"# S-N5 Limiter placement vs Rules A/B: Bench Rev C rules check, Rev T, 2026-11-19\n\n"
"*Change log (Rev S to Rev T, FC Rev S delta report 1 of 3; text only, no design-rate change, no Rev S number changed):*\n"
"1. #12: FC #29 restated the right way round: the (iv) 210 ms margins are used up by well under 1 ms of arrest time, so they are fragile. Own arrest figures added (new script block `revT`).\n"
"2. #11: switch trigger T2 made measurable: window recomputed from measured hold torque, statistic (maximum over trials, including arrest) and timing resolution named.\n"
"3. #20: basis tags (0.1 ms Euler vs FC converged) on every catch-time figure in §5c and the checklist.\n"
"4. #13: `edit_revS.py` now reproduces the shipped Rev S byte for byte from Rev R; Rev T is produced by `edit_revT.py` from Rev S, with no hand edits.\n")
rep("Worst-corner catch time at which the drop reaches 10° (fast +5 %, early STO edge, 0.1 ms Euler, B-A15): (b) 208.3 ms e-stop / 208.2 ms comm; (iv) 210.4 / 210.1 ms.",
"Worst-corner catch time at which the drop reaches 10° (fast +5 %, early STO edge, B-A15): (b) 208.3 ms e-stop / 208.2 ms comm; (iv) 210.4 / 210.1 ms (0.1 ms Euler); FC converged: 208.37 / 208.31 and 210.45 / 210.17 ms (FC figures, not from this script).")
rep("(T2) a bench B-A15 test (catch time including arrest, hold torque) shows a worst catch later than 208.2 ms but no later than 210.1 ms.",
f"(T2) a bench B-A15 test puts the worst catch inside the switch window. "
f"Window at nominal hold torque: {f1(lo)}–{f1(hi)} ms (0.1 ms Euler, width {f1(T['window_width_ms'])} ms); FC converged 208.31–210.17 ms. "
"The window is not fixed: recompute both crossings with this script from the measured hold torque T_h (FC: the window moves about 0.65 ms per 10 % of T_h) and use those, not the nominal values. "
f"Measured quantity: catch time from drop onset to arrest complete (arm speed zero), so the arrest time is included. "
f"Statistic: the maximum over all trials, at least {T['n_trials_min']} trials per subject and condition (assumption). "
f"Timing resolution: {f1(T['timing_res_ms'])} ms or finer (at most 1/10 of the window width, rounded down to the sim step). "
"Switch if that maximum is above the recomputed (b) crossing and at or below the recomputed (iv) crossing.")
rep("FC's converged margins and its arrest-time check (#29: (iv) margins survive well under 1 ms of arrest time) are FC's figures, in /workspace/fc_check/benchC_rules/REPORT_5c_compare.md, and are not reproduced by this script.",
f"(iv)'s 210 ms margins are fragile: they are used up by well under 1 ms of arrest time. Own figures (0.1 ms Euler, linear deceleration from the catch speed): comm margin {f3(ac['margin_deg'])}° at {f1(ac['omega_dps'])} °/s is used up by {f2(ac['arrest_ms_lin_decel'])} ms; e-stop margin {f3(ae['margin_deg'])}° at {f1(ae['omega_dps'])} °/s by {f2(ae['arrest_ms_lin_decel'])} ms. "
"FC #29 (converged): 0.33 ms comm, 0.90 ms e-stop. FC's converged margins and #29 are FC's figures, in /workspace/fc_check/benchC_rules/REPORT_5c_compare.md.")
rep("(worst catch to 10°: (b) 208.2 ms, (iv) 210.1 ms; B-A15 catch time including arrest UNVERIFIED);",
f"(worst catch to 10°: (b) {f1(RS['catch10_ms_min']['b'])} ms, (iv) {f1(RS['catch10_ms_min']['iv'])} ms, 0.1 ms Euler; FC converged 208.31 / 210.17 ms; window recomputed from measured T_h; max over >= {T['n_trials_min']} trials, timing resolution <= {f1(T['timing_res_ms'])} ms; B-A15 catch time including arrest UNVERIFIED);")
rep("Rev D–S blocks at end","Rev D–T blocks at end")
rep("(`revD`–`revS`), log `run_revS.txt` (script output only; exit code in `run_revS.exit`, 0)","(`revD`–`revT`), log `run_revT.txt` (script output only; exit code in `run_revT.exit`, 0)")
rep("`_revS_bak.py`. Rev S edit script: `edit_revS.py`.","`_revS_bak.py`, `_revT_bak.py`. Edit scripts: `edit_revS.py` (Rev R to Rev S, `python3 edit_revS.py SN5_BenchC_rules_RevR_final_bak.md out.md`), `edit_revT.py` (Rev S to Rev T, `python3 edit_revT.py SN5_BenchC_rules_RevS.md out.md`).")
for d in dst: open(d,'w').write(s)
print('ok')
