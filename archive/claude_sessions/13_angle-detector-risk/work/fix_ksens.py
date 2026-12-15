from pathlib import Path
p=Path('/workspace/sv-angle/scripts/angle_detector_risk.py'); s=p.read_text()
i=s.index('    out["k_sens"] = {'); j=s.index('    # 4. options on the same footing', i)
j=s.rfind('    _log(', i, j)
new='''    dks = (0.0, 1e-6, 1e-5, K_ROUNDED[0] - K_LO_CAP, 1e-4)  # the 4-digit rounding of k_lo is +3.2e-5
    out["k_sens"] = [dict(dk=dk, k=K_LO_CAP + dk, **exact_worst(K_LO_CAP + dk)) for dk in dks]
'''
s=s[:i]+new+s[j:]
old='''    for key, v in r3["k_sens"].items():
        ksens.append(f"| k_lo {key} = {v['k']:.7f} | {v['t10_err_max_ms']:.5f} | {_ok(v['t10_ok'])} |")'''
new='''    for v in r3["k_sens"]:
        ksens.append(f"| k_lo {v['dk']:+.1e} = {v['k']:.7f} | {v['t10_err_max_ms']:.5f} | {_ok(v['t10_ok'])} |")'''
assert old in s; s=s.replace(old,new)
p.write_text(s)
t=Path('/workspace/sv-angle/scripts/angle_detector_risk.template.md'); x=t.read_text()
i=x.index("- **Why round 1's FC run read"); j=x.index("| k | Exact worst crossing error (ms) | Result |", i)
new_b='''- **Why FC's round-1 run read 0.16004 ms at k_lo while round 2's run read 0.15662 ms there (and why the rows differ).** It is not random draws alone. The crossing supremum depends on where k·d and (k−1)·d fall on the count grid, so a change of k of 3·10⁻⁵ can flip a row. FC's round-1 run used the rounded k 0.7345, where the grid supremum is {{r3.exact.k_lo_rounded.t10_err_max_ms|.5f}} ms (FAIL; my MC at 0.7345: {{r3.mc_rounded.k_lo_rounded.t10_err_max_ms|.5f}} ms). Round 2 used the exact k_lo = 0.7344681, where the supremum is {{r3.exact.k_lo.t10_err_max_ms|.5f}} ms (pass; round-2 MC {{r2.budget.k_lo.t10_err_max_ms|.5f}} ms). The 0.16025 ms of round 2 is a different row, k_hi = 1.2655319 (grid supremum {{r3.exact.k_hi.t10_err_max_ms|.5f}} ms). All MC values here are lower bounds of their suprema. The k-sensitivity of the supremum near k_lo (grid {{r3.grids.key|s}}):

'''
x=x[:i]+new_b+x[j:]
old="  Both MC values (0.16004 and 0.16025) are lower bounds of their suprema, and neither is a supremum.\n"
assert old in x; x=x.replace(old,"")
x=x.replace(" over {{r3.grids.key|s}} (sampling phase × joint mount × pivot mount); a grid maximum"," over {{r3.grids.key|s}}; a grid maximum")
old="- The drop-at-200 error is {{r3.exact.k_lo.d200_err_min_deg|.5f}}° at every k ≠ 1"
assert old in x
x=x.replace(old,"- The one-channel exact value here ({{r3.exact.one_channel.t10_err_max_ms|.5f}} ms) uses 128 mount phases; section 3 quotes {{r2.exact.t10_abs_max_ms|.5f}} ms from 1001 mount phases.\n"+old)
t.write_text(x)
