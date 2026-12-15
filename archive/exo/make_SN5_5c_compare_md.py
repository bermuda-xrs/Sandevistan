import json, datetime
R = json.load(open("SN5_5c_compare_out.json")); G = R["grid"]; O = R["opts"]
f3 = lambda x: f"{x:.3f}"; f1 = lambda x: f"{x:.1f}"; f2 = lambda x: f"{x:.2f}"
def g(o, kd, rn, s, cn): return G[f"{o}|{kd}|{rn}|{s}|{cn}"]
def st(x): return "holds" if x <= 10 else "LOST"
L = []; A = L.append
A("# S-N5 §5c comparison: option (b) vs option (iv), Rev R model")
A("Rev A, 2026-11-17. Hardware Engineer. Model: calc_SN5_benchC_rules.py (Rev R), loaded unchanged. Script: calc_SN5_5c_compare_b_vs_iv.py, output SN5_5c_compare_out.json, md built from that json by make_SN5_5c_compare_md.py.")
A("")
A("**Integrator basis.** Every degree figure is 0.1 ms Euler (the Rev R basis) unless tagged [0.01 ms], which is 0.01 ms Euler. This script has no converged (step → 0) run. Catch-time crossings are found to the 0.1 ms step.")
A("")
A("## 1. Model and inputs")
A("Arm at k_hi, clamp start. Euler step: a = (k·T(t) + T_h − G_arm·sin θ − b_h·ω)/J. T(t) = clamp torque, held until the path's detect delay t_d, then ramped down at rate r, then zeroed at STO. Drop = 90° − θ at the catch time t_c. The model has no motion after the catch, so the drop at t_c is the peak angle.")
A("")
A("| Input | (b) | (iv) |")
A("|---|---|---|")
for kd, nm in (("nom", "Nominal rate, e-stop and comm (N·m/s)"), ("slow", "Slow edge −5 % (N·m/s)"), ("fast", "Fast edge +5 % (N·m/s)")):
    A(f"| {nm} | {f2(O['b'][kd])} | {f2(O['iv'][kd])} |")
A("| EMG rate (N·m/s) | 50 ±5 % (unchanged) | 50 ±5 % (unchanged) |")
A("| STO band (ms) | e-stop 148–160, comm 142–160 | same |")
A("")
A("The EMG path has no STO under D-2 = A, so its angle does not depend on STO time and is the same under (b) and (iv). E-stop at 142 ms is outside its 148 ms band edge and is shown only because the brief asked for it.")
A("")
A("## 2. One-table comparison (worst corner = fast rate +5 %)")
A("| Item | (b) 20 ±5 % | (iv) 19 ±5 % |")
A("|---|---|---|")
for kd, nm in (("estop", "E-stop"), ("comm", "Comm")):
    for s in ("142", "148", "150"):
        tag = " (outside band)" if (kd == "estop" and s == "142") else ""
        A(f"| {nm} peak at STO {s} ms{tag}, 200 / 210 ms catch (°) | {f3(g('b',kd,'fast',s,'nom'))} / {f3(g('b',kd,'fast',s,'late10'))} | {f3(g('iv',kd,'fast',s,'nom'))} / {f3(g('iv',kd,'fast',s,'late10'))} |")
E = R["emg"]
A(f"| EMG peak, 52.5 N·m/s, no STO, 200 / 210 ms catch (°) | {f3(E['fast|nom'])} / {f3(E['fast|late10'])} | same |")
for kd, nm in (("estop", "E-stop"), ("comm", "Comm")):
    lo = "148" if kd == "estop" else "142"
    A(f"| 210 ms margin, {nm}, at 150 / {lo} ms (°) | {st(g('b',kd,'fast','150','late10'))} / {st(g('b',kd,'fast',lo,'late10'))} | {st(g('iv',kd,'fast','150','late10'))} / {st(g('iv',kd,'fast',lo,'late10'))} |")
A(f"| 210 ms margin, EMG | {st(E['fast|late10'])} | same |")
Fn = R["fine"]
A(f"| Worst 210 ms margin, 10° − drop [0.01 ms] (°) | e-stop {f3(10-Fn['b|estop|fast_early_210'])}, comm {f3(10-Fn['b|comm|fast_early_210'])} | e-stop {f3(10-Fn['iv|estop|fast_early_210'])}, comm {f3(10-Fn['iv|comm|fast_early_210'])} |")
A(f"| B9 at 200 ms catch, worst corner (pass at ≤ 10°) | PASS, max {f3(max(g('b','estop','fast','148','nom'), g('b','comm','fast','142','nom')))}° | PASS, max {f3(max(g('iv','estop','fast','148','nom'), g('iv','comm','fast','142','nom')))}° |")
C = R["catch10"]
A(f"| Catch time at which drop reaches 10°, worst corner, e-stop / comm (ms) | {f1(C['b|estop|fast_early'])} / {f1(C['b|comm|fast_early'])} | {f1(C['iv|estop|fast_early'])} / {f1(C['iv|comm|fast_early'])} |")
A(f"| B-A15 catch −20 % (160 ms), worst (°) | {f3(max(g('b','estop','fast','148','m20'), g('b','comm','fast','142','m20')))} PASS | {f3(max(g('iv','estop','fast','148','m20'), g('iv','comm','fast','142','m20')))} PASS |")
A(f"| B-A15 catch +20 % (240 ms), worst (°) | {f3(max(g('b','estop','fast','148','p20'), g('b','comm','fast','142','p20')))} FAIL | {f3(max(g('iv','estop','fast','148','p20'), g('iv','comm','fast','142','p20')))} FAIL |")
H = R["hold"]
A(f"| B-A15 hold torque −20 %, 200 ms catch, worst (°) | {f3(max(H['b|estop|0.8|200'], H['b|comm|0.8|200']))} PASS | {f3(max(H['iv|estop|0.8|200'], H['iv|comm|0.8|200']))} PASS |")
S = R["steps"]; D = R["delta"]
A(f"| P10 STO step limit, slow edge at early STO, e-stop / comm (N·m arm) | {f3(S['b|estop|P10'])} / {f3(S['b|comm|P10'])} | {f3(S['iv|estop|P10'])} / {f3(S['iv|comm|P10'])} (+{f2(D['estop|P10'])} % / +{f2(D['comm|P10'])} %) |")
A(f"| Nominal STO step at 150 ms, e-stop / comm (N·m arm) | {f3(S['b|estop|nom150'])} / {f3(S['b|comm|nom150'])} | {f3(S['iv|estop|nom150'])} / {f3(S['iv|comm|nom150'])} (+{f2(D['estop|nom150'])} % / +{f2(D['comm|nom150'])} %) |")
A("| Design change needed | None. This is D-4 as it stands. | D-2 rate change, a full §5c / P9 / P10 rerun, and a full FC check |")
A("")
A("## 3. Peak angles, full grid (°, 0.1 ms Euler, 200 / 210 ms catch)")
A("| Option | Path | Rate | STO 142 | STO 148 | STO 150 | STO 160 |")
A("|---|---|---|---|---|---|---|")
for o in ("b", "iv"):
    for kd in ("estop", "comm"):
        for rn in ("slow", "nom", "fast"):
            cells = " | ".join(f"{f3(g(o,kd,rn,s,'nom'))} / {f3(g(o,kd,rn,s,'late10'))}" for s in ("142", "148", "150", "160"))
            A(f"| ({o}) | {kd} | {rn} {f2(O[o][rn])} | {cells} |")
A(f"| both | EMG | 47.5 / 50 / 52.5 | no STO: {f3(E['slow|nom'])} / {f3(E['slow|late10'])}, {f3(E['nom|nom'])} / {f3(E['nom|late10'])}, {f3(E['fast|nom'])} / {f3(E['fast|late10'])} | | | |")
A("")
A("## 4. B-A15 sensitivity (±20 %)")
A("B-A15 is UNVERIFIED. Its parameters are: catch time t_c = 200 ms, human hold torque T_h = G_arm − k·T_0 held constant until the catch, and human damping b_h = 0. The sweep varies **one parameter at a time**, with the other at nominal, at the worst corner (fast rate, early STO edge). b_h is 0, so ±20 % leaves it at 0. It is not swept and stays an open item.")
A("")
A("| Parameter | Value | (b) e-stop / comm (°) | (iv) e-stop / comm (°) | EMG 52.5 (°) |")
A("|---|---|---|---|---|")
for cn, lab in (("m20", "160 ms (−20 %)"), ("nom", "200 ms"), ("late10", "210 ms"), ("p20", "240 ms (+20 %)")):
    A(f"| t_c | {lab} | {f3(g('b','estop','fast','148',cn))} / {f3(g('b','comm','fast','142',cn))} | {f3(g('iv','estop','fast','148',cn))} / {f3(g('iv','comm','fast','142',cn))} | {f3(E['fast|'+cn])} |")
for hs in ("0.8", "1.0", "1.2"):
    for tc in ("200", "210"):
        A(f"| T_h × {hs} | t_c {tc} ms | {f3(H[f'b|estop|{hs}|{tc}'])} / {f3(H[f'b|comm|{hs}|{tc}'])} | {f3(H[f'iv|estop|{hs}|{tc}'])} / {f3(H[f'iv|comm|{hs}|{tc}'])} | {f3(E['fast|hold'+hs]) if tc=='200' else '—'} |")
A("")
A("**10° crossings, worst corner.**")
A("")
A("| Crossing | (b) e-stop / comm | (iv) e-stop / comm | EMG 52.5 |")
A("|---|---|---|---|")
A(f"| t_c at 10°, T_h nominal (ms) | {f1(C['b|estop|fast_early'])} / {f1(C['b|comm|fast_early'])} | {f1(C['iv|estop|fast_early'])} / {f1(C['iv|comm|fast_early'])} | {f1(E['catch10_fast'])} |")
for hs in ("0.8", "1.2"):
    A(f"| t_c at 10°, T_h × {hs} (ms) | {f1(C[f'b|estop|fast_early|hold{hs}'])} / {f1(C[f'b|comm|fast_early|hold{hs}'])} | {f1(C[f'iv|estop|fast_early|hold{hs}'])} / {f1(C[f'iv|comm|fast_early|hold{hs}'])} | {f1(E[f'catch10_fast|hold{hs}'])} |")
H10 = R["hold10"]
hz = lambda x: "passes at T_h = 0" if x < 1e-6 else f3(x)
for cn, lab in (("nom", "200"), ("late10", "210")):
    A(f"| Lowest T_h scale that keeps ≤ 10°, t_c {lab} ms | {hz(H10[f'b|estop|{cn}'])} / {hz(H10[f'b|comm|{cn}'])} | {hz(H10[f'iv|estop|{cn}'])} / {hz(H10[f'iv|comm|{cn}'])} | {hz(H10[f'emg|{cn}'])} |")
A("")
hd = sorted([(1-H10['iv|estop|late10'])*100, (1-H10['iv|comm|late10'])*100])
A(f"At a 200 ms catch, B9 passes on every path even with no human hold torque (scale searched over 0–3). At 210 ms, (b) needs more hold torque than nominal, and (iv) can lose {f1(hd[0])}–{f1(hd[1])} % of it before failing.")
A("")
A(f"Both options fail B9 if the catch is 20 % slow (240 ms), and so does EMG, which does not depend on the option. (iv) moves the worst-corner 10° crossing by only about {f1(min(C['iv|estop|fast_early'],C['iv|comm|fast_early'])-min(C['b|estop|fast_early'],C['b|comm|fast_early']))} ms. The ±20 % B-A15 band is ±40 ms.")
A("")
A("## 5. What (iv) would change")
A(f"- D-2 / D-4 rates: e-stop and comm go from 20 to {f2(O['iv']['nom'])} N·m/s nominal, ±5 % ({f2(O['iv']['slow'])}–{f2(O['iv']['fast'])}). EMG stays at 50 N·m/s.")
A(f"- P10 STO step limit: e-stop {f3(S['b|estop|P10'])} → {f3(S['iv|estop|P10'])}, comm {f3(S['b|comm|P10'])} → {f3(S['iv|comm|P10'])} N·m arm.")
A(f"- Nominal STO step at 150 ms: e-stop {f3(S['b|estop|nom150'])} → {f3(S['iv|estop|nom150'])}, comm {f3(S['b|comm|nom150'])} → {f3(S['iv|comm|nom150'])} N·m arm. STO step acceptability is still UNVERIFIED.")
A("- Rerun needed: §5c, P9, P10, the rate rows in §4, and the T09 / B9 test numbers. Then a full FC check, not a text-only check.")
A("- STO bands, B9 limit and catch model stay as they are.")
A("")
A("## 6. Recommendation (engineering opinion, not a computed result; Charlie decides)")
gain_ms = min(C['iv|estop|fast_early'],C['iv|comm|fast_early'])-min(C['b|estop|fast_early'],C['b|comm|fast_early'])
gain_deg = max(g('b','estop','fast','148','nom'), g('b','comm','fast','142','nom')) - max(g('iv','estop','fast','148','nom'), g('iv','comm','fast','142','nom'))
ratio = 40.0/gain_ms
A(f"Keep (b). (iv) buys a small margin: {f1(gain_ms)} ms of catch time and {f3(gain_deg)}° at the 200 ms catch. It also restores the 210 ms margin on every corner. That margin is thin, though: comm keeps only {f3(10-Fn['iv|comm|fast_early_210'])}° [0.01 ms], and it is lost again at T_h × 0.8. The B-A15 uncertainty (±40 ms at ±20 %) is {f1(ratio)} times bigger than what (iv) gains, and EMG fails at 240 ms either way. The cost of (iv) is real: STO steps go up {f2(min(D.values()))}–{f2(max(D.values()))} % and it needs a full rerun and recheck. Better next step: test B-A15 (catch time and hold torque) on the bench.")
A("")
A("Choose (iv) instead if Charlie wants the 210 ms late-catch margin to hold at every band corner as a stated rule. Then accept the larger STO step and the rerun.")
A("")
A("## 7. Open risks")
A("1. B-A15 human model UNVERIFIED (catch time, hold torque, b_h = 0). This dominates both options.")
A("2. STO step acceptability UNVERIFIED (higher under (iv)).")
A("3. Results are at k_hi only. Item 4 matches Rev Q's max over the full k sweep, so k_hi is the worst case for these corners.")
X = R["xcheck"]
A(f"4. Cross-check against Rev Q: (b) comm 142 / 210 = {f3(X['b_comm_142_210'])} vs {f3(X['revQ_b_comm'])}; (iv) comm = {f3(X['iv_comm_142_210'])} vs {f3(X['revQ_iv_comm'])}.")
A("")
A("## Appendix: scripts")
A("### calc_SN5_5c_compare_b_vs_iv.py"); A("```python"); A(open("calc_SN5_5c_compare_b_vs_iv.py").read().rstrip()); A("```")
A("### make_SN5_5c_compare_md.py"); A("```python"); A(open("make_SN5_5c_compare_md.py").read().rstrip()); A("```")
R["derived"] = dict(emg_rates=[47.5, 50.0, 52.5], hold_scales=[0.8, 1.0, 1.2],
    margin_fine={k: 10 - v for k, v in Fn.items()}, gain_ms=gain_ms, gain_deg=gain_deg, ratio=ratio, iv_hold_headroom_pct=hd)
json.dump(R, open("SN5_5c_compare_out.json", "w"), indent=1)
open("SN5_5c_compare_b_vs_iv.md", "w").write("\n".join(L) + "\n")
