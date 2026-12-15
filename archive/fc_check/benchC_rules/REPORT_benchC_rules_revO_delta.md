# FC delta check: S-N5 Bench C rules, Rev O
Fact Checker, 2026-11-16 (KST). Files checked: /workspace/exo/SN5_BenchC_rules.md (identical to _RevO.md), run_revO.txt, run_revO.exit, benchC_rules_out.json O["revO"].
D-2 = Option A, the rates and the STO window are per doc/Seren.

## Verdict: **PASS WITH UNVERIFIED ITEMS**
- **No critical WRONG or UNSAFE items.** Every Rev O number reproduces.
- **The worst corners are the ones claimed.** The largest step is at 19 N·m/s with the early STO edge. The largest drop is at 21 N·m/s with the early edge, and it still passes at a 200 ms catch (8.671 / 8.656°).
- **One major honesty gap (H1).** §5c still says e-stop 20 was chosen so that B9 survives a 210 ms catch. Across the new ±5 % band that is no longer true, even at the nominal 150 ms STO, and §4 and risk #12 disclose only the early-edge loss.
- **The P10 widening is a labelled design number**, not presented as an acceptance limit, so it is not MISLEADING. It is cumulatively +5.69 % / +8.89 % since Rev M with no human source.

## Method
1. **My own full check.** check_benchC_rules_revO.py is the Rev N script plus a REV O block (DOP853, plus explicit Euler 1e-5 for the labels). I smoke-tested the block first, then ran the full script with cwd /tmp/authA2_inputs. Every earlier FC value reproduces (revN_fc is identical). Outputs: fc_run_revO.txt and fc_out_revO.json.
2. **HE's script, rerun in /tmp/authA13.** The JSON, run_revO.txt and run_revO.exit ("0") are **byte-identical** to the shipped files. The JSON delta against Rev N is only /revO. numcheck reports 0 misses.
3. **Diff of RevN.md against RevO.md** (diff_revO.txt). Every hunk maps to change-log items 1–6: the title, items 1–6, the earlier-logs and script lines, the §4 rate row, ramp-source row, new STO-integrity row and step row, risks #0, #11, #12 and #13, the checklist, P9, P10, the new P11, the Appendix, and the m7 restore. No unlogged change.

## Verdict table
Values at k_hi, clamp start 6.304. Step in N·m at the arm. FC = converged DOP853.

| # | Item | Doc | FC | Verdict |
|---|---|---|---|---|
| 1 | P10 limit = step at 19 N·m/s and the early edge | 5.540 (e-stop) / 5.811 (comm), +4.43 % / +3.94 % against Rev N | 5.5395 / 5.8108; +4.43 % / +3.94 % | OK |
| 2 | Is 19 N·m/s × early edge the worst step corner of the box (19–21) × (148 or 142, 150, 160 ms)? | yes | Yes. The step falls with both rate and STO time. Maximum is at 19 × 148 (5.5395) and 19 × 142 (5.8108); the minimum is at 21 × 160 (4.670 / 4.770) | OK |
| 3 | 21 N·m/s, 200 ms catch, early edge (the worst B9 corner) | 8.674 / 8.659° | 8.671 / 8.656°. Worst k is k_hi. B9 allows up to +27.0 % / +29.5 % there | OK, **passes** |
| 4 | 21 N·m/s, 210 ms catch | 10.28 / 10.29° at the early edges; 10.17° at e-stop 150 ms | 10.273 / 10.287°; 10.168° (comm at 150 ms: 9.827°, passes) | OK. Fails the 210 ms catch, as stated |
| 5 | Largest fast-side tolerance that keeps the 210 ms catch | +0.84 % / +0.16 % at the early edge | +0.88 % / +0.22 % (converged). At 150 ms: e-stop **+2.51 %**, comm +7.71 % | OK. The doc's values are 0.1 ms Euler, on the safe side (m4) |
| 6 | Rate-ceiling tolerance | +28.1 % / +34.8 % | +28.17 % / +34.80 % | OK |
| 7 | T09 at 19 N·m/s and STO 160 ms | (implicit) | 160 ms at every k (STO). The ramp alone at 19 takes 315.2 / 318.2 ms | OK. Relies on STO, which is now covered by F3 |
| 8 | Honesty: is the 210 ms catch margin loss at +5 % stated? | §4 rate row: "a fast ramp loses the 210 ms catch margin at the early band edge". Risk #12: "at both early edges (10.28° / 10.29°)". Change-log item 3 also gives e-stop 150 ms at 10.17° | The e-stop loss at the **nominal** 150 ms STO (10.17°; the margin holds only to 20.50 N·m/s) appears only in the change log, not in §4, §5c or the risks. **§5c "Why each rate" (line 395) is unchanged and still says "E-stop 20: below the 210 ms-catch ceiling 20.49, so B9 still passes with a 10 ms later catch"**, which no longer holds across the band (21 > 20.49) | **INCOMPLETE / stale: H1 (major)** |
| 9 | Is widening P10 justified or a goalpost move? | "Limits are design-consistency numbers; acceptability UNVERIFIED" (P10, the §4 step row and the checklist) | The widening follows directly from the new rate tolerance in P9, so it is internally consistent and labelled as a design number, not presented as an acceptance limit. **Not MISLEADING.** But the step a person must accept has risen every round: from Rev M's 5.241 / 5.336 to 5.540 / 5.811, **+5.69 % (e-stop) / +8.89 % (comm)**, with no human source. A design that meets P9 can't fail P10, so P10 is a conformance check only | OK as labelled. Acceptability **UNVERIFIABLE** (m2) |
| 10 | F3: if STO fails, T09 late / B9 drop | 99.5 / 102.5 ms late (ramp alone 299.5 / 302.5); B9 7.265 / 6.944°; ramp ends 315.2 / 318.2 ms | k_hi: 299.45 / 302.45 ms (99.5 / 102.5 late); B9 7.265 / 6.944°. k_lo: 254.8 / 257.8 ms (54.8 / 57.8 late); B9 1.90 / 1.81°. At 19 N·m/s: 315.2 / 318.2 ms | OK. The worst k is k_hi; the k_lo values are not in the doc (optional) |
| 11 | F3: §4 integrity spec, P11, checklist, risk #13 | single-fault tolerance, diagnostics, enable block, power-on proof test. "A drive STO function rated to a functional-safety standard (standard and level: must be verified)" | All four are present and consistent. P11 specifies the diagnostic test: power-on proof test, single-fault injection (channel open or shorted, feedback stuck) at power-on and during operation, enable blocked, and STO still inside the P9 band with one fault. **No standard or integrity level (SIL/PL) is cited or stated**, so there is no citation to check. The required level is left open and flagged "must be verified" | OK as a requirement. **Integrity level UNVERIFIED / open** (m3) |
| 12 | m5: no-ramp ratios against the new limits | 1.721 / 1.805 | 10.0 / 5.8108 = 1.7209; 10.0 / 5.5395 = 1.8052. Also 1.874 against the nominal 5.336 and 1.789 / 1.885 against Rev N | OK |
| 13 | m7: Rev M log item 3 restored | "<= 150 ms" restored, with a Rev O note | The original Rev M wording is back verbatim, with the note | OK |
| 14 | m8: 220 ms values at 0.01 ms | 11.555 / 11.207 / 10.960° | Euler 1e-5: 11.5551 / 11.2068 / 10.9596; converged 11.5548 / 11.2065 / 10.9596 | OK. Hold deficits 0.503 / 0.591 / 0.690 also confirmed |
| 15 | m9: comm early edge, 210 ms catch | 9.990° (0.1 ms), 9.987° (0.01 ms), margin 0.013° | Converged 9.9871° (margin 0.0129°); Euler 1e-5 9.9874° | OK |
| 16 | Nothing else changed | items 1–6 | Confirmed | OK |

## Fix list
- **H1 (major, honesty): update the §5c rate rationale and the risks.**
  - **§5c "Why each rate" (e-stop).** Replace "below the 210 ms-catch ceiling 20.49, so B9 still passes with a 10 ms later catch" with the truth under the ±5 % band: the 210 ms margin holds for e-stop only up to 20.50 N·m/s (+2.5 %) at 150 ms and +0.9 % at 148 ms. At 21 N·m/s it is lost (10.17° at 150 ms, 10.27° at 148 ms).
  - **§5c "Why each rate" (comm).** Comm keeps it at 150 ms (up to +7.7 %) but not at 142 ms (+0.2 %).
  - **§4 rate row and risk #12.** Add the e-stop nominal-STO loss.
  - Optionally tighten the e-stop tolerance to about +2 % on the fast side, or accept the loss explicitly (Charlie's call).
- **m2 (minor): say plainly what P10 can and can't show.** P10 is a conformance check that can't fail a P9-compliant design. Human acceptance needs its own threshold and test, which is still UNVERIFIABLE. Optionally note the cumulative rise since Rev M (+5.69 % / +8.89 %).
- **m3 (minor, open): name the STO integrity target.** Name the target standard and level once the risk assessment sets it (e.g. a drive STO per IEC 61800-5-2 with a SIL or PL from the risk assessment). Until then the requirement is incomplete. It is flagged correctly, but it is not verifiable.
- **m4 (minor): label or replace the fast-side tolerances.** Label +0.84 % / +0.16 % as 0.1 ms Euler, or quote the converged +0.88 % / +0.22 %.
- **Optional:** add the k_lo STO-fail residuals (T09 54.8 / 57.8 ms late) for completeness.

## Unverified items
- B-A15 human drop model: **UNVERIFIED**.
- STO torque step acceptability (up to 5.540 / 5.811 N·m arm in the box; 10.0 with the ramp lost): **UNVERIFIABLE** (no source).
- STO integrity level and standard: **open / must be verified**.
- P9 band, rate tolerance and independence; P11: specs not yet tested.
- §2c end stops; E chain timing (P6/P8); the ±2 % specs; x_act; the 70 N forearm value: **UNVERIFIED**.

## Files
- Report: /workspace/fc_check/benchC_rules/REPORT_benchC_rules_revO_delta.md
- FC script: check_benchC_rules_revO.py
- FC output: fc_run_revO.txt, fc_out_revO.json
- md diff: diff_revO.txt
- HE rerun: /tmp/authA13

## Appendix: REV O block of check_benchC_rules_revO.py
(The full script is the Rev N script with its output paths renamed, plus this block. Run with python3 and cwd /tmp/authA2_inputs.)
```python
# =====================================================================================
# REV O DELTA CHECK (FC, 2026-11-16): ramp tolerance +-5 % x STO band, P10 widening, STO-fail residual, m5/m8/m9
# =====================================================================================
Q = {}
SB = {"estop": (0.148, 0.150, 0.160), "comm": (0.142, 0.150, 0.160)}
stepf = lambda kd, r, s, T0=None: max(0.0, (Tcl(khi) if T0 is None else T0) - r*(s - TD[kd]))*khi
Q["box"] = {}
for kd, ss in SB.items():
    for r in (19.0, 20.0, 21.0):
        for s in ss:
            Q["box"][f"{kd}_r{r:.0f}_s{s*1000:.0f}"] = dict(step=stepf(kd, r, s), drop200=dropM(kd, r, khi, Tcl(khi), sto=s),
                                                          drop210=dropM(kd, r, khi, Tcl(khi), sto=s, t_end=0.21),
                                                          drop200_worstk=max(dropM(kd, r, k, Tcl(k), sto=s) for k in np.linspace(klo, khi, 41)),
                                                          T09_ms_worstk=max(t09M(kd, r, k, Tcl(k), sto=s) for k in np.linspace(klo, khi, 241))*1e3)
Q["step_max_corner"] = {kd: max((v["step"], key) for key, v in Q["box"].items() if key.startswith(kd)) for kd in SB}
Q["drop200_max_corner"] = {kd: max((v["drop200"], key) for key, v in Q["box"].items() if key.startswith(kd)) for kd in SB}
Q["P10_O"] = {kd: stepf(kd, 19.0, SB[kd][0]) for kd in SB}
Q["P10_pct_vs_N"] = {kd: (Q["P10_O"][kd]/stepf(kd, 20.0, SB[kd][0]) - 1)*100 for kd in SB}
Q["P10_pct_vs_M"] = {kd: (Q["P10_O"][kd]/stepf(kd, 20.0, 0.150) - 1)*100 for kd in SB}
def fast_tol(kd, s, tc):
    return brentq(lambda f: dropM(kd, 20*(1+f), khi, Tcl(khi), sto=s, t_end=tc) - 10, -0.5, 1.5, xtol=1e-7)*100
Q["fast_tol_pct"] = {f"{kd}_{nm}_{int(tc*1000)}": fast_tol(kd, s, tc) for kd in SB for nm, s in (("early", SB[kd][0]), ("nom", 0.150)) for tc in (0.2, 0.21)}
Q["ceil_tol_pct"] = {kd: (rmaxM(kd, khi, Tcl(khi)) / 20 - 1)*100 for kd in SB}
# STO fails: ramp only (no STO)
Q["sto_fail"] = {}
for kd in SB:
    Q["sto_fail"][kd] = dict(drop200_khi=dropM(kd, 20, khi, Tcl(khi), sto=None), drop200_klo=dropM(kd, 20, klo, Tcl(klo), sto=None),
                             drop200_worstk=max(dropM(kd, 20, k, Tcl(k), sto=None) for k in np.linspace(klo, khi, 41)),
                             T09_khi_ms=t09M(kd, 20, khi, Tcl(khi), sto=None)*1e3, T09_klo_ms=t09M(kd, 20, klo, Tcl(klo), sto=None)*1e3,
                             T09_worstk_ms=max(t09M(kd, 20, k, Tcl(k), sto=None) for k in np.linspace(klo, khi, 241))*1e3,
                             T09_r19_worstk_ms=max(t09M(kd, 19, k, Tcl(k), sto=None) for k in np.linspace(klo, khi, 241))*1e3)
Q["noramp_ratio_vs_P10_O"] = {kd: Tcl(khi)*khi/Q["P10_O"][kd] for kd in SB}
Q["m8_eul1e5_220"] = {kd: dropE(kd, r, khi, Tcl(khi), 1e-5, t_end=0.22) for kd, r in RATES.items()}
Q["m8_hold_eul1e5"] = {kd: brentq(lambda h: dropE(kd, r, khi, Tcl(khi), 1e-5, dTh=h) - 10, 0.0, 5.0, xtol=1e-6) for kd, r in RATES.items()}
Q["m9_comm_early_210"] = {"dop": dropM("comm", 20, khi, Tcl(khi), sto=0.142, t_end=0.21), "eul1e5": dropE("comm", 20, khi, Tcl(khi), 1e-5, sto=0.142, t_end=0.21)}
O["revO_fc"] = Q
json.dump(O, open("/workspace/fc_check/benchC_rules/fc_out_revO.json", "w"), indent=1, default=lambda o: float(o) if hasattr(o, "__float__") else str(o))
print("REVO", json.dumps(Q, indent=1, default=lambda o: float(o) if hasattr(o, "__float__") else str(o)))
```
