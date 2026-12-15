# FC report: SN5 Bench C rules, Rev H (delta confirm of the revG-delta minor fixes)

**Checked:** `/workspace/exo/SN5_BenchC_rules.md` (Rev H) against `_RevG.md`; `calc_SN5_benchC_rules.py` against `_revG_bak.py`; `benchC_rules_out.json` (`revH`); `run_revH.txt`. Date 2026-11-15 (KST).

**Method:**
1. I reran my full check, `check_benchC_rules_revH.py` (a copy of the revG script), with the current inputs. Its output is identical to my revG run.
2. I ran the author's script in a scratch copy (`/tmp/authA6`). The JSON is identical to the shipped file and the log is identical to `run_revH.txt`.
3. Compared with the Rev G output, the only new JSON block is `revH`; blocks `revB`–`revG` are unchanged.
4. The script diff adds only the Rev H block.

## Overall: **PASS WITH UNVERIFIED ITEMS**

Fixes 1 and 2 are correct. Fix 3 is misapplied, which is cosmetic.

| # | Fix | Status | Evidence |
|---|---|---|---|
| 1 | §5 #3 and §6 B8: margin below one 1 ms loop tick; flip points t_det +0.55 %, rate_dn −0.18 %, T_resid −3.5 %; ±5 % on any one flips T09 | VERIFIED | Author / FC: +0.5476 / +0.5476 %, −0.1825 / −0.1825 %, −3.474 / −3.475 %. A ±5 % change flips all three in both runs. Tick/margin = 3.65× (my "3.7×" rounded); the doc only says "less than one 1 ms tick" |
| 2 | §5 #6 reframed as a double fault only: 12.53 / 13.16 N·m arm at k_hi; single fault ≤ 10.0, ≤ 9.70 with E working | VERIFIED | Author / FC: 12.5295 / 12.5295, 13.1559 / 13.1559, 10.000 / 10.000, 9.6967 / 9.6967 |
| 3 | B-A12 full stop | **Not applied as intended** (cosmetic) | The full stop was added at the end of the "If wrong" column. The typo it was meant to fix is still there in the "Why" column: "…no source Valid only with drive bus…". It should read "no source. Valid only…" |
| 4 | Nothing else changed | VERIFIED, with one trivial unlisted slip | The 9 diff hunks are: header and change log; earlier-change-log reference; script reference; B-A12; §5 #3; §5 #6; §6 T09 test line; appendix reference. The script-reference line now says "Rev A–F kept as … `_RevG.md`"; it should be "A–G" (cosmetic). No design numbers changed |

## Fixes (cosmetic only)
1. B-A12, "Why" column: change "no source Valid only" to "no source. Valid only".
2. Script reference line: change "Rev A–F kept as … `_RevG.md`" to "Rev A–G".

## Unverified items
Unchanged from the revG delta report (`REPORT_benchC_rules_revG_delta.md`, "Remaining UNVERIFIED items"). The top one is still the T09 bench measurement at k 1.5862 from the 6.304 clamp, with 0.274 ms margin, below one loop tick.

## Appendix: author vs FC diff (`diff_revH.txt`)
```
flip t_det %     author 0.547590  FC 0.547646  diff -5.67e-05
flip rate_dn %   author -0.182530  FC -0.182549  diff 1.89e-05
flip T_resid %   author -3.474411  FC -3.474771  diff 3.60e-04
tick/margin      author 3.652369  FC 3.651991  diff 3.78e-04
dbl fault arm    author 12.529452  FC 12.529455  diff -2.37e-06
dbl fault sep    author 13.155925  FC 13.155928  diff -2.49e-06
single prim ok   author 10.000000  FC 10.000000  diff 0.00e+00
single E ok      author 9.696684  FC 9.696684  diff 0.00e+00
flip_5pct author: {"t_det_up": true, "rate_dn_dn": true, "T_resid_dn": true}
FC T09_sens: {"t_detx0.95": true, "t_detx1.05": false, "T_residx0.95": false, "T_residx1.05": true, "rate_dnx0.95": false, "rate_dnx1.05": true, "clampx0.95": true, "clampx1.05": false}
```
Full FC script: `check_benchC_rules_revH.py` (identical to `check_benchC_rules_revG.py` apart from the output filename; full text in REPORT_benchC_rules_revG_delta.md Appendix B).
