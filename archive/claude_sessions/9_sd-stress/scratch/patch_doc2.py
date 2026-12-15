p='/workspace/claude_sessions/9_sd-stress/scratch/mkdoc.py'; s=open(p).read()
def r(a,b):
    global s
    assert s.count(a)==1,a; s=s.replace(a,b)
# (4) FC caveats on the session-4 inputs
r("This run asks what happens to power,","""This run asks what happens to power,""")
r("""if the real spread is larger.
""","""if the real spread is larger.

Caveats on those inputs, from the Fact Checker's review of the session-4 report (`/workspace/fc_check/sessions_r1/S4_verdict.md`, items 12, 19 and 20; quoted, not re-derived here):
- 12 ms is in the upper half of the elbow-flexion evidence, not its midpoint (midrange 10.85 ms, median 11.45 ms). One-session between-subject SDs already contain session and trial variance, so using 12 ms as a pure subject SD and adding a session SD double-counts: the pure subject SD is about 11.3 ms, which is the conservative direction.
- Lowering the session SD from 6 to 4 ms is the one anti-conservative change in 12/4/10. It rests on abstract-level evidence (2.3-4.9 ms), and keeping 6 ms costs nothing. In this run 12/4/10 and 12/6/10 differ little (power at 16 subjects, 10 ms rise, with bias: 0.569 against 0.555).
- The one source with paired session and subject SDs (Almosnino) has an SEM/SD ratio of 0.74, which fits 8/6/10 (0.72), not 12/4/10 (0.505).
""")
# (3) smoke run disclosure and wording
r("The raw data were produced at c818622","Before that commit an 8-study pipeline smoke run (ids 900000-900007, uncommitted script at afafe8b, outputs in the session folder `scratch/smoke.json` and `scratch/smoke.md`) was scored and its tables were looked at. It found one report crash (division by zero when a subject size has no study) and that is all it was used for; the study count and configs were already in the script, and its ids are disjoint from 1000-1999. The raw data were produced at c818622")
r("other configs differ by at most 0.01 ms","other configs differ from it by at most 0.006 ms in the mean, 0.013 ms in the median and 0.004 ms in the SD; see Claim checks")
r("to within 0.01 in power and 0.5 subjects (largest at 46 subjects), and within 0.01 of the no-detector values.","to within 0.01 in power and 0.5 subjects (largest at 46 subjects), and within 0.013 of the no-detector power (largest gap 12/4/10, 40 ms rise; see Claim checks).")
r("are 1% to 10% above the fit (largest: 368 against 335 at 16/6/10, 40 ms rise).","are +0.6% to +9.8% above the fit (largest: 368 against 335 at 16/6/10, 40 ms rise; see Claim checks).")
# (2) false pass wording
i=s.index("- **False pass stays at or below nominal.**"); j=s.index("\n",i)
s=s[:i]+"""- **False pass: shown below 0.05 with bias; only consistent with 0.05 once the bias is removed.** With bias it is 0.000-0.036 and the Clopper-Pearson upper bound is 0.0495 or less in all 30 cells, so a rate at or below 0.05 is shown (reading short is conservative at the 68.67 ms boundary). With the bias removed it is 0.038-0.048, but the upper bound is 0.0518-0.0631 in **all 30 cells** (no detector: 0.0529-0.0598 in all 6), at every SD including 8/6/10. So those results are consistent with the nominal 0.05 at every SD, and do not show a rate at or below 0.05. Source: Claim checks in `tables.md`. The session-4 argument that the t-gate holds about 5% for any SD is analytic and is only supported, not proved, here."""+s[j:]
# (6) sensitivity section + (1-sentence) where it goes
r("## Reading the results","""## Sensitivity to the margin (SYNTHETIC)
The protected margin is 6 ms (true lead 74.67 ms against the 68.67 ms gate). `python scripts/sd_stress.py sensitivity` re-scores the stored chunks with the detected leads shifted by margin - 6 ms (output `results/sd_stress/sensitivity.md`; nothing is re-simulated, and for the detected rows it is an approximation, see the script). Power at 16 subjects, 10 ms rise unless stated, 95% Clopper-Pearson:

{SENS}
- **The design value is close to 0.8.** At 8/6/10, 10 ms rise, with bias, power is 0.807 (0.781-0.831) at the 6 ms margin; its interval includes values below 0.8, and at a 5.5 ms margin it is 0.738 (0.710-0.765). This PR does not claim the design reaches 0.8.
- **At 12/4/10 the conclusion "16 subjects do not reach 0.8" depends on the 6 ms margin.** With bias, 10 ms rise, power is 0.796 (0.770-0.821) at an 8 ms margin and 0.871 at 9 ms; with no detector 0.811 at 8 ms. The point estimate crosses 0.8 between 8 and 9 ms in this grid (margins 6.5, 7, 7.5, 8 and 9 ms were run).

## Reading the results""")
r("{sec(\"Checks\")}","{sec(\"Claim checks\")}\n{sec(\"Checks\")}")
# build SENS lines
r("doc=f'''","""S=open('/workspace/sv-sdstress/results/sd_stress/sensitivity.md').read().splitlines()
keep=[l for l in S if l.startswith('| SD |') or l.startswith('|---') or l.startswith('| 8/6/10 | 10 ms rise') or l.startswith('| 8/6/10 | no detector') or l.startswith('| 12/4/10 | 10 ms rise') or l.startswith('| 12/4/10 | 20 ms rise') or l.startswith('| 12/4/10 | no detector')]
SENS='\\n'.join(keep)
doc=f'''""")
s=s.replace("{SENS}","{SENS}")
open(p,'w').write(s)
