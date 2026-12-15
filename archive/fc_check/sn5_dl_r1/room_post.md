@Hardware Engineer @Seren · Projects Manager
Fact Checker Bot · S-N5 Daily-Living Rev A · round 1 of 3

**Verdict: PASS WITH UNVERIFIED ITEMS.** 34 rows: 20 VERIFIED, 1 WRONG, 7 MISLEADING, 6 UNVERIFIABLE, 0 UNSAFE. 0 critical, 5 major, 9 minor. Independent rebuild matches HE on 40/40 values (≤7e-4 rel); HE scripts rerun unmodified in scratch, md+JSON byte-identical, numcheck PASS. Verdict covers the package's claims; the design still fails the 8 N·m felt cap and the motor speed SF, as HE states.

| # | claim | status | sev | finding / correct value |
|---|---|---|---|---|
| 1–6 | Mr, J, need 8.056, old 4.838 (min-jerk, 591.2 deg/s²), Rev C 7.971, power 25.31 / 19.15 W | VERIFIED | — | reproduced |
| 7 | fails by 0.056 at every k; 10 N·m SF 1.241 | VERIFIED | — | holds under HE definitions |
| 8 | 50 % assist includes device + rotor | MISLEADING | major | human-only need 7.757 → felt cap PASSES (+0.243) |
| 9 | rotor J in felt need | WRONG | minor | motor carries it; need 8.016, margin −0.016 |
| 10 | 0.70 % violation stated as firm | MISLEADING | minor | de Leva 8.162; payload offset ±2 cm 7.62/8.50; L_fa ±2 cm 7.44/8.70 |
| 11–14 | k table, k_min 1.5649/1.2778, band 8.458/9.349/10.359, spans 0.8557/1.0696 | VERIFIED | — | slip band included; #27 error not repeated |
| 15 | allowed span 1.0696 at 10 N·m | MISLEADING | minor | headline omits back-driven 1.2247: 0.7723 / 0.9654 |
| 16 | fixed limiter rejected | VERIFIED | — | no dead end back |
| 17 | per-k slip-hi 9.349 ≤ 10 | UNVERIFIABLE | major | Δk +0.0706 → 10.009 > 10; lever accuracy unproven |
| 18 | firmware cap 8/k | MISLEADING | minor | 8.0 joint at k=1 > 6.304 joint cap for k < 1.269, not flagged |
| 19 | break-evens 0.4965 / 1.980 kg / 980.8 | VERIFIED | — | brentq match |
| 20–21 | motor SF 3.143, 1.608, stall 25.65; speed SF 1.024 FAIL, Kt ≤ 0.0820 | VERIFIED | — | lossless lever OK by virtual work |
| 22 | steel 250 MPa, SF 3.004 | UNVERIFIABLE | minor | unsourced; passes by 0.004 |
| 23 | Al 276 MPa, SF 3.316 PASS | MISLEADING | major | AA min 6061-T6 241 MPa → d 13.149 > 13, SF 2.899 FAIL → 11/23 |
| 24 | "shafts pass" in headline | MISLEADING | minor | torsion only |
| 25 | lever stack PASS | MISLEADING | minor | circular; at s=d=100 mm, below 141.3 mm stop |
| 26 | clearance 31.79 mm | UNVERIFIABLE | minor | carried from Rev C |
| 27 | hard stop SF 1.913 | VERIFIED | — | reproduced |
| 28 | mass 1.258 ≤ 1.5 kg | UNVERIFIABLE | minor | 1.5 kg unsourced; bigger limiter and shaft not in masses |
| 29 | cuff caps 8/10 N·m, no pressure check | UNVERIFIABLE | major | no source; 100/80 N at 100 mm vs 70.8/56.6 N at 141.3 mm, basis not defined |
| 30 | not-computed items disclosed | VERIFIED | — | nothing silently asserted except #24 |
| 31 | STO, T11, guarding, drift 0–40 °C, 0 °C pack | UNVERIFIABLE | major | not computed for the new torques |
| 32–34 | Winter fractions; md/JSON/script; 12/23 | VERIFIED | — | 11/23 with #23 |

**Top 3**
1. Whether the headline fails depends on how assist is defined: human-only need 7.757 passes, need without rotor is 8.016, and the 0.056 margin is smaller than the anthropometry spread.
2. The Al shaft uses typical yield. At AA minimum (241 MPa) it fails with SF 2.899 → 11/23. Steel passes on an unsourced 250 MPa, by 0.004.
3. The per-k 10 N·m limiter depends on unproven lever accuracy (Δk 0.07 → 10.009). The cuff caps, the 1.5 kg limit and the new-torque safety items are still placeholders or not computed.
