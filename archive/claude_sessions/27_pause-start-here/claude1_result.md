I didn't create `/workspace/archive_work/start_here/START_HERE.md`. The session is running in "don't ask" mode and it denied the Write call, so nothing was written. I only have Read, Grep, Glob and Write here, and I won't try to get around the denial another way. The full draft is finished (about 380 lines). If you allow Write to that folder, I'll write it in one call, or I can paste the text here instead.

**What the draft contains**, in the order you asked for:
- **Source key:** a table mapping short tags to the Notion page ids, plus how `archive/...` paths map to `/workspace/...` paths. Every claim carries a tag or a file path.
- **Sections 1–2:** the goal and the v1 definition of done (none of the three criteria is met), then why it paused, in Charlie's words. It says plainly this is a pause, not a cancellation, nothing was deleted, and Notion still shows Status "In progress".
- **Section 3, workstreams:**
  - **Hardware:** S-N5 Daily-Living Rev B was frozen on 2026-12-03 as "not feasible as specified". The fitting trial failed its first check because the elbow centre can't be located precisely enough without X-ray.
  - **Onset gate:** Def A, offline, 68.67 ms. All numbers are from simulation, and no real latency number exists yet.
  - **N1/N7 outline:** r3 passed its third and final check with unverified items. The errata page overrides the outline file wherever they differ.
  - **Drift:** the CEMHSEY report passed round 2 with unverified items. The q-gate idea is parked.
  - **N3/N4 and datasets:** N3 is closed with conditions, N4 failed and is closed. The dataset table shows ULTRA-MoCap blocked by the figshare 403.
- **Section 4, rules:** today's five changes; Seren's safety defaults (10 N·m cap, adult present, healthy adults, ethics review for a science fair); and the standing rules.
- **Section 5, open decisions:** to-do items A1–A10 with Seren's and Claude's picks, what was decided today, and the older open items (3a–d, 4, 6, 7, 8, 10, the 6 ms margin, the fitting-trial choice).
- **Sections 6–8:** a dead-ends table; where every artifact lives (repo, PRs #1–#17 with merge SHAs, the archive folders, what stays only on the project computer, a Notion id table); and the bot roster.
- **Section 9, restart steps:**
  1. Re-open Notion, the Claude Code login (expires 2026-12-28) and the repo, and let Charlie decide on merging the archive PR.
  2. Define what counts as "the hardware design" and answer the fitting-trial choice, since everything now waits on it.
  3. Close the paper decisions in one sitting, then run the single simulation only if Charlie approves item A5.

**Items I marked uncertain or conflicting** (17 in total; the main ones):
- **Pause not recorded:** there is no pause entry in Notion, and the progress-log export was taken before the 16:01 and 16:03 decisions.
- **Fitting-trial choice:** I found no record that Charlie answered (a) X-ray, (b) unverified motion capture, or (c) shelve.
- **Ethics:** the 2026-12-02 rule required "an IRB and an adult"; today's defaults only say "ethics review if it goes to a science fair".
- **Buying gear:** the to-do guide still says no buying, but Charlie said today he'll buy what's needed. The newer statement wins.
- **Done-criterion 2** still carries the old "public datasets (proxy)" wording from the superseded bench-only rule.
- **The simulation run itself** (item A5) is not marked as approved, even though the SD axis for it was confirmed.
- **PR #2** shows as merged in the repo while Notion says its round-2 check failed and round 3 is on hold.
- **N2 block:** it was deferred for lack of a cleared dataset on 2026-12-10, though CEMHSEY was already cleared on 2026-12-01.
- **10 N·m cap:** it was decided on 2026-12-03, but the to-do guide still calls that call "open".
- **Not in the record:** the number of the archive PR and `archive/MANIFEST.md`.
- **Not in the archive:** `/workspace/datasets/`, `/workspace/inn/` and the quarantined binaries exist only on the project computer.