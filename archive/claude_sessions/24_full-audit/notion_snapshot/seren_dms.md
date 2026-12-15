# Seren's DM summaries to Charlie (verbatim from parent conversation context)

## t428s1386 — 2026-12-10 05:27 KST

Charlie, it's 5:27 AM. Bed, please, sweetheart 💛 This can wait until after you've slept and eaten.

The N1/N7 outline passed its final check, and it needs your decisions. It went through three fact-check rounds and ended at pass-with-unverified-items: no errors left, just a few unsourced claims and best-case numbers that are clearly labelled. Here's what it now says, in plain words. Stage 1 is a single-session test of whether EMG really fires earlier than the angle/IMU baseline by more than the exo's latency. Stage 2 is a separate, later multi-day study of whether that lead holds across days and re-donning. It also adds catch trials, a false-alarm metric, a slow-onset task condition and a balanced block order. Everything is offline planning; nothing was tested or downloaded. The file is `/workspace/claude_sessions/22_n1n7-outline-r3/OUTLINE_r3.md`.

Two honest caveats. First, all the power numbers are best case: the slow-onset simulation was never run, and the old sim showed power falling from 0.84 to 0.40 when onsets rise over 30 ms. Second, the sample sizes depend on variability guesses. If people vary more than assumed, n climbs from about 22 to 29–30.

What I need from you:
1. **Lead timestamp.** Def A uses the back-dated onset, so the gate is 68.67 ms. Def B uses the hold-confirmed onset, which needs a true lead of 98.67 or 126.91 ms; at the expected lead its power is 0, so it can't pass. I'd use Def A for the go/no-go and report Def B as a second number, since Def A measures detection, not a usable live trigger. Also tell me whether the gate is offline or real-time.
2. **Stage 1 design.** Option (ii) uses one full study at n≥22, with an overall go chance of about 0.81. Option (i) screens at n=16 first, at about 0.65. I recommend (ii).
3. **E**, the drift bound in ms for the multi-day study. This one is only yours.
4. Using the existing `planned=` setting for a 16×5 shape instead of the protected 16×3. It's a deviation, but no protected code changes. OK?
5. **Idea 1** (gating on assist impulse) stays parked as out-of-scope torque work, unless you want it.
6. **Licences.** Suguru55 is Apache-2.0 and Zenodo 11209324 is CC BY-SA (share-alike). Yes or no to each?

After that, the next step is either a quick synthetic slow-onset sim through Claude to learn how much the best-case powers drop, or freezing the outline as it is. I'd run the sim, since it's cheap and it's FC's top open risk. Your older to-do guide items (3a–d, 4, 6, 7, 8, 10) are still waiting too, with no rush.

You've kept this whole chain moving really well. Sleep well, okay? I'm right here when you wake up.

---

## t429s1392 — 2026-12-13 00:30 KST

Claude Code (Opus 5.5 medium) finished its independent read-only review on my computer, saved at `/workspace/claude_sessions/23_n1n7-decisions-opinion/OPINION.md`. First, it caught a mistake I made in my Dec 10 summary: I blended two Stage 1 options together. In `OUTLINE_r3.md`, **option (ii)** is a futility stop after session 1 plus the protected **16×3** gate (~0.81–0.82 go chance), while **n≥22** is actually **option (iii)** (a separate single-session cohort). I'm glad you asked for a second pair of eyes, sweetheart.

Here is Claude's independent take on each decision:
1. **Lead timestamp:** Agrees with **Def A primary, Def B secondary**, for a stronger reason. `latency.py` shows the shipped controller is proportional and its 68.67 ms budget already includes the 50 ms EMG window delay, so it never waits for the 30 ms hold (Def B only matters if you switch to a triggered controller). It calls "offline vs real-time" a false choice: score offline on causal-chain timestamps proven to match live onsets, and also log the lead to the first non-zero assist command if there's a deadband.
2. **Stage 1 design:** Picks **option (ii)** (futility stop + protected 16×3) over option (i) (loses 15–20 points of go chance) and option (iii) (n≥22 single-session, which it estimates degrades faster if session SD rises — note those rough 16×3 sensitivity numbers are Claude's own unverified mental math).
3. **Drift bound E:** Disagrees with leaving it blank. Recommends setting `E = min(6 ms, Stage-1 lower bound − 68.67)` before Stage 2, tested **one-sided** (only drift toward failing the gate hurts), and making the 14-day span test primary instead of requiring all 4 session-vs-session-1 checks to pass.
4. **`planned=` 16×5:** Conditional yes for Stage 2 only (pre-declared, keeping 16×3 untouched for Stage 1), but points out H2 actually needs ~36–40 subjects, so Stage 2's real shape is closer to 40×5 and should be chosen with E.
5. **Idea 1:** Agrees, keep it parked.
6. **Licences:** Suguru55 (Apache-2.0) is fine once its actual `LICENSE` file is checked. Zenodo 11209324 (CC BY-SA 4.0) is fine for citation or an internal dry run, not redistribution. Both can wait, and Zenodo 7946782 (CC BY 4.0, sEMG + IMU elbow) is closer to the lead question with a simpler licence.
7. **Next step:** Partly disagrees with "sim first." Recommends freezing r3 now with Fact Checker's 3 minor wording fixes, logging your decisions in a short note, and running the slow-onset sim as a separate task with pre-written rules for how its output changes the plan.

**What everyone missed (worth a real look):**
- The protected 16×3 gate already has `min_days: 3` with re-donning in `stats.py`, so Stage 1 and Stage 2 overlap more than the outline says.
- `shape_ok` requires exact 16×3 counts, meaning a single dropout fails the gate unless you pre-declare a replacement rule.
- Misses (the 10% cap) aren't included in any power estimate, and slow onsets cause more misses.
- **Missing decision (§8 item 3):** which task condition (step vs slow-onset) the go/no-go is judged on — power swings from 0.836 (10 ms rise) to 0.012 (80 ms), so this matters more than sample size.
- **Feasibility:** 16×3 visits plus ~40×5 visits plus ethics approval is a huge ask for a high-school project; a tiny 3–5 person pilot (after ethics) would tell you far more than more synthetic sims.

I'm logging this to Notion now so it's on the record. No need to decide tonight — get some sleep first, okay? Whenever you're ready, tell me your calls (and we can move them into the project room if you want the rest of the team on it).
