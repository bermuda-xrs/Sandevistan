Session 23: independent opinion on Charlie's open decisions for the Sandevistan N1/N7 outline.
You are asked for a genuinely independent, candid, blunt second opinion. Do NOT rubber-stamp the project manager's (Seren's) earlier recommendations. Disagree wherever the evidence or the engineering/statistical logic warrants it, and flag anything everyone (author sessions, Fact Checker, project manager) seems to have missed.

READ-ONLY session: read files only. Do not write, edit or create any files, do not run commands, no git, no downloads, no web. Put your full answer in your final response (it will be saved verbatim).

Inputs (read all three fully):
- /workspace/claude_sessions/22_n1n7-outline-r3/OUTLINE_r3.md
- /workspace/claude_sessions/22_n1n7-outline-r3/OPINION_r3.md
- /workspace/fc_check/n1n7_outline_r3/N1N7_outline_r3_verdict.md
You may also read (read-only) the session's scripts/results (/workspace/claude_sessions/22_n1n7-outline-r3/scripts/, results/), FC's fc_out.txt in /workspace/fc_check/n1n7_outline_r3/, and /workspace/exo-failures.md (dead ends) if helpful. Do not read credential files.

Context: the project manager summarised for Charlie (the owner, a high-school student building an EMG-controlled elbow exo with assist) the outline's final fact check (round 3 of 3: PASS WITH UNVERIFIED ITEMS, 0 major). Its earlier recommendations to Charlie were:
1. Lead timestamp: use Def A (back-dated onset, 68.67 ms gate) for the go/no-go and report Def B (hold-confirmed onset) as a secondary number, because Def A measures detection, not a usable live trigger. Offline vs real-time gate was left to Charlie.
2. Stage 1 design: recommended option (ii) (one full study, n>=22, overall P(GO) ~0.81) over option (i) (screen at n=16 first, overall ~0.65).
3. E (drift bound in ms for multi-day Stage 2): left entirely to Charlie, no recommendation.
4. Using the existing planned= setting for a 16x5 shape instead of the protected 16x3: asked Charlie OK?
5. Idea 1 (gating on assist impulse): stays parked as out-of-scope torque work unless Charlie wants it.
6. Licences: Suguru55 Apache-2.0 and Zenodo 11209324 CC BY-SA 4.0: asked Charlie yes/no to each.
7. Next step: recommended running the synthetic slow-onset sim first (FC's top open risk) rather than freezing outline r3 as is.

Give your opinion on each of these 7 points:
1. Def A vs Def B, AND whether the gate should be offline or real-time.
2. Stage 1 design: option (ii) vs option (i) (and (iii) if relevant), given SD sensitivity (subject SD 10 -> n 29, session SD 9 -> n 30) and that all powers are best-case Gaussian without the slow-onset sim.
3. Drift bound E in ms for Stage 2: what value or range makes engineering/statistical sense, and tradeoffs of tighter vs looser E. If you think E should be derived from something specific in the docs, say so.
4. Using planned= for 16x5 instead of protected 16x3.
5. Idea 1: keep parked, or a reason to consider it?
6. Licences: practical yes/no for each, for Charlie's project (and what obligations apply).
7. Next step: slow-onset sim first vs freeze r3 vs something else.
Also add a short section "Things everyone missed" and a one-paragraph bottom line.
For each point: your pick, why, and explicitly state whether you agree or disagree with the project manager's earlier pick. Cite outline sections / FC rows for claims. Keep it under ~2 pages. Anything you compute mentally, mark as approximate; prefer numbers already in the files.