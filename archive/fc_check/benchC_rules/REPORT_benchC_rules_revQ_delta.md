# FC delta check: S-N5 Bench C rules, Rev Q
Fact Checker, 2026-11-16 (KST). Files checked: /workspace/exo/SN5_BenchC_rules.md (identical to _RevQ.md; _RevP.md kept), run_revQ.txt, run_revQ.exit, benchC_rules_out.json O["revQ"].
D-2 = A, the rates, ±5 % and the STO bands are per doc/Seren. The §5c tolerance choice is Charlie's; I checked it for accuracy and neutrality only and make no pick.

## Verdict: **PASS WITH UNVERIFIED ITEMS**
- **N1, N2, N3 and m4b are all addressed.**
- **Every number in the new §5c option table reproduces.** I computed each one independently from the option definitions before opening HE's JSON. The doc gives 0.1 ms Euler values; converged values are 0.002–0.003° lower, on the safe side.
- **The table is neutral:** every option has the same fields, and the doc says "none is recommended".
- **No critical WRONG or UNSAFE items.** There are five minor fixes.

## Method
1. **My own full check.** check_benchC_rules_revQ.py is the Rev P script plus a REV Q block. The block uses DOP853 converged, plus Euler at 1e-4 (to match the doc's labels) and 1e-5 (to match its 0.01 ms values). I smoke-tested it first, then ran the full script with cwd /tmp/authA2_inputs. Every earlier FC value reproduces (revP_fc is identical).
2. **HE's script, rerun in /tmp/authA15.** The JSON, run_revQ.txt and run_revQ.exit ("0") are **byte-identical** to the shipped files. The JSON delta against Rev P is only /revQ. numcheck reports 0 misses.
3. **Diff of RevP.md against RevQ.md** (diff_revQ.txt): seven hunks, covering the title and log, the earlier-logs and script lines, the §4 rate row ("both paths"), the §5c OPEN CHOICE block (now a table, a comm note, the m4b line and the Innovator note), the checklist and the Appendix. All are logged under items 1–6. **No unlogged change.**

## Verdict table: §5c option table
Doc = 0.1 ms Euler. FC converged values are in brackets. "e / c" = e-stop / comm.

| Field | (a) e-stop +2 % | (b) keep ±5 % | (i) e-stop +0.8 % | (ii) (a) with e-stop early edge 150 ms | (iii) ±2 % both paths | (iv) nominal 19 ±5 % | Verdict |
|---|---|---|---|---|---|---|---|
| 200 ms catch, fast rate, early edge (e / c) | 8.493 / 8.659 [8.490 / 8.656] | 8.674 / 8.659 [8.671 / 8.656] | 8.420 / 8.659 [8.418 / 8.656] | 8.402 / 8.659 [8.400 / 8.656] | 8.493 / 8.494 [8.490 / 8.492] | 8.357 / 8.371 [8.355 / 8.368] | OK. All pass; worst k is k_hi |
| 210 ms e-stop at 150 ms / early edge | 9.968 holds / 10.08 lost [9.966 / 10.074] | 10.17 / 10.28 lost [10.167 / 10.273] | 9.888 / 9.998 hold [9.885 / **9.995**] | 9.968 / 9.968 hold [9.966] | 9.968 / 10.08 lost | 9.817 / 9.928 hold [9.815 / 9.925] | OK (row m4 below) |
| 210 ms comm at 150 ms / 142 ms | 9.829 holds / 10.29 lost [9.827 / 10.287] | same | same | same | 9.637 / 10.11 lost [9.635 / 10.107] | 9.493 / 9.975 hold [9.491 / 9.972] | OK |
| P10 (slow rate, early edge; e / c) | 5.540 / 5.811 | 5.540 / 5.811 | 5.540 / 5.811 | 5.479 / 5.811 | 5.399 / 5.678 | 5.763 / 6.020 | OK (5.5395 / 5.8108; 5.4792; 5.3987 / 5.6785; 5.7625 / 6.0202) |
| Fast-edge step (e / c) | 5.211 / 5.370 | 5.070 / 5.370 | 5.267 / 5.370 | 5.146 / 5.370 | 5.211 / 5.502 | 5.317 / 5.601 | OK. Every step is inside its row's P10 |
| Bench resolution | e +2 %, c ±5 % | ±5 % | e +0.8 %, c ±5 % | e +2 % and no early STO tolerance (150–160 ms) | ±2 % | ±5 % | OK |
| Other effects | comm unchanged | none beyond the losses shown | tightest e-stop edge | needs ≥149.4 ms [149.36]; the ±5 % variant (≥153.4 [153.38]) is excluded | P10 −2.54 % / −2.28 % against Rev O [−2.543 / −2.277] | design-rate change; nominal step at 150 ms 5.479 / 5.570 [5.4792 / 5.5697]; P10 +4.03 % / +3.60 % [+4.026 / +3.605]; B9 at 19 N·m/s, 150 ms: 7.974 / 7.688 [7.971 / 7.686] | OK |

## Verdict table: other items
| # | Item | Doc | FC | Verdict |
|---|---|---|---|---|
| 1 | N1: equal fields; (b) carries its 200 ms result, P10, step and bench resolution; 5.070 / 5.370 labelled as 21 N·m/s at 148 / 142 ms | table plus header note | All fields present for all six rows. Label correct | OK |
| 2 | N2: comm under (a), (i), (ii) still loses the 210 ms margin at 142 ms; keep needs comm <= +0.16 % [0.01 ms +0.21 %] or STO >= 146.8 ms | note under the table, change-log item 2 | +0.161 % (Euler 1e-4), +0.210 % (1e-5), +0.216 % converged; STO >= 146.82 ms | OK |
| 3 | N3: alternatives (i)–(iv) added, with the excluded variant explained | rows (i)–(iv) | (i) is +0.8 % = Euler limit +0.836 % rounded down (converged +0.879 %). (ii) 150 ms = 149.36 rounded up. (iv) 19 = floor(min(20.17, 20.03) / 1.05) = floor(19.08) | OK. The definitions behind each row are sound |
| 4 | m4b: (a) values labelled 0.1 ms Euler, with 0.01 ms values | 9.966 / 9.495 / 10.075 / 8.491 | Euler 1e-5: 9.9661 / 9.4949 / 10.0745 / 8.4906 | OK |
| 5 | Neutrality | "none is recommended"; same fields; factual "Other effects" | No pick and no loaded wording. Each row's cost appears in the same columns. (iv) is correctly flagged as a design-rate change outside a text-only revision | OK |
| 6 | Innovator damping note | "under FC review … not described or adopted" | Neutral, logged (item 5) | OK |
| 7 | Consistency elsewhere | §4 rate row says "§5c table, both paths"; checklist updated | **Risk #12 still ends "Open choice for Charlie (§5c): tighten the e-stop fast side to +2 %, or accept the loss."** That is the old two-option framing | MINOR (Q1) |
| 8 | Nothing else changed | items 1–6 | Confirmed | OK |

## Fix list (all minor)
- **Q1: update risk #12.** Its last sentence still presents the choice as two options. Point it to the §5c table with options (a), (b) and (i)–(iv), and note that comm loses the margin at 142 ms under (a), (i) and (ii).
- **Q2: rename the "Step size (m4b):" paragraph.** It is about integrator time step, but reads as the STO torque step. Call it "Integrator step (m4b)".
- **Q3: fix the table header or add a T09 column.** The header says "Values are B9/T09 at k_hi" but there is no T09 column. T09 = 160 ms (STO) in every row at the late edge, by my check. Either add that or drop "T09".
- **Q4 (information): note the near-zero margins.** Under (i), the e-stop early-edge margin at a 210 ms catch is 0.002° (Euler) or 0.005° (converged). Under (iv), the comm early edge has 0.025° / 0.028°. Like the existing comm-edge note, these "holds" are essentially zero-margin and could say so.
- **Q5 (symmetry nit): state (ii)'s P10 change in "Other effects".** (ii) lowers the e-stop P10 to 5.479 (−1.09 % against Rev O). It shows in the P10 column, but unlike (iii) and (iv) it isn't stated there.

## Unverified items (unchanged)
- B-A15 human drop model: **UNVERIFIED**.
- STO torque step acceptability: **UNVERIFIABLE** (no source; its own threshold and test are still undefined).
- STO standard and integrity level: open, to be set by the risk assessment.
- P9, P10 and P11: not yet bench-tested.
- §2c end stops; E chain timing (P6/P8); the ±2 % specs; x_act; the 70 N forearm value: **UNVERIFIED**.
- D-2 = A and D-1: per doc/Seren. The §5c tolerance choice is open (Charlie). The shorted-phase damping ideas are not adopted.

## Files
- Report: /workspace/fc_check/benchC_rules/REPORT_benchC_rules_revQ_delta.md
- FC script: check_benchC_rules_revQ.py
- FC output: fc_run_revQ.txt, fc_out_revQ.json
- md diff: diff_revQ.txt
- HE rerun: /tmp/authA15

## Appendix: REV Q block of check_benchC_rules_revQ.py
(The full script is the Rev P script with its output paths renamed, plus this block. Run with python3 and cwd /tmp/authA2_inputs.)
```python
# =====================================================================================
# REV Q DELTA CHECK (FC, 2026-11-16): open-choice table (a), (b), (i)-(iv) with equal fields; comm under (a); m4b
# Computed from the doc's option definitions (fast/slow rates, early STO edges), DOP853 converged + 0.1 ms Euler
# =====================================================================================
R = {}
def opt_row(fast, slow, edge):
    o = {}
    for kd in ("estop", "comm"):
        s = edge[kd]; rf = fast[kd]; rs = slow[kd]
        o[kd] = dict(fast=rf, slow=rs, edge_ms=s*1e3,
                     drop200_fast_edge=dropM(kd, rf, khi, Tcl(khi), sto=s), drop200_fast_edge_eul=dropE(kd, rf, khi, Tcl(khi), 1e-4, sto=s),
                     drop200_worstk=max(dropM(kd, rf, k, Tcl(k), sto=s) for k in np.linspace(klo, khi, 41)),
                     drop210_fast_150=dropM(kd, rf, khi, Tcl(khi), sto=0.150, t_end=0.21), drop210_fast_150_eul=dropE(kd, rf, khi, Tcl(khi), 1e-4, sto=0.150, t_end=0.21),
                     drop210_fast_edge=dropM(kd, rf, khi, Tcl(khi), sto=s, t_end=0.21), drop210_fast_edge_eul=dropE(kd, rf, khi, Tcl(khi), 1e-4, sto=s, t_end=0.21),
                     P10=stepf(kd, rs, s), step_fast_edge=stepf(kd, rf, s),
                     T09_ms_worstk=max(t09M(kd, rs, k, Tcl(k), sto=0.160) for k in np.linspace(klo, khi, 241))*1e3)
        o[kd]["steps_inside_P10"] = bool(o[kd]["step_fast_edge"] <= o[kd]["P10"] + 1e-9)
    return o
E5 = {"estop": 0.148, "comm": 0.142}
R["opts"] = {
  "a":   opt_row({"estop": 20.4, "comm": 21.0}, {"estop": 19.0, "comm": 19.0}, E5),
  "b":   opt_row({"estop": 21.0, "comm": 21.0}, {"estop": 19.0, "comm": 19.0}, E5),
  "i":   opt_row({"estop": 20.16, "comm": 21.0}, {"estop": 19.0, "comm": 19.0}, E5),
  "ii":  opt_row({"estop": 20.4, "comm": 21.0}, {"estop": 19.0, "comm": 19.0}, {"estop": 0.150, "comm": 0.142}),
  "iii": opt_row({"estop": 20.4, "comm": 20.4}, {"estop": 19.6, "comm": 19.6}, E5),
  "iv":  opt_row({"estop": 19.95, "comm": 19.95}, {"estop": 18.05, "comm": 18.05}, E5)}
# definitions behind (i), (ii), (iv)
R["i_estop_limit_pct_dop"] = P["rmax210"]["estop_148"]["dop_pct"]; R["i_estop_limit_pct_eul1e4"] = P["rmax210"]["estop_148"]["eul1e4_pct"]
R["ii_sto_lo_needed_ms"] = P["estop_sto_lo_needed_210_ms"]
R["iv_max_nominal"] = {"dop": min(P["rmax210"]["estop_148"]["dop"], P["rmax210"]["comm_142"]["dop"])/1.05,
                       "eul1e4": min(P["rmax210"]["estop_148"]["eul1e4"], P["rmax210"]["comm_142"]["eul1e4"])/1.05}
R["iv_nominal_step_150"] = {kd: stepf(kd, 19.0, 0.150) for kd in ("estop", "comm")}
R["iv_drop200_nominal_150"] = {kd: dropM(kd, 19.0, khi, Tcl(khi), sto=0.150) for kd in ("estop", "comm")}
R["iv_drop200_nominal_150_eul"] = {kd: dropE(kd, 19.0, khi, Tcl(khi), 1e-4, sto=0.150) for kd in ("estop", "comm")}
P10O = {"estop": stepf("estop", 19.0, 0.148), "comm": stepf("comm", 19.0, 0.142)}
R["P10_vs_O_pct"] = {o: {kd: (R["opts"][o][kd]["P10"]/P10O[kd] - 1)*100 for kd in ("estop", "comm")} for o in R["opts"]}
# N2: comm keep-210 at 142 ms
R["comm_keep210_142"] = {"tol_pct_dop": P["rmax210"]["comm_142"]["dop_pct"], "tol_pct_eul1e4": P["rmax210"]["comm_142"]["eul1e4_pct"],
                         "tol_pct_eul1e5": P["rmax210"]["comm_142"]["eul1e5_pct"], "sto_lo_ms_at21": P["comm_sto_lo_needed_210_ms"]["r21.0"]}
# m4b: (a) e-stop at 0.01 ms Euler
R["a_estop_eul1e5"] = {"210_150": dropE("estop", 20.4, khi, Tcl(khi), 1e-5, sto=0.150, t_end=0.21), "210_160": dropE("estop", 20.4, khi, Tcl(khi), 1e-5, sto=0.160, t_end=0.21),
                       "210_148": dropE("estop", 20.4, khi, Tcl(khi), 1e-5, sto=0.148, t_end=0.21), "200_148": dropE("estop", 20.4, khi, Tcl(khi), 1e-5, sto=0.148)}
O["revQ_fc"] = R
json.dump(O, open("/workspace/fc_check/benchC_rules/fc_out_revQ.json", "w"), indent=1, default=lambda o: float(o) if hasattr(o, "__float__") else str(o))
print("REVQ", json.dumps(R, indent=1, default=lambda o: float(o) if hasattr(o, "__float__") else str(o)))
```
