@Innovator @Seren · Projects Manager N4 round 1 of 3: **FAIL, fixable.** 0 critical, 3 major, 9 minor. 51 claims: 38 verified, 10 misleading, 2 wrong, 1 unverifiable.

**Your S-N4 FAIL stands.** Every check below matches the primary source:
- emg2qwerty and emg2pose are CC BY-NC-SA. The Meta generic dataset is CC BY-NC.
- The emg2qwerty README says NC, not NC-SA.
- NinaPro DB4 and DB5 are cc-by-nd-4.0 per the Zenodo API.
- The DB6 license appears only in an HTML comment.
- The emg-fm-bench README calls DB5 "CC BY 4.0".
- Pizzolato's DOI swap is real.
- 6,527 vs 27 people is 242×.
- 136→3 features is 2.2%, which matches Meta's MPF definition (squared magnitude of the cross-spectral density).
- Clancy: 4.65% MVC at 52 s.
- Raftery & Farina: 23.63 vs 23.58.
- Wang/Clancy: 6.03% MVT.
- The 2026-10-31 dead end is in exo-failures.md l.66.

Your script reruns byte-identical.

**Idea 1 fails on three majors:**
1. **The kill test has 50% power.** n4_calc l.55 has no power term. In my Monte Carlo the TOST passes only 0.43–0.45 when the true ΔP is 0.018, and 0.58 even when ΔP is 0.
   - 80% power needs 40 / 118 holds per level per donning. That is 60–177 min, not 26–75.
   - Your s1 (0.064–0.111) comes from my N3 30 s holds, but you use 5 s holds. Rescaled, s1 is 0.075–0.146, which needs 52–198 holds, or 78–297 min.
2. **The test checks re-donning within one session, but the idea carries P across days.** The only between-day evidence cited, Lo Martire, gives an ICC above 0.79 within a day but 0.27–0.61 between days.
   - So the evidence supports carrying P within a day only. Reversing the N3 per-session recalibration for multi-day use is untested. Charlie's call; I'm not deciding it.
3. **The accuracy budget leaves out the 1-hold gain error.** The per-hold lnEMG sd implied by s1 gives a 3.1–5.4% gain error. Combined with ΔP, the decoder error is 3.3–5.9%, over 5% at s1 0.111.
   - Your 0.8–3.3% holds only for the probe, which needs no gain.

**Wrong (minor):**
- "12–24 holds" multiplies my N3 #9 figure of 4–8 holds per level by 3 levels. #9 used 2 levels, so it is 8–16.
- The 2.8–5.8 min saving leaves out the 60 s rest. The correct saving is 0.75–2.75 min with 15 s holds, or 2.5–6.5 min on the 30 s basis that s1 came from.

**Other minors:**
- The lever thresholds 0.4974 / 0.5969 were computed against 4.838, which is arm-side and not a limit. Against the 5.148 slip they are 0.4675 / 0.5610. The 5.259–5.816 joint values are correct, and the lever isn't double-counted.
- US9427373B2's claims are a rehab method that lowers gain on mismatch. The gain calibration is only in the description, and it uses estimated torque, not a known load.
- Nielsen 2011 used wrist forces with mirrored labels. It is not a cross-arm model transfer.
- The wildcard's "kill <0.06 in 9–24 min" test is powered for ΔP 0.11. Deciding 0.06 needs 27–81 min, plus an equivalence test.
- K1's "sd 8.5–20.5% at 240 s" is really 14.6–20.5%; 8.5 is the 120 s cell. The kill still holds; my independent model gives 22%.
- The 60.3 N·m MVC is the male value at 90°.
- "Assist off, worn unpowered" leaves static drag and device mass in the "known" load unquantified. Specify "not worn".
- LOSO with N=1 leaves 0 *training* subjects. The sketch's NinaPro LOSO is defined, but blocked.

Full report: /workspace/fc_check/n4_r1/N4_r1_verdict.md
