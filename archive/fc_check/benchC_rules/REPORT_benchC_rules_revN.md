# FC full check: S-N5 Bench C rules, Rev N (round 2 of 3 for the D-2 change)
Fact Checker, 2026-11-16 (KST). Files checked: /workspace/exo/SN5_BenchC_rules.md (identical to _RevN.md), run_revN.txt, run_revN.exit, benchC_rules_out.json O["revN"].
D-2 = Option A and the rates 20 / 20 / 50 N·m/s are Charlie's decision **per doc/Seren**.

## Verdict: **PASS WITH UNVERIFIED ITEMS**
- **F1 is fixed.** STO is now a two-sided window, and the lower edges are correct.
- **The new 160 ms upper edge breaks nothing.** It meets T09, B9 and the step limit at worst k.
- **F2 is fixed.** The ratio 1.874 is right against 5.336, but the change log calls 5.336 "P10's comm step" (m5).
- **No critical WRONG or UNSAFE items.** There is one major spec gap (F3: T09 rests entirely on STO and nothing requires STO integrity) and some minor items.

## Method (in order)
1. **My own full check.** check_benchC_rules_revN.py is the Rev M script (which includes the check_revM_stotiming content) plus a REV N block.
   - Solver: DOP853, rtol 1e-10; tight run 1e-12 / 1e-5; explicit Euler at 1e-4 / 1e-5 / 1e-6 for convergence.
   - Run with cwd /tmp/authA2_inputs. Before the full run, I smoke-tested the REV N block on rounded constants.
   - Every Rev I–M FC value reproduces unchanged (revM_fc is identical).
   - Outputs: fc_run_revN.txt and fc_out_revN.json (key revN_fc).
2. **HE's script, rerun in /tmp/authA12.** The JSON, run_revN.txt and run_revN.exit ("0") are all **byte-identical** to the shipped files.
   - The JSON delta against Rev M is only the added /revN block.
   - numcheck reports 0 misses on RevN.md.
3. **Diff of RevM.md against RevN.md** (diff_revN.txt), checked hunk by hunk against change-log items 1–6.

## Verdict table
Values at k_hi 1.5862, clamp start 6.304, rate 20 (e-stop, comm), 200 ms catch unless stated. FC = converged DOP853. HE = 0.1 ms Euler.

| # | Item | Doc (Rev N) | FC | Verdict |
|---|---|---|---|---|
| 1 | Earliest STO for B9 at 200 / 210 ms catch | 122.4 / 147.0 (e-stop), 119.2 / 141.8 (comm) | 122.443 / 146.981, 119.244 / 141.802 | OK |
| 2 | Lower edges 148 (e-stop) / 142 (comm) | 210 ms value rounded up to 1 ms | 148 > 146.98 (1.0 ms spare). 142 > 141.80 (**0.2 ms spare**) | OK. The comm edge has almost no spare (m9) |
| 3 | Drop at the lower edge, 200 / 210 ms catch | e-stop 8.372 / 9.945°; comm 8.385 / 9.990° | e-stop 8.370 / 9.942°; comm 8.382 / 9.987°. The worst k is k_hi. Catch time at 10°: 210.35 / 210.08 ms | OK (Euler values on the safe side) |
| 4 | Upper edge 160 ms: B9 | e-stop 7.886°, comm 7.577° (210 ms: 9.353 / 9.019°) | 7.884 / 7.576° (9.351 / 9.017°). Worst k is k_hi. Catch time at 10°: 214.09 / 216.22 ms | OK. A later STO only lowers the drop |
| 5 | Upper edge 160 ms: T09 at worst k | 160 ms vs 200 (40 ms margin) | t_off = 160 ms at every k. The ramp alone gives 299.5 / 302.5 ms at k_hi and 254.8 / 257.8 ms at k_lo | OK. **T09 relies wholly on STO** (F3) |
| 6 | Does the ramp finish before STO? | not stated | No, not at either edge. From 6.304 the ramp ends at 315.2 / 318.2 ms; from 5.6896 at 284.5 / 287.5 ms (e-stop / comm). STO always cuts a non-zero torque | Information; it supports F3 |
| 7 | 160 ms against other bounds | — | **P6/P8 (E chain):** independent of STO timing; set by 0.191 N·m / dT/dt to phase current zero. No 150 ms assumption. **EMG:** no STO, unchanged. **Step:** smaller at 160 ms (4.924 / 5.019). **Slip-cap start 5.6896:** smaller still | OK |
| 8 | Old "≤150 ms" anywhere | — | None left. "STO at 150 ms" remains only as the nominal value (§0 B-A16, §5c, Rev M log). §4, P9 and the checklist all carry the band | OK. The Rev M log item 3 was edited retroactively (m7) |
| 9 | Step at the band edges | e-stop 5.305 / 4.924, comm 5.590 / 5.019 N·m arm | 5.3048 / 4.9241, 5.5903 / 5.0192 | OK |
| 10 | P10 limit raised from 5.241 / 5.336 (Rev M) to 5.305 / 5.590 | "the values at the early band edges"; acceptability UNVERIFIED | References agree in §4, risk #11, the checklist and P10. It is a design value (the step the band permits), not a sourced tolerance. The doc doesn't present it as anything else, so this is **not a goalpost move as written**. Still, the step a human must accept rose 4.8 % (comm) and 1.2 % (e-stop) with no source. The limit assumes exactly 20 N·m/s: at 18 N·m/s (−10 %) the step is 5.774 / 6.031 at the early edges and 5.717 / 5.803 at 150 ms | OK as a design number. Tolerance missing (m6) |
| 11 | STO-step human tolerance | UNVERIFIED | No source anywhere | **UNVERIFIABLE** (unchanged) |
| 12 | F2: watchdog independent of comm logic; ramp source outside it | §4 (2 rows), P9, P10, checklist, risk #11 | Present in all of them. P9 now fails a stopped ramp, including with hung comm logic | OK |
| 13 | F2: no-ramp drop / step / ratio | 2.15° / 10.0 N·m / 1.874 | 2.150° / 10.000 / **1.8739 against 5.336** (the nominal comm step, Rev M's P10 value). Against the new P10 limits: 1.789 (comm 5.590) and 1.885 (e-stop 5.305) | OK in §4 ("1.874 × the 5.336 comm step"). The change-log item 2 wording "P10's comm step" is stale (m5) |
| 14 | m1: drops 8.278 / 7.977 / 7.635° (0.01 ms Euler) | labelled 0.01 ms Euler | Converged: 8.2773 / 7.9765 / 7.6354. Euler 1e-5: 8.2775 / 7.9767 / 7.6354 | Resolved. 8.278 is the 0.01 ms Euler value (8.27754, rounding up across .2775); converged is 8.277 / 7.976. Correctly labelled, not called "converged" (m8) |
| 15 | m1: catch times 211.0 / 213.0 / 214.6 ms | 0.01 ms | 211.02 / 213.01 / 214.63 | OK |
| 16 | m4: hold deficit 0.502 / 0.590 / 0.690 N·m arm | risk #0 | Converged 0.5030 / 0.5908 / 0.6899; 0.1 ms Euler 0.5021 / 0.5899 / 0.6895 | OK. The doc's values are the Euler ones, on the safe side (m8) |
| 17 | m4: 220 ms catch 11.56 / 11.21 / 10.96° | risk #0 | Converged 11.5548 / 11.2065 / 10.9596; 0.1 ms Euler 11.5580 / 11.2097 / 10.9596 | Resolved. 11.56 is the 0.1 ms Euler value; converged is 11.55. Safe side. Label it (m8) |
| 18 | m2, m3 | logged / Rev L pointer | Present | OK |
| 19 | Unlisted changes | items 1–6 | Only one: the Rev M change-log item 3 text was rewritten ("<= 150 ms" became "at 150 ms (Rev N: …)"). Everything else maps to items 1–6 | MINOR (m7) |
| 20 | B-A15 / D-2 attribution | UNVERIFIED; per Seren | Unchanged | OK |

## Fix list
- **F3 (major, spec gap; it dates from Rev M's Option A, not a Rev N regression): require STO integrity.**
  - For e-stop and comm loss, T09 is met only by STO. The ramp alone would take 299.5 / 302.5 ms at k_hi, and the ramp is still running at 284–318 ms.
  - Nothing in the doc requires STO to be fault-tolerant or diagnosed, for example a rated STO function per IEC 61800-5-2 with a target SIL/PL, or a test that a failed STO is detected. Add a requirement and a P-test, or state the residual risk: if STO fails, T09 is about 100 ms late.
- **m5: fix the stale ratio wording.** Change-log item 2 says "1.874 × P10's comm step", but P10's comm limit is now 5.590 (ratio 1.789). Write "1.874 × the nominal 5.336 comm step", as §4 does.
- **m6: give P10 a tolerance.** The P10 limits are exact nominal values at r = 20 and the band edge.
  - State a ramp-rate tolerance, or compute the pass limit from the measured rate and STO time. A ramp 10 % slow gives 5.774 / 6.031 N·m and fails P10 even inside the STO band.
  - Say explicitly that the limit is a design consistency number, not an acceptability limit.
- **m7: restore the Rev M log wording.** Put back the original Rev M change-log item 3 ("<= 150 ms") and keep the Rev N note beside it, so the history stays accurate. Or log the edit.
- **m8: label the integrator for each value.** Mark the 220 ms values and the hold deficits as 0.1 ms Euler (converged: 11.55 / 11.21 / 10.96°; 0.503 / 0.591 / 0.690 N·m). Converged drops are 8.277 / 7.976 / 7.635°.
- **m9 (information): the comm lower edge has almost no spare.** 142 ms is 0.2 ms above the model limit, and the drop at a 210 ms catch is 9.987°. The 210 ms margin at that edge is essentially zero by design. Worth one clause in risk #12.

## Top 3 problems
1. **F3:** T09 for e-stop and comm depends entirely on STO, with no STO integrity or diagnostic requirement.
2. **B9 margin rests on B-A15 (UNVERIFIED).** It fails at a 220 ms catch or with a 0.50 N·m weaker hold. At the comm early edge, the 210 ms catch margin is 0.013°.
3. **The P10 step limits are untoleranced design values** (5.305 / 5.590), raised from Rev M with no source for human acceptability. A slow ramp fails them.

## Unverified items
- B-A15 human drop model (200 ms catch, constant hold, b_h = 0): **UNVERIFIED**.
- STO torque step acceptability (5.241–5.590 N·m arm in the band; 10.0 with the ramp lost): **UNVERIFIABLE**. No source exists in the doc and I found none. Needs human/clinical acceptance (P10).
- STO band timing, watchdog independence and ramp-source independence: required specs, untested (P9).
- §2c end stops; E chain timing (P6/P8); the ±2 % specs; x_act; the 70 N forearm value: **UNVERIFIED** (unchanged).
- D-2 = Option A and D-1: per doc/Seren.

## Files
- Report: /workspace/fc_check/benchC_rules/REPORT_benchC_rules_revN.md
- FC script: check_benchC_rules_revN.py
- FC output: fc_run_revN.txt, fc_out_revN.json
- md diff: diff_revN.txt
- HE rerun: /tmp/authA12

## Appendix: REV N block of check_benchC_rules_revN.py
(The full script is the Rev M script with its output paths renamed, plus this block. Run with python3 and cwd /tmp/authA2_inputs; it takes about 23 minutes.)
```python
# =====================================================================================
# REV N FULL CHECK (FC, 2026-11-16): STO window 148-160 (e-stop) / 142-160 (comm), P10 limits, ramp-lost case, m1-m4
# =====================================================================================
N = {}
def dropE(kind, r, k, T0, dt, t_end=0.2, sto="dflt", dTh=0.0):
    """explicit Euler (HE style: velocity then angle), for convergence comparison"""
    td = TD[kind]; s_ = STO[kind] if sto == "dflt" else sto; Th = Gm - k*T0 - dTh; th = math.pi/2; w = 0.0
    for i in range(int(round(t_end/dt))):
        t = i*dt; T = T0 if t < td else max(T0 - r*(t - td), 0.0)
        if s_ is not None and t >= s_: T = 0.0
        a = (k*T + Th - Gm*math.sin(th))/J9; w += a*dt; th += w*dt
    return math.degrees(math.pi/2 - th)
EDGE = {"estop": (0.148, 0.160), "comm": (0.142, 0.160)}
N["sto_earliest_ms"] = {}
for kd in ("estop", "comm"):
    for tc in (0.2, 0.21):
        N["sto_earliest_ms"][f"{kd}_{int(round(tc*1000))}"] = brentq(lambda ts: dropM(kd, 20, khi, Tcl(khi), sto=ts, t_end=tc) - 10, 0.0, 0.16, xtol=1e-8)*1e3
kscan2 = np.linspace(klo, khi, 121)
N["edges"] = {}
for kd, (lo, hi) in EDGE.items():
    for nm, ts in (("lo", lo), ("nom", 0.150), ("hi", hi)):
        d200 = [dropM(kd, 20, k, Tcl(k), sto=ts) for k in kscan2]
        d210 = [dropM(kd, 20, k, Tcl(k), sto=ts, t_end=0.21) for k in kscan2]
        e = {}
        e["sto_ms"] = ts*1e3
        e["drop200_khi"] = dropM(kd, 20, khi, Tcl(khi), sto=ts)
        e["drop200_worstk"] = max(d200); e["k_worst200"] = float(kscan2[int(np.argmax(d200))])
        e["drop210_khi"] = dropM(kd, 20, khi, Tcl(khi), sto=ts, t_end=0.21); e["drop210_worstk"] = max(d210)
        e["drop200_khi_euler1e4"] = dropE(kd, 20, khi, Tcl(khi), 1e-4, sto=ts)
        e["drop210_khi_euler1e4"] = dropE(kd, 20, khi, Tcl(khi), 1e-4, sto=ts, t_end=0.21)
        e["tcatch10_ms"] = brentq(lambda t: dropM(kd, 20, khi, Tcl(khi), sto=ts, t_end=t) - 10, 0.2, 0.4, xtol=1e-8)*1e3
        e["step_arm_khi"] = max(0.0, Tcl(khi) - 20*(ts - TD[kd]))*khi
        e["step_arm_khi_rate_m10pct"] = max(0.0, Tcl(khi) - 18*(ts - TD[kd]))*khi
        e["step_arm_khi_slipstart"] = max(0.0, min(5.689596, Tcl(khi)) - 20*(ts - TD[kd]))*khi
        e["T09_ms_worstk"] = max(t09M(kd, 20, k, Tcl(k), sto=ts) for k in kscan2)*1e3
        e["T09_ramp_only_ms_worstk"] = max(t09M(kd, 20, k, Tcl(k), sto=None) for k in kscan2)*1e3
        e["T09_ramp_only_ms_klo"] = t09M(kd, 20, klo, Tcl(klo), sto=None)*1e3
        N["edges"][f"{kd}_{nm}"] = e
N["ramp_end_ms"] = {f"{kd}_{nm}": (TD[kd] + T0/20)*1e3 for kd in ("estop", "comm") for nm, T0 in (("6.304", Tcl(khi)), ("5.6896", 5.689596))}
N["noramp"] = {kd: dropM(kd, 0.0, khi, Tcl(khi), sto=0.15) for kd in ("estop", "comm")}
N["noramp_step_arm"] = Tcl(khi)*khi
N["noramp_ratio"] = {"vs_5.336": N["noramp_step_arm"]/5.336486811468708, "vs_P10_comm_5.590": N["noramp_step_arm"]/(max(0.0, Tcl(khi) - 20*(0.142 - 0.003))*khi),
                     "vs_P10_estop_5.305": N["noramp_step_arm"]/(max(0.0, Tcl(khi) - 20*0.148)*khi)}
# m1 / m4: integrator convergence at k_hi, STO 150 (e-stop, comm), 200 / 220 ms catch
N["conv"] = {}
for kd, r in RATES.items():
    c = {}
    for tc in (0.2, 0.21, 0.22):
        c[f"{int(round(tc*1000))}"] = {"dop_1e10": dropM(kd, r, khi, Tcl(khi), t_end=tc), "dop_1e12": dropM(kd, r, khi, Tcl(khi), t_end=tc, rtol=1e-12, mstep=1e-5),
                                        "eul_1e4": dropE(kd, r, khi, Tcl(khi), 1e-4, t_end=tc), "eul_1e5": dropE(kd, r, khi, Tcl(khi), 1e-5, t_end=tc),
                                        "eul_1e6": dropE(kd, r, khi, Tcl(khi), 1e-6, t_end=tc)}
    c["hold_deficit_10deg_dop"] = brentq(lambda h: dropM(kd, r, khi, Tcl(khi), dTh=h) - 10, 0.0, 5.0, xtol=1e-7)
    c["hold_deficit_10deg_eul1e4"] = brentq(lambda h: dropE(kd, r, khi, Tcl(khi), 1e-4, dTh=h) - 10, 0.0, 5.0, xtol=1e-7)
    N["conv"][kd] = c
O["revN_fc"] = N
json.dump(O, open("/workspace/fc_check/benchC_rules/fc_out_revN.json", "w"), indent=1, default=lambda o: float(o) if hasattr(o, "__float__") else str(o))
print("REVN", json.dumps(N, indent=1, default=lambda o: float(o) if hasattr(o, "__float__") else str(o)))
```
