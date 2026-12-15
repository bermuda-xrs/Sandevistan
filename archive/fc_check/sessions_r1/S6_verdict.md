# FC verdict: S6 "Latency budget basis" (round 1), 2026-11-22 KST

Under check: `/workspace/claude_sessions/6_latency-budget/REPORT.md` plus `latency_chain.py`, `t10_protocol.py`, `budget_variants.py`, `derived.py`, `out/` and `src_cache/`. Project files: `/workspace/exo/EMG_Exo_Package_RevC.md` and `src/emg_onset_lead/latency.py` at 504c035. **All model numbers are SYNTHETIC.**

## Method
1. **Independent script** `check_S6.py`.
   - Chain responses: closed form for MAV ramp → delay → first-order lag; quadrature for the 2nd-order and RMS cases; a fine-grid ZOH for update intervals. No `lsim`.
   - AAF: DC group delay from Butterworth poles.
   - Budget arithmetic: pint.
   - Monte Carlo: FC's own, with an FIR band-pass carrier and a different RNG and window implementation.
   - Output: `check_S6_out.txt`.
2. **Author's scripts:** all four were rerun in a scratch copy (`/tmp/fc_s6`). All 6 output files are byte-identical to `out/`.
3. **Sources:** FC fetched them itself.
   - Farrell & Weir 2007: full author manuscript, PMC8173529. The report says only the abstract is available there; that's wrong.
   - Smith 2011 (PMC4241762), Beck 2023 (PMC10169237), Chen 2019 (PMC6953725), Cain 2007 (PMC2234414), Sawicki 2009 (PMC2717982) and Missiroli 2020 (PMC7805765).
   - An 2026: arXiv 2609.25417v1, abstract and PDF.
   - RevC lines 43, 132, 203, 228 and 344; `latency.py`.
   - Copies are in `src_S6/`.

## Claim table
| # | Section | Claim | Status | Severity | Evidence | Correct value |
|---|---|---|---|---|---|---|
| 1 | §0 | RevC 3.12: t = t_win/2 + t_proc + t_comm + 0.35/f_bw = 68.67 ms; inputs 100/5/2 ms, 30 Hz; 100 ms is an "Engineering target" (A18) and unvalidated (risk #7); T10 "EMG onset to torque ≤ 100 ms" has no definition; `latency.py` 18.67 + 50 | VERIFIED | — | RevC lines 43, 132, 203, 228, 344; `latency.py` lines 21–22. pint: 50+5+2+11.667 = 68.67 | — |
| 2 | §A | Centroids: MA 50.000 (49.750 for 200 taps), τ = 5.305, 2nd-order 7.502, AAF 0.832; ln9·τ = 11.657 vs 0.35/f = 11.667; sum 62.305 / 63.137; gap 6.365 | VERIFIED | — | Recomputed identically (AAF from poles: 0.832) | — |
| 3 | §B | Step t10/t50/t90: S0 22.79/63.11/103.11; S0b 21.94/62.26/102.26; S1 65.30; S2 RMS 38.50; S3 65.58; S4 68.08; S5 82.80; S6 87.80; S7 74.07; S8 95.17 | VERIFIED | — | Closed form or quadrature gives the same values within ≤ 0.05 ms (S0b 62.31, S2 38.53, S4 68.13, S8 95.20). The residual is the author's `lsim` discretization. Note: the 0.05 ms t50 vs centroid gap is a numerical artifact, not loop "asymmetry" (closed form gives 62.305) | — |
| 4 | §B2 | Ramp rises 10/40/80/150 ms → t50 68.13/83.13/103.11/138.13; t50 − a50 = 63.06–63.13 for linear and smoothstep | VERIFIED | — | FC: 68.15/83.15/103.10/138.15; t50 − a50 63.10–63.15 | — |
| 5 | §(b) table | Budget variants 82.00 / 87.00 / 93.46 / 151.59 / 103.67 | VERIFIED (arithmetic) | — | pint reproduces all of them | — |
| 6 | §(b) H2 | Chen 2019: "system bandwidth 3.7 Hz" used as the *elbow* exoskeleton; single SEA "9.6 Hz" used as f_bw in 0.35/f_bw | WRONG (inputs) | minor | Chen 2019 Results: the **elbow FE DOF is 3.9 Hz**; 3.7 Hz is forearm supination/pronation. The single-SEA **−3 dB is 9.8 Hz**; 9.6 Hz is the 45° phase-margin crossover. 0.35/f_bw needs −3 dB | Elbow 3.9 Hz → 146.74 ms (t50 93.66); SEA 9.8 Hz → 92.71 ms (t50 73.79). The conclusions are unchanged |
| 7 | §(b) H1/L5 | Beck 2023: 27 ± 5 ms desired vs measured current; detection 14 ± 6 ms; torque 68 ± 11 vs 171 ± 15 ms; balance +9%; RPi 4B at 200 Hz over USB | VERIFIED (numbers); location wrong | minor | PMC10169237: the sync-test numbers are in **Materials and Methods › ExoBoots**, not "p. 7, Discussion" | — |
| 8 | §(b) H3/H4/L6 | Cain 2007 "approximately a 50 ms electromechanical delay"; Sawicki 2009 "~50 ms"; Missiroli 2020 "≤ 55 ms", no measurement of its own | VERIFIED | — | PMC2234414 Methods; PMC2717982 Methods; PMC7805765 Abstract | — |
| 9 | §(b) H5/L4 | An 2026: n = 8; delays 40–320 ms; fixed 40 ms latency = ~10 ms inference + ~30 ms filtering; discomfort > 320 ms in pilots; highest mean preference at 250/180/40 ms | VERIFIED | — | arXiv 2609.25417v1, Methods and Results | — |
| 10 | §(a) L4 | An 2026 "shows that tolerance depends on the task" | MISLEADING | minor | The same paragraph says: "no effect of Task (p = 0.234), Delay (p = 0.126) … subjective ratings did not identify a consistent group-level preference". The abstract says "We did not detect task-dependent differences in the delay response" | "No delay preference was detected; it neither supports nor sets 100 ms" |
| 11 | §(a) L1 | Farrell & Weir 2007: 20 subjects, PHABS, Box and Block, 7 delays 0–300 ms, 2 speeds; optimum ≈ 100 ms (fast) and 125 ms (slow); linear degradation | VERIFIED | — | PMC8173529 abstract and §IV | — |
| 12 | §(a) L1 | "It reports an *optimum* with a linear decline, **not a threshold**"; only the abstract was readable | MISLEADING | minor | Full text, Introduction: the optimum is defined as "the maximum amount of time … without affecting quantitatively observed prosthesis performance". §IV: 100 ms = the delay at which **90% of users show < 3-block change** (99.8 → 100 ms), i.e. a population-percentile tolerance threshold. The full text is available in PMC | It's a 90th-percentile threshold for a clinically significant drop (prosthesis, not exo) |
| 13 | §(a) L2 | "**The 100 ms is measured in the half-window (centroid) convention**, the same convention as RevC's t_win/2" | WRONG | **major** | Farrell & Weir 2007 added **pure artificial delays** to a 1 ms myo-pulse controller: "our controller delay (time from EMG development to motor drive signal) is only 1 ms … up to 300 ms of additional delay was artificially added". Smith 2011 §I confirms "artificially induced controller delays for a myopulse-based control system". D = ½Ta + ½Tinc + Td comes from Farrell & Weir **2008** (unread). Smith uses it to map window lengths onto the 2007 pure-delay scale. The 2007 delay also stops at the motor drive signal, and actuator time is treated separately via prehensor speed | The 100 ms is an added transport delay, EMG → motor command, excluding actuator rise. Comparing it with torque t50 (which includes the loop) is stricter than the source, not "the same convention" |
| 14 | §(a) L2 | Smith 2011: D = ½Ta + ½Tinc + Td; "noticeable reduction … greater than approximately 100 ms"; 150–250 ms windows → 88–138 ms; prehensor 221 / 123 deg/s | VERIFIED | — | PMC4241762 §II, §I, §V (88 = 75 + 12.5 + 0.5) | — |
| 15 | §(c) | t50 justification #1: "a T10 t50 is directly comparable with … the 100 ms reference" (same convention) | MISLEADING (rests on #13) | major | The comparability with the **68.67 RevC formula** holds within the model (#2–3). The comparability with the **100 ms literature value** does not follow from the convention, because the source's delay is a pure delay excluding the actuator | Compare 100 ms against the EMG → command delay, or state that torque t50 vs 100 is conservative |
| 16 | §(c) | t90 = 102.26–103.11 ms on RevC's own assumptions (fails ≤ 100), while t50 = 62–63 passes. The RevC formula mixes a centroid with a 10–90 rise | VERIFIED | — | Closed form: 102.31 / 103.14. Mixed convention confirmed from the formula | — |
| 17 | §(c) MC | Single-trial SD t10/t50/t90 2.49/5.91/26.16 ms; t90 97.5th percentile 179.5; t10 bias 21.70 → 10.82 (0 → 5% noise); ensemble t50 SD 1.93 (10) / 1.36 (20); P(> 68.67) ≤ 0.001; single trial 0.079; sine 1.34 / 55.75 | VERIFIED (author reproducible); carrier-dependent | minor | Author byte-identical. FC's independent FIR-carrier MC: 2.64/6.66/29.80, p97.5 206.5; t10 21.81 → 10.55; ensemble 2.19 / 1.50, P(> 68.67) 0.000; **single trial 0.103**; sine 1.32 / 55.59. The qualitative conclusions hold (ensemble needed, sine biased under noise). The exact SDs depend on the carrier spectrum | Single-trial P(> 68.67) ≈ 0.08–0.10 |
| 18 | §(b) verdict | "Realistic total about 82–93 ms (RevC convention), 74–88 ms t50 … in every case above 68.67" | MISLEADING (framing) | minor | The arithmetic is right (#5), but the inputs are an ankle ExoBoot over USB and a rehab SEA bandwidth turned into a rise via 0.35/f. The "32–44 ms measured" range includes a bandwidth-derived 43.5 ms that wasn't measured. The Limits section concedes this; the verdict sentence doesn't | "Literature hardware suggests the 18.67 ms term is optimistic; unverified until T7/T10" |
| 19 | §(b) | RMS decoder −24.61 ms; update +2.48 / +4.97 ms; AAF +0.85 ms | VERIFIED | — | FC: −24.61, +2.49, +5.00, +0.83 | — |
| 20 | Open items | Onset vs amplitude-midpoint reference; T10 definition; t_proc/t_comm unsourced; nothing changed | VERIFIED | — | Flagged only; no repo edits found | — |

## Overall: **PARTIAL**
- Every computed number reproduces, both from the author's scripts (byte-identical) and from FC's independent closed-form model and Monte Carlo, apart from the small input slips in #6.
- The core sourcing claim about the 100 ms (#13) is **WRONG (major)**. Farrell & Weir 2007's 100 ms is an added pure EMG → motor-command delay, not a half-window or centroid quantity. The "same convention" argument for comparing T10's t50 against 100 ms (#15) therefore doesn't follow. The report's other conclusion, that 100 ms is not a validated exoskeleton limit, still stands.

## Top 3 problems
1. **The 100 ms convention is mis-sourced (#13, #15).** The source's 100 ms is a pure added delay, EMG → motor drive signal, with no actuator. The half-window formula is from the unread 2008 paper.
2. **The source's definition of "optimal" is misdescribed (#12).** The 100 ms is the delay at which 90% of users show < 3-block change on Box and Block, a tolerance threshold. The full text is in PMC.
3. **Input and framing slips.** Chen's elbow DOF is 3.9 Hz, not 3.7, and the SEA's −3 dB is 9.8, not 9.6 (#6). An 2026 found no task or delay preference effect (#10). The "realistic 82–93 ms" rests on non-comparable hardware (#18).

## Unverified / limits
- Farrell & Weir 2008 (MEC) was not read by FC either.
- Lenzi 2012 was checked as metadata only.
- Everything is synthetic.

## Appendix: check script
`/workspace/fc_check/sessions_r1/check_S6.py`. Output: `check_S6_out.txt`. Author reruns: `reruns/S6/out` (byte-identical). Sources: `src_S6/`.
