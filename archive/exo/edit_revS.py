import json,re
O=json.load(open('benchC_rules_out.json'));R=O['revS']
import sys
src=sys.argv[1] if len(sys.argv)>1 else 'SN5_BenchC_rules_RevR_final_bak.md'
dst=sys.argv[2:] or ['SN5_BenchC_rules.md','SN5_BenchC_rules_RevS.md']
L=open(src).read().split('\n')
f1=lambda x:f"{x:.1f}";f2=lambda x:f"{x:.2f}";f3=lambda x:f"{x:.3f}"
c=R['catch10_ms'];P=R['P10']
rmin,rmax=f2(R['step_rise_pct_min']),f2(R['step_rise_pct_max'])
assert rmin=='3.60' and rmax=='5.71'
assert all(R['P10_is_grid_max'].values())
# swap D-3/D-4 in body (lines after Rev R log, idx>=11)
for i in range(11,len(L)):
    L[i]=L[i].replace('D-3','@@X').replace('D-4','D-3').replace('@@X','D-4')
s='\n'.join(L)
def rep(a,b):
    global s; assert s.count(a)==1,(a,s.count(a)); s=s.replace(a,b)
rep("# S-N5 Limiter placement vs Rules A/B: Bench Rev C rules check, Rev R, 2026-11-16",
"# S-N5 Limiter placement vs Rules A/B: Bench Rev C rules check, Rev S, 2026-11-19\n\n"
"*Change log (Rev R to Rev S; text only, no design-rate change; rates 20 / 20 / 50 N·m/s, ±5 %; no Rev R number changed):*\n"
"1. Decision labels swapped to match Notion: D-3 = Innovator Idea 1 kept under study; D-4 = §5c option (b). Applied to the body (§4 rate row, risk #12, §5c, checklist). The Rev R and older change logs keep their old labels as history (their \"D-3\" = today's D-4 and vice versa).\n"
"2. §5c comm-path note title fixed: \"under (a), (b), (i) and (ii)\".\n"
"3. §5c: (iv) relabelled from rejected to named backup; reconfirmation note added (Charlie, 2026-11-19) with switch triggers.\n"
f"4. Compare figures folded in from SN5_5c_compare_b_vs_iv.md as corrected by FC (#28, #26): STO-step rise across all corners {rmin}–{rmax} % ((iv) vs (b)); P10 limit is the slow edge (−5 %) at the early STO edge, not the fast corner. New script block `revS` computes both; nothing else changed.\n")
rep("The table is kept as the decision record; (a), (i), (ii), (iii) and (iv) are rejected options.",
"The table is kept as the decision record; (a), (i), (ii) and (iii) are rejected options; (iv) is the named backup (note below).")
rep("| (b) keep ±5 % (CHOSEN, D-4) |","| (b) keep ±5 % (CHOSEN, D-4, reconfirmed 2026-11-19) |")
rep("| (iv) lower nominal 19 N·m/s ±5 % (rejected) |","| (iv) lower nominal 19 N·m/s ±5 % (named backup, not adopted) |")
rep("P10 limits +4.03 % / +3.60 % vs Rev O;",
f"P10 limits +4.03 % / +3.60 % vs Rev O (slow edge −5 %, early STO edge); STO-step rise vs (b) {rmin}–{rmax} % across all rate corners and STO edges (max at e-stop, fast, 160 ms);")
rep("Comm path under (a), (i) and (ii):","Comm path under (a), (b), (i) and (ii):")
note=(f"**D-4 reconfirmed (Charlie, relayed by Seren, 2026-11-19): (b) stays; (iv) is the named backup, not adopted.** "
f"Worst-corner catch time at which the drop reaches 10° (fast +5 %, early STO edge, 0.1 ms Euler, B-A15): (b) {f1(c['b|estop'])} ms e-stop / {f1(c['b|comm'])} ms comm; (iv) {f1(c['iv|estop'])} / {f1(c['iv|comm'])} ms. "
"Switch (b) to (iv) only if one of these happens: "
"(T1) Charlie makes the 210 ms late-catch margin at every rate corner and STO edge a hard rule ((b) loses it, see table); "
f"(T2) a bench B-A15 test (catch time including arrest, hold torque) shows a worst catch later than {f1(R['catch10_ms_min']['b'])} ms but no later than {f1(R['catch10_ms_min']['iv'])} ms. "
f"Above {f1(R['catch10_ms_min']['iv'])} ms both options fail, so (iv) does not help. "
"FC's converged margins and its arrest-time check (#29: (iv) margins survive well under 1 ms of arrest time) are FC's figures, in /workspace/fc_check/benchC_rules/REPORT_5c_compare.md, and are not reproduced by this script. "
f"Switching costs: a design-rate change (19 N·m/s), larger STO steps ({rmin}–{rmax} %), P10 limits {f3(P['iv|estop'])} / {f3(P['iv|comm'])} N·m arm (from {f3(P['b|estop'])} / {f3(P['b|comm'])}), and a rerun of §5c, P9 and P10.\n")
rep("Note (D-3, Charlie): Innovator Idea 1", note+"\nNote (D-3, Charlie): Innovator Idea 1")
rep("Innovator Idea 1 under study (D-3), not adopted;",
f"Innovator Idea 1 under study (D-3), not adopted; (iv) backup switch triggers T1/T2 (worst catch to 10°: (b) {f1(R['catch10_ms_min']['b'])} ms, (iv) {f1(R['catch10_ms_min']['iv'])} ms; B-A15 catch time including arrest UNVERIFIED);")
# appendix
rep("Rev D–R blocks at end","Rev D–S blocks at end")
rep("(`revD`–`revR`), log `run_revR.txt` (script output only; exit code in `run_revR.exit`)","(`revD`–`revS`), log `run_revS.txt` (script output only; exit code in `run_revS.exit`, 0)")
rep("`_revR_bak.py`.","`_revR_bak.py`, `_revS_bak.py`. Rev S edit script: `edit_revS.py`.")
# post-edits made after the first run (folded in so this script reproduces the shipped Rev S)
rep("These were further variants of the same choice; not taken (D-4 = (b)).","(a), (i) and (ii) were further variants of the same choice and were not taken; (b) is chosen (D-4).")
rep("Above 210.1 ms both options fail, so (iv) does not help.","Above 210.1 ms (iv) also fails on comm, and above 210.4 ms it fails on both paths, so (iv) does not help there.")
rep("Comm path under (a), (b), (i) and (ii): comm stays at ±5 % and still loses the 210 ms margin at its 142 ms early edge (10.29° at 21 N·m/s).",
    "Comm path under (a), (b), (i), (ii) and (iii): comm loses the 210 ms margin at its 142 ms early edge in every one of these (10.29° at 21 N·m/s with ±5 % under (a), (b), (i) and (ii); 10.11° at 20.4 N·m/s with ±2 % under (iii)); only (iv) holds it (9.975°).")
rep("Keeping it there needs either","For the ±5 % variants, keeping it there needs either")
rep("(a), (i) and (ii) were further variants of the same choice and were not taken;","(a), (i), (ii) and (iii) were not taken;")
rep('2. §5c comm-path note title fixed: "under (a), (b), (i) and (ii)".','2. §5c comm-path note title fixed: "under (a), (b), (i), (ii) and (iii)" (comm also loses the 210 ms margin under (iii), 10.11° at 142 ms; per Innovator / Seren, FC Rev R delta #9).')
for d in dst: open(d,'w').write(s)
print('ok')
