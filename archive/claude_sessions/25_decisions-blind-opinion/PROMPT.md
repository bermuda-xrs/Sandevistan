Session 25: independent, blind opinion on Charlie's open decisions for the Sandevistan N1/N7 outline (r3).

You are asked for a genuinely independent, candid second opinion. Form your own view from the files. Do not assume any existing recommendation is right, and flag anything the author sessions, Fact Checker, earlier opinion sessions or the project manager seem to have missed or framed poorly.

READ-ONLY session: use only Read, Grep and Glob. Do not write, edit or create any files, do not run commands, no git, no downloads, no web. Do not read credential files (~/.claude, ~/.claude.json, tokens). Put your full answer in your final response (it will be saved verbatim).

Inputs (read fully):
- /workspace/claude_sessions/22_n1n7-outline-r3/OUTLINE_r3.md  (see especially section 8, "Open decisions for Charlie")
- /workspace/claude_sessions/22_n1n7-outline-r3/OPINION_r3.md
- /workspace/claude_sessions/22_n1n7-outline-r3/scripts/r3_check.py and /workspace/claude_sessions/22_n1n7-outline-r3/results/r3_out.txt
- /workspace/fc_check/n1n7_outline_r3/N1N7_outline_r3_verdict.md (and fc_out.txt in the same folder)
- /workspace/claude_sessions/24_full-audit/AUDIT.md (a later read-only audit of the outline, the records and the DMs; findings F1-F32, J1-J8)
- /workspace/claude_sessions/23_n1n7-decisions-opinion/OPINION.md (an earlier Claude opinion on some of these decisions; treat it as a prior Claude opinion, and note that AUDIT.md findings J1, F23 and J7 found flaws in it)
- Code and docs: /workspace/main_ref/ (src/emg_onset_lead/stats.py, latency.py, detect.py, README.md, PLAN.md, tests/), /workspace/sv-followups/docs/row12_power_sim.md, /workspace/main_ref/docs/row12_power_sim.md
- Dead ends: /workspace/exo-failures.md (stale copy) and /workspace/claude_sessions/24_full-audit/notion_snapshot/failures_dead_ends.md
- Rules/decision context snapshot (as of 2026-12-13): /workspace/claude_sessions/24_full-audit/notion_snapshot/ (project_page.md, decision_log.md, charlie_todo_guide.md)

Settled context (do not re-decide these):
- On 2026-12-15 Charlie kept the 2026-11-22 decision: the go/no-go uses Def A (back-dated onset), the gate is scored offline, and the gate is 68.67 ms. Triggered mode stays rejected. Outline section 8 items 1 and 1b are therefore closed.
- Fact Checker's two downloaded archives are quarantined (moved, not deleted), per Charlie on 2026-12-15.
- v1 is bench-only, with no human trials (Charlie, 2026-12-02).
- No new downloads.
- No torque or sizing side-rounds.
- No exact parts; force assist only.
- Charlie is a high-school student.
- Outline r3 itself is not to be edited: Fact Checker's 3-round limit for it is used up. A separate Notion errata page listing r3's errors and corrected values exists (it is not on this box).

Decisions for Charlie. Each is stated neutrally; options are as in OUTLINE_r3 section 8 and AUDIT.md.

1. Stage 1 design (section 8 item 2):
   - (i) a session-1 screen at n=16 followed by the 16x3 gate
   - (ii) a futility-only stop plus the protected 16x3 gate
   - (iii) a separate single-session cohort, n>=21/22
2. Which task condition judges the go/no-go (section 8 item 3): step, self-paced, slow-onset, or all.
3. E, the H2 drift bound, and the Stage 2 sample size (section 8 item 4): when to set them and how.
4. The planned-shape deviation (section 8 item 2b): whether tests may run outside the protected 16x3 shape (for example 16x5 or about 40x5 for Stage 2, or (22,1) for option iii).
5. The next step:
   - (a) freeze r3 plus the errata, then one synthetic simulation session (slow-onset power and one-sided E)
   - (b) freeze r3 plus the errata and run nothing more
   - (c) simulate before freezing
6. Accept r3 plus the errata as the working plan: yes or no.
7. Licences (section 8 item 8):
   - Suguru55 (Apache-2.0; FC precedents r2 verified the LICENSE file): use, yes or no.
   - Zenodo 11209324, the Quesada dataset (CC BY-SA 4.0): use, yes or no, and in what way.
   - May either Zenodo set ever be downloaded?
8. The smaller section 8 items 5-7 (catch-trial rate and block length; fatigue/sweat confound and Williams carryover limit; reference onset sensor and matched-FAR range): decide now, or after decisions 1-3?
9. Idea 1 (section 8 item 9: judge benefit by assist delivered rather than ms; needs torque work): keep it parked, or not?
10. Ethics and scale: how to handle the human-study requirement, given v1 is bench-only and this is a high-school project.

For EACH of the 10 decisions, give:
- your pick
- your reasoning
- your confidence (high / medium / low)
- what evidence would change your mind
- any option we missed
Cite file:line where possible. Label any simulated number SYNTHETIC and mark any number you compute yourself as approximate.

Then add:
- "Things everyone missed": a short list.
- A short bottom line.

Be concise but complete; about 3 pages is fine.
