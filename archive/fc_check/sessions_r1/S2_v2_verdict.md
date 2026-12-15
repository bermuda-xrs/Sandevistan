# FC verdict: S2 REPORT_v2 (round 2 of 3), 2026-11-22 KST

Under check: `/workspace/claude_sessions/2_real-rise-times/REPORT_v2.md` against FC's `S2_verdict.md` (round 1, PASS). Context: `/workspace/claude_sessions/8_seedfix-prs/REPORT.md` §5, with `scripts/snr_gap_same_seeds.py` and `out/{snr_gap_same_seeds,s2_fullrise_bias}.txt`. Repo: `feat/dataset-rates` eaceb3f + 31bf3c4 (unchanged). FC made no repo change. REAL = HS02; everything else SYNTHETIC.

## Method
1. **Full rerun.** `check_S2_v2.py` is `check_S2.py` unchanged, plus a new part J. Parts A–I output equals round 1 line for line (`check_S2_v2_out.txt` vs `check_S2_out.txt`; the only diff is one blank line). The S2 inputs are unchanged: `out/` and `scripts/` mtimes are 11:43 or earlier, and all 8 key outputs are still byte-identical to FC's round-1 rerun. `REPORT.md` is unchanged (mtime 11:43; SHA-256 ebca708d…).
2. **v1→v2 diff** in `S2_v1_v2.diff`. Five edits, all additive: a header, the Answer bullet, §3, §6, §7, and a change log. No original number was altered.
3. **New claim, in FC's own code first.** Part J computes the per-trial lead-error SD on the same seeds at SNR 15 and 4.7, on FC's 31bf3c4 copy. As a sensitivity check it also runs on PR #7 head 524059c (fixed seeding).
4. **Author script.** `snr_gap_same_seeds.py` was rerun in scratch `src_S2/author_v2/`. Data lines are byte-identical to `8_seedfix-prs/out/snr_gap_same_seeds.txt`.
5. **Citations.** No new external citations in v2. The only new sources are FC and s8 files, checked above.

## Round-1 flags
| # | Section | Round-1 flag | Status | Severity | Evidence (v2 text) | Correct value |
|---|---|---|---|---|---|---|
| 6 | §2 | Onset/10–90% search windows unstated | NOT RESOLVED | minor | §2 is unchanged. The v2 change log lists it as not addressed | State the windows |
| 10 | §3 | Rep-1 "full pre-Start rest (1.27–2.74 s)" is really 0.1 s → Start−0.2 s; n=6 median moves to 25.0 with another window | NOT RESOLVED | minor | §2/§3 are unchanged | As round 1 |
| 12 | Answer/§3 | 32.9 ms full-rise framed as comparable to true R | **RESOLVED** | — | The Answer now says it is "a biased full-rise reading, not the simulation's true R", with near-step 12.0 → 19.7 ms. §3 says it "must not be compared with those cells directly. Compare through the §4 calibration." 12.0/0.6084 = 19.72 and 20.0/0.6084 = 32.87 (recomputed) | — |
| 16 | Answer/§4 | Compatibility exclusions depend on carrier and SNR | NOT RESOLVED | minor | Unchanged. The change log says not addressed. FC sweep still stands: white carrier or SNR 15 → [30,40]; SNR ×0.7 → 10–160 all compatible | Add a caveat |
| 21 | §5 | "Narrow spectrum" from a median frequency | NOT RESOLVED | minor | Unchanged | — |
| 22 | §5 | "Some at the 200 ms grid edge" = 1 rep | NOT RESOLVED | minor | Unchanged | "one" |
| 23 | §6 | SNR gap undersold ("not defined identically") | **RESOLVED** | — | Now reads "To first order it is the same quantity … about 3 times below the simulated SNR: 4.7 against 15", with the harness SD consequence and sources | — |
| 27 | §7 | "Clear errors for unusable rates" overstated (100 Hz accepted) | NOT RESOLVED | minor | §7 is unchanged. `PR_BODY.md` is unchanged too | As round 1 |
| 30 | §7 | Rate check at SNR 15 only | **RESOLVED** | — | Adds "This check is at SNR 15 only", with FC's SNR 4.7 paired shift +0.64 ms (CI −0.25 to +1.52) and SD 7.12 vs 6.23. Matches `check_S2_v2_out.txt` §I | — |
| 31, 32 | §1/§8 | Disclosures / unverifiable process history | No change needed | minor | Unchanged | — |

## New claims in v2
| # | Section | Claim | Status | Severity | Evidence | Correct value |
|---|---|---|---|---|---|---|
| N1 | §6 | Same seeds: lead-error SD 3.05 → 6.28 ms (seeds 100–115) and 3.01 → 6.23 ms (500–515); SyntheticSource 4×3×6 × 16 seeds = 1152 trials, 2000/150 Hz, 31bf3c4 | VERIFIED | — | FC part J: 3.045 → 6.276 and 3.014 → 6.228 (ddof 1; ddof 0 is the same to 2 dp). Ratios 2.061 and 2.066. Misses 1/1152 and 0/1152. Author script rerun byte-identical | — |
| N2 | §6 | "All of these use the old SyntheticSource seeding" | VERIFIED; the size of the effect isn't stated | minor | On PR #7 head 524059c (fixed seeding), FC gets 3.103 → 5.873 and 3.064 → 5.959 (×1.89–1.95, not ×2.06). "Roughly doubles" holds; 6.2–6.3 ms is specific to the old seeding | Optional: "≈5.9 ms with the PR #7 seeding" |
| N3 | §6 | The bold headline pair "3.05 ms → 6.23 ms" mixes seed sets; the same-seed pair follows in the same sentence | VERIFIED (disclosed) | minor | The bold figure is the cross-seed pair, and the v2 change log repeats it. The same-seed numbers barely differ (6.28 vs 6.23) | Lead with the same-seed pair |
| N4 | Header | "Wording only: no number in the original was changed or recomputed" | VERIFIED | — | `S2_v1_v2.diff`: every v1 number survives. The new numbers are additions with sources | — |
| N5 | §7 | FC SNR 4.7 paired shift +0.64 (−0.25..+1.52), SD 7.12 vs 6.23 | VERIFIED | — | `check_S2_v2_out.txt` §I: +0.635 (−0.252..+1.522), 7.12 vs 6.23 | — |

No new overclaims. `PR_BODY.md`, `DONE.txt` and the committed README still carry the round-1 wording (#27, plus no SNR-15 scope note in PR_BODY). The session 8 report already flags this as its item 6, before these branches become PRs.

## Overall: **PASS**
Numbers are unchanged from v1, and FC's full rerun is identical. All three flags v2 set out to fix are fixed in the text: #12, #23 and #30. The new SD claim reproduces exactly in FC's own code and in the author's script. The remaining open flags (#6, #10, #16, #21, #22, #27) are minor. v2 declares them not addressed.

## Top 3 problems
1. **#16 is still open.** "R = 1/10/80/120/160 not compatible" and the "weak lean ≥30" depend on the calibration carrier and SNR, and the text doesn't say so.
2. **The SD doubling is quoted for the old seeding only (N2).** With PR #7's seeding the same check gives 3.06–3.10 → 5.87–5.96 ms (×1.9). The bold headline also uses the cross-seed pair (N3).
3. **Docs outside REPORT_v2 are stale (#27).** `PR_BODY.md` and README still say "clear errors for unusable rates" and give no SNR-15 scope note. They need the same edits before PR.

## Appendix: check script
`/workspace/fc_check/sessions_r1/check_S2_v2.py`. Run `python3 check_S2_v2.py`, then `python3 check_S2_v2.py I`, then `python3 check_S2_v2.py J`. Output: `check_S2_v2_out.txt`. Diff: `S2_v1_v2.diff`. Author rerun: `src_S2/author_v2/snr_gap_same_seeds.txt`. Repo copies: `src_S2/repo_{504c035,eaceb3f,31bf3c4,524059c}`. Round-1 files are unchanged.
