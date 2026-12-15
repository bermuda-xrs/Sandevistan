# FC verdict: S7 "Safety basis for D-2 / D-4" (round 1), 2026-11-22 KST

Under check: `/workspace/claude_sessions/7_safety-basis/REPORT.md` plus `safety_basis.py`, `safety_basis_out.json`, `sources_log.md` and `lit_raw/`. Project inputs: `/workspace/exo/calc_SN5.py`, `benchC_rules_out.json`, `SN5_BenchC_rules_RevU.md`, `SN5_Shield_RevB1.md` and `exo-progress-log-final.md`. **All model numbers are SYNTHETIC.**

## Method
1. **Independent script** `check_S7.py`.
   - FC's own drop ODE, solved with `solve_ivp` DOP853 (rtol 1e-11), piecewise at every torque breakpoint (detection, ramp end, STO). Catch = instant arrest, read off the trajectory. The 10° crossing comes from brentq.
   - Deficit times are analytic. Probabilities use scipy `norm`.
   - Gravity moment: pint (Mr·g).
   - Inputs (k_hi, T0, rates, STO) come from the project JSON, plus `calc_SN5.arm_model`.
   - Output: `check_S7_out.txt`.
2. **Author's script:** rerun in a scratch copy (`/tmp/fc_s7`). Both `safety_basis_out.json` and the printed log are byte-identical to the shipped files.
3. **Sources:** FC fetched them itself.
   - Pruszynski 2009: full text, PMC2724331.
   - Abstracts via Europe PMC: Hugon 1982, Lacquaniti & Maioli 1989, Hall & McCloskey 1983, Der & Deary 2006, Cavanagh & Komi 1979. Hayes & Hatze 1977 has no abstract, as the author also found.
   - Massardi 2023 (PMC10230768), Bessler 2021 (PMC8080797), and the IEC webstore page for 80601-2-78.
   - Copies are in `src_S7/`.

## Claim table
| # | Section | Claim | Status | Severity | Evidence | Correct value |
|---|---|---|---|---|---|---|
| 1 | §0 | Definitions: S9 `t_off_lim` = t_react 200 ms, S10 `t_react` 200 ms, S11 `drop_lim` 10°, B-A15 = catch at exactly 200 ms, b_h = 0, hold constant; "unsourced" / "no human data" | VERIFIED | — | `calc_SN5.py:37–39`; `SN5_Shield_RevB1.md:38`; `RevU.md:132` | — |
| 2 | §1 | Model reproduces shipped B9: drop at 200 ms 8.280 / 7.979 / 7.635°, at 210 ms 9.834 / 9.509 / 9.213°, 10° crossing 211.0 / 213.0 / 214.6 ms; D-4 corners 8.674 / 8.659°, 208.35 / 208.30 ms | VERIFIED | — | FC ODE: 8.277 / 7.976 / 7.635; 9.831 / 9.507 / 9.213; 211.02 / 213.01 / 214.63; 8.671 / 8.656; 208.37 / 208.31. Differences ≤ 0.003° and ≤ 0.02 ms are Euler error. Inputs: k_hi 1.5862, T0 6.3043, J 0.3331, G 10.2971 | — |
| 3 | §2.1 | PRU09 epochs R1 20–45, R2 50–75, R3 75–105, voluntary 120–180 ms; 8 subjects; KINARM, horizontal plane, shoulder 45° / elbow 90°; background ±1/2/3 N·m; steps 1.25 / 2.5 N·m after a 1–4 s hold; return within 500 ms | VERIFIED | — | PMC2724331, Abstract and Methods, word for word | — |
| 4 | §2.1 | HUG82 biceps EMG drop 50–80 ms after passive unloading; CK79 EMD 49.5 / 53.9 / 55.5 ms, n = 14; LM89 ≈ 130 ms after ball release | VERIFIED | — | PubMed 7122204, 527577 and 2913200 abstracts | — |
| 5 | §2.1 | "T09's 'off before the user reacts' rationale is contradicted; T09 stands as a device requirement"; device off at 150 / 150 / 169.8 ms | VERIFIED | — | Follows from #3 (R1 at 20–45 ms). T09_ms from the RevM JSON | — |
| 6 | §2.1 | Voluntary force onset 169.5–235.5 ms (VOL epoch edges + CK79 EMD); drops 3.88–4.84° and 14.0–15.2° | VERIFIED (arithmetic); MISLEADING (inference) | minor | FC: 3.88–4.84° and 14.00–15.21°. But VOL 120–180 ms is an analysis *epoch*, not an onset distribution, and the same paper has elbows **reversing** at 170–193 ms. So force is clearly present well before 235.5 ms, and the upper edge is inconsistent with PRU09's own kinematics | Drop the 235.5 ms bound, or label it as an epoch-edge illustration |
| 7 | §2.2 | PRU09 reversal 193 ± 16 (1 N·m BG) / 170 ± 22 (3 N·m BG) ms; max-excursion time 178 ± 22 / 184 ± 15 ms; excursion 5.1 ± 1.1 / 12.2 ± 2.2° ("means ± SD"); "±" is not labelled for the times | VERIFIED | — | PMC2724331, Results ¶ "Behavior and kinematics" | — |
| 8 | §2.2 table | Drops at literature catch times (e.g. 209 ms: 9.671 / 9.349 / 9.047 / 10.108 / 10.119°; 219.3 ms: 11.435 … 11.963°) | VERIFIED | — | FC: 9.668 / 9.346 / 9.047 / 10.105 / 10.116; 11.432 … 11.959. All 30 cells agree within 0.004° | — |
| 9 | §2.2 | P(catch after 10° crossing) 2.1–17.0% if ± = SD; 23.5–36.8% if ± = SE (SD = SE·√8) | VERIFIED | — | FC: 0.021–0.169 and 0.235–0.368 | — |
| 10 | §2.2 | D-4 windows 208.31 / 210.16 ms; P(max of 10 > window) (iv) 29.2–78.3%, (b) 34.1–84.3% | VERIFIED | — | FC: (iv) 0.292–0.783, (b) 0.341–0.843. FC's own worst-corner (b) crossing is 208.31 ms | — |
| 11 | §2.2 | Deficit reaches 1.25 / 2.5 N·m at 39.6 / 79.0 ms (e-stop); max deficit 10.0 N·m = 4.0× the largest PRU09 step | VERIFIED (≤ 0.2 ms Euler lag) | minor | Analytic 39.40 / 78.80 ms; k·T0 = 10.000 N·m = 4.00 × 2.5 | 39.4 / 78.8 ms |
| 12 | §2.2 | "At the **mean** catch time of every PRU09 condition (170–193 ms) all paths pass"; "200 ms is a typical value for attentive young adults" | MISLEADING (omission) | **major** | PRU09 shows reversal gets **later as background load falls**: 193 ms at 1 N·m vs 170 ms at 3 N·m, −11.5 ms per N·m. In this model the user holds only **G − k·T0 = 0.297 N·m**, below PRU09's lowest preload. A linear extrapolation (outside the data, indicative only) gives a mean of **≈ 201 ms**: drops 8.44 / 8.13 / 7.80 / 8.84 / 8.83°, and P(catch after the 10° crossing) **20–33%** at SD 16 ms, against the report's 2.1–17.0%. The report names "preloaded" only qualitatively | Say: at our hold level, PRU09's trend puts the *mean* catch at ≈ 200 ms, so B9 passes for only about half of attentive users, before any ramp-onset or unprepared-user penalty |
| 13 | §2.2 | HM83 elbow detection best at 2–80 °/s; arm at 5.5 °/s at 45 ms; DD06 simple RT "little slowing until around 50" | VERIFIED | — | PubMed 6875893 and 16594792 abstracts; FC speed at 45 ms 5.52 °/s | — |
| 14 | §2.3 | No source for the 10° drop; PRU09 excursions aren't a harm threshold; speed at the 200 ms catch 146.9 °/s (worst 151.6) | VERIFIED; minor omission | minor | FC: e-stop 146.91 / 151.66 °/s. But the **comm worst corner is faster, 154.60 °/s**, and the report leaves it out | Max 154.6 °/s (comm, +5%, STO 142) |
| 15 | §2.4 (ii) | b_h = 0 is conservative | VERIFIED | — | Damping only opposes the drop velocity; the project sweep at 0.1 / 0.5 showed no flip (`SN5_Shield_RevB1.md:39`) | — |
| 16 | §2.4 (iii) | Hold-constant assumption is "not conservative if the user is relaxed"; cites RevU: "a hold 0.502 N·m weaker reaches 10°" | VERIFIED (direction); MISLEADING (number) | minor | A fully relaxed user can lose at most the modelled 0.297 N·m, less than 0.502. FC with hold = 0: drop at 200 ms 9.30 / 8.99 / 8.65 / 9.69 / 9.67° (passes), but the **10° crossing moves to 204.4 / 206.3 / 208.1 / 201.9 / 202.0 ms**. The relevant fact is the margin shrinking to about 2 ms at the D-4 corners, not the 0.502 figure | Relaxed user: margin at the D-4 corner ≈ 1.9 ms |
| 17 | §2.4 (iv) | Instant arrest = PRU09 reversal = RevU row 14's "arrest complete" | VERIFIED | — | Same quantity | — |
| 18 | §2.5 | MAS23: exoskeletons = "restrain-type physical assistant robots" under ISO 13482; clause 5.3 "…power failure … unexpected shutdown"; Table 2 unintended shutdown 6 / 20 / 37 of 63 | VERIFIED | — | PMC10230768, Introduction and Table 2 (severity) | — |
| 19 | §2.5 | BES21: "graceful collapse" can reduce injury risk on power failure, no number; ISO/TS 15066 limits come from pain-onset contact studies; IEC 80601-2-78 excludes personal care robots (ISO 13482) | VERIFIED | — | PMC8080797 (the "graceful collapse" sentence is about lower-limb falls); IEC webstore 33594 | — |
| 20 | §2.5 | Standards clause text not obtained; no clause claims made | UNVERIFIABLE (by both FC and the author) | minor | FC didn't get the clause texts either. The report correctly makes no claim from them | — |
| 21 | §3 | "All four values remain unsourced"; "200 ms catch is a central value, not a bound"; "D-2 rates and D-4 (b) are not shown safe by the literature"; no limits changed | VERIFIED | — | Follows from #3–#17. #12 and #16 make it *stronger* | — |

## Hazards (UNSAFE check)
The report contains no UNSAFE claim: it never asserts that a limit is safe. These hazards stay unaddressed in the design, and the report only partly flags them:
1. **Low-preload catch delay (#12).** The user carries ~0.3 N·m. By PRU09's own trend, the expected catch is ≈ 200 ms, so the B9 10° margin is roughly a coin flip, even for attentive young adults.
2. **Relaxed or unprepared user (#16).** With hold = 0, the 10° crossing is at 201.9–208.1 ms, about 2 ms of margin at the D-4 corners.
3. **Arrest dynamics.** The forearm plus payload reaches 145–155 °/s at the catch. The human deceleration torque, end stops and cuff loads aren't analysed (the report flags this).
4. **Over-response after device torque vanishes.** Flagged by the report; not analysed.

## Overall: **PASS**
- Every model number reproduces: the author's run is byte-identical, and FC's independent DOP853 ODE agrees within ≤ 0.004° and ≤ 0.02 ms.
- Every citation checked says what's claimed.
- The conclusions follow and are, if anything, too mild. One major omission (#12) understates the catch-time risk. It strengthens rather than overturns the report's "not shown safe" conclusion.

## Top 3 problems
1. **The PRU09 background-load trend is omitted (#12).** At our ~0.30 N·m hold, extrapolation puts the mean catch at ≈ 201 ms, and the P(> 10° crossing) is 20–33%, not 2–17%.
2. **The relaxed-user case is quantified with the wrong number (#16).** A 0.502 N·m loss is impossible when the hold is only 0.297. The real effect: a hold of 0 cuts the D-4 corner margin to ≈ 2 ms.
3. **Small omissions and an inconsistency.** The fastest catch speed is 154.6 °/s on the comm corner (#14). The 235.5 ms "voluntary force onset" contradicts PRU09's 170–193 ms reversals (#6).

## Appendix: check script
`/workspace/fc_check/sessions_r1/check_S7.py`. Output: `check_S7_out.txt`. Author rerun: `reruns/S7/` (byte-identical). Sources: `src_S7/`.
