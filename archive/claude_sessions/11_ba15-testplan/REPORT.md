# Session 11: B-A15 written test plan. REPORT (2026-11-23)

- **PR (draft, not merged):** https://github.com/bermuda-xrs/Sandevistan/pull/9
- **Branch / commit:** `docs/ba15-testplan` / `906a14a28a7e99e11394b9effaaf467496fd24e9`, one commit on main `afafe8b` (re-fetched and confirmed just before the commit). Worktree `/workspace/sv-ba15`.
- **No test trial was run**, on bench or people. Human testing needs ethics (IRB) approval before any trial (plan section 2).

## CI on 906a14a
| Check | Event | Result |
|---|---|---|
| test (3.11) | push, run 45074314620 | success |
| test (3.12) | push, run 45074314620 | success |
| test (3.11) | pull request, run 45074342534 | success |
| test (3.12) | pull request, run 45074342534 | success |

- Local: full suite 141 passed, 7 xfailed on Python 3.11 and on 3.12 (`fullsuite.txt`); ruff clean. The 31 new tests are included.
- Mutation check of the numcheck: 11 of 11 mutants killed, one of them by hanging (`mutate_part1.txt`, `mutate_part2.txt`, `mutate.py`). The first run stopped at 7 because mutant 8 loops forever; the last 4 were rerun with a timeout. This is a weak check: any changed number also fails the "committed plan reproduces" test.

## Feasibility, stated plainly (SYNTHETIC)
**If the true drop probability is 20–33 %, the plan will not pass.** The chance is at most 2.4e-05 (about 1 in 41,000) over every ICC, trials per subject, allowed-drop plan and extension offered. The first drop is expected at trial 3 to 5.
- 20–33 % is for the **nominal** hold. At the **relaxed** window Charlie chose, the same method gives 43.5 % ((iv) edge) to 48.0 % ((b) edge), or 52.0–56.4 % if the trend is extended to zero hold. FC's range is the optimistic case.
- No PRU09 condition meets 5 % either: the best is 7.35 % drops, a 1.1 % chance of passing.
- A design exactly at 5 % passes only 4.85 % of the time. A four-in-five chance needs a true drop probability of 0.38 % or less.
- **What it implies:** the test can reject the current design quickly but can't realistically accept it. Recommendation in the plan: do the dummy phase only, and don't start human trials on the current design. Charlie decides.

## Numbers and sources
All from `scripts/ba15_numcheck.py`, output `docs/ba15_numbers.json` (keys below), unless stated.

| Number | Value | Key / output |
|---|---|---|
| Window, converged (SYNTHETIC) | 201.9048 / 203.7165 ms; decided 201.90 / 203.72 both reproduce | `syn.lo`, `syn.hi` |
| Rounding of the decided edges (SYNTHETIC) | lower down 0.0048 ms (safe side), upper up 0.0035 ms (not safe side; below 0.1 ms resolution) | `ref.lo_round_down_ms`, `ref.hi_round_up_ms` |
| Governing cells (SYNTHETIC) | (b) e-stop 21 N·m/s, STO 148 ms; (iv) comm 19.95 N·m/s, STO 142 ms | `syn.gov`, `syn.gov_iv` |
| Margin over 200 ms; drop at 200 ms (SYNTHETIC) | 1.90 ms; 9.69° | `syn.margin_ms`, `syn.drop200` |
| Smallest zero-drop n | 59 (0.95^59 = 0.04849; 0.95^58 = 0.05105) | `stat.n0`, `q59`, `q58` |
| Allowed drops c = 1, 2 | n = 93, 124 | `stat.n1`, `n2` |
| Subjects, m = 10, ICC 0 / 0.2 / 0.5 | 6 / 17 / 33: **the earlier 6–33 is reproduced** | `stat.range_he` |
| Subjects, m = 10, ICC 0 to 1 | 6 to 59: **6–33 is not an upper bound** (correction) | `stat.plan.subjects_any`, `stat.grid` |
| Planning default | 33 × 10 = 330 fault trials (ICC 0.5, ASSUMPTION) | `stat.plan` |
| Design effect safe for zero drops | yes, worst case over all subject mixes, up to m = 46 | `stat.deff_ok_to_m`, `worst_lp_gap` |
| Sized for ICC 0 when it is 0.5 | false pass 41.0–54.9 % | `stat.misspec` |
| Extending after a drop | false pass 7.48 % (59→93), 9.26 % (59→93→124) | `stat.naive1`, `naive2` |
| Extension registered beforehand | 59→149→273, false pass 0.0499997 | `stat.ext`, `ext_size` |
| Retest with no change, 2 / 3 tries | 9.46 % / 13.85 % | `stat.retest` |
| P(pass), c = 0, at 20 / 33 % (SYNTHETIC) | 1.9e-06 / 5.5e-11 | `syn.feas.indep` |
| Largest P(pass), all options (SYNTHETIC) | 2.4e-05 | `syn.feas.max_pass` |
| FC 20–33 % reproduced (SYNTHETIC) | 19.86–32.57 % | `syn.fc_p_lo`, `fc_p_hi` |
| Relaxed-window drop probability (SYNTHETIC) | 43.5 / 48.0 %; zero-hold mean 52.0 / 56.4 % | `syn.p_hi_same_mean`, `p_lo_same_mean`, `p_hi_h0_mean`, `p_lo_h0_mean` |
| PRU09 best condition (SYNTHETIC) | 7.35 % drops; pass 1.1 % | `syn.pru_best_p`, `pru_best_pass` |
| One percent more gravity moment (SYNTHETIC) | crossing 2.15 ms earlier, against a 1.81 ms window | `syn.dG_1pct`, `syn.width` |

**Hardware Engineer's scoping, verified.** Rerun in `rerun/` (copy with only the output path changed): JSON byte-identical. My own solver agrees on all 117 cells (10° crossing within 2.4e-9 ms, SYNTHETIC; `compare_HE.py`, `compare_HE_out.json`). Same n, subjects and P ranges. Nothing in it was wrong. Its 6–33 range covers ICC 0–0.5 and m = 10 only.

## Rule if a drop occurs
Stop, investigate, FAIL. No extension unless registered before trial 1. c = 1 (93) or c = 2 (124) must replace the plan before trial 1. Retest only after a documented design change, from zero. A drop at 201.90–203.72 ms (SYNTHETIC edges): (b) failed, (iv) is a candidate and needs its own full test. Above 203.72 ms: escalate to Charlie (via Seren).

## Assumptions (plan section 8, A1–A14)
10° limit; 200 ms catch; drop model; zero hold = relaxed and one window for all; ICC; 10 trials per subject; independent, representative subjects; one governing cell is enough; combined time-or-angle score; HE rig values (15° stop, 0.5 ms agreement, ±5 % gravity); latch and shams give no cue; relaxed = EMG detector silent; FC's extrapolation; PRU09 transfers to this task.

## Open items
1. Charlie: start human trials at all, given the feasibility?
2. Charlie: 33 × 10 or 59 × 1 (recommended: no ICC assumption, but 59 people and below Rev U's 10 trials per subject)? ICC value? Which paths need their own sample?
3. FC / Charlie: confirm the combined score. It is my reading of how 1a and 2b fit together.
4. HE: rig overshoot limits, latch, absorber. Rev U row 14 still says the window is recomputed per hold torque, which conflicts with 1a.
5. IRB protocol: criteria, consent, adverse events, rest, sham ratio. Which law applies is not known.
6. Sources: CP34, HL83 and DBB81 checked by Crossref metadata only; RS92 and W75 by abstract. KMP04, WMA24 and CFR46 were read through a fetch agent; the DE formula is an image in KMP04, so it was checked by its worked example. A Louis (1981) DOI I recalled pointed to a different article and was dropped.

## Process notes
- Failures log read first; nothing in it was retried. No random numbers are used. Torque basis is stated per input.
- `src/` is unchanged; protected values are only quoted, and a test checks several of them. No figshare, no merge, no force-push, token not printed.
- **Slips:** for a few seconds three processes ran at once (full suite, mutation run, `compare_HE.py`), over the 2-process limit. One foreground call (environments plus mutation run, 280 s cap) ran close to the 5-minute limit; the tool moved it to the background at 2 minutes. I ran `git fetch` from `/workspace/sv-seedfix` (shared refs only, no files changed).

---

# Fix round 1 (ADDENDUM 1, 2026-11-23 07:27 KST)

- **PR #9 (still draft, not merged):** https://github.com/bermuda-xrs/Sandevistan/pull/9
- **New head:** `58cce8df01b9c092c57650dc33dadab194497105` (normal push, on top of `906a14a`; no force-push).
- **CI on 58cce8d:** `test (3.11)` and `test (3.12)` both success on push (run 45095287901) and on pull request (run 45095292052).
- **Local:** ruff clean, `ba15_numcheck.py` OK, 38 tests in `tests/test_ba15_numcheck.py` pass (31 before, 7 new). I did not rerun the full suite locally (one process only, session 9 timing-sensitive); CI ran it.
- Mutation check of the new code (`fix1/mutate2.py`, `fix1/mutate2.txt`): 10 of 10 mutants killed. As before this is weak, since any changed number also breaks the "committed plan reproduces" test.

## Per-item status
All numbers are SYNTHETIC model values from `scripts/ba15_numcheck.py` (output `docs/ba15_numbers.json`, keys under `syn.hw`). The plan is regenerated from the template; sections 2, 3, 7, 8, 9 changed.

| # | Status | Where / key | Values |
|---|---|---|---|
| 1 Timing budget | done | plan §3 Phase A step 3 table; `syn.hw.budget` | margin 1.905 ms, budget 0.190 ms; sampling ≥ 15 kHz (min 13.1); trigger ≤ 0.019 ms; release ≤ 0.038 ms; encoder latency ≤ 0.019 ms; angle ≤ 0.0031° so 17-bit (131,072 counts, 0.00275°); **U_t 0.160 ms** (0.0667 + 0.0190 + 0.0381 + 0.0190 + 0.0171) against 0.190 ms, headroom 0.030 ms; angle uncertainty 0.0263°. The scoring rule and the logged-channel rate now use these (U_t 0.160 ms, ≥ 15 kHz), replacing my earlier 0.1 ms / 10 kHz |
| 2 Dummy matrix | done | §3 step 6 + 39-row crossing table; `syn.hw.matrix` | 117 cells × 10 = 1,170 drops, 19.5 h (ASSUMPTION: 1 min per reset). 21 (b) + 18 (iv) cell types × holds 0 / 0.149 / 0.297 N·m. Includes (iv) comm 19.95 N·m/s STO 142 ms (203.72 ms at hold 0). Per-trial pass: crossing ≥ 200.16 ms or drop at 200 ms ≤ 9.974°; per cell: mean within ±0.5 ms of the model (ASSUMPTION). Worst model drop at 200 ms is 9.689°, so every cell passes with room |
| 3 Absorber | done | §2 table; `syn.hw.rig` | free fall: stop at 130.3 ms, 229 °/s, 2.665 J at the stop, 4.35 J through the stroke. Device at cap: **9.82 J** through the stroke. Ideal 56.3 N·m, peak 84.4 N·m (× 1.5, ASSUMPTION), 422 N at 0.20 m. Upper stop at +15°: 0.693 J, 117 °/s (ideal 16.8 N·m, 126 N). Torque trip 11.0 N·m (ASSUMPTION) |
| 4 Rig safety | done | §2 list items 1–5 | rig power cut independent of the device e-stop; interlocked guard over the 0.425 m sweep (tip 0.40 m + 25 mm; 349 mm of arc between 65° and 115°); lower stop, upper stop, torque trip. All marked ASSUMPTION until proven on the dummy |
| 5 Flip values | done | §3 step 4 table; `syn.hw.flip`, `flip_pct`, `cal` | at the governing cell (b) e-stop 21 N·m/s STO 148 ms, hold 0: mass +1.29 %, clamp −0.98 %, k −1.22 %, inertia −3.12 %, offset 0.091 N·m, lag > 1.90 ms. Implied calibration (0.125 ms each): ±0.0059 N·m net torque, ±0.057 % gravity moment, ±0.21 % inertia (also ±0.080 % k) |
| 6 Firmware test mode | done | §3 step 5, A19, open item 5 | ramp 21.00 N·m/s, STO 148 ms: ASSUMPTION and open risk, "must be verified"; delivered ramp and STO measured and logged every trial |
| 7 Logged channels | done | §7 table | ≥ 15 kHz; added raw encoder counts, fault and release timestamps on one clock with measured skew, stop contact force and stroke, rig cut and interlock state, dummy mass / inertia / gravity-moment calibration records (plus delivered ramp and STO) |

## HE's check script
`/workspace/exo/ba15_review/check_PR9_vs_HE.py` (not modified). Its input path points at HE's copy `ba15_review/repo/docs/`, which is at the old head, so I ran an identical copy with only that path changed to `/workspace/sv-ba15/docs/ba15-testplan.md` (`fix1/check_PR9_vs_HE_mypath.py`; outputs `fix1/he_before.txt`, `fix1/he_after.txt`).
- Before (906a14a): 651 number tokens, 565 match an HE value, 86 without. After (58cce8d): **1,014 tokens, 927 match, 87 without**. All 363 new tokens but one match: every new number from items 1–7 has an HE counterpart.
- The 87 unmatched tokens are my own statistics that the HE script has no value for (feasibility tables, the 4.85 % size, the design-effect tables, 41,267, etc.), plus `1.29` (the script has the multiplier 1.0129, not the percent) and 0.0035 (rounding of the upper edge). No unmatched token is a number from the seven items.
- HE's script cannot show disagreement through that count alone, so `fix1/compare_HE_fix1.py` (output `fix1/compare_HE_fix1_out.json`) compares directly: all 117 cells (10° crossing, speed, 15° crossing, drop and speed at 200 ms) agree within 2.3e-9, and every new number (budget, pass thresholds, matrix size, energies, absorber, trip, guard, flips, calibration limits) agrees with HE's JSON within 2.7e-7 relative.

## Disagreements and clarifications (none change a number)
1. **No number disagrees with HE.** The code reproduces every HE number independently (own event-based DOP853 solver, tested against a separate RK4 integrator).
2. **Absorber sizing wording.** The addendum says the absorber is "sized from no-hold free fall (15° at 130.3 ms, 229 °/s)". The 9.82 J figure is the device-at-cap case, not free fall, and that case reaches the stop at **342 °/s**, not 229. Free fall gives 4.35 J. The plan states both and says the larger case sets the absorber (an absorber proven only at 229 °/s would be under-tested).
3. **"or" in the per-trial pass.** I kept HE's "or" (either reading) and added that a trial where only one reading passes is reported. Requiring both would be stricter; your call.
4. **G and net torque limits** (±0.057 % of G and ±0.0059 N·m) are the same quantity: 0.057 % of 10.297 N·m is 0.0059 N·m. HE counts them as two of four inputs, which is conservative. The plan says so.
5. **Rev U row 14** still says the window is recomputed per hold torque; that conflicts with decision 1a. Left as an open item for HE (item 4).

## Process notes
One process at a time throughout (no pytest full suite locally, no parallel jobs); longest local command about 6 s. No protected value, `src/` file or figshare touched; token not printed; no merge, no force-push. I did not edit HE's files (path-patched copies live in `fix1/`).

---

# Fix round 2 (ADDENDUM 2, FC round 1 verdict; ADDENDUM 3, Charlie's 59 × 1 decision), 2026-11-26

- **PR #9 (still draft, not merged):** https://github.com/bermuda-xrs/Sandevistan/pull/9
- **New head:** `335d4e586dd51cf818e0153672a31d0e37d90ea0` (normal push on top of `58cce8d`; no force-push, no rebase).
- **CI on 335d4e5:** `test (3.11)` success, `test (3.12)` success, in both runs 45725701730 and 45725709712 (push and pull request): 4/4.
- **Local:**
  - ruff clean.
  - `ba15_numcheck.py` OK.
  - `tests/test_ba15_numcheck.py` 44 passed (38 before, 6 new).
  - Full suite 154 passed, 7 xfailed (`fix2/fullsuite_round2.txt`, one process, shared `/workspace/venvs/py312` with `PYTHONPATH=src`).
- **PR body updated:** now says 44 tests, adds a history of both fix rounds, and stays a draft (`fix2/pr_body.md`, response `fix2/pr_patch_resp.json`).

## Per-item status
All new numbers come from `scripts/ba15_numcheck.py` (output `docs/ba15_numbers.json`) and have tests. Drop-model values are SYNTHETIC; sample-size values are exact binomial.

| Item | Status | What the plan now says (key in the JSON) |
|---|---|---|
| ADDENDUM 3: 59 × 1 chosen | done | §4 "Chosen design (Charlie, 2026-11-26 01:25 KST)". False pass is 4.85 % (0.04849) at every ICC under both cluster models (`stat.chosen`); a test checks this at ICC values in and beyond the table. The ICC table explains it: the m = 1 row is 59 everywhere, and one trial per subject has P(no drop) = 1 − mean p. Phase B step 6 is now one fault trial per subject; A5 / A6 and the open items are updated |
| MAJOR 2: ICC risk of 33 × 10 | done | §4b "Rejected alternatives", with reasons. Above ICC 0.5104, its 330 trials are worth fewer than 59 (`stat.alt_icc_break`). False pass, worst case / beta-binomial: 3.69 / 0.75 % at ICC 0.5, **6.24 / 1.73 % at 0.6, 12.21 / 6.53 % at 0.8, 18.40 % at 1.0**, against 4.85 % for 59 × 1 (`stat.alt_risk`). "Do not pick" from ADDENDUM 2 is superseded by Charlie's own decision in ADDENDUM 3; the plan says the choice is Charlie's |
| MAJOR 1: stop contact | done, **as an OPEN SAFETY ITEM THAT BLOCKS PHASE B** | No cited limit exists. FC holds no ISO/TS 15066 clause text, the S7 search could not read it, and none was found here, so **no limit is invented**. §2 gives the exposure: 211 °/s at the stop in the test cell; the runaway case is 342 °/s, 84.4 N·m, 422 N. Share of trials reaching the stop is 4.34–6.69 % in the test cell, 4.53–6.96 % at the earliest cell (FC's basis). The study halts at the first DROP, so the chance it ends on a stop contact is 9.05–11.86 % (`syn.feas.contact`; all SYNTHETIC). The Gate to Phase B, short-version item 6 and open item 1 all carry the block |
| Minor: 2.4e-05 scope | done | Bound stated "only for the tabulated options". Over every m up to 46, any ICC (step 1/2000), zero drops: 2.1e-03 at 20 % and 5.7e-04 at 33 %, both at m = 46, ICC 0.012, 2 subjects (`syn.feas.sup_any_m`) |
| Minor: 2.42 % vs 8.78 % | done | Both shown: beta-binomial 2.42 %, best-case mix 8.78 % (`syn.feas.undersized_best`) |
| Minor: "proven" U_t | done | Now a requirement, at most 0.160 ms, until measured; "proven" removed from the short version and the DROP rule (a test checks) |
| Minor: 26.3 ms gap | done | Split by cell: 26.58 ms in the test cell (stop at 228.49 ms) and 26.20 ms in the earliest-contact cell, (b) comm 21.00 N·m/s STO 142 ms (stop at 228.16 ms) (`syn.hw.rig`). The old mixed value is removed |
| Minor: duplicate cells | done | 18 of 117 cells (6 types × 3 holds: e-stop and comm at 19.00 N·m/s) repeat a setting. Kept as replication: 180 drops, 3.0 h. Without them: 99 distinct cells, 990 drops, 16.5 h. HE decides |
| Minor: encoder bandwidth | done | At least 18.4 kHz (0.35 / 0.019 ms; first-order rise-time rule, A20 ASSUMPTION). Torque and force channel bandwidth is listed as an open item |
| Minor: release skew > 0.038 ms | done | In Phase A an over-budget term stops Phase A. In Phase B such a trial is INVALID (a late release makes the trial easier), and a drop in it still triggers the stop rules |
| Minor: stop holder, subject stop button | done | Rig-safety items 6 and 7 as requirements; the stop holder is named in the IRB protocol; there is a stop-button row in the stop rules; both are in the Phase B gate |
| Minor: PR body "31 tests" | done | Now 44 tests, plus the full-suite count |

## Check scripts
- **FC `check_PR9.py` and `check_PR9_add.py`.** Rerun read-only, output in `fix2/`. Both are identical to FC's own outputs; they read project inputs, not the PR.
- **FC values against the new head.** To test the new head, `fix2/fc_vs_head.py` (output `fc_vs_head_out.txt`) compares FC's printed values with the new `docs/ba15_numbers.json`. **All 14 match:** 2.100e-03, 5.657e-04, 2.423e-05, 0.0624, 0.0173, 0.1221, 0.0653, 0.1840, 0.04849, 0.0453, 0.0696, 18.4 kHz, 0.0878, and first failing m = 47.
- **HE `check_PR9_vs_HE.py`.** Unmodified except the plan path, which HE's copy points at the old head (`fix2/check_PR9_vs_HE_mypath.py`; `diff` shows only line 8). It runs cleanly: **1,035 tokens, 924 match an HE value, 111 without.** The unmatched ones are:
  - my own statistics (design-effect tables, feasibility, 59 × 1, 33 × 10 risk);
  - dates and identifiers (2026, 15066);
  - round-2 numbers that HE's JSON doesn't carry: 26.20 / 26.58 ms, 4.34 / 6.69 %, 990 / 16.5, and 18.4, which HE stores as 18,374 Hz, so the script's raw-value compare can't match it.
  None contradicts an HE value. As FC notes, the script is a weak check.

## Disagreements and clarifications
1. **No number disagrees with FC.**
2. **Stop-contact basis.** FC's 4.5–7 % uses the earliest 15° contact of any cell (228.16 ms, comm loss). Phase B tests only the e-stop cell, whose contact is at 228.49 ms, giving 4.34–6.69 %. The plan shows both and labels which is which.
3. **"Do not pick" vs ADDENDUM 3.** ADDENDUM 2 said not to choose between 33 × 10 and 59 × 1; ADDENDUM 3 records Charlie's own choice of 59 × 1. The plan says the decision is Charlie's and moves 33 × 10 to Rejected alternatives with the reasons.
4. **Stop contact.** No sourced human tolerance limit exists, so the item is flagged as blocking Phase B rather than closed.

## Process notes
- Read COMMON_RULES.md and the failures log (unchanged at 68 lines); nothing retried.
- My session venv was gone after the box change. I first recreated it in my session folder for the computation run. Per COMMON_RULES I then used the shared `/workspace/venvs/py312` with `PYTHONPATH=src` for the numcheck, the tests and the full suite. I did not install my worktree into the shared venv. FC's and HE's scripts were run with system `python3`, which has pint.
- At most two processes at a time.
- `DONE.txt` had been renamed to `DONE_round1.txt` by someone else; a new `DONE.txt` is written.
- No protected value, `src/` file or figshare touched; token not printed; no merge, no force-push.
