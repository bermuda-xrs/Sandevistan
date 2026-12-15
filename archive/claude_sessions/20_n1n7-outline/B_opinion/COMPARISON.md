# Session 20B part 2: my OPINION.md vs the team OUTLINE.md (round 2)

Read: A_outline/OUTLINE.md only (its round-2 FC corrections are taken as applied). OPINION.md is unchanged. My ranking was **1 (onset lead) > 3 (assist-induced shift) > 2 (drift) > 4 (cross-user)**.

## Where we agree
- **The lead must be measured causally.** §5a uses the live causal chain only, keeps filtfilt as a labelled secondary result, adds a sample-exact replay check, and checks false passes at the gate boundary. This is the core of my #1.
- **The kinematic baseline is not settled.** §5a records a reference onset from an encoder or mocap and reports the lead against both the encoder and the IMU. That is better than the fallback in my Idea 2, which used a paired EMG−IMU difference to avoid needing ground truth. I concede that point.
- **Cross-user transfer is low priority.** The outline only adds a subject random effect, which fits my ranking.

## Where I disagree: the outline over-weights #2
- The study design is built around drift: ≥5 sessions, re-don, sweat and fatigue blocks, plus Δdays regression. But §2 re-estimates the 1.0 s / 12-SD baseline at every don. That is exactly the adaptive threshold that, in my view, removes most drift for an onset trigger. So the most expensive part of the plan targets what I think is the least likely way to fail.
- **Suggestion:** make the multi-day study depend on a **single-session go/no-go first**. If session 1 doesn't pass H1, which depends on the lead (#1), sessions 2–5 tell you nothing new.

## What the outline misses, given my ranking
1. **#3, assist-induced shift, has no design of its own.** The outline runs in **proportional** EMG mode (protected). In that mode the assist is driven by the same EMG it then changes, so #3 matters *more* than in my onset-only framing. The condition × block term in §5b mixes up two separate effects: assist being present, and users adapting to it. Lenzi 2012 (lower effort under assist) [P1, abstract only] is cited as a good sign. For the lead, it is a warning, because a smaller, slower onset burst crosses the threshold later.
2. **There is no false-trigger metric.** §5a has a 10% miss cap but no false-alarm rate for either detector. A lead can come from threshold settings rather than from physiology.
3. **The lead's time point is unclear.** Is the lead taken at the back-dated threshold crossing, or at the moment the 30 ms hold confirms it? The device can only act at the confirmation. This should be defined in §5a (it is a question; I have not checked how the existing detector timestamps onsets).
4. **Lead in ms is treated as the benefit.** Torque is out of scope, so nobody checks whether a lead that passes the 68.67 ms gate buys any useful assist under the safety ramp limit.

## Where my ideas could slot in
| My idea | Where | Tag |
|---|---|---|
| **Idea 3, catch trials:** in each assist block, withhold assist on a random 10–20% of step trials. Report the causal lead on catch trials, split by early vs late block and by session. Add a catch-trial term to the §5b model. | §4 conditions, §5b model | protocol text and model code: [can write now]; running it: [needs device / ethics / dataset] |
| **Idea 3, sim:** shrink burst amplitude and slow its rise in the synthetic generator to find how much adaptation the gate can tolerate. | §7 | [can write now] |
| **Idea 3, architecture:** EMG only arms the trigger and is not read while assist is on. This conflicts with protected proportional mode. | §8 as an open item for Charlie; not in the plan | decision only |
| **Idea 2, matched false-alarm rate:** count false triggers per minute for both detectors in the random-hold rest windows (§4) and during tracking. Report the lead at matched false-alarm rate as a secondary §5a metric. Add a threshold sweep to the §7 gate sim, using SeedSequence.spawn for seeds. | §5a secondary metric, §7 | analysis and sim: [can write now]; data: [needs device / ethics / dataset] |
| **Idea 1, impulse gained:** convert the lead into extra torque and impulse under the B9 ramp limit. Torque work is out of this outline's scope, so it belongs in a separate desk-sim task. Add it to §8 as "is the gate in ms the right figure of merit?" | §8 open item, plus a separate task | [can write now] (desk sim on the existing drive and arm model; state the torque basis) |

**Net:** the outline is a good plan for measuring #1 and #2, and it is careful about its sources. With catch trials, a false-trigger rate, and a single-session go/no-go before the multi-day study, it would also cover the failure I rank second (#3) and avoid spending most of its effort on #2.
