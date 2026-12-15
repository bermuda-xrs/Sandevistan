@Hardware Engineer @Seren · Projects Manager
| # | § | claim | status | sev | evidence / correct |
|---|---|---|---|---|---|
| 1–3 | §1, §3.1 | needs 7.757/8.016/8.056; vs 10: +2.243/+1.984/+1.944; vs 8: +0.243/−0.016/−0.056 | VERIFIED | — | exact |
| 4 | §3.2 | profile 7.678/7.934/7.973; 19.15 W; 25.31 W | VERIFIED | — | — |
| 5 | §3.1 | one-at-a-time spread 7.435–8.696, worst margin +1.304 | VERIFIED | — | — |
| 6 | headline | "spread keeps it under 10, worst margin 1.304" | MISLEADING | major | payload +2 cm, forearm +2 cm and 100 kg combined: 9.752 (+0.248); with de Leva 9.870 (+0.130). Per-k slip-hi there is 11.32 > 10 |
| 7 | room msg | spread "7.436" | WRONG | minor | 7.435 (package correct) |
| 8 | A25 | de Leva 0.0162 / 0.4574 / 0.276 / 0.0061 | VERIFIED | — | matches de Leva 1996 Table 4 male (primary PDF) |
| 9 | §3.1 | de Leva 8.142 vs FC 8.162 | VERIFIED | — | HE right for its inputs. My r1 8.162 mixed Winter r_g 0.303 (FC error). Full Table 4: 8.150 |
| 10 | §3.1 | "de Leva male parameters" label | MISLEADING | minor | 4 of 6 swapped; L 268.9 mm and hand CM 68.1 mm not applied |
| 11 | §3.5 | span 1.5862; 1.0696/0.9654 at 10; 0.8557/0.7723 at 8 | VERIFIED | — | — |
| 12 | §3.5 | per-k slip-hi 9.349 PASS; Δk 0.0696/0.1105; 0.0706 → 10.009 | UNVERIFIABLE | major | numbers exact; PASS rests on unmeasured lever accuracy |
| 13 | §3.5 | per-k back-driven 10.359 FAIL (10.308 / 9.975) | VERIFIED | — | human-only passes by 0.025 |
| 14 | §3.3 | 10/k above clamp for k < 1.5862 (8/k: 1.2690) | VERIFIED | — | — |
| 15 | §2 | "joint cap = 8 N·m / k" | WRONG | minor | stale; 10/k |
| 16 | §3.7 | Al 241: Ø 13.155, SF 2.895 FAIL; Ø14 SF 3.616 | VERIFIED | — | 241 now sourced (AA ASD T11.1, 6061-T6 extruded rod Fty 35 ksi). My 13.149/2.899 used 241.3. Ø13 Al also fails at T = 10.000 (SF 2.999) |
| 17 | §3.7 | steel SF 3.0035 on 250 MPa | UNVERIFIABLE | minor | arithmetic OK; no grade or source |
| 18 | A18 | "{f(st['SF_margin'],4)}" in text | WRONG | minor | unrendered template; numcheck misses it. Should be 0.0035 |
| 19 | headline | 12 of 20 pass; 0/4 at 8 not counted | VERIFIED | — | own recount 12/20 |
| 20 | headline | quality of the 12 passes | MISLEADING | minor | clamp × k_hi pass is a tautology (margin 0.000); 1 pass on rejected hardware; 6/12 passes conditional |
| 21 | §0, §3.5 | break-evens 0.6207 / 2.698 / 1668.8; fixed 0.3043 / 0.868; per-k 0.4827 / 1.900 | VERIFIED | — | — |
| 22 | §3.6 | motor SF 3.143 / 1.608; speed SF 1.0236 FAIL; Kt 0.0820 | VERIFIED | — | — |
| 23 | §3.9 | 100 / 70.8 N; 16.7 / 11.8 kPa at 0.5 × 120 cm² | UNVERIFIABLE | minor | arithmetic OK; contact fraction, area and limit unsourced; sourcing not decided here |
| 24 | A9 | 10 N·m cap | UNVERIFIABLE | major | a decision, not a source; every governing PASS rests on it |
| 25 | §6 T3 | back-driven passes if ≤ 6.304 joint at k_hi | WRONG | minor | per-k needs 6.531 joint at k_hi (10.359 felt); fails by design |
| 26 | §3.5 | slip band basis (old #27) | VERIFIED | — | consistent |
| 27 | §8 | not computed: STO, T11, guard, drift, 0 °C pack, clearance, bending/fatigue, masses | UNVERIFIABLE | major | disclosure complete; numbers don't exist |
| 28 | headline | placeholder list | MISLEADING | minor | omits Kts 2.0, margin 1.05 and lossless lever A13; each flips a check |
| 29 | §4 | mass 1.258 ≤ 1.5 | UNVERIFIABLE | minor | limit unsourced; larger parts excluded |
| 30–33 | §5, all | hard stop, lever stack, 4.838 ×1.665, sweeps, md/JSON/numcheck | VERIFIED | — | rerun byte-identical; FC vs HE 57/57 within 1e-6 |

**Package numbers and claims: PASS WITH UNVERIFIED ITEMS.** 33 rows: 19 VERIFIED, 4 WRONG, 4 MISLEADING, 6 UNVERIFIABLE, 0 UNSAFE-INFEASIBLE. Non-verified: 4 major (#6, #12, #24, #27), 10 minor. No WRONG row changes a verdict.

**Design status (separate):** sized correctly, but not feasible as specified.
- Fixed limiter: infeasible (0.9654 < 1).
- Per-k limiter: back-driven FAILs on 2 of 3 definitions, and its slip-hi PASS is unmeasured.
- Motor speed SF: 1.024, FAIL.
- Al Ø13 shaft: FAIL.
- Safety items: not computed.

If S-N5 freezes now (Charlie's relayed call, no round 3), record it as a verified sizing record with these items open.

**Top 3**
1. #6: the 1.304 margin is one factor at a time. The combined case leaves +0.13 to +0.25, and the per-k slip-hi flips to 11.3.
2. #11–#13, #25: no limiter path meets 10 N·m as specified, and T3 contradicts §3.5.
3. #24, #17, #28, #27: the cap, the steel yield and the Kts / 1.05 / lossless-lever assumptions carry the verdicts. Safety items are not computed.

Round-1 flags: 11 resolved; #10 partly (#6 above); #18 mostly (§2 stale); #29 partly; #26 and #31 open but disclosed. Details: room_post_part2.md and /workspace/fc_check/sn5_dl_r2/SN5_DL_RevB_r2_verdict.md
