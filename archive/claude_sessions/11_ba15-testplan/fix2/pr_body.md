**Draft, for Fact Checker. Do not merge.** Written plan only: no bench or human trial has been run.

### What is here
- `docs/ba15-testplan.md`: procedure, fixed window, chosen design, pass/fail and stop rules, rig safety, timing budget, dummy matrix, feasibility, data log, assumptions, open items.
- `scripts/ba15_numcheck.py`: computes every number and renders the plan from `scripts/ba15_testplan.template.md`. It fails on a hand-typed number, a missing SYNTHETIC label, or any mismatch with `docs/ba15_numbers.json`.
- `tests/test_ba15_numcheck.py`: **44 tests**, including an independent RK4 integrator, exact binomial bounds, cluster models and closed-form checks. The full suite on the head is 154 passed, 7 xfailed.
- `src/` is unchanged. No protected value is touched.

### History
- `906a14a`: first version.
- `58cce8d`, fix round 1 (HE's 7 items): timing budget, 117-cell dummy matrix, absorber and stops, rig power cut and guard, flip values and calibration limits, firmware test mode as an open risk, extra logged channels.
- `335d4e5`, fix round 2 (FC round 1 plus Charlie's design decision):
  - **59 subjects × one fault trial is the chosen design** (Charlie, 2026-11-26). Its false-pass chance is 4.85 % at any ICC.
  - **33 × 10 moved to "Rejected alternatives".** Its false-pass chance is 6.24 / 12.21 / 18.40 % at a true ICC of 0.6 / 0.8 / 1.0.
  - **Open safety item that blocks Phase B:** there is no sourced human tolerance for an arm hitting the 15° stop. None is invented.
  - FC minors fixed.

### Main results
Drop-model numbers are SYNTHETIC; sample sizes are exact binomial.
- **Window:** 201.90–203.72 ms (SYNTHETIC) reproduces.
- **Sample size:** n = 59 is verified as the smallest zero-drop sample.
- **Feasibility (SYNTHETIC):** at a true drop probability of 20–33 %, the chosen design passes with chance 1.9e-06 to 5.5e-11. Over every tabulated option the bound is 2.4e-05; over every m up to 46 it is 2.1e-03.

### To check first
- **Combined score:** catch time **or** angle. This is an ASSUMPTION.
- **Test cell:** only the governing e-stop cell is tested.
- **Stop-contact limit:** still open, and it blocks Phase B.
- **Unsourced values:** the 10° limit and the 200 ms catch are ASSUMPTIONS.
- **Ethics:** human testing needs IRB approval before any trial.

🤖 Generated with [Claude Code](https://claude.com/claude-code)
