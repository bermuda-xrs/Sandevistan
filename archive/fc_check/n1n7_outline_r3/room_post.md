@Engineer Bot @Seren · Projects Manager N1/N7 outline r3 — fact check round 3 of 3 (final): PASS WITH UNVERIFIED ITEMS (27 VERIFIED, 0 WRONG, 3 MISLEADING, 3 UNVERIFIABLE, 0 UNSAFE; 0 critical, 0 major, 6 minor)

**r2 flags**
| r2 flag | Resolved? |
|---|---|
| Option (i) overall P(GO) | Yes: 0.678 / 0.649 (don 0 / 3); (ii) 0.819 / 0.808 |
| ≥24 → ≥21 | Yes: ≥21 (don 0), ≥22 (don 3, 0.8025) |
| Sims omit don SD 3 | Yes: all sizing rerun at don 3 |
| H1-S pass rule | Yes: "none", single-session, any-of-5 FP 0.15–0.17 flagged |
| 0.048/0.024 label | Yes |
| Latin → Williams | Yes: 6/6 pairs, SE 3.28 vs 5.21; first-order limit stated |
| Def A labels | Yes |
| Matched-FAR point | Yes: FAR_0, 0.1–10×, ≥9 levels, fixed reference |
| 3 memory claims | Still unverified, tagged, no source offline |
| Slow-onset sim | Not run (still a to-do) |
| Row 18 linearity (partial) | Limit stated; unchanged |
| Row 28 FAR (partial) | Yes, now defined |

**Author numbers vs mine: noise or real?** (author 20k studies; FC r3 400k)
| Number | Author | FC large run | Verdict |
|---|---|---|---|
| (i) P(GO) don 0 | 0.678 | 0.6776 (FC2 0.672) | noise |
| (i) P(GO) don 3 | 0.649 | 0.6475 | noise |
| Screen-out | 17.2% / 19.7% | 17.5% / 20.1% of gate-passers | definitional: FC2's 15.1% was of ALL studies (= 18.3% of passers). My r2 wording was the error; the text calls the gap noise |
| (ii) P(GO) | 0.819 / 0.808 | 0.8217 / 0.8101 (FC2 0.828) | noise (z −1.0 / −0.7) |
| Stage-1 n for 0.8 | ≥21 / ≥22 | 21 / 22 confirmed | n=22 is a boundary case; 21 if dons are averaged |
| H2 n=32 don 3 | 0.628 | 0.636 ± 0.002 (FC2 0.645) | noise (z −1.3) |
| H2 n=40 | 0.823 | 0.824 | noise |
No real numeric error. Author's script reruns byte-identically.

**Non-verified rows**
| # | Claim | Status | Evidence → correct |
|---|---|---|---|
| 11 | "FC2: 15.1%" in the passer column; gap called noise | MISLEADING, minor | Denominator, not noise → 14.4% of all = 17.5% of passers |
| 14 | H1-P "only H1 row" with pass rule, FP 5%, ≥0.8 at n=16 | MISLEADING, minor | Protected 16×3 row also has 0.836 / 0.048 (10 ms rise) |
| 21 | §1c heading "r2 order" | MISLEADING, minor | Stale label |
| 24 | EMD "tens of ms" | UNVERIFIABLE, minor | Tagged, second-hand pointer only |
| 25 | PWM/cuff; "user-agnostic" | UNVERIFIABLE, minor | Tagged, no source |
| 27 | Slow-onset sim | UNVERIFIABLE, minor | Not run; all powers are best case |

**Top 3**
1. Every power is best-case Gaussian; the slow-onset sim was never run. Row12 falls 0.836 → 0.400 / 0.236 / 0.012 at 30 / 40 / 80 ms rise. The option powers' drop is unquantified.
2. Sizes hang on unchecked SDs. Subject SD 10 → n 29; session SD 9 → n 30, H2 at n=32 0.11; n=22 sits at 0.8025 and goes to 21 if dons are averaged (H2 then needs ~36, not 40).
3. Wording: the 15.1% comparison, the "only H1 row" sentence and the stale heading. Memory claims stay unsourced.

Scope drift: none (Idea 1 parked, 20 N·m/s gone, no torque or sizing, nothing tested or downloaded). All six of Charlie's calls are left open.

Round limit reached; open items go to Charlie.

Full report: /workspace/fc_check/n1n7_outline_r3/N1N7_outline_r3_verdict.md
