# FC delta check: S-N5 Bench C rules, Rev P
Fact Checker, 2026-11-16 (KST). Files checked: /workspace/exo/SN5_BenchC_rules.md (identical to _RevP.md), run_revP.txt, run_revP.exit, benchC_rules_out.json O["revP"].
D-2 = A, the rates and the STO band are per doc/Seren. The e-stop tolerance is Charlie's open choice; I make no pick.

## Verdict: **PASS WITH UNVERIFIED ITEMS**
- **H1 is fixed.** §5c, the §4 rate row and risk #12 now state plainly that the 210 ms catch margin holds at the nominal rate only, including the e-stop loss at 150 ms.
- **Every number reproduces.**
- **The open choice is marked "no pick"** and its wording isn't loaded. It is a little uneven: (b) gets fewer fields than (a), and (a) doesn't say what happens on the comm path. Some alternatives go unmentioned (minor N1–N3).
- **No critical WRONG or UNSAFE items.**

## Method
1. **My own full check.** check_benchC_rules_revP.py is the Rev O script plus a REV P block (DOP853, and Euler at 1e-4 / 1e-5 to resolve the labels). I smoke-tested the block first, then ran the full script with cwd /tmp/authA2_inputs. Every earlier FC value reproduces (revO_fc is identical).
2. **HE's script, rerun in /tmp/authA14.** The JSON, run_revP.txt and run_revP.exit ("0") are **byte-identical** to the shipped files. The JSON delta against Rev O is only /revP. numcheck reports 0 misses.
3. **Diff of RevO.md against RevP.md** (diff_revP.txt). Every hunk maps to change-log items 1–6: the title and log, the Rev O log item 3 label (logged as m4), the earlier-logs and script lines, the §4 rate, STO-integrity and step rows, risks #11, #12 and #13, the §5c "Why each rate" lines, the new OPEN CHOICE paragraph, the checklist, P10 and the Appendix. **No unlogged change.**

## Verdict table
The doc gives 0.1 ms Euler values, with 0.01 ms values in brackets. FC = converged DOP853.

| # | Item | Doc | FC | Verdict |
|---|---|---|---|---|
| 1 | §5c: "210 ms margin holds at the nominal rate only" | §5c e-stop and comm lines, §4 rate row, risk #12 | Present in all three | OK |
| 2 | E-stop, highest rate keeping the 210 ms margin, at 150 ms | 20.49 (+2.47 %) [20.50, +2.50 %] | 20.5017 (+2.508 %). Euler 1e-5: +2.505 %; Euler 1e-4: +2.469 % | OK |
| 3 | E-stop at 148 ms | +0.84 % [+0.87 %] | +0.879 % (converged). Euler 1e-5: +0.874 %; 1e-4: +0.836 % | OK. **Resolved:** the doc's +0.87 % is the 0.01 ms Euler value (labelled), my +0.88 % is converged, and the Euler figures sit on the safe side |
| 4 | Comm at 150 / 142 ms | +7.67 % [+7.71 %] / +0.16 % [+0.21 %] | +7.710 % / +0.216 % (converged). Euler 1e-5: +7.706 % / +0.210 % | OK. Same resolution: 0.21 is 0.01 ms Euler and 0.22 is converged |
| 5 | Drops at 21 N·m/s, 210 ms catch | e-stop 10.17 / 10.28°; comm 9.829 / 10.29° | 10.167 / 10.273°; 9.827 / 10.287° | OK |
| 6 | (a) e-stop at 20.4 N·m/s, 210 ms catch: 150 / 160 / 148 ms | 9.968 / 9.497 / 10.08° | 9.966 / 9.495 / 10.074°. Euler 1e-4: 9.968 / 10.077 | OK. These are Euler values but carry no label in the OPEN CHOICE paragraph (m4b) |
| 7 | (a) at 148 ms, keeping the margin needs | <= +0.84 % [+0.87 %] | +0.879 % converged | OK (as row 3) |
| 8 | (a) 200 ms catch at the early edge | 8.493° | 8.490° (Euler 8.4927). Worst k is k_hi | OK. Passes |
| 9 | (a) fast-edge step at 148 / 150 ms | 5.211 / 5.146 N·m arm | 5.2109 / 5.1461 | OK. Inside P10 |
| 10 | (a) P10 and slow edge | "P10 unchanged (set by the slow side)" | Slow edge 19 N·m/s at 148 ms gives 5.5395, so P10 stays 5.540. T09 at 20.4 with STO at 160 ms: 160 ms | OK. Tightening only the fast side doesn't change the slow edge |
| 11 | (a) bench must resolve a +2 % rate edge | stated | — | OK |
| 12 | (b) keep ±5 % and accept the loss | e-stop 10.17° / 10.28°, comm 10.29° at 142 ms | as row 5 | OK |
| 13 | Neutrality: no pick, wording | "OPEN CHOICE for Charlie (no pick)"; "accept the loss" is factual | No recommendation and no loaded wording | OK |
| 14 | Neutrality: same fields for both options | (a): 210 ms results at 3 STO times, 200 ms result, P10, step, bench. (b): 210 ms losses only | (b) doesn't restate its 200 ms result (worst 8.674° / 8.659°, passes), its P10 (unchanged, 5.540 / 5.811), its fast-edge step (5.070 / 5.370), or the bench resolution (±5 %) | MINOR (N1) |
| 15 | Neutrality: comm path | (b) gives comm 10.29° at 142 ms | (a) doesn't say comm stays at ±5 % and **still loses the margin at 142 ms (10.287°)**. Keeping it there needs comm <= +0.22 %, or STO >= 146.8 ms at 21 N·m/s | MINOR (N2) |
| 16 | Neutrality: other options mentioned or excluded? | only the "<= +0.84 %" remark | **Not mentioned and not excluded:** (i) e-stop fast side <= +0.87 %; (ii) moving the e-stop early STO edge later: >= 149.4 ms keeps the 210 ms margin at 20.4, >= 153.4 ms at 21, which conflicts with the 150 ms nominal; (iii) a symmetric ±2 % (a −2 % slow side would cut P10 to the step at 19.6 N·m/s); (iv) a lower nominal rate | MINOR (N3) |
| 17 | m2: P10 is a conformance check only | §4 step row, P10, risk #11; +5.69 % / +8.89 % since Rev M, no human source | +5.690 % / +8.888 % | OK |
| 18 | m3: STO standard and level set by the risk assessment | §4, risk #13, checklist | Present; still open | OK (UNVERIFIED / open) |
| 19 | m4: Euler and converged labels | Rev O log item 3 labelled; H1 numbers bracketed | Labels correct | OK (except m4b) |
| 20 | Optional k_lo item | 54.8 / 57.8 ms late; B9 1.897 / 1.813° | 254.79 / 257.79 ms (54.8 / 57.8 late); 1.897 / 1.813° | OK |
| 21 | Nothing else changed | items 1–6 | Confirmed | OK |

## Fix list (all minor; none blocks PASS)
- **N1: give (b) the same fields as (a).** Add its 200 ms result (8.674° / 8.659°, passes), P10 unchanged (5.540 / 5.811), fast-edge step (5.070 / 5.370 at the early edges) and bench resolution (±5 %).
- **N2: say what (a) means for comm.** State that comm stays at ±5 % under (a) and still loses the 210 ms margin at 142 ms (10.29°). Keeping it would need comm <= +0.22 %, or a later comm early edge.
- **N3: mention or deliberately exclude the other options.** These are the e-stop fast side at <= +0.87 %, a later e-stop early STO edge (>= 149.4 ms at 20.4 N·m/s), a symmetric ±2 % (which lowers P10), and a lower nominal rate.
- **m4b: label the OPEN CHOICE values.** Mark 9.968 / 9.497 / 10.08 / 8.493 as 0.1 ms Euler (converged: 9.966 / 9.495 / 10.074 / 8.490).

## Unverified items (carried over)
- B-A15 human drop model: **UNVERIFIED**.
- STO torque step acceptability: **UNVERIFIABLE** (no source; its own threshold and test are still undefined).
- STO standard and integrity level: open, to be set by the risk assessment.
- P9, P10 and P11: not yet bench-tested.
- §2c end stops; E chain timing (P6/P8); the ±2 % specs; x_act; the 70 N forearm value: **UNVERIFIED**.
- D-2 = A and D-1: per doc/Seren. The e-stop tolerance choice is open (Charlie).

## Files
- Report: /workspace/fc_check/benchC_rules/REPORT_benchC_rules_revP_delta.md
- FC script: check_benchC_rules_revP.py
- FC output: fc_run_revP.txt, fc_out_revP.json
- md diff: diff_revP.txt
- HE rerun: /tmp/authA14

## Appendix: REV P block of check_benchC_rules_revP.py
(The full script is the Rev O script with its output paths renamed, plus this block. Run with python3 and cwd /tmp/authA2_inputs.)
```python
# =====================================================================================
# REV P DELTA CHECK (FC, 2026-11-16): H1 rate limits for the 210 ms catch, open choice (a) e-stop +2 %, k_lo residual
# =====================================================================================
P = {}
def rmax210(kd, s, eul=None):
    if eul is None: f = lambda r: dropM(kd, r, khi, Tcl(khi), sto=s, t_end=0.21) - 10
    else: f = lambda r: dropE(kd, r, khi, Tcl(khi), eul, sto=s, t_end=0.21) - 10
    return brentq(f, 15.0, 30.0, xtol=1e-7)
P["rmax210"] = {}
for kd, ss in (("estop", (0.150, 0.148)), ("comm", (0.150, 0.142))):
    for s in ss:
        r = rmax210(kd, s); re5 = rmax210(kd, s, eul=1e-5); re4 = rmax210(kd, s, eul=1e-4)
        P["rmax210"][f"{kd}_{s*1000:.0f}"] = dict(dop=r, dop_pct=(r/20-1)*100, eul1e5=re5, eul1e5_pct=(re5/20-1)*100, eul1e4=re4, eul1e4_pct=(re4/20-1)*100)
P["r21_210"] = {f"{kd}_{s*1000:.0f}": dropM(kd, 21.0, khi, Tcl(khi), sto=s, t_end=0.21) for kd, ss in (("estop", (0.150, 0.148)), ("comm", (0.150, 0.142))) for s in ss}
rA = 20.4
P["choiceA"] = dict(drop210_150=dropM("estop", rA, khi, Tcl(khi), sto=0.150, t_end=0.21), drop210_160=dropM("estop", rA, khi, Tcl(khi), sto=0.160, t_end=0.21),
                    drop210_148=dropM("estop", rA, khi, Tcl(khi), sto=0.148, t_end=0.21), drop200_148=dropM("estop", rA, khi, Tcl(khi), sto=0.148),
                    drop200_148_worstk=max(dropM("estop", rA, k, Tcl(k), sto=0.148) for k in np.linspace(klo, khi, 41)),
                    drop210_150_eul1e4=dropE("estop", rA, khi, Tcl(khi), 1e-4, sto=0.150, t_end=0.21), drop210_148_eul1e4=dropE("estop", rA, khi, Tcl(khi), 1e-4, sto=0.148, t_end=0.21),
                    step_148=stepf("estop", rA, 0.148), step_150=stepf("estop", rA, 0.150), step_160=stepf("estop", rA, 0.160),
                    P10_slow_edge_unchanged=stepf("estop", 19.0, 0.148), T09_worstk_ms=max(t09M("estop", rA, k, Tcl(k), sto=0.160) for k in np.linspace(klo, khi, 241))*1e3)
# comm under (a) unchanged: still +-5 % -> 21 at 142 ms
P["comm_under_a_21_142_210"] = dropM("comm", 21.0, khi, Tcl(khi), sto=0.142, t_end=0.21)
# alternatives (information only): e-stop lower STO edge needed to keep 210 ms at 20.4 / 21
P["estop_sto_lo_needed_210_ms"] = {f"r{r}": brentq(lambda s: dropM("estop", r, khi, Tcl(khi), sto=s, t_end=0.21) - 10, 0.13, 0.17, xtol=1e-8)*1e3 for r in (20.4, 21.0)}
P["comm_sto_lo_needed_210_ms"] = {f"r{r}": brentq(lambda s: dropM("comm", r, khi, Tcl(khi), sto=s, t_end=0.21) - 10, 0.13, 0.17, xtol=1e-8)*1e3 for r in (20.4, 21.0)}
P["klo_sto_fail"] = dict(T09_estop_ms=t09M("estop", 20, klo, Tcl(klo), sto=None)*1e3, T09_comm_ms=t09M("comm", 20, klo, Tcl(klo), sto=None)*1e3,
                         drop_estop=dropM("estop", 20, klo, Tcl(klo), sto=None), drop_comm=dropM("comm", 20, klo, Tcl(klo), sto=None))
P["P10_growth_pct"] = {"estop": (stepf("estop", 19.0, 0.148)/stepf("estop", 20.0, 0.150) - 1)*100, "comm": (stepf("comm", 19.0, 0.142)/stepf("comm", 20.0, 0.150) - 1)*100}
O["revP_fc"] = P
json.dump(O, open("/workspace/fc_check/benchC_rules/fc_out_revP.json", "w"), indent=1, default=lambda o: float(o) if hasattr(o, "__float__") else str(o))
print("REVP", json.dumps(P, indent=1, default=lambda o: float(o) if hasattr(o, "__float__") else str(o)))
```
