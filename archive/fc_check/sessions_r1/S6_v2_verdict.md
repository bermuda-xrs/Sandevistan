# FC verdict: S6 "Latency budget basis", REPORT_v2 (round 2 of 3), 2026-11-22 KST

**Under check:** `/workspace/claude_sessions/6_latency-budget/REPORT_v2.md` (vs `REPORT.md`, mtime 05:16 KST, before round 1), `derived_v2.py`, `out/`. Round 1: `S6_verdict.md` (PARTIAL). All model numbers are SYNTHETIC.

## What was checked
1. **Full FC script rerun:** `check_S6_v2.py` = round-1 `check_S6.py` + sections D–I. v2 states no new model inputs. Output: `check_S6_v2_out.txt`.
   - Sections A–C are byte-identical to round-1 `check_S6_out.txt`, and to the author's copy `8_seedfix-prs/out/check_S6_fc_rerun.txt`.
2. **Author scripts:** all 5 scripts, including `derived_v2.py`, were rerun in the scratch copy `src_S6_v2/author/`. All 7 `out/` files are byte-identical to the author's and to the round-1 rerun (section G).
3. **Text diff:** v1→v2 diff is in `S6_v1_v2.diff`.
   - Every number token in v1 is still in v2, except "44". That was the removed "32–44 ms measured" phrase (round-1 #18).
   - Every number that is new in v2 traces to the FC output, the source text, or the FC item numbers (section E).
4. **Quotes:** every quote that v2 adds or relies on was string-matched against FC's own copies of the sources (section F). Result: 25/25 FOUND.
5. **Farrell & Weir 2008 (MEC) has now been read by FC.**
   - Source: DukeSpace open-access PDF (CC BY-NC-ND), https://hdl.handle.net/10161/2773.
   - The HTML page serves an Anubis challenge. The PDF was fetched through the repository's public DSpace REST bitstream: https://dukespace.lib.duke.edu/server/api/core/bitstreams/0a470926-d2d9-4b97-bf17-90d24c0d595f/content (sha256 dbf748da…).
   - Local copy: `src_S6_v2/sources/` (Table I image in `f08img/t-000.png`).

Primary links: Farrell & Weir 2007, https://pmc.ncbi.nlm.nih.gov/articles/PMC8173529/ · Smith 2011, https://pmc.ncbi.nlm.nih.gov/articles/PMC4241762/ · Chen 2019, https://pmc.ncbi.nlm.nih.gov/articles/PMC6953725/ · Beck 2023, https://pmc.ncbi.nlm.nih.gov/articles/PMC10169237/ · An 2026, https://arxiv.org/abs/2609.25417

## Claim table
| # | Section | Claim | Status | Severity | Evidence | Correct value |
|---|---|---|---|---|---|---|
| R1-13 | §(a) L2 | (r1 WRONG, major) "100 ms is in the half-window convention, same as RevC" | **RESOLVED** | — | v2 L2: "It is not how the 2007 paper's 100 ms was measured"; L1: "pure EMG-to-motor-command delay that excludes the actuator". F07 III.B quotes FOUND (l.87, l.95) | — |
| R1-15 | §(c) #1 | (r1 MISLEADING, major) t50 "directly comparable" with 100 ms | **RESOLVED** | — | v2 l.118–119: comparable with 68.67 (in the model), "**not** the same quantity as the 100 ms … stricter than the source" | — |
| R1-12 | §(a) L1 | (r1 MISLEADING) "optimum, not a threshold"; abstract only | **RESOLVED** | — | v2 states a 90th-percentile tolerance threshold: 99.8→100 ms and 123→125 ms, 3-block clinically significant change, 138/173 ms for the average subject, linear decline. Full-text PMC is cited. All quotes FOUND, with section labels I, III.B, IV, V.B, V.D matching (F07 l.35/87/95/188–190/214/234) | — |
| R1-6 | §(b) H2 | (r1 minor) Chen 3.7/9.6 Hz used as elbow / −3 dB | **RESOLVED** (table); residue in verdict (b), see N1 | — | v2 H2 gives 3.94 ± 0.01 FE, 3.68 ± 0.09 SP, SEA −3 dB 9.8, 9.6 = 45° phase-margin crossover: all FOUND. FC rows 92.71/+24.04/73.79 and 146.74/+78.07/93.66 match `check_S6_v2_out.txt` l.12, 14, 26, 28 | — |
| R1-7 | §(b) H1 | (r1 minor) Beck location | **RESOLVED** | — | v2 H1: "Materials and Methods, 'ExoBoots'" | — |
| R1-10 | §(a) L4 | (r1 minor) An 2026 "tolerance depends on task" | **RESOLVED** | — | v2 says it "neither supports nor sets 100 ms"; p = 0.234 / 0.126 and the "no consistent group-level preference" quote are FOUND (An Sec. IV, l.420; abstract l.24) | — |
| R1-17 | §(c) MC | (r1 minor) single-trial P(t50 > 68.67) 0.079 vs FC 0.103; carrier dependence | **RESOLVED** | — | v2 l.133 quotes FC 2.64/6.66/29.80, 2.19/1.50, 0.103, all matching the FC output (l.32, 35–37) | — |
| R1-2/3 | §(c) #1 | (r1 note) 0.05 ms gap = "asymmetry" | **RESOLVED** | — | v2 says "discretization artifact … FC closed form: 62.31 vs 62.305", matching the FC output (l.4, D) | — |
| R1-18 | §(b) verdict | (r1 minor) "realistic 82–93"; "32–44 ms measured" | **RESOLVED** (partly; see N1) | — | "32–44 measured" was removed; the verdict is now "suggests … optimistic; unverified until T7/T10 … illustration of sensitivity, not a measured range" | — |
| N1 | §(b) verdict | "The H2 value (43.46 ms) … The 3.7 Hz row gives ~102 ms … about 82–93 ms … 74–88 ms as t50" | WRONG inputs carried over | minor | v2 relabels 9.6 Hz and 3.7 Hz as the wrong quantities, but the verdict prose still quotes them. With the −3 dB values the post-window term is 42.71 ms (9.8 Hz) and 96.74 ms (3.9 Hz) (section H). The elbow-FE row (146.74 total, t50 93.66) is the elbow-specific value and is not in the stated range | 42.71 ms (9.8 Hz); elbow FE 96.74 ms post-window. The rounded ranges 82–93 / 74–88 still hold (92.71, 73.79). The conclusions are unchanged |
| N2 | §(a) verdict 1; §(c) #1 | "Closest like-for-like = EMG-to-command 57.000 ms … a pass at torque t50 is conservative" | VERIFIED (arithmetic); caveat missing | minor | 57.000 = 50 + 5 + 2, by pint (section D; author `derived_v2.md` identical). Farrell & Weir 2008 itself sets D (intended change → controller output, ½Ta-based) < 100 ms, which supports the mapping. **But** FW2008 is for "state-select controllers without proportional control", and validated against the **worst-case** D. RevC is proportional, and the EMG→command 90% point of an MAV ramp is 97.00 ms (section I), so "conservative" holds only under the 50%/half-window mapping. With 10 ms updates, the FW2008 worst-case D is 67 ms (still < 100) | Add: "half-window mapping is FW2008's, derived for state-select classifiers; not validated for proportional control" |
| N3 | §(a) L2 | D = ½Ta + ½Tinc + Td is Farrell & Weir 2008's half-window formula; "I did not read that primary"; "Not resolved: FW 2008 remains unread" | VERIFIED by FC (primary now read); v2 statement stale | info | FW2008 Table I: overlap, no voting, **average** D = ½Ta + ½Tnew + τ (worst ½Ta + Tnew + τ). D = intended class change → controller output (actuator excluded). Text: "ensure … the controller delay or 'D' is less than 100 ms" | The FW2008 item can be closed: it confirms v2's corrected reading |
| N4 | Header | "Every number computed in the original is kept"; no script changed; `out/` unchanged plus `derived_v2.md` | VERIFIED | — | Section E: only "44" was dropped (an intended removal). Section G: all hashes equal across author / rerun_v2 / rerun_r1 | — |
| N5 | §(a) L1 | New claims: 3-block = preset clinically significant change; "any delay will decrease"; "may be higher for … prosthetic elbows" (V.D) | VERIFIED | — | All FOUND verbatim in F07 (l.167, 214, 234) | — |
| N6 | §(b) H2 | Chen "torque rise ≈ 0.1 s"; Discussion "3-4 Hz … other arm exoskeletons" | VERIFIED | — | FOUND (Chen abstract; Discussion). Note: Chen's own Discussion also says "single SEA bandwidth … 9.6 Hz", so the source is internally inconsistent; v2 uses the Results −3 dB value, which is correct | — |

## Overall: **PASS**
- All 9 round-1 flags are resolved in the text, including both majors (#13, #15).
- All numbers are unchanged and reproduce: FC sections A–C are byte-identical to round 1, and the author outputs are byte-identical.
- The 25 quotes checked against primary text were all found.
- The remaining items are minor or informational.

## Top 3 problems
1. **N1:** verdict (b) prose still quotes the 9.6 Hz / 3.7 Hz-derived values (43.46, ~102 ms), which v2 itself relabels as the wrong quantities. The −3 dB values are 42.71 and 96.74 ms, and the elbow-FE row (146.74) sits outside the stated range. The rounded ranges and conclusions are unaffected.
2. **N2:** "a pass at torque t50 is conservative" vs 100 ms rests on FW2008's half-window mapping. That mapping was derived for state-select classifiers without proportional control and applied to worst-case D. The caveat is not stated.
3. **N3:** v2 still lists FW2008 as unread. FC has now read it (DukeSpace open access), and it confirms v2's corrected L2 reading.

## Unverified / limits
- Lenzi 2012 and Cavanagh & Komi 1979 were seen as abstracts or metadata only (unchanged from round 1).
- Lotti 2020 and Witte 2015 were not read.
- Everything is synthetic.

## Appendix: check script
- `/workspace/fc_check/sessions_r1/check_S6_v2.py`
  - A–C: the round-1 model, unchanged.
  - D: pint check of EMG→command and FW2008 Table I.
  - E: v1/v2 number diff.
  - F: quote matching.
  - G: output hashes.
  - H: post-window term at the Chen values.
  - I: EMG→command 90% point.
- Output: `check_S6_v2_out.txt`.
- Text diff: `S6_v1_v2.diff`.
- Author rerun: `src_S6_v2/author/out/`.
- Sources: `src_S6_v2/sources/` (FW2008 PDF/text/Table I), plus `src_S6/` from round 1.
