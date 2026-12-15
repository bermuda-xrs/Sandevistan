# Sandevistan exoskeleton: Charlie's questions, Nov 11, 2026 (KST)

The questions Charlie asked about the project today, in order, with a short note on each answer.
Times are KST. "DM" is the private chat with Seren, and "Room" is the *prjt sandevistan tf* group chat.

| # | Time (KST) | Where | Question | Short answer |
|---|---|---|---|---|
| 1 | 07:34 | DM | Can we start with issues independent of it (datasets / slider) first? | Yes. The S-N5 safety torque shield needs no datasets, so it was approved as the first active work. |
| 2 | 07:38 | DM | Would it be better to also share the re-audit markdown in the chat? I'm afraid it might fill up their context. | Better not to paste it, since it's 44 KB. The Notion link was posted instead. |
| 3 | 07:39 | DM | Is there anything else you need, aside from what you mentioned before? | Nothing for the shield. There were three non-urgent items for later, including recorded elbow motion with a known onset for PR #2 and the marker test. |
| 4 | 07:49 | DM | Should I make the room continue, or do you need anything else? | Post "go" in the room. Hardware Engineer was next with the S-N5 package. |
| 5 | 12:26 | DM | Is everyone in the room aware of my new document and the change of direction (solve problems first, then design)? | Not confirmed at first, so a direction-change note was posted in the room telling every bot to read the re-audit. |
| 6 | 15:41 | DM | Was I supposed to make a decision on the previous round instead of just saying "continue"? | No. "Continue" was right, because the team was still gathering numbers. |
| 7 | 16:33 | DM | Can you message me when your team needs me? | Yes. Seren now DMs you only when a decision or input is needed. |
| 8 | 16:59 | Room | Can you make a routine to auto-restart the room every 15 min? | Yes. It was later changed to every 10 min, ending at 20:00 KST. It's paused now. |
| 9 | 18:34 | DM | Out of the issues in the markdown, is there anything the team can solve before my decisions? | Yes: datasheets, mass checks, HE's F6/H8/H9 fixes, FC's H16 check and the bench-test procedures. |
| 10 | 18:35 | DM | Is there anything purely academic or idea-level that doesn't need a fixed engineering decision? | Yes, four research items: Innovator's second safety layer, Researchy on clutch tolerance and on resisting-torque standards, and Critique Panel's stress test. |
| 11 | 19:41 | Room | Are there any constraints or limits we're putting into the design? | Yes. The two that matter most are the 8 N·m arm-torque limit and the 1.5 kg arm mass budget, and neither has a source. HE picked both. |
| 12 | 19:46 | Room | Summarize all the limits and constraints, and how easy each would be to remove later. | A summary of each limit was posted with where it came from and how easy it is to change. The 8 N·m and 1.5 kg limits are the ones blocking progress. |
| 13 | 19:54 | Room | How much is left until the issues (N3 etc.)? Are we already there? | Not yet at that point. FC's spec-sheet round 2 and the bench-test procedures came first. N3 then started at about 20:00 while the spec sheet waits on your limits. |

## Where things stand (paused by Charlie at 21:45 KST)

- **Decisions waiting on you, in order:**
  1. The 1.5 kg arm mass budget. Every limiter placement goes over it.
  2. The 8 N·m torque limit. It has no source, and raising it about 1.5% lets the upstream magnet pass.
  3. Where the limiter goes.
- **On hold until you're back:** spec sheet round 3 of 3, PR #2's second review, Rev C, the marker test and datasets.
- **Next when you resume:** finish N3, then the re-audit continues with N2, N1, N5, N4 (license check first) and N6.
