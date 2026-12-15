# Session 20B: independent opinion (part 1)
Context: an EMG-driven elbow exoskeleton, force assist only, where EMG is meant to detect movement onset earlier than kinematics (joint angle/IMU) so assist can start sooner.
Do NOT read anything outside this folder except /workspace/exo-failures.md (dead ends). In particular do not read ../A_outline/ or /workspace/n1n7_precedents/. We want your own view first.

Question: which of these is the REAL bottleneck, and why?
1. EMG onset lead over kinematics (is the lead real and large enough under causal filtering?)
2. cross-day drift
3. assistance-induced EMG shift (assist changes the EMG it is driven by)
4. cross-user transfer
Rank them with reasoning. Then give 1-3 NON-OBVIOUS ideas, each with its key assumption and the cheapest test that could falsify it (no testing on people here; describe the test). Mark anything from literature you are unsure of as [UNVERIFIED]; never invent citations.
Write OPINION.md here, then DONE.txt (first line DONE, then a 3-line summary). No downloads, no git, no shell call over 5 minutes. A later message will show you a team outline to compare against.
