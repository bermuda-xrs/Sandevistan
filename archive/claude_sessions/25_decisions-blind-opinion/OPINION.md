I've read all the inputs except two parts: the appendix script in the Fact Checker verdict (lines 414–538) and its `fc_out.txt`, which I relied on through the verdict tables and the audit. No files were written; this tool set has no write access. Simulated numbers are labelled SYNTHETIC, and numbers I worked out myself are marked "≈ (mine)".

# Independent opinion on the 10 open decisions (outline r3)

**Main view:** five of these decisions (1–4 and 8) are about a human study that can't run in v1. Since Charlie decided on 2026-12-02 that v1 is bench-only (`decision_log.md:43`), the outline is a protocol for a later version. The cheapest sound approach is to pick provisional defaults, label them as such, and not spend more effort tuning synthetic power to three decimals. The code itself says the planned sizes are "unverified until real data" (`stats.py:198-202`).

## 1. Stage 1 design → **(ii), but say plainly what it is**
- **Reasoning:**
  - (ii) is the protected 16×3 gate with a futility look after session 1. Its overall P(GO) is 0.819 / 0.808 SYNTHETIC (`r3_out.txt:38,40`), the same as the gate alone.
  - (i) costs about 14–16 points of P(GO) (0.678 / 0.649) and buys almost nothing (audit F11).
  - (ii) also keeps Charlie's own 2026-11-03 decision on 16 subjects (`decision_log.md:254`) and needs no change to the gate's shape.
  - **But (ii) is not "single session".** It means 3 visits per person on at least 3 days, with re-donning (`stats.py:193-194`; audit F1).
  - The futility stop is only useful when the lead is actually short: P(stop) is about 0.52 at a true lead of 64 ms (`OUTLINE_r3.md:70`).
- **The honest trade nobody priced:**
  - (ii) ≈ 48 visits, while (iii) at n = 22 ≈ 22 visits (≈, mine). Power is about the same (0.80 vs 0.81).
  - (iii) is cheaper to run, but it claims less (nothing across days) and is much more sensitive to between-session variation: it needs n = 29–36 if the subject SD is 10 ms and/or the session SD is 9 ms (`r3_out.txt:74-76`).
- **Two caveats to carry with the choice:**
  - 16×3 is optimistic even on the step task. The row-12 analytic power is 0.79, and the safer planning reading is 17 subjects (`row12_power_sim.md:117-119`; audit F10).
  - One dropout fails `shape_ok` (`stats.py:175-176`; J2).
- **Confidence:** medium.
- **What would change my mind:** if recruiting or visits are the binding limit, I'd switch to (iii), or to a smaller pilot.
- **Missed option:** a **Stage 0 pilot** (3–5 adults, or Charlie alone if that is allowed; see #10) to measure the SDs and rise times before anyone picks n.

## 2. Which task condition judges the go/no-go → **step as the formal gate; self-paced required as a co-reported condition with a pre-declared reading; slow-onset ramp as a stress test, reported only**
- **Reasoning:**
  - The gate and the row-12 power were sized on sharp step bursts.
  - Requiring "all" conditions to pass caps P(GO) at roughly the weakest condition: below 0.40 if self-paced rises are near 30 ms (row12: 0.400 at 30 ms; ≈, mine).
  - But the target use is daily living (`project_page.md:45`), so a pass on step trials alone is a best case.
- **Pre-declare the reading:** if step passes and self-paced fails, the result is "GO (best case only)", and self-paced becomes the primary condition in Stage 2.
- **Confidence:** medium.
- **What would change my mind:** real self-paced rise times. If they are near 10–20 ms, judge on both conditions; if they are well above 40 ms, the EMG premise for daily-living use is weak whatever the gate says.
- **Missed:** this choice moves power more than n does (row12: 0.836 → 0.012 across 10–80 ms rise). That's why real rise-time data is worth more than another sim.

## 3. E, the H2 drift bound, and the Stage 2 sample size → **don't set E now; make Stage 2's main test anchored to the gate, then size n from pilot variances**
- **Reasoning:**
  - What matters for the device is whether the lead stays above 68.67 ms, not whether it is symmetrically "stable".
  - A one-sided test removes the need for E: the 95% lower bound on the lead at the end of the span (from the fitted slope, or the last session) must be above 68.67.
  - Report the two-sided drift and the changes from session 1 descriptively.
  - Drop the requirement that all four session changes pass. It is the main power drain: span 0.935 vs both 0.628 at n = 32 SYNTHETIC (`r3_out.txt:63`).
  - Rough size: a last-session-only test needs n ≈ 22 (`r3_out.txt:18`); a regression end-point should land in the same region (≈, mine, **not simulated**). That is far below "about 40".
- **On the earlier proposal:** I reject session 23's E = min(6, headroom). It probably gives E ≈ 2 ms and makes H2 impossible to pass (J1).
- **Confidence:** medium.
- **What would change my mind:** if Charlie wants a scientific claim that the lead is stable (not just "still clears the gate"), then a two-sided E is needed. Set it after Stage 1, from real variances.
- **Missed:**
  - The H2 sims have no subject-level random drift; the slope is a fixed population value (`r3_check.py:26`). Real differences between people would cut H2 power further.
  - The "6 ms margin" that E keeps borrowing is itself unsettled (F29).

## 4. Running tests outside the protected 16×3 shape → **keep 16×3 untouched for the gate; allow other shapes only through a dated, Fact Checker-checked analysis plan written before any data exists**
- **Reasoning:**
  - The shape guard exists to stop the shape being picked after the data is in. Writing the shape down in advance meets that purpose.
  - (22,1) is only needed if (iii) is chosen.
  - The Stage 2 shape follows from #3 (more like ~22–24×5 than 40×5, unsimulated).
- **Decide now (this is itself a shape deviation):** a dropout and replacement rule. Example: subjects with fewer than 3 sessions are excluded from the gate input and replaced, decided before data (J2).
- **Confidence:** high.
- **What would change my mind:** nothing short of evidence that a pre-declared shape is being used to shop for a pass.

## 5. Next step → **(b), freeze r3 plus the errata and run no more synthetic sizing for now, with one real-data step added**
- **Reasoning:**
  - The "slow-onset power" that (a) would add mostly exists already for option (ii): row12 is detector-level 16×3×10 at rise times of 10–80 ms (`row12_power_sim.md:59-63`).
  - A one-sided E sim matters only if E survives #3.
  - New synthetic numbers can't settle the two inputs that dominate: real rise times and real SDs.
- **Confidence:** medium.
- **What would change my mind:** if Charlie chooses (iii) or "all conditions", a short sim of the Stage-1 single-session test at slow rise times would be justified.
- **Missed option (d):** freeze, then get one real input. Either Charlie's own recording with assist off and an encoder reference (to-do guide `charlie_todo_guide.md:82`, if it is still allowed under bench-only), or the pending ULTRA-MoCap call (item 6).

## 6. Accept r3 plus the errata as the working plan → **yes, labelled "draft post-v1 human protocol, not executable in v1"**
- The errata must cover at least:
  - F1 (Stage-1 definition)
  - F4 (Def B uses ≈ 47 ms, not 30; `README.md:179`, `test_harness.py:385`)
  - F10 (0.79 analytic)
  - F13 (stale detector bias)
  - F14 (the miss cap is pooled in code)
  - F29 (the 6 ms margin and the 5% false-pass rule are unconfirmed)
  - F9 (v1's criterion-2 proxy)
- **Confidence:** high.
- **What would change my mind:** an errata page that leaves out F1 or F29.

## 7. Licences (practical, not legal advice)
- **Suguru55 (Apache-2.0, LICENSE verified, F21): yes in principle.** It is permissive with attribution and NOTICE duties. But it is forearm sEMG over 30 days with no evident elbow kinematics (`project_page.md:90`), so its value is as a drift proxy for criterion 2, not for measuring onset lead. No download now.
- **Zenodo 11209324 (Quesada, CC BY-SA 4.0): yes for citation and internal analysis; no redistribution of adapted datasets except under BY-SA.** This is the same question as to-do item 7 (`charlie_todo_guide.md:39`), so answer it once.
- **Downloads ever? Not now.** Allow later only by a separate explicit approval tied to a concrete analysis, with a logged hash.
- The quarantined Fact Checker archive of 11209324 should stay quarantined and should not count as an approved download.
- If 7946782 comes up, it carries the 2026-10-31 bias caveat (F6).
- **Confidence:** medium.
- **What would change my mind:** a commercial plan that ships derived data. Then BY-SA matters a lot.

## 8. Smaller items 5–7 → **after decisions 1–3, except the reference sensor**
- Pick the **encoder as the provisional reference now.** It is cheap and on the device, and both the IMU bias and the matched-FAR sweep depend on it. Caveat: it measures the device's motion through strap compliance, not the limb's.
- Catch-trial rate depends on #2, because the number of conditions sets block length.
- Accept the fatigue confound and the Williams first-order-only limit for now; separate fatigue visits add burden.
- **Confidence:** medium-high.

## 9. Idea 1 → **keep it parked**
- It needs torque work, which is out of scope.
- The more relevant open item is "what 'assist arrived' means under proportional control", still undefined (`decision_log.md:143`). Logging the time to the first non-zero assist command costs nothing.
- **Confidence:** high.

## 10. Ethics and scale → **the outline is a post-v1 protocol; the first human step is a small, ethics-approved pilot of adults, ideally through a university or lab partner**
- Users are defined as **healthy adults** (`project_page.md:120`). Recruiting classmates (minors) would be off-target and harder to get approved.
- The scale is about 48 visits for Stage 1 and, as now sized, about 200 for Stage 2 (≈, mine). That needs an IRB, an adult sponsor, consent, and the 10 N·m and B9 safety sign-off first (`OUTLINE_r3.md:31`).
- Self-recording, even with assist off, should be confirmed by Charlie as allowed under "bench-only" and done with adult supervision. The to-do guide and the 2026-12-02 rule are ambiguous here.
- **Confidence:** high.

## Things everyone missed
1. **Row12 already gives the slow-onset power for option (ii).** The proposed sim would mostly repeat it.
2. **A gate-anchored, one-sided Stage 2 test removes E** and probably halves the Stage 2 n (≈, mine, unsimulated).
3. **Every power figure assumes a true lead of exactly gate + 6 ms.** The real lead is unknown and could be far above or below that. One real recording narrows it more than any further sim.
4. **Two unconfirmed rules sit under every number:** the 5% false-pass rule and the 6 ms margin (F29; to-do 3b and 10). Confirming the 5% rule is cheap and could be done now.
5. **The days line up.** Under (ii), Stage 1's sessions could be pre-declared as days 1, 3 and 5 of the Stage 2 schedule, saving visits. Also check whether `min_days: 3` means span or distinct days; it is a label only (F15).
6. **Visits, not subjects, measure the cost,** and the target population excludes Charlie's peers.
7. **The H2 sims leave out differences in drift between subjects,** so even the "about 40" is optimistic.

## Bottom line
- Pick (ii), stated honestly as the protected multi-day gate.
- Judge on step trials, with self-paced trials co-reported under a pre-declared "best case" label.
- Replace E with a gate-anchored test.
- Freeze r3 plus the errata, and run no more synthetic sizing. The next useful input is real: rise times and SDs from a permitted recording.
- Treat the whole outline as a post-v1 protocol. Its scale (about 48 visits for Stage 1, about 200 for Stage 2 as now sized) needs ethics approval and probably an outside partner.
