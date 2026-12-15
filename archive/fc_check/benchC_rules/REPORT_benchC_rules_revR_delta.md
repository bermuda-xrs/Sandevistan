# FC delta check: S-N5 Bench C rules, Rev R (final) vs Rev Q
Fact Checker, 2026-11-17 (KST). Files checked: `/workspace/exo/SN5_BenchC_rules_RevR.md` (byte-identical to `SN5_BenchC_rules.md`, sha256 `474cfcc6eb330a6fb1ce3fc932fb84df4be2a312c41df43a25c522cac1525b21`), `calc_SN5_benchC_rules_revR_bak.py` (byte-identical to `calc_SN5_benchC_rules.py`, sha256 `dbb7544fa19ee122e80a4b0207d9832b517fbdef0fbc6cd734d0ed170bd53705`), `run_revR.txt`, `run_revR.exit` (`0\n`), `benchC_rules_out.json` `O["revR"]`. Draft `SN5_BenchC_rules_RevR_draft1.md` used as context only. HE files were not edited; work was in scratch copies.

Doc figures are 0.1 ms Euler unless labelled 0.01 ms. FC also reports DOP853 converged. All new numbers were computed independently with pint and scipy (no hand math) before comparing to HE's JSON.

## Verdict table

| # | Section | Claim | Status | Severity | Evidence | Correct value |
|---|---|---|---|---|---|---|
| 1 | Q4 note, §5c | (i) e-stop at 148 ms, 210 ms catch: margin 0.002° (0.1 ms Euler), 0.005° (0.01 ms) | VERIFIED | — | FC: Euler 1e-4 drop 9.997596°, margin 0.002404°; Euler 1e-5 drop 9.995075°, margin 0.004925°. HE `fine_thin` 9.995073° / 0.004927°. Both round to the doc. | 0.002° is 0.1 ms Euler. 0.005° is 0.01 ms Euler. DOP853: drop 9.994794°, margin 0.005206° (also 0.005° at 3 decimals) |
| 2 | Q4 note, §5c | (iv) comm at 142 ms, 210 ms catch: margin 0.025° (0.1 ms Euler), 0.028° (0.01 ms) | VERIFIED | — | FC: Euler 1e-4 drop 9.975332°, margin 0.024668°; Euler 1e-5 drop 9.972392°, margin 0.027608°. HE `fine_thin` 9.972391° / 0.027609°. | **0.025° is 0.1 ms Euler, not converged.** **0.028° is 0.01 ms Euler.** DOP853: drop 9.972066°, margin 0.027934° (also 0.028°). The two figures are different integrator bases, not a conflict |
| 3 | Q4 note | All other "holds" have >= 0.032° margin (0.1 ms Euler) | VERIFIED | — | Next-thinnest hold is (a)/(ii)/(iii) e-stop at 150 ms: drop 9.968469°, raw margin 0.031531°, which is 0.032° at the doc's 3 decimals (10 − 9.968). | Raw 0.03153°; displayed 0.032° |
| 4 | §4, risk #12, §5c, checklist | (b) 210 ms e-stop at 150 ms is 10.17° (margin lost) | VERIFIED | — | FC Euler 1e-4: 10.170037°. DOP853: 10.167462°. | 10.17° (0.1 ms Euler) |
| 5 | §4, risk #12, §5c, checklist | (b) early-edge 210 ms drops 10.28° (e-stop 148 ms) / 10.29° (comm 142 ms); both lost | VERIFIED | — | FC Euler 1e-4: 10.275632° / 10.290168°. DOP853: 10.272935° / 10.287036°. | 10.28° / 10.29° (0.1 ms Euler) |
| 6 | §4, §5c table | (b) 200 ms catch B9 at the fast early edges: 8.674° / 8.659° (pass) | VERIFIED | — | FC Euler 1e-4: 8.673702° / 8.658817°. DOP853: 8.671439° / 8.656144°. Worst k over 41-point scan equals k_hi. | 8.674° / 8.659° (0.1 ms Euler). Pass depends on B-A15 (UNVERIFIED), stated in the §4 rate-row status |
| 7 | §5c (ii) Other effects (Q5) | (ii) e-stop P10 drops to 5.479 N·m arm (−1.09 % vs (a)/(b)) | VERIFIED | — | FC closed-form: 5.479247 N·m; (a)/(b) P10 5.539524 N·m; (−1.088121)%. HE `ii_P10_vs_O_pct` estop −1.088120%. | 5.479 N·m, −1.09 % |
| 8 | risk #12, Q1, comm note | Keeping the 210 ms comm margin at 142 ms needs comm <= +0.16 % (0.1 ms Euler; 0.01 ms: +0.21 %) or STO >= 146.8 ms at 21 N·m/s | VERIFIED | — | FC bisection: +0.161304 % (Euler 1e-4), +0.210149 % (Euler 1e-5), +0.215576 % (DOP853); STO lo 146.820 ms. | +0.16 % / +0.21 % / 146.8 ms as labelled |
| 9 | risk #12 (Q1) | Comm loses the 210 ms margin at 142 ms under (a), (b), (i), (ii) and (iii); only (iv) keeps it (9.975°) | VERIFIED | — | FC Euler 1e-4 at 142 ms: (a)/(b)/(i)/(ii) 10.290° (21 N·m/s, lost); (iii) 10.110° (20.4, lost); (iv) 9.975° (19.95, holds). Same keep/lose on DOP853. HE's Q1 wording is right; the Rev Q FC report that listed only (a), (i) and (ii) was wrong. | Only (iv) keeps it. (b) and (iii) also lose it |
| 10 | §5c (Q2) | Heading renamed "Integrator step (m4b)"; (a) e-stop 0.01 ms values 9.966 / 9.495 / 10.075 / 8.491° | VERIFIED | — | Body has "Integrator step (m4b)" at L439; no leftover "Step size (m4b)" heading. Values carried from Rev Q (FC Euler 1e-5: 9.9661 / 9.4949 / 10.0745 / 8.4906) and unchanged. | As stated |
| 11 | §5c intro (Q3) | Table intro is B9 drops, not "B9/T09"; T09 = 160 ms max in every row (late STO edge) | VERIFIED | — | Intro at L424. FC T09 at sto=0.160, slow rate, max over 241 k-points: 160.0 ms in every option, both paths. | 160 ms in every row |
| 12 | §5c, §4, risk #12, checklist (D-3) | §5c closed as option (b), keep ±5 % on all ramp paths; 210 ms margin losses accepted; rejected options kept as a record with unchanged numbers | VERIFIED | — | Decision paragraph L424; table row (b) labelled CHOSEN; (a), (i)–(iv) labelled rejected. Table number sequences match Rev Q except (ii) Other effects, which adds the Q5 P10 note. Diff of the whole doc: no unlogged number change. | As stated |
| 13 | §5c note, checklist (D-4) | Innovator Idea 1 under study, not adopted and not dropped; nothing from it is in the design or its numbers | VERIFIED | — | L441 and checklist L459. No Idea 1 / resistor-short / shorted-phase content in requirements or tests. P11 "one channel open or shorted" is the pre-existing STO fault-injection test (identical in Rev Q), not Idea 1. | As stated |
| 14 | Current body | No stale "open choice / none recommended" wording remains for the §5c tolerance | VERIFIED | — | Current §4, risk #12, §5c and checklist all say the choice is closed as (b). "The risk stays open until B-A15 and the catch time are measured" (risk #12) is about the unverified human model, not the tolerance pick. Earlier changelogs still say "open choice"; that is historical and correct for those revisions. | — |
| 15 | Script / JSON / numcheck | Text only: no design or rate change; `O["revR"]` added; numcheck 0 misses; exit 0 | VERIFIED | — | HE script rerun in `/tmp/authA16`: exit 0, `run_revR.txt` and `benchC_rules_out.json` byte-identical to the shipped files. JSON delta vs Rev Q (`/tmp/authA15`) is only the new `/revR` key; all earlier keys identical. numcheck: 0 misses on lines 1–498. | — |
| 16 | FC regression | Every earlier FC value reproduces | VERIFIED | — | Full `check_benchC_rules_revR.py` run, cwd `/tmp/authA2_inputs`, exit 0. `fc_out_revR.json` vs `fc_out_revQ.json`: every shared key identical, including `revP_fc` and `revQ_fc`. Only `revR_fc` is new. | — |

## Overall verdict: **PASS WITH UNVERIFIED ITEMS**

No critical WRONG or UNSAFE items. Q1–Q5 are actually resolved in the body, not just listed in the change log. D-3 and D-4 are stated accurately in the doc, and the consequences of (b) are recorded honestly. One minor traceability item (decision numbering vs Notion) does not affect the numbers or the technical pass.

**Q4 answer, 0.025° vs 0.028° (option (iv), comm early edge, 210 ms catch):** both are right, on different bases. 0.025° is the 0.1 ms Euler margin (10 − 9.975332 = 0.02467°). 0.028° is the 0.01 ms Euler margin (10 − 9.972392 = 0.02761°). Converged DOP853 is 0.02793°, which also rounds to 0.028°. HE's earlier reading that FC's 0.025° was the converged value was wrong; the Rev Q report's 0.025° was the 0.1 ms Euler figure.

## Fix list

- **Minor, traceability: D-3 / D-4 numbering is inconsistent between Rev R and Seren's Notion log.** Rev R is internally consistent: **D-3 = §5c option (b) ±5 % on all ramp paths**, **D-4 = Innovator Idea 1 under study**. Notion uses the reverse (D-3 = Idea 1, D-4 = §5c (b)). This needs one shared numbering. I am not picking which scheme is right. Citations in Rev R (all use the doc's scheme):
  - L2 change-log header: "Q1–Q5 plus D-3 / D-4" and "§5c closed as (b)"
  - L8 item 6: "D-3 (Charlie, relayed by Seren): §5c closed as option (b)"
  - L9 item 7: "D-4: Innovator Idea 1 under study, not adopted"
  - L322 §4 rate row: "closed by D-3 = option (b)"
  - L345 risk #12: "Closed by D-3 (Charlie): option (b)"
  - L424 §5c: "**DECISION D-3 … option (b)**"
  - L429 table: "(b) keep ±5 % (CHOSEN, D-3)"
  - L435 comm note: "not taken (D-3 = (b))"
  - L441: "Note (D-4, Charlie): Innovator Idea 1"
  - L459 checklist: "closed by D-3 = (b)" and "Idea 1 under study (D-4)"

No other fix is required for a technical pass. A leftover wording nit, not a finding: L435 still titles the comm-keep note "under (a), (i) and (ii)". That is true of those rows, and the keep-conditions are the rejected variants. The chosen option (b) has the same comm loss (10.29°), which is already stated in the decision paragraph, the table, and risk #12.

## Method
1. **My own full check.** `check_benchC_rules_revR.py` is the Rev Q script with output paths renamed, plus a REV R block. The block independently recomputes every number Rev R adds or restates, using DOP853, Euler 1e-4 (doc labels) and Euler 1e-5 (0.01 ms labels). Run with cwd `/tmp/authA2_inputs`. Every earlier FC value reproduces.
2. **HE's script, rerun in `/tmp/authA16`.** JSON, `run_revR.txt` and exit `0` are byte-identical to the shipped files. JSON delta against Rev Q is only `/revR`. numcheck reports 0 misses.
3. **Diff of RevQ.md against RevR.md** (`diff_revR.txt`): six hunks — title and Rev R change log; §4 rate row; risk #12; §5c (decision close, table labels, Q1–Q5 notes, D-4 note); checklist; Appendix. All are logged under change-log items 1–8. **No unlogged change.** Every new or more-frequent decimal in Rev R is one of the Q4 margins, the Q5 P10 note, or a restatement of an existing (b) / comm-keep figure.

## Flag status (Q1–Q5, D-3, D-4)
- **Q1: resolved.** Risk #12 points at the full §5c table and states that comm loses the 210 ms margin at 142 ms under (a), (b), (i), (ii) and (iii), and keeps it only under (iv), with the +0.16 % / +0.21 % / 146.8 ms conditions. The numbers confirm that wording.
- **Q2: resolved.** "Integrator step (m4b)".
- **Q3: resolved.** Intro no longer says "B9/T09"; T09 is 160 ms max in every row.
- **Q4: resolved.** Near-zero margins are noted, with the correct 0.1 ms / 0.01 ms bases.
- **Q5: resolved.** (ii) Other effects states 5.479 N·m (−1.09 %), kept as a rejected-option record.
- **D-3 (content): resolved in the doc.** Closed as (b) ±5 % on all ramp paths. The 210 ms margin is lost on both paths (e-stop 10.17° at 150 ms and 10.28° at 148 ms; comm 10.29° at 142 ms) and accepted. The 200 ms B9 pass (8.674° / 8.659°) is stated, and the §4 rate row records that B9 depends on B-A15, still UNVERIFIED. Rejected-option numbers are unchanged. (Numbering vs Notion: see fix list.)
- **D-4 (content): resolved in the doc.** Idea 1 under study, not adopted, not dropped; nothing from it is in the design. (Numbering vs Notion: see fix list.)

## Unverified items (carried forward, unchanged)
- B-A15 human drop model: **UNVERIFIED**. Every B9 figure in this revision, including the (b) 200 ms pass and the 210 ms losses, rests on it.
- STO torque step acceptability: **UNVERIFIABLE** (no source; its own threshold and test are still undefined).
- STO standard and integrity level (SIL/PL): open, to be set by the risk assessment.
- P9, P10 and P11: not yet bench-tested.
- §2c end stops; E chain timing (P6/P8); the ±2 % specs; x_act; the 70 N forearm value: **UNVERIFIED**.

## Files
- Report: `/workspace/fc_check/benchC_rules/REPORT_benchC_rules_revR_delta.md`
- FC script: `/workspace/fc_check/benchC_rules/check_benchC_rules_revR.py`
- FC output: `/workspace/fc_check/benchC_rules/fc_run_revR.txt`, `/workspace/fc_check/benchC_rules/fc_out_revR.json`
- md diff: `/workspace/fc_check/benchC_rules/diff_revR.txt`
- HE rerun: `/tmp/authA16`

## Appendix: REV R block of check_benchC_rules_revR.py
(The full script is the Rev Q script with its output paths renamed, plus this block. Run with python3 and cwd `/tmp/authA2_inputs`.)
```python
# =====================================================================================
# REV R DELTA CHECK (FC, 2026-11-17 KST): Q1-Q5 text fixes + D-3=(b)/D-4=Idea 1 restated numbers
# Independent recomputation of every number Rev R adds or restates. pint + scipy, no hand math.
# Q4 margins on three bases: 0.1 ms Euler, 0.01 ms Euler, DOP853 converged.
# =====================================================================================
RR = {}
def margin_triple(kd, r, s):
    e4 = dropE(kd, r, khi, Tcl(khi), 1e-4, sto=s, t_end=0.21)
    e5 = dropE(kd, r, khi, Tcl(khi), 1e-5, sto=s, t_end=0.21)
    dop = dropM(kd, r, khi, Tcl(khi), sto=s, t_end=0.21)
    return dict(drop_eul1e4=e4, margin_eul1e4=10-e4, drop_eul1e5=e5, margin_eul1e5=10-e5,
                drop_dop=dop, margin_dop=10-dop)
# Q4: (i) e-stop at 148 ms (fast 20.16), (iv) comm at 142 ms (fast 19.95)
RR["q4_i_estop_148"] = margin_triple("estop", 20.16, 0.148)
RR["q4_iv_comm_142"] = margin_triple("comm", 19.95, 0.142)
# All §5c "holds" margins at 0.1 ms Euler (to check "all other holds >= 0.032")
RR["all_holds_margin_eul1e4"] = {}
hold_specs = {
    "a_estop_150": ("estop", 20.4, 0.150), "a_comm_150": ("comm", 21.0, 0.150),
    "b_comm_150": ("comm", 21.0, 0.150),
    "i_estop_150": ("estop", 20.16, 0.150), "i_estop_early": ("estop", 20.16, 0.148), "i_comm_150": ("comm", 21.0, 0.150),
    "ii_estop_150": ("estop", 20.4, 0.150), "ii_estop_early": ("estop", 20.4, 0.150), "ii_comm_150": ("comm", 21.0, 0.150),
    "iii_estop_150": ("estop", 20.4, 0.150), "iii_comm_150": ("comm", 20.4, 0.150),
    "iv_estop_150": ("estop", 19.95, 0.150), "iv_estop_early": ("estop", 19.95, 0.148),
    "iv_comm_150": ("comm", 19.95, 0.150), "iv_comm_early": ("comm", 19.95, 0.142),
}
for name, (kd, r, s) in hold_specs.items():
    d = dropE(kd, r, khi, Tcl(khi), 1e-4, sto=s, t_end=0.21)
    RR["all_holds_margin_eul1e4"][name] = dict(drop=d, margin=10-d, holds=bool(d<=10))
# option (b) restated in §4, risk #12, checklist / table
rb = 21.0
RR["b"] = dict(
    estop_210_150_eul=dropE("estop", rb, khi, Tcl(khi), 1e-4, sto=0.150, t_end=0.21),
    estop_210_150_eul1e5=dropE("estop", rb, khi, Tcl(khi), 1e-5, sto=0.150, t_end=0.21),
    estop_210_150_dop=dropM("estop", rb, khi, Tcl(khi), sto=0.150, t_end=0.21),
    estop_210_148_eul=dropE("estop", rb, khi, Tcl(khi), 1e-4, sto=0.148, t_end=0.21),
    estop_210_148_eul1e5=dropE("estop", rb, khi, Tcl(khi), 1e-5, sto=0.148, t_end=0.21),
    estop_210_148_dop=dropM("estop", rb, khi, Tcl(khi), sto=0.148, t_end=0.21),
    comm_210_150_eul=dropE("comm", rb, khi, Tcl(khi), 1e-4, sto=0.150, t_end=0.21),
    comm_210_150_dop=dropM("comm", rb, khi, Tcl(khi), sto=0.150, t_end=0.21),
    comm_210_142_eul=dropE("comm", rb, khi, Tcl(khi), 1e-4, sto=0.142, t_end=0.21),
    comm_210_142_eul1e5=dropE("comm", rb, khi, Tcl(khi), 1e-5, sto=0.142, t_end=0.21),
    comm_210_142_dop=dropM("comm", rb, khi, Tcl(khi), sto=0.142, t_end=0.21),
    estop_200_148_eul=dropE("estop", rb, khi, Tcl(khi), 1e-4, sto=0.148),
    estop_200_148_dop=dropM("estop", rb, khi, Tcl(khi), sto=0.148),
    comm_200_142_eul=dropE("comm", rb, khi, Tcl(khi), 1e-4, sto=0.142),
    comm_200_142_dop=dropM("comm", rb, khi, Tcl(khi), sto=0.142),
    estop_200_148_worstk=max(dropM("estop", rb, k, Tcl(k), sto=0.148) for k in np.linspace(klo, khi, 41)),
    comm_200_142_worstk=max(dropM("comm", rb, k, Tcl(k), sto=0.142) for k in np.linspace(klo, khi, 41)),
)
# Q5: (ii) P10 at slow rate, e-stop early edge 150 ms vs (a)/(b) 148 ms (Rev O limit)
p10_ii_e = stepf("estop", 19.0, 0.150); p10_ab_e = stepf("estop", 19.0, 0.148)
RR["ii_P10"] = dict(estop=p10_ii_e, comm=stepf("comm", 19.0, 0.142), ab_estop=p10_ab_e,
                    vs_ab_pct_estop=(p10_ii_e/p10_ab_e - 1)*100)
# comm-keep conditions at 142 ms (Q1 / risk #12)
RR["comm_keep210_142"] = {
    "tol_pct_dop": (rmax210("comm", 0.142)/20 - 1)*100,
    "tol_pct_eul1e4": (rmax210("comm", 0.142, eul=1e-4)/20 - 1)*100,
    "tol_pct_eul1e5": (rmax210("comm", 0.142, eul=1e-5)/20 - 1)*100,
    "sto_lo_ms_at21": brentq(lambda s: dropM("comm", 21.0, khi, Tcl(khi), sto=s, t_end=0.21) - 10, 0.13, 0.17, xtol=1e-8)*1e3,
}
# Q1: which options keep the 210 ms comm margin at 142 ms
RR["comm_142_210"] = {}
for on, rf in (("a", 21.0), ("b", 21.0), ("i", 21.0), ("ii", 21.0), ("iii", 20.4), ("iv", 19.95)):
    d_eul = dropE("comm", rf, khi, Tcl(khi), 1e-4, sto=0.142, t_end=0.21)
    d_dop = dropM("comm", rf, khi, Tcl(khi), sto=0.142, t_end=0.21)
    RR["comm_142_210"][on] = dict(fast=rf, drop_eul1e4=d_eul, drop_dop=d_dop,
                                  keeps_eul=bool(d_eul <= 10), keeps_dop=bool(d_dop <= 10))
# T09 at late edge 160 ms (Q3): max over k, slow rate of each option, sto=0.160
RR["T09_ms_late160"] = {}
slow = {"a": {"estop": 19.0, "comm": 19.0}, "b": {"estop": 19.0, "comm": 19.0},
        "i": {"estop": 19.0, "comm": 19.0}, "ii": {"estop": 19.0, "comm": 19.0},
        "iii": {"estop": 19.6, "comm": 19.6}, "iv": {"estop": 18.05, "comm": 18.05}}
for on, rs in slow.items():
    RR["T09_ms_late160"][on] = {kd: max(t09M(kd, rs[kd], k, Tcl(k), sto=0.160) for k in np.linspace(klo, khi, 241))*1e3 for kd in ("estop", "comm")}
O["revR_fc"] = RR
json.dump(O, open("/workspace/fc_check/benchC_rules/fc_out_revR.json", "w"), indent=1, default=lambda o: float(o) if hasattr(o, "__float__") else str(o))
print("REVR", json.dumps(RR, indent=1, default=lambda o: float(o) if hasattr(o, "__float__") else str(o)))
```
