**Draft, for Fact Checker. Do not merge.** Written plan only: no bench or human trial was run.

### What is here
- `docs/ba15-testplan.md`: procedure, fixed window, sample size, pass/fail and stop rules, feasibility, data log, assumptions, open items.
- `scripts/ba15_numcheck.py`: computes every number and renders the plan from `scripts/ba15_testplan.template.md`. It fails on a hand-typed number, a missing SYNTHETIC label, or any mismatch with `docs/ba15_numbers.json`.
- `tests/test_ba15_numcheck.py`: 31 tests (independent RK4 window check, exact binomial bounds, cluster models, staged tests, protected values).
- `src/` is unchanged. No protected value is touched.

### Main results
Drop-model numbers are SYNTHETIC. Sample-size numbers are exact binomial.
- Window 201.90–203.72 ms (SYNTHETIC) reproduces (201.9048 / 203.7165 ms).
- n = 59 is verified as the smallest zero-drop sample. c = 1 needs 93, c = 2 needs 124.
- 6–33 subjects is reproduced for 10 trials each and ICC 0–0.5. It is not an upper bound: over ICC 0–1 it is 6–59.
- A drop means stop, investigate, FAIL. Extending afterwards has a 7.48–9.26 % false-pass chance.
- **Feasibility (SYNTHETIC): at a true drop probability of 20–33 % the chance of passing is at most 2.4e-05.** 20–33 % is for the nominal hold; at the chosen relaxed window the same method gives 43–48 %.

### To check first
- The combined score (catch time **or** angle) is my reading of 1a + 2b. It is an ASSUMPTION.
- Only the governing cell (e-stop) is tested.
- ICC, trials per subject, the 10° limit and the 200 ms catch are ASSUMPTIONS.
- Human testing needs ethics (IRB) approval before any trial.

🤖 Generated with [Claude Code](https://claude.com/claude-code)
