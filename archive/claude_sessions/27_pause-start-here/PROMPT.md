# Task: draft START_HERE.md, the restart pack for the paused "Sandevistan" project

You are drafting a handoff document. The project (Notion title "EMG-Controlled Assistive Exoskeleton", repo name "Sandevistan") is being paused by its owner, Charlie L, on 2026-12-15. Charlie wants everything bundled so that he, another person, or another AI agent with no chat history can pick it up later. Write the page in plain words a newcomer understands. Explain jargon briefly the first time it appears (the glossary file can help).

## Inputs you may read (read-only)
- Notion exports (read-only copies taken 2026-12-15 ~16:11 KST): /workspace/archive_work/notion_export/
  - project_40a891c1fe008190a563d5fa24650292.md (project page: goal, rules, plan, open questions, who does what, versions)
  - progress_log_40f891c1fe0081f99aaec1f8c0b1a17f.md (very large, ~530k chars: use Grep to find topics instead of reading it all)
  - decision_log_40f891c1fe008166b0c1c9af2bde1180.md (newest entries at the top)
  - failures_40f891c1fe00811cad2edbfd143ef129.md
  - errata_436891c1fe0081499568e5323cbe8f45.md (Outline r3 errata)
  - todo_guide_420891c1fe0081f58db7dea8b84a929a.md (Charlie's to-do guide, with "Decisions waiting on you")
  - design_deliverables_40f891c1fe0081e48691e7ccc6ac0ae1.md, issue_reaudit_414891c1fe0081d39d73d6a3358b486a.md, glossary_423891c1fe008111b0f2d077e547713a.md (other child pages of the project page)
- Repo index (commits on main, all pull requests with merge SHAs, tracked files): /workspace/archive_work/repo_index.md
- The repo working copy on main: /workspace/archive_work/Sandevistan/ (README.md, PLAN.md, docs/, ...)
- The archive copy of project files that lived only on this computer: /workspace/archive_work/Sandevistan/archive/
  (claude_sessions/, fc_check/, exo/, quarantine/). archive/MANIFEST.md may not exist yet; if missing, list the folders yourself.
  When you cite an archived file, give both paths: the archive path (archive/...) and the original path (/workspace/...).

## Context from the conversation on 2026-12-15 (use it, but still cite Notion where the same fact is recorded)
- Charlie is pausing the project. His words: "For about two month-ish of time, we didn't get any of the hardware design. And I constantly have this feeling that hardware engineering isn't for agents now." He is also running two other projects (a harness, and active steering) and wants this one organized/bundled so it can be continued anytime. He asked that the team "Finish the tasks that can be done" rather than leave loose ends.
- Seren's reply noted: S-N5 Rev B is a frozen, checked hardware package built around the 10 N·m cap, but it is a text package, not something buildable yet, and it stalled on the fitting rule because the elbow pivot can't be measured precisely enough; and for most of the last month the team's effort went into onset statistics and datasets instead of hardware.
- Earlier the same day (see decision log 2026-12-15 16:01 and 16:03 KST) Charlie changed rules, listed below.

## Required contents (in this order)
1. What the project is and its goal (and the v1 definition of done).
2. Why it paused: 2026-12-15; Charlie's reason (about two months with no buildable hardware design); he is focusing on two other projects. Say it is paused, not cancelled, and nothing was deleted.
3. Where things stand, per workstream: hardware (S-N5 Rev B frozen around the 10 N·m cap, and the fitting-rule failure); EMG onset gate (Def A, offline gate 68.67 ms); N1/N7 outline r3 plus errata; drift N2; N3/N4 ideas; datasets (including CEMHSEY and the blocked ULTRA-MoCap download). For each: what exists, its status/verification, and what is unfinished.
4. Current rules, including today's changes:
   - Human trials are allowed once the hardware design exists (supersedes the 2026-12-02 "v1 is bench-only, no human trials" rule).
   - Recording Charlie's own elbow waits for the hardware design.
   - An inconclusive self-paced result no longer counts as GO (the "GO (best case only)" label is dropped).
   - An SD axis is added to the synthetic run, and the 22x1 Stage 1 switch is approved only if its 22x1 cell passes; the pass rule is described as "not clearly above 5%".
   - Charlie will buy whatever gear is needed.
   - Also list the other standing rules still in force (for example: no new downloads without Charlie, do not retry the ULTRA-MoCap figshare download unless Charlie says so, quarantined files elbow.zip and z_tail.bin must not be used or deleted without Charlie, merges only on Charlie's word, no drift into side details, route heavy work through Claude Code via Engineer Bot, 3-round limit on checks). Mark the safety conditions Seren kept as defaults unless Charlie says otherwise (10 N·m cap, adult present, healthy adult users, ethics review if it goes to a science fair).
5. Every open decision, with the team's recommendation (Seren's pick and Claude's view where recorded). Include the outline r3 items still unchecked in the to-do guide, and note which were decided today.
6. The dead ends not to retry, from the failures page (short list: what was tried, why it failed, the lesson).
7. Where every artifact lives: the GitHub repo bermuda-xrs/Sandevistan, main at c3e8efe, PRs #8-#17 (and #1-#7 briefly), the archive/ folder on branch archive/pause-2026-12-15 (an open pull request, not merged; Charlie merges only on his own words), and the Notion page ids. Include a small table of Notion page ids.
8. The bot team roster and what each bot did (Seren / Projects Manager, Engineer Bot, Hardware Engineer, Fact Checker Bot, Innovator, Researchy, Critique Panel, Claude Code sessions), based on the record.
9. The first three concrete steps to restart. They must respect the current rules and must not depend on chat history.
End with a short "Uncertain or conflicting items" list.

## Rules for the draft
- Every factual claim must trace to a Notion page or a file. Put the source beside it, as a path or a Notion page id, e.g. [decision_log 40f891c1fe008166b0c1c9af2bde1180] or [archive/claude_sessions/22_n1n7-outline-r3/OUTLINE_r3.md].
- Do not invent numbers, dates, verdicts or decisions. If sources disagree, say so and mark it uncertain. If something cannot be found, write "not found in the record" rather than guessing.
- Note: the Notion project row still shows Status "In progress" at export time; the pause itself may not be recorded in Notion yet. Mention that if so.
- Do not include secrets, tokens or credentials.
- Keep it readable: aim for roughly 250-450 lines. Use headings, short paragraphs and tables.

## Output
Write exactly one file: /workspace/archive_work/start_here/START_HERE.md
You may only use Read, Grep, Glob, and Write to that folder. Do not modify any other file. When done, reply with a short summary of what you wrote and any items you marked uncertain.
