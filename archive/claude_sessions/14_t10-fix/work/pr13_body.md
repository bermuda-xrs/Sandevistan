Session 10, item E (decision A). T10's pass criterion is now: assist arrived = torque t50 on the ensemble mean (at least 10 steps, preferably 20), limit still at most 100 ms. t10 and t90 are reported but are not the criterion.

- `docs/t10-assist-arrived.md`: the spec.
- `scripts/t10_protocol.py`: copied from session 6 (where it was edited in session 10), then ruff-formatted (14648ba, logic unchanged), then given the validity guard below (88e46e3). The simulation now runs in `main()`, so tests can import the script.
- `docs/t10/`: its outputs. Regenerated at 88e46e3 and byte-identical to the files committed at 20d5645/14648ba. All SYNTHETIC.
- `tests/test_t10_guard.py`: 14 tests for the guard, run in CI.

**Validity guard (fix round 1, FC items #8/#9).** `assist_arrived()` now returns PASS, FAIL or INVALID. Only PASS counts as passed. A run is INVALID unless:
- the ensemble-mean step is positive and larger than 10 × the baseline SD (ASSUMPTION; that puts the t50 threshold more than 5 SDs above baseline),
- the step is larger than an absolute floor of 0.5 (N·m on the bench; RevC T5 felt-torque limit; ASSUMPTION),
- the t50 crossing is strictly after T0, and
- the trace has settled by T0 + 350 ms: the two halves of the plateau window differ by at most 15 % of the step (ASSUMPTION).

Zero torque, sensor noise only and a reversed step used to give t50 = 0.00 ms and PASS. They are now INVALID. FC's slow ramp (true t50 500 ms, read 375 ms) is INVALID. On the synthetic runs behind `docs/t10/`, 0 of 4000 are flagged.

**Validity limit that remains (stated in the spec).** The plateau is the T0 + 350–550 ms mean, not the final value. Slow first-order responses (τ 80–156 ms) can read up to 8.63 ms early near the limit, and the drift check cannot see them (SYNTHETIC sweep).

The spec also says what the 100 ms is: RevC's engineering target. Torque t50 is not Farrell & Weir 2007's quantity, which runs from EMG to command with the actuator excluded. It points to session 6's REPORT_v2 for the caveats. The file-wide `# ruff: noqa: E501` is replaced by per-line noqa on the 3 lines that need it.

Source: the RevC design package (`EMG_Exo_Package_RevC.md`, line 203), which is outside the repo. Docs, script and tests only; no protected values touched.

For Fact Checker review. Do not merge until Charlie approves.
