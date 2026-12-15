# Session 23: independent opinion on Charlie's open decisions (N1/N7 outline r3)

All simulated numbers are SYNTHETIC. "≈" marks my own approximate mental arithmetic. Code facts come from `main_ref/src/emg_onset_lead/stats.py` and `latency.py` (read-only).

## 1. Def A vs Def B; offline vs real-time gate
**My pick: Def A as the primary go/no-go, Def B reported as a secondary number. Score the gate offline, but from causal-chain timestamps that the replay harness proves match the live onsets.**
- **I agree with the pick but not the reason.** "Def A measures detection, not a usable live trigger" is really an argument *against* Def A. The better reason is in the code. `latency.py` says the shipped controller is proportional and that its 68.67 ms budget already includes the controller's own EMG feature delay: 18.67 ms IMU path + 50 ms, which is half of the 100 ms EMG window (`emg_extra_ms`). A proportional controller never waits for the 30 ms hold. So Def A is the definition that matches the architecture Charlie has protected. Def B only applies if Charlie moves to a triggered controller (OUTLINE §5a; OPINION Idea 3).
- Choosing Def B as primary would decide the result in advance: P(GO) = 0.000 at a true lead of 74.67 ms (FC row 6). You would only pick it to change the architecture, so it should be decided as an architecture question, not a statistics one.
- "Offline vs real-time" is a false choice. §5a's replay check (offline replay must reproduce the live onsets sample for sample) makes an offline Def A score equal to what the live chain computed. Write that down as the rule.
- **Caveat nobody checked:** if the proportional controller has a deadband or activation threshold before assist starts, the real usable lead sits somewhere between A and B. The assist command is logged (§6), so also report lead measured to the first non-zero assist command.

## 2. Stage 1 design
**My pick: option (ii) at the protected 16×3 shape. I agree with (ii), but not with "n≥22".**
- **Seren mixed up two options.** Option (ii) is the protected 16×3 gate with a futility stop after session 1, and its overall P(GO) is 0.819 / 0.808 (FC row 9). The "n≥22 for 0.8" figure belongs to option (iii), a single-session cohort (FC row 5). Charlie was told "(ii), n≥22, ~0.81", which blends the two and is not one design.
- (ii) is also more robust to the SD that matters most. The "n 29 / n 30" sensitivity numbers apply to single-session designs. In 16×3, session SD is divided by 3. My approximate figures for 16×3 are: base ≈0.81, session SD 9 ≈0.74, subject SD 10 ≈0.67. Under the same changes, (iii) at n=22 falls to about 0.69 / 0.69 (§1a table).
- Option (i) costs 15–20 points of P(GO) and saves almost nothing (FC rows 8 and 10). Reject it.
- (ii)'s futility stop barely ever fires: P(stop) is 0.000 at 74.67 ms, 0.05 at 68.67 and 0.52 at 64 (§1a). Keep it anyway, because it costs no power.
- All of these numbers are a Gaussian best case. At 20 ms rise time the detector-level 16×3 power is 0.668 [row12]. Treat ~0.8 as a ceiling, not an estimate.

## 3. Drift bound E for Stage 2
**My pick: derive E from the headroom; don't choose it freely. E = min(6 ms, Stage-1 lower bound − 68.67), set before Stage 2 begins. Test it one-sided (non-inferiority on lead decline). I disagree with leaving E open with no guidance.**
- Engineering logic: drift only matters if it pushes the lead below the gate. A rising lead does no harm. The two-sided ±E TOST in §5c therefore tests the wrong question and spends power on the harmless side.
- E cannot be larger than the headroom. At a true lead of 74.67, E = 9 would let a 9 ms decline to 65.67 pass H2 while the device fails the gate. The data also rule out tight values: at n=32, E = 3 → P(both) 0.000, E = 6 → 0.636, E = 9 → 0.993 (FC §15b; FC rows 16 and 18). So 6 ms, the protected margin, is the only value that is both defensible and achievable, unless Stage 1 shows more headroom.
- **The real power drain is not E.** It is the requirement that all 4 session-vs-session-1 changes pass: at n=32 the span test alone passes 0.935, but with the changes required, P(both) is 0.628 (§5c table). Make the span test primary and report the per-session changes descriptively. That probably brings the needed n well below about 40 (not simulated).

## 4. `planned=` for 16×5 instead of protected 16×3
**My pick: yes, but only for Stage 2, only if written down before any data exists, and the 16×3 gate stays untouched for Stage 1. Seren only asked "OK?"; my answer is a conditional yes.**
- `planned=(16,5)` works in code (fc_out §3c). The shape guard exists to stop the shape being chosen after the data is in, so a written pre-declaration is enough to satisfy what it protects.
- Seren missed that 16×5 is probably the wrong shape anyway. H2 needs about 36–40 subjects (FC row 17). The Stage-2 shape is something like 40×5, so decide it together with E.

## 5. Idea 1 (judge benefit in assist delivered)
**My pick: keep it parked. I agree.** It needs torque modelling that is out of scope (FC row 31), and it means nothing until a GO. The one relevant part is the assist-command lead mentioned under point 1, and that is logging, not torque work.

## 6. Licences (practical view, not legal advice)
- **Suguru55, Apache-2.0: yes**, once the repo's actual LICENSE file has been checked. The outline's source is only "per Researchy README" (§6). Obligations if code is reused: keep the licence and any NOTICE file, and mark what you changed. It is permissive and includes a patent grant.
- **Zenodo 11209324, CC BY-SA 4.0: yes for citation and an internal replay-harness dry run; no for anything you redistribute.** Obligations: credit the source, and any *adapted dataset* you share must also be CC BY-SA. Your own code and results are not "adapted material" in the usual reading.
- Both decisions can wait. Nothing is being downloaded (§6), and citing a source needs no licence decision.
- **Missed:** Zenodo 7946782 (CC BY 4.0, sEMG + IMU elbow angle, already rated FIT) is closer to an EMG-vs-IMU lead problem and has the simpler licence. If any public set is used for the dry run, use that one.

## 7. Next step
**My pick: freeze r3 now (with FC's three wording fixes, rows 11, 14 and 21), record Charlie's decisions in a short decisions note, then run the slow-onset sim as a separate task. I partly disagree with "sim first rather than freeze".**
- FC's 3-round limit has been reached. The sim changes numbers, not the outline's structure.
- Write down before running the sim which result changes which decision. For example: if detector-level 16×3 power at 20–30 ms rise is below about 0.6, the go/no-go is judged on step trials only and reported as a best case.
- The sim should also count misses against the 10% cap (see below).

## Things everyone missed
1. **The protected 16×3 is already multi-day.** `stats.py` records the plan as `min_days: 3` with electrodes re-donned between sessions. So option (ii) is not a single-session Stage 1; it already includes cross-day session variance. Stage 1 and Stage 2 overlap more than the outline says.
2. **One dropout fails the gate.** `shape_ok` needs exactly 16 subjects, each with exactly 3 sessions. If one subject withdraws, the gate fails. Assuming 5% dropout per subject, P(all 16 complete) ≈ 0.44 (my approximation). P(GO) needs a recruitment and dropout rule, such as pre-declared replacement subjects. No document mentions this.
3. **Misses are left out of every power figure.** The 10% cap is pooled, and slow onsets produce more misses as well as later ones.
4. **§8 item 3 (which task condition the go/no-go is judged on) is missing from Seren's list.** Power ranges from 0.836 at 10 ms rise to 0.012 at 80 ms [row12], so this choice drives power more than n does.
5. **The code itself says** "synthetic power is not a substitute; use pilot variances" (`stats.py` plan_note). A small pilot of about 3–5 people, after ethics approval, to estimate SDs and rise times is worth more than any further sim.
6. **Feasibility.** 16 people × 3 visits, then about 40 × 5, with ethics approval, is a lot for a high-school project. No document asks whether it can be done.

## Bottom line
I'd keep the core of Seren's advice, but parts of it need correcting:
- **Def A as primary is right,** and the code (the proportional budget already includes the controller's 50 ms window delay) gives a better reason than the one Charlie was given.
- **Option (ii) is right, but at the protected 16×3,** not "n≥22" (that figure belongs to option iii). 16×3 is also the shape most robust to session SD.
- **E should not be left blank:** set it to min(6 ms, Stage-1 headroom), tested one-sided, and drop the all-4-changes conjunction.
- **Freeze r3 now,** then run the slow-onset sim with its decision rules written in advance.

The biggest risks nobody has priced are practical, not statistical: one dropout fails the protected gate, misses count against the cap, and there's the question of whether Charlie can recruit enough people at all. Those should be settled before anyone tunes power to the third decimal.
