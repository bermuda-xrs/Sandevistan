# FC delta check: S-N5 Bench C rules, Rev L
Fact Checker, 2026-11-15 (KST). Files checked: /workspace/exo/SN5_BenchC_rules.md (identical to _RevL.md), run_revL.txt, benchC_rules_out.json O["revL"].

## Verdict: **PASS WITH UNVERIFIED ITEMS**
No WRONG or UNSAFE items. Two MINOR housekeeping notes; neither changes a number or a conclusion.

## Method (in order)
1. My own full check: check_benchC_rules_revL.py = the Rev K script (check_benchC_rules_revK.py + check_revK_extra.py items) plus a REV L DELTA block (pint/scipy DOP853, rtol 1e-10, tight run 1e-12 / max_step 1e-5). Run with cwd /tmp/authA2_inputs. Output in fc_run_revL.txt and fc_out_revL.json (key revL_fc). All earlier FC values reproduce unchanged.
2. HE's script rerun in /tmp/authA10. **JSON byte-identical** to the shipped benchC_rules_out.json. The log matches except for one extra trailing line "EXIT 0" in the shipped run_revL.txt (see M1). The only JSON change from Rev K is the added /revL block.
3. Diffed RevK.md against RevL.md (diff_revL.txt, 33 changed lines) and the revK JSON against revL. Every text change maps to change-log items 1–5. No other text changed, and no Rev K number changed.

## Verdict table
| # | Item | Doc (Rev L) | FC (DOP853) | HE JSON | Verdict |
|---|---|---|---|---|---|
| 1a | C at k 1.182 on the clamp basis, with E: one rate, STO on all triggers | <= 36.79 | 36.788 (min of e-stop / comm+STO / EMG+STO) | 36.786 | OK |
| 1b | C+A: e-stop | <= 36.79 | 36.788 | 36.786 | OK |
| 1c | C+A: comm with STO | <= 38.69 | 38.690 | 38.688 | OK |
| 1d | C+A: EMG window | 39.21–121.7 | T09 min 39.209 (worst k in [k_lo, 1.182]); B9 max 121.661 (121.661 with STO) | 39.209 / 121.661 | OK |
| 1e | Comm without STO (new) | 29.85 to 38.88 | lower end = T09 bound (start − 0.5/k)/0.197 s, worst k = 29.855; upper end = B9 = 38.878 | 29.855 / 38.878 | OK. Both ends are the right quantities. |
| 1f | C row and Combinations paragraph consistent | — | Same numbers and the same "assist-only for one rate 40 with no STO" wording in both places | — | OK |
| 2 | G required spec, plus the case where torque is clamped using the nominal Kt | actual <= 5.403 at +5 %; nominal-Kt clamp 5.673 (8.999 arm), drops 10.09 / 10.00 / 10.22° | 5.6730 / 8.9987; 10.092 / 10.001 / 10.223 | 5.67299; 10.0922 / 10.0011 / 10.2227 | OK |
| 3a | Primary slip cap: start / arm torque | 5.690 (9.025 arm) | 9.0256 arm at 5.690 | 5.689596 / 9.025 | OK |
| 3b | B drops with the slip cap | 10.10 / 10.00 / 10.24° | 10.098 / 9.99987 / 10.236 | 10.0979 / 10.0011 / 10.2357 | OK |
| 3c | D drops with the slip cap | 11.38 / 11.41° | 11.378 / 11.408 | 11.3774 / 11.4068 | OK |
| 3d | D EMG passes up to | 73.65 | 73.643 at start 5.690 (tight 73.643); **73.647 at the exact 5.689596** | 73.647 (start 5.689596) | OK. See M3: the gap comes from the start value, not from the integrator. |
| 3e | A/E ceilings with the slip cap | 26.32 / 27.68 | 26.319 / 27.680 | 26.315 / 27.676 | OK |
| 4 | "3 rates to set and test" con | A, B, D | Present in the Against column of rows A, B and D (3 hits) | — | OK |
| 5 | Previously unlogged Rev K edits | logged as item 5 | A's "3 rates" con and "drive limit working" on the Deliv basis row are now both logged | — | OK |
| 6 | Nothing else changed | — | Diff shows only items 1–5, the title, the earlier-logs reference, the script range (Rev I–L), and the appendix line | — | OK (except M2) |
| 7 | Neutral text, no pick on D-2 | — | No recommendation language. D-2 is still Charlie's decision. D-1 is stated per the doc/Seren. | — | OK |

Sensitivity (FC only, not in the doc): the clamp-basis ceilings at the cap rise as k falls (k 1.15: e-stop 38.02, comm+STO 39.99, EMG 131.2; k 1.0: 44.88 / 47.33 / 220.1). So quoting the ceilings at the fitted k_hi 1.182 is the conservative end, provided the fit holds k <= 1.182. The C-combination checklist line ("rates at the fitted k_hi") covers this.

## Minor notes (no fix needed for PASS)
- **M1** The shipped run_revL.txt ends with an extra "EXIT 0" line, which the script itself doesn't print. So the log is not byte-identical to a rerun, but the JSON is. Optional fix: regenerate the log without the runner trailer, or note it.
- **M2** numcheck_benchC.py (new, 22:23) is named on the appendix line but isn't in the change log. I ran it read-only: RevL.md against the JSON gives "0 misses". It is a weak check, though. It only tests that each decimal in the md equals some JSON value or script literal at the shown precision. It doesn't check that the value is the *right* one. Optional fix: add one change-log line.
- **M3** The note says start "5.690", but the 73.65 is computed at the unrounded slip maximum, 5.689596. At exactly 5.690 the value is 73.643, which rounds to 73.64. Either value is fine. Optional fix: write "5.6896", or "73.64 (at 5.690)".

## Unverified items (carried over from Rev K, unchanged)
- B-A15 human drop model and the 200 ms catch reaction time: **UNVERIFIED**, with no primary source for this population/task.
- §2c end stops (cap k_hi 1.182 depends on the fitting offset envelope e being held): **UNVERIFIED** until measured.
- E chain timing (STO at 150 ms, P6/P8): **UNVERIFIED**.
- The ±2 % specs and ±5 % torque-constant tolerance are taken from the datasheet. They are not measured.
- x_act, and the 70 N forearm value: synthetic or cited, not measured.
- T09 margin of 0.274 ms at rate 40: too thin to count as verified without bench timing.

## Fixes
None required. M1–M3 are optional cleanups.

## Files
- Report: /workspace/fc_check/benchC_rules/REPORT_benchC_rules_revL_delta.md
- FC script: check_benchC_rules_revL.py, plus check_revL_slipsens.py (start-value sensitivity for 3d)
- FC output: fc_run_revL.txt, fc_out_revL.json
- md diff: diff_revL.txt
- HE rerun: /tmp/authA10

## Appendix A: Rev L delta block of check_benchC_rules_revL.py
(The full script is the Rev K script plus this block. Run with python3, cwd /tmp/authA2_inputs. It takes about 15 minutes.)
```python
# =====================================================================================
# REV L DELTA (FC, 2026-11-15): C at the 2c cap with A/E (EMG ceiling, comm T09 min), G arm torque, slip-cap D EMG
# =====================================================================================
L = {}
for kk in (kc_, 1.15, 1.10, 1.0):
    Tc = min(clamp, capB, 10/kk)
    L[f"cap_clamp_k{kk:.4f}"] = dict(emg=rmax_T0("emg", kk, Tc), emg_sto=rmax_T0("emg", kk, Tc, sto=0.15),
                                    estop=rmax_T0("estop", kk, Tc), comm=rmax_T0("comm", kk, Tc), comm_sto=rmax_T0("comm", kk, Tc, sto=0.15))
ksC = np.linspace(klo, kc_, 2001)
L["cap_T09_rmin_comm_worstk"] = max((min(clamp, capB, 10/k) - 0.5/k)/0.197 for k in ksC)
L["cap_T09_rmin_emg_worstk"] = max((min(clamp, capB, 10/k) - 0.5/k)/0.150 for k in ksC)
L["cap_E_single_rate"] = min(L[f"cap_clamp_k{kc_:.4f}"][x] for x in ("estop", "comm_sto", "emg_sto"))
L["G_nomKt_actual"] = T_del*1.05; L["G_nomKt_arm_khi"] = T_del*1.05*khi
L["slip_arm_khi"] = 5.690*khi
L["D_slip_emg_rmax"] = rmax_T0("emg", khi, 5.690)
L["D_slip_emg_rmax_tight"] = brentq(lambda r: drop_T0("emg", r, khi, 5.690, rtol=1e-12, mstep=1e-5) - 10, 60, 90, xtol=1e-6)
L["AE_slip_rmax"] = {"estop": rmax_T0("estop", khi, 5.690), "comm_sto": rmax_T0("comm", khi, 5.690, sto=0.15)}
O["revL_fc"] = L
json.dump(O, open("/workspace/fc_check/benchC_rules/fc_out_revL.json", "w"), indent=1, default=lambda o: float(o) if hasattr(o, "__float__") else str(o))
print("REVL", json.dumps(L, indent=1, default=lambda o: float(o) if hasattr(o, "__float__") else str(o)))
```

## Appendix B: check_revL_slipsens.py (D EMG at start 5.690 vs 5.689596)
```python
import math
from scipy.integrate import solve_ivp
from scipy.optimize import brentq
J9=0.333137; Gm=1.050008*9.80665; khi=1.58623; td=0.050
def drop(rd,T0):
    Th=Gm-khi*T0
    Tf=lambda t: T0 if t<td else max(T0-rd*(t-td),0.0)
    s=solve_ivp(lambda t,y:[y[1],(khi*Tf(t)+Th-Gm*math.sin(y[0]))/J9],(0,0.2),[math.pi/2,0],method="DOP853",rtol=1e-10,atol=1e-12,max_step=1e-4)
    return math.degrees(math.pi/2-s.y[0,-1])
for T0 in (5.690,5.689596):
    print(T0, brentq(lambda r: drop(r,T0)-10,60,90,xtol=1e-6))
```
Output: 5.690 -> 73.6432; 5.689596 -> 73.6468.
