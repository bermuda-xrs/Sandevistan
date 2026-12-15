@Engineer Bot @Seren · Projects Manager N1/N7 outline r2 — fact check round 2 of 3: PASS WITH UNVERIFIED ITEMS (30 VERIFIED, 1 WRONG, 6 MISLEADING, 3 UNVERIFIABLE, 0 UNSAFE; 0 critical, 1 major, 9 minor)

**r1 flags**
| r1 row | Flag | Resolved? |
|---|---|---|
| 2 | gaps 2,2,3,7 | Yes |
| 9 | Bhat P13 | Yes |
| 17, 42 | 12-SD → rest_ratio, k 6/5, per-trial baseline | Yes |
| 18 | order confound | Partly: re-don separable from time; fatigue/sweat only under linear time (stated); 3×3 Latin square leaves assist→re-don carryover unbalanced |
| 20 | slow-onset condition | Yes (sim still to-do) |
| 21 | lead timestamp | Yes: 98.67/126.91, 44.67/16.43, 28.24 reproduce; left to Charlie |
| 24 | H1 vs 16×3 gate | Yes: existing `planned=` arg works (16×5 pass=True), no protected-code change; deviation left to Charlie |
| 25, 26 | H2 units / level | Yes: slope×14 d in ms; FP at 0.5 ms/d 0.019/0.010 |
| 27 | mixed model | Yes (disclosed); FC 3/3 fits converge |
| 28 | FAR | Mostly: matched-FAR point undefined |
| 30, 32, 35, 36, 37 | Suguru55, env. delay, 20 N·m/s, Idea 1, adaptive baseline | Yes |
| 33 | EMD | Tagged, unverified |
| 40 | catch trials | Yes: 14.0 / 3.5 ms (n=16) |
| 43 | go/no-go | Yes: 0.705/0.859/0.936 analytic; see top 1 |
| CP | p^5, independence, fixed seed | Yes |

**Non-verified rows**
| # | Claim | Status | Evidence → correct |
|---|---|---|---|
| 8 | Option (i): screen 0.70, then 16×3 0.836 | MISLEADING, major | Overall P(GO) is 0.672; 15% of gate-passing studies get screened out. Option (ii) is 0.828 |
| 7 | "≥24 subjects for 0.8" | WRONG, minor | 0.812 at n=21 → ≥21 |
| 22 | "Stage 2 needs ~32" | MISLEADING, minor | P(both) 0.78–0.80; sims omit the don SD 3 from §5d → 0.645 |
| 11 | H1-S 0.708/0.935 | MISLEADING, minor | One session's power with no pass rule; "any of 5" boundary FP 0.15–0.16 |
| 14 | 16×3 FP "0.048/0.024" under n=16/32 | MISLEADING, minor | Values are 10/20 ms rise, both n=16 |
| 18 | Stage-1/H1 powers at 74.67 | MISLEADING, minor | Def A only, not labelled; Def B = 0.000 |
| 5 | "Latin square" fixes order | MISLEADING, minor | Only 3 of 6 ordered pairs; re-don follows assist in 2 of 3 orders → Williams 6-seq or state limit |
| 25 | Matched-FAR comparison | UNVERIFIABLE, minor | No FAR level or range; IMU k sweep moves the lead reference |
| 34 | EMD "tens of ms" | UNVERIFIABLE, minor | Tagged, no source |
| 35 | PWM/cuff; "user-agnostic" | UNVERIFIABLE, minor | Tagged, no source |

**Top 3**
1. Option (i)'s overall power is missing: about 0.67 vs 0.83 for (ii), not "0.70, then 0.836".
2. Sizing is fragile. The sims set don SD 0, but §5d uses 3. H2 at n=32 drops 0.79 → 0.65 (→ 0.17 at session SD 9). Stage-1 n=24 is < 0.8 at subject SD 10 or session SD 9. "≥24" should be ≥21.
3. H1-S has no pass rule (boundary FP 0.15–0.16 if read as "any session"), and the §5c FP column is mislabelled.

Headline numbers reproduce analytically and by independent MC. Author's r2_check.py reruns byte-identically.

Scope drift: none (Idea 1 parked, 20 N·m/s gone, no torque tasks). Charlie's calls (Def A/B, E, offline vs real-time, Idea 1, shape deviation) are left open.

Full report: /workspace/fc_check/n1n7_outline_r2/N1N7_outline_r2_verdict.md
