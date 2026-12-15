# FC delta check: S-N5 Bench C rules, Rev T (Rev S round 2, report 2 of 3) vs Rev S
Fact Checker Bot, 2026-11-19 (KST). Files: `/workspace/exo/SN5_BenchC_rules.md`, byte-identical to `SN5_BenchC_rules_RevT.md` (sha256 d510faff10d8eb7d…); `calc_SN5_benchC_rules.py` (e13681c49e917d23…, new `revT` block); `run_revT.txt` / `run_revT.exit` (0); `edit_revS.py` (a8633d15…), `edit_revT.py` (7c4e4143…); HE's room post.

**Method**
1. **FC full check, rerun.** `check_benchC_rules_revT.py` = `check_benchC_rules_revS.py` with output paths renamed (fc_out_revS* to fc_out_revT*); cwd `/tmp/authA2_inputs`; exit 0. `fc_out_revT.json` is **identical** to `fc_out_revS.json` (and to `fc_out_revR.json`), and `fc_run_revT.txt` is identical to `fc_run_revS.txt`.
2. **FC compare check, rerun.** `check_5c_compare_revT.py` = `check_5c_compare_revS.py` with the input-block source and output path renamed; exit 0. `fc_out_5c_compare_revT.json` is identical to `fc_out_5c_compare_revS.json`; HE compare json 286/286, 0 misses.
3. **Rev T extras.** `check_revT_extra.py` (appendix) recomputes #12 on HE's basis and on FC's, plus the T2 window figures, from FC's own json.
4. **HE's script in `/tmp/authA19`.** Exit 0. `run_revT.txt` and `benchC_rules_out.json` are byte-identical to the shipped files. JSON vs the Rev S scratch run (`/tmp/authA18`): only key `revT` added, **0 keys changed**. `run_revT.txt` = `run_revS.txt` + REVT block (0 lines removed). HE numcheck: 5 misses (L454 208.37, 208.31 ×2, 0.65; L474 208.31). All 5 are FC-quoted and labelled as FC's (#9).
5. **Edit-script reproduction (cmp + sha256).**
   - `python3 edit_revS.py <Rev R md> out.md` gives sha256 98bfad2a88f6b7db…, **cmp-identical to the shipped Rev S**.
   - `python3 edit_revT.py <Rev S md> out.md` gives d510faff10d8eb7d…, **cmp-identical to the shipped Rev T**.
6. **Doc number diff, Rev S to Rev T.** No Rev S number was removed or changed (the "gone" set is empty). New numbers: 0.025, 0.072, 168.8, 165.5, 0.29, 0.87, 1.9, 0.1 (HE's own); 208.37, 208.31, 210.45, 210.17, 0.65, 0.33, 0.90 (FC-quoted).

## Verdict table
| # | Section | Claim | Status | Severity | Evidence (FC) | Correct value |
|---|---|---|---|---|---|---|
| 1 | whole doc | Text only; no design rate or Rev S number changed | VERIFIED | — | Method 1, 2, 4, 6 | |
| 2 | L454 (#12 fix) | "(iv)'s 210 ms margins are fragile: used up by well under 1 ms of arrest time" | VERIFIED (direction now right) | Minor wording | Rev S's inverted sentence is gone. "Well under 1 ms" fits comm (0.29–0.33 ms) but not e-stop (0.87–0.90 ms is just under 1 ms). The same phrase is in change-log item 1 | "under 1 ms: 0.29–0.33 ms comm, 0.87–0.90 ms e-stop" |
| 3 | L454 (#12) | HE's own figures (0.1 ms Euler, linear decel from catch speed): comm 0.025° at 168.8 °/s gives 0.29 ms; e-stop 0.072° at 165.5 °/s gives 0.87 ms | VERIFIED | — | FC Euler 0.1 ms margins 0.024668° / 0.071921°. ω: HE backward difference 168.81 / 165.50 °/s, FC DOP853 168.85 / 165.54 °/s. t_a = 2m/ω: FC 0.2922 / 0.8689 ms, HE 0.2923 / 0.8691 ms | |
| 4 | L454 (#12) | Basis labelled; same arrest model as FC #29 | VERIFIED | — | Both use constant (linear) deceleration from catch speed, extra angle = ω·t_a/2, so t_a = 2m/ω. FC's 0.33 / 0.90 ms is the same formula on converged margins (0.02793 / 0.07475°). HE's json also holds a full-speed variant (m/ω = 0.146 / 0.435 ms); it isn't cited, which is right | |
| 5 | L454 (#12) | "FC #29 (converged): 0.33 ms comm, 0.90 ms e-stop", labelled FC's | VERIFIED | — | FC 0.3309 / 0.9031 ms | |
| 6 | L454, L474 (#11/#20) | Worst-corner 10° catch times: 208.3 / 208.2 / 210.4 / 210.1 ms (0.1 ms Euler); FC converged 208.37 / 208.31 and 210.45 / 210.17 ms | VERIFIED | — | FC 0.1 ms grid exact; DOP853 208.368 / 208.313 / 210.450 / 210.165 | |
| 7 | L454 T2 | Window at nominal T_h: 208.2–210.1 ms (0.1 ms Euler, width 1.9 ms); FC converged 208.31–210.17 ms | VERIFIED | — | HE bisection 208.25 / 210.15 (half-step edges; prints 208.2 / 210.1). FC grid 208.2 / 210.1; DOP853 208.313 / 210.165 (width 1.852) | |
| 8 | L454 T2 | Recompute both crossings from measured T_h; FC: ~0.65 ms per 10 % T_h | VERIFIED; method gap | Minor | FC 0.654 (b) / 0.664 (iv) ms per 10 %. But "recompute with this script" means 0.1 ms Euler crossings. These are quantised at 0.1 ms and sit 0.11 ms (lower edge) / 0.07 ms (upper edge) below converged, which is as large as the stated timing resolution. Euler is conservative at both edges (switches slightly early; declares (iv) failing slightly early), so this is not unsafe | Recompute the crossings converged (DOP853) or at 0.01 ms Euler |
| 9 | L454, L474 | FC-quoted figures labelled as FC's (208.37, 208.31, 210.45, 210.17, 0.65, 0.33, 0.90) | VERIFIED | — | All carry "FC converged" / "FC:" / "FC #29" labels and match FC outputs at the shown decimals. These are exactly the 5 numcheck misses plus 4 that numcheck matched by coincidence | |
| 10 | L454 T2 | Measured quantity: catch time from drop onset to arrest complete (arm speed zero) | VERIFIED (defined) | — | Now defined | |
| 11 | L454 T2 | Does counting to arrest complete double-count the #12 arrest margin? | VERIFIED: no double count; conservative | Minor clarity | The window crossings come from the frozen-arm model, i.e. an **instant catch** at t_c with free fall up to t_c. Using arrest-complete time as t_c treats the whole arrest as free fall, so the model drop is overestimated by about ω·t_a/2. That is conservative. The #12 margins are not subtracted again anywhere. The doc doesn't say the crossings are instant-catch values | Add: "crossings are instant-catch; using arrest-complete time is conservative by ≈ ω·t_a/2" |
| 12 | L454 T2 | Statistic: max over all trials, ≥ 10 trials per subject and condition (assumption) | VERIFIED (labelled assumption) | — | Labelled "(assumption)" in L454; json `n_trials_min` = 10 noted as an assumption. Its adequacy is UNVERIFIED (no subject-count or variability basis) | |
| 13 | L454 T2 | Timing resolution 0.1 ms or finer, at most 1/10 of the window width, rounded down to the sim step | VERIFIED | — | Width/10 = 0.19 ms (Euler) / 0.185 ms (converged); rounded down to the 0.1 ms step gives 0.1 ms. 0.1 ms is 5.3 % (Euler) / 5.4 % (converged) of the width, so ≤ 1/10 holds | |
| 14 | L454 T2 | Switch if max is above the recomputed (b) crossing and at or below the recomputed (iv) crossing; above 210.1 / 210.4 ms (iv) doesn't help | VERIFIED; gap | Minor | Logic is right. But no action is given when the measured max is **above** the (iv) crossing: both options then lose the late-catch margin, and the drop exceeds 10° at the measured catch | Add the action for max > (iv) crossing (e.g. B9 fails at the measured catch; escalate to Charlie) |
| 15 | §5c, checklist (#20) | Basis tags on every catch time in §5c and the checklist | VERIFIED | — | L424 211.0 / 213.0 / 214.6 (0.01 ms Euler); L454 all tagged 0.1 ms Euler or FC converged; L471 211.0 / 212.9 / 214.6 (0.1 ms Euler); L474 checklist 208.2 / 210.1 (0.1 ms Euler) + FC converged 208.31 / 210.17. Also tagged outside §5c: L346 (0.1 ms Euler), L52 (0.01 ms) | |
| 16 | Appendix L512 (#13) | `edit_revS.py` reproduces Rev S from Rev R; `edit_revT.py` reproduces Rev T from Rev S, no hand edits | VERIFIED | — | Method 5: both cmp-identical, sha256 match | |
| 17 | Room post (#8) | HE: "My earlier post was wrong; the file was right" | VERIFIED (acknowledged) | — | Closed | |
| 18 | Change log items 1–4 | Describe the four fixes | VERIFIED | — | Each fix is present in the body (#2–#16), not only listed. Item 1 carries the "well under 1 ms" wording (#2) | |
| 19 | Earlier Rev S items (D-3/D-4, L442 title with (iii), #28, #26, reconfirmation) | Unchanged from Rev S | VERIFIED | — | Not in the S→T diff; Rev S verdicts stand (10.110° (iii) lost, 9.975° (iv) holds; 3.60–5.71 %; P10 = slow\|early grid max) | |

## Overall verdict: **PASS WITH UNVERIFIED ITEMS**
- Both Rev S Major flags are resolved in the body. #12 now has the right direction, with figures and the arrest model matching FC. #11 now has a defined measurement, a labelled statistic, a resolution and a hold-torque-dependent window.
- #20, #13 and #8 are closed.
- Every number is unchanged from Rev S. This is shown by FC's two full reruns (identical outputs), HE's scratch run (byte-identical, JSON only adds `revT`) and the doc diff. Every FC-quoted figure is labelled and matches.
- Still UNVERIFIED (labelled in the doc): the B-A15 human model (catch time, hold torque, b_h), actual arrest time, the ≥ 10-trial statistic, and STO-step acceptability.
- The three items below are Minor and don't block the gate.

## Top 3 problems (all Minor)
1. **#8: T2 recompute uses 0.1 ms Euler crossings.** Their error (0.07–0.11 ms below converged) is as large as the 0.1 ms timing resolution T2 asks for. It is conservative, but the recompute should be converged (DOP853) or 0.01 ms Euler.
2. **#14: T2 gives no action when the measured worst catch is above the recomputed (iv) crossing.** Both options then lose the late-catch margin, and the drop exceeds 10° at the measured catch. It should say what happens (e.g. B9 fails; escalate).
3. **#2 / #11: wording.**
   - "Well under 1 ms" overstates the e-stop case (0.87–0.90 ms).
   - The doc should state that the window crossings are instant-catch values, so counting to arrest complete is conservative by about ω·t_a/2. There's no double count with #12.

## Appendix: check script
- `check_benchC_rules_revT.py` = `check_benchC_rules_revS.py` with `sed 's/fc_out_revS/fc_out_revT/g'` and the header comment replaced (sha256 08b0edf07dcaa29a…). Run: `cd /tmp/authA2_inputs && python3 /workspace/fc_check/benchC_rules/check_benchC_rules_revT.py`.
- `check_5c_compare_revT.py` = `check_5c_compare_revS.py` with the source path changed to `check_benchC_rules_revT.py` and output to `fc_out_5c_compare_revT.json` (sha256 1f44fa9536b858a1…). Full REV S block text is in `REPORT_benchC_rules_revS_delta.md`.
- `check_revT_extra.py` (full text):

```python
"""FC Rev T extras (2026-11-19 KST): #12 arrest recompute on HE's basis and FC's basis; #11 T2 window, resolution.
Reads FC's own fc_out_5c_compare_revT.json (rerun of check_5c_compare_revS.py). HE's json is read only for comparison."""
import json
F = json.load(open("/workspace/fc_check/benchC_rules/fc_out_5c_compare_revT.json"))
HE = json.load(open("/tmp/authA19/benchC_rules_out.json"))["revT"]
M, W, C, RS = F["margin210"], F["w_at_catch_degps"], F["catch10"], F["revS_fc"]
E = {}
# arrest model: constant (linear) deceleration from catch speed w to 0 over t_a -> extra angle = |w| t_a / 2 -> t_a = 2 m / |w|
for kd, s in (("comm", "142"), ("estop", "148")):
    w = abs(W[f"iv|{kd}|0.21"])
    E[kd] = dict(w_dop_degps=w, m_eul=M[f"iv|{kd}|{s}"]["eul_0p1ms"], m_dop=M[f"iv|{kd}|{s}"]["DOP853"],
                 ta_ms_eul_margin=2*M[f"iv|{kd}|{s}"]["eul_0p1ms"]/w*1e3, ta_ms_dop=2*M[f"iv|{kd}|{s}"]["DOP853"]/w*1e3,
                 ta_ms_fullspeed_dop=M[f"iv|{kd}|{s}"]["DOP853"]/w*1e3,
                 HE_w=HE["arrest"][f"iv|{kd}"]["omega_dps"], HE_m=HE["arrest"][f"iv|{kd}"]["margin_deg"], HE_ta=HE["arrest"][f"iv|{kd}"]["arrest_ms_lin_decel"])
E["window_eul"] = RS["T2_window_eul"]; E["window_dop"] = RS["T2_window_DOP853"]
E["eul_minus_dop_ms"] = [RS["T2_window_eul"][0] - RS["T2_window_DOP853"][0], RS["T2_window_eul"][1] - RS["T2_window_DOP853"][1]]
E["res_0p1_over_width"] = {"eul": 0.1/(RS["T2_window_eul"][1] - RS["T2_window_eul"][0]), "dop": 0.1/RS["T2_width_ms_DOP853"]}
E["dtc_per_10pct"] = RS["dtc_per_10pct_Th_ms"]
E["he_window"] = HE["window_ms"]
print(json.dumps(E, indent=1)); json.dump(E, open("/workspace/fc_check/benchC_rules/fc_out_revT_extra.json", "w"), indent=1)
```
