# S-N5 Limiter placement vs new Rules A/B — Bench Rev C (rules check), Rev A, 2026-11-15
Change log: Rule A (shoulder-load budget) replaces 1.5 kg arm mass budget; Rule B (70 N x cuff distance, <= 10 N*m) replaces 8 N*m. All numbers from calc_SN5_benchC_rules.py (imports calc_revC, calc_SN5). Output: benchC_rules_out.json.

## 0. Assumptions
| ID | Value | Why | If wrong (sweep) |
|---|---|---|---|
| B-A1 | L_ua = 0.326 m | Researchy reference (H 1.75 m) | Swept 0.30/0.326/0.344: upstream magnet PASS all; joint cases FAIL except noted below |
| B-A2 | Actuator CG x_act = 0.10 m proximal of elbow | Motor+planetary on upper-arm frame | Swept 0–0.20 m: joint magnet 1.0 kg flips to PASS only at x_act >= 0.15 (L_ua 0.30) or 0.20 (L_ua 0.326), Rev C actuator |
| B-A3 | Behrens 70 N humerus blunt-pinch value applied at forearm cuff | Seren: conservative | Body-region value for forearm must be verified |
| B-A4 | Force point = carriage pivot, can sit at rail_lo 100 mm | Rail window 100–250 mm | At cuff centre 175 mm cap is set by 10 N*m instead |

## 1. Rule A — shoulder-load budget
M_sh_lim = 1.5 kg * g * (L_ua + 0.43*L_fa) = 1.5*9.807*(0.326 + 0.43*0.27) = **6.503 N*m** (ref geometry check: 6.415 N*m, matches Researchy).
M_el_lim = 1.5*g*0.43*L_fa = **1.708 N*m**.
Lever: upper-arm item at d proximal → (L_ua − d); forearm item at d distal → (L_ua + d). Elbow moment = forearm items only. Elbow-joint mass → L_ua only.
Base (all items except actuator + limiter): 0.928 kg, M_sh 2.964 N*m, M_el 0.494 N*m.

| Limiter (position) | Act 0.27 kg (Rev C alloc) mass / M_sh / margin | Act 0.485 kg (ref) | Act 0.621 kg (ref) | Result |
|---|---|---|---|---|
| Magnet upstream 0.32 kg (x_act) | 1.518 kg / 4.272 / +2.231 | 1.733 / 4.748 / +1.755 | 1.869 / 5.05 / +1.453 | PASS |
| Magnet upstream 0.48 kg (x_act) | 1.678 / 4.627 / +1.877 | 1.893 / 5.103 / +1.40 | 2.029 / 5.404 / +1.099 | PASS |
| Magnet at joint 1.0 kg (elbow) | 2.198 / 6.76 / −0.256 | 2.413 / 7.236 / −0.733 | 2.549 / 7.538 / −1.034 | FAIL |
| Magnet at joint 2.5 kg (elbow) | 3.698 / 11.555 / −5.052 | 3.913 / 12.032 / −5.528 | 4.049 / 12.333 / −5.83 | FAIL |
| Spring-wrap pair 2.136 kg (elbow) | 3.334 / 10.391 / −3.888 | 3.549 / 10.868 / −4.365 | 3.685 / 11.169 / −4.666 | FAIL |
Elbow moment 0.494 N*m in all cases vs 1.708 → PASS (limiters sit on upper arm or at the joint).
Max limiter mass under Rule A: upstream 1.327 / 1.112 / 0.976 kg; at joint 0.920 / 0.771 / 0.676 kg (act 0.27 / 0.485 / 0.621).

## 2. Rule B — torque cap
T_arm_cap = min(70 N * s, 10 N*m).
- s = 175 mm (cuff centre): 12.25 → **10 N*m**. Chain unchanged: cap 7.899, T_cl_lim 6.304 N*m, Ts 1.0837–1.1978 N*m. need 4.838 → PASS.
- s = 100 mm (carriage at rail_lo, worst): **7.0 N*m**. cap 5.529, T_cl_lim 4.413 N*m < need 4.838 → assist FAIL (limiter would slip in normal use). Ts 0.7586–0.8385 N*m.
- s = 250 mm: 17.5 → 10 N*m.
- Shortest s where 70 N still covers need: s = need*k100/70 = 0.1096 m; with ±5 % current tol, 0.1212 m. → Required spec: force point (carriage pivot) >= 122 mm from elbow, i.e. raise rail_lo from 100 to >= 122 mm, or keep 100 mm and accept assist < need. k100 used for all s (must verify k(s)).

## 3. Seized-limiter backup
Drive-only back-drive Tj_bd_max 6.319 N*m (single limit I_lim 1.6049 A) > 6.304 (nom) and > 4.413 (worst) → exceeds bound. Arm side: 10.02 N*m at k100 (> 10 hard), 8.0 at k_ratio.
Single symmetric limit holding the bound: 1.6011 A (nom) / 1.1208 A (worst) → forward min 3.901 / 2.731 N*m < need 4.838 → FAIL.
Split limits (forward ≠ back-drive), forward joint torque = 2.565 N*m/A * I:
| Reading | Forward I window (need … bound, ±5 %) | Feasible |
|---|---|---|
| Nominal (bound 6.304) | 1.985 … 2.341 A; back-drive limit <= 1.601 A | YES |
| Worst (bound 4.413) | 1.985 … 1.639 A | NO (bound/need 0.912 < 1.105) |
**Verdict:** worst reading → seized-limiter backup (or rail_lo >= 122 mm) required. Nominal reading → backup not needed only if a split hardware current limit in the drive counts as an independent safety channel; otherwise required. Charlie/FC to decide.

## 4. Required specs (no models)
| Item | Required spec | Confidence |
|---|---|---|
| Limiter | Upstream of gearbox at actuator; mass <= 1.112 kg (0.485 kg actuator) / <= 0.976 kg (0.621); joint-side mass <= 0.920 kg (Rev C act) | must be verified against datasheet |
| Drive current limit | Hardware, separate forward / back-drive, tol <= ±5 %; nom: fwd 1.985–2.341 A, bd <= 1.601 A | must be verified against datasheet |
| Carriage rail | rail_lo >= 122 mm from elbow (if Rule B at carriage) | computed, k(s) must verify |

## 5. Open risks (by impact)
1. Rule B at 100 mm drops limiter below need (assist FAIL). 2. 70 N is a humerus value, forearm value unverified. 3. Seized-limiter backup vs drive-limit-as-channel undecided. 4. Actuator CG x_act and L_ua assumed. 5. k(s) taken at 100 mm for all s. 6. Bench B5/B8/B9 + seized-limiter test not yet folded in.
Verify checklist: magnet limiter mass, driver current-limit tol and split-limit capability, 70 N forearm applicability, actuator CG, k(s).

## 9. Appendix: calc script
/workspace/exo/calc_SN5_benchC_rules.py (reruns with calc_revC.py, calc_SN5.py).
