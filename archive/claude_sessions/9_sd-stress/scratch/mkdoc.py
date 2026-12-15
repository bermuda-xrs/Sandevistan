import re
R='/workspace/sv-sdstress/results/sd_stress/tables.md'
T=open(R).read()
secs={}
parts=re.split(r'^(### .*)$',T,flags=re.M)
for h,b in zip(parts[1::2],parts[2::2]): secs[h[4:]]=b.strip('\n')
def sec(prefix,title=None):
    k=[k for k in secs if k.startswith(prefix)]
    assert len(k)==1,(prefix,k)
    return f"### {title or k[0]}\n"+secs[k[0]]+"\n"
method=open('/workspace/claude_sessions/9_sd-stress/draft/method.md').read()
method=method.replace('## Method (fixed in commit c818622, pushed before any result existed)','## Method')
S=open('/workspace/sv-sdstress/results/sd_stress/sensitivity.md').read().splitlines()
keep=[l for l in S if l.startswith('| SD |') or l.startswith('|---') or l.startswith('| 8/6/10 | 10 ms rise') or l.startswith('| 8/6/10 | no detector') or l.startswith('| 12/4/10 | 10 ms rise') or l.startswith('| 12/4/10 | 20 ms rise') or l.startswith('| 12/4/10 | no detector')]
SENS='\n'.join(keep)
doc=f'''# Row-12 power under larger SD (SD stress runs, SYNTHETIC)

**Every number here is SYNTHETIC.** No recorded EMG or motion was used, and nothing here validates the detectors on real signals. The design values stay 8/6/10 ms (subject/session/trial SD). The gate (68.67 ms, proportional), the 16 x 3 PLANNED_SHAPE and `src/` are unchanged.

Scripts: `scripts/sd_stress.py` (run, score, report) and `tests/test_sd_stress.py`. Output: `results/sd_stress/scored.json` (all counts), `results/sd_stress/tables.md` (every table, with Clopper-Pearson intervals), `results/sd_stress/raw_manifest.sha256` (sha256 of the 40 raw chunks, 79 MB, not committed).

## Question
Row 12 plans 16 subjects x 3 sessions x 10 trials against a gate of 68.67 ms with a true lead of 74.67 ms (gate + 6 ms margin). `docs/row12_power_sim.md` assumed 8/6/10 ms. The session-4 literature report (`claude_sessions/4_published-variance/REPORT.md` section 1, not in this repo) recommends 12/4/10 as a nominal split and 8-16 ms as the plausible range of the subject SD. This run asks what happens to power, to the subject count for 0.8 power and to the false-pass rate if the real spread is larger.

Caveats on those inputs, from the Fact Checker's review of the session-4 report (`/workspace/fc_check/sessions_r1/S4_verdict.md`, items 12, 19 and 20; quoted, not re-derived here):
- 12 ms is in the upper half of the elbow-flexion evidence, not its midpoint (midrange 10.85 ms, median 11.45 ms). One-session between-subject SDs already contain session and trial variance, so using 12 ms as a pure subject SD and adding a session SD double-counts: the pure subject SD is about 11.3 ms, which is the conservative direction.
- Lowering the session SD from 6 to 4 ms is the one anti-conservative change in 12/4/10. It rests on abstract-level evidence (2.3-4.9 ms), and keeping 6 ms costs nothing. In this run 12/4/10 and 12/6/10 differ little (power at 16 subjects, 10 ms rise, with bias: 0.569 against 0.555).
- The one source with paired session and subject SDs (Almosnino) has an SEM/SD ratio of 0.74, which fits 8/6/10 (0.72), not 12/4/10 (0.505).

## Study count (fixed before the 1000-study run)
**1000 independent studies per cell, ids 1000-1999**, written into the script and pushed as commit c818622 before the first chunk was computed. Before that commit an 8-study pipeline smoke run (ids 900000-900007, uncommitted script at afafe8b, outputs in the session folder `scratch/smoke.json` and `scratch/smoke.md`) was scored and its tables were looked at. It found one report crash (division by zero when a subject size has no study) and that is all it was used for; the study count and configs were already in the script, and its ids are disjoint from 1000-1999. The raw data were produced at c818622 (`head` stored in every chunk). Afterwards main was merged into the branch (the detector changes on main are parameter validation only, so the settings used here are unaffected) and, after the run, three things were added that read the stored results without changing them: a compact summary section and a Claim checks section in `report`, the `sensitivity` command, and stronger tests. The simulation and scoring code are unchanged since c818622.

{method}
## Results (SYNTHETIC; 1000 studies per cell, 16 x 3 x 10, gate 68.67 ms)
The summary tables show point values. Every proportion with its 95% Clopper-Pearson interval, and the subject sweeps, are in `results/sd_stress/tables.md`.

{sec("Realised spread")}
{sec("Detector error","Detector error, detected - true lead (design config; other configs differ from it by at most 0.006 ms in the mean, 0.013 ms in the median and 0.004 ms in the SD; see Claim checks)")}
{sec("Summary: Power at 16 subjects, with bias")}
{sec("Summary: Power at 16 subjects, bias removed")}
{sec("Summary: Subjects for 0.8 power, with bias")}
{sec("Summary: Subjects for 0.8 power, bias removed")}
{sec("Summary: False pass at 68.67 ms, with bias")}
{sec("Summary: False pass at 68.67 ms, bias removed")}
{sec("8/6/10 here against")}
{sec("Claim checks")}
{sec("Checks")}
## Sensitivity to the margin (SYNTHETIC)
The protected margin is 6 ms (true lead 74.67 ms against the 68.67 ms gate). `python scripts/sd_stress.py sensitivity` re-scores the stored chunks with the detected leads shifted by margin - 6 ms (output `results/sd_stress/sensitivity.md`; nothing is re-simulated, and for the detected rows it is an approximation, see the script). Power at 16 subjects, 10 ms rise unless stated, 95% Clopper-Pearson:

{SENS}

- **The design value is close to 0.8.** At 8/6/10, 10 ms rise, with bias, power is 0.807 (0.781-0.831) at the 6 ms margin; its interval includes values below 0.8, and at a 5.5 ms margin it is 0.738 (0.710-0.765). This PR does not claim the design reaches 0.8.
- **At 12/4/10 the conclusion "16 subjects do not reach 0.8" depends on the 6 ms margin.** With bias, 10 ms rise, power is 0.796 (0.770-0.821) at an 8 ms margin and 0.871 at 9 ms; with no detector 0.811 at 8 ms. The point estimate crosses 0.8 between 8 and 9 ms in this grid (margins 6.5, 7, 7.5, 8 and 9 ms were run).

## Reading the results
- **The 8/6/10 design reproduces the row-12 doc.** At 8/6/10 here, power at 16 subjects is 807/1000 (10 ms rise) against 209/250 in the row-12 doc, and no cell of the five-row table differs (two-sided Fisher p >= 0.11 over the 10 comparisons above). Subjects for 0.8 power at 10 ms rise: 16.4 (15.6-17.5), against 14.7 (12.4-16.8) there and 17 analytically.
- **At 12/4/10 the planned 16 subjects do not reach 0.8 at any rise time.** With bias, power is 0.569 (10 ms rise), 0.418, 0.223, 0.127 and 0.010 (80 ms). Even with no detector at all (the gate on the true leads) it is 0.610 (0.579-0.640). Subjects for 0.8: 28.8 (27.4-32.1) at 10 ms, 43.9 (40.5-49.1) at 20 ms, 97.6 (88.6-117.6) at 30 ms, 203.1 (171.9-257.1) at 40 ms; not reachable at 80 ms, where the mean detected lead is 1.87 ms below the gate. With bias removed it is 26.6 (25.3-29.6), close to the 28 of the session-4 analytic value and to the noncentral-t 28 here.
- **Subject-SD sweep (session and trial at 6/10).** Power at 16 subjects, bias removed: 0.832, 0.703, 0.582, 0.473, 0.406 at subject SD 8, 10, 12, 14, 16 ms. Subjects for 0.8, bias removed (10 ms rise): 15.1, 20.8, 27.7, 36.5, 46.5. With bias at 10 ms rise: 16.4, 22.6, 30.6, 39.4, 50.3. The count grows about with the variance of a subject mean (realised 8.93 to 16.53 ms), not with the subject SD alone.
- **Detector bias is what makes rise time matter.** The mean error is -0.26, -1.39, -3.01, -3.95 and -7.95 ms at 10, 20, 30, 40 and 80 ms rise, the same in every config. With the bias removed (an oracle reference, see Method), power and subject counts are the same at every rise time, to within 0.01 in power and 0.5 subjects (largest at 46 subjects), and within 0.013 of the no-detector power (largest gap 12/4/10, 40 ms rise; see Claim checks). So for any SD the rise-time loss is the detector bias, and the SD sets the baseline.
- **False pass: shown below 0.05 with bias; only consistent with 0.05 once the bias is removed.** With bias it is 0.000-0.036 and the Clopper-Pearson upper bound is 0.0495 or less in all 30 cells, so a rate at or below 0.05 is shown (reading short is conservative at the 68.67 ms boundary). With the bias removed it is 0.038-0.048, but the upper bound is 0.0518-0.0631 in **all 30 cells** (no detector: 0.0529-0.0598 in all 6), at every SD including 8/6/10. So those results are consistent with the nominal 0.05 at every SD, and do not show a rate at or below 0.05. Source: Claim checks in `tables.md`. The session-4 argument that the t-gate holds about 5% for any SD is analytic and is only supported, not proved, here.
- **Subject counts that need a model.** The count for 0.8 power comes from a probit-in-sqrt(n) fit (the row-12 method). Where it is above the largest grid size it would be extrapolated; none is (largest 335.1, grid to 512). At the fitted ceil(n) the measured power is 0.75-0.85 in every cell (table "Power measured at the fitted subject count" in `tables.md`), and the noncentral-t counts from the measured mean and SD are +0.6% to +9.8% above the fit (largest: 368 against 335 at 16/6/10, 40 ms rise; see Claim checks).
- **Caveats.** (1) One burst shape (smoothstep, SNR 15 x U(0.7, 1.3)), one motion shape (minimum jerk), one set of detector settings; nothing here says how the real distribution of rise times looks. (2) The SDs are inputs: this run says what each would cost, not which is true. (3) Counts above 100 subjects are far beyond the planned design and rest on the fit's tail. (4) Cells are paired through shared draws, so differences between cells are less noisy than their separate intervals suggest, and the cells cannot be treated as independent replicates. (5) The subject sweeps for n other than 16 use disjoint cuts of the same 16000 subjects, so a larger n means fewer studies (down to 31 at n = 512; 47 at the fitted n of the 16/6/10, 40 ms rise cell).
- **Early IMU onsets.** In every cell (the draws are shared) 13 of 480,000 trials have a detected lead more than 100 ms too short (IMU fired on noise) and 1 has one more than 100 ms too long; 87 trials are missed. All are kept, as in the row-12 doc.

## Reproduce
```
python scripts/sd_stress.py run --raw raw-data --procs 6        # 40 restartable chunks of 25 studies; about 16 h wall on 6 shared cores
python scripts/sd_stress.py score --raw raw-data --out results/sd_stress/scored.json --procs 6    # about 3 min
python scripts/sd_stress.py report results/sd_stress/scored.json --out results/sd_stress/tables.md
```
`run` defaults to the pre-registered 1000 studies, ids 1000-1999; `--studies` and `--first` exist for smoke tests only. numpy 2.5.5, scipy 1.18.1, Python 3.12.16.
'''
open('/workspace/sv-sdstress/docs/sd_stress.md','w').write(doc)
