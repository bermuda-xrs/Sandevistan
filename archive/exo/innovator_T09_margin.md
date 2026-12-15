# Innovator: T09 margin options (S-N5, Bench Rev C rules, Rev G inputs), 2026-11-15
Script: `/workspace/inn/t09_margin.py` (my own model, rebuilt from `calc_SN5.py` / `fault2` in `calc_SN5_benchC_rules.py`). Validation: it reproduces HE's B9 e-stop rate limit, 48.896 vs 48.90 N·m/s, and the 0.274 ms T09 baseline margin. Everything below is model output; the human model is HE's (b_h = 0, constant hold torque, catch at t_react = 200 ms) and is UNVERIFIED.

## The leverage
B9 is bound by the **e-stop** path (ramp starts at t = 0). T09 is bound by the **EMG-loss** path (ramp starts after t_det = 50 ms). One shared rate_dn serves both. At rate 40 the e-stop drop is 8.74°, while the EMG-loss drop is only 3.86° (3.87° from the 6.304 clamp start). The EMG path has about 6° of unused drop budget. The T09-vs-B9 conflict comes from forcing one number to serve two fault cases.

## Option 1: Separate ramp rate per fault path (main recommendation)
- Mechanism: e-stop and comm-loss paths keep rate_dn ≤ 48.90 N·m/s (B9 unchanged). EMG-loss path gets its own rate_dn_emg.
- Limit from B9 on the EMG path: drop ≤ 10° up to 220 N·m/s (clamp start); the assist start doesn't bind.
- Margin: t_off = t_det + (6.304 − 0.5/1.5862)/r.
  - r = 60: t_off = 149.82 ms, margin **50.2 ms**, EMG drop 5.65°.
  - r = 80: t_off = 124.86 ms, margin 75.1 ms, drop 6.91°.
- Robust at r = 60: t_det +20% → 40.2 ms; rate −10% → 39.1 ms; T_resid −50% → 47.6 ms; +1 ms tick → 49.2 ms. No 5% flips.
- Cost: one more firmware parameter and a per-fault test (T09 at the EMG rate, B9 run per path). No hardware, current limit unchanged, force-only.
- What makes it wrong: if rate_dn is a single safety-rated value for a separate reason (one SS1 profile per safety function), or if the user's catch is slower than 200 ms. If nobody catches by 250 ms, the r = 60 EMG drop is 12.25°. But today's e-stop at r = 40 is already 15.78° at 250 ms, so this doesn't add new risk past what B9 already accepts.
- Prior art: graded, per-fault stop responses are standard practice (IEC 60204-1 stop categories; SS1 deceleration "within set limits", [IFA Report 7/2013e](https://dguv.de/medien/ifa/en/pub/rep/pdf/reports2013/ifar0713e/rep0713engl.pdf)). The mechanism isn't new. What's new is the finding that this project's B9 binds only on the e-stop path.

## Option 2: Provisional ramp at the first suspect sample (changes what the detector gates)
- Mechanism: start a gentle ramp (r_a) on the first suspect EMG sample (1 ms tick). The 50 ms detector then confirms loss (switch to the full rate) or cancels (restore torque at rate_up).
- Margin:
  - r_a = 10 then 40: t_off = 187.5 ms, margin **12.5 ms**, drop 5.16°. A false alarm dips torque 0.49 N·m, which is under the 0.5 N·m transparency target.
  - r_a = 20 then 40: margin 24.7 ms, drop 6.44°, false-alarm dip 0.98 N·m.
  - Stacked with Option 1 (r_a = 10 then 60): margin 58.3 ms, drop 6.83°.
- Cost: false-alarm torque dips on EMG artifacts. Their rate is unknown.
- What makes it wrong: if "suspect sample" fires often in normal use (motion artifact, saturation spikes). Then users feel frequent ~0.5 N·m dips. Needs a measured false-trigger rate.

## Wildcard (shaky): Concave ramp (slow then fast)
- Mechanism: T = T0 − c·s² until a slope cap. This back-loads the torque deficit.
- c = 400, cap 100: margin 27.6 ms, drop@200 2.86°.
- Why it's shaky: it passes B9 by putting the fall right before the 200 ms catch. Arm speed at 200 ms is 72 deg/s. If nobody catches by 250 ms, drop is 7.8° (9.7° at c = 600). It also needs peak slopes above the 48.9 rule, which is the same gaming problem CP flagged for k. Don't rely on it without a real reaction-time distribution.

## Killed
- Faster single rate_dn: breaks B9 (≥ 50.03 vs 48.90 limit). Banned by the brief.
- Provisional ramp at full 40 from onset, alone: 49 ms margin but 2.0 N·m false-alarm dips. Kept only as the r_a = 10–20 version.
- Provisional ramp at 20–30 alone: T09 fails (−100 to −0.6 ms).
- Exponential decay: front-loads the deficit, so it's worse for B9 at the same t_off. Dominated.

## Banned list (obvious answers)
Shorter t_det; faster single ramp; higher T_resid; lower clamp (costs assist); faster loop; choose a k that passes; add a brake.

## One assumption that would kill Option 1, and the cheapest test
That the EMG-loss path can have its own rate under the safety case. Check: does the safety concept define one stop function per trigger, or one shared SS1 profile? It's a document read, not a test. Second: rerun HE's `fault2` with kind="emg" at r = 60 and 80 and confirm the drops of 5.65° and 6.91°.
