from pathlib import Path
p=Path('/workspace/sv-angle/scripts/angle_detector_risk.py'); s=p.read_text()
old='''    return out


def derive(R) -> None:'''
assert s.count(old)==1
new='''    # 9. stuck-reading misses after the checks at three deceleration limits: the round-2 "just above the clean
    # maximum" value, one grid unit above the larger pool's maximum, and the illustrative 50,000 (appended last)
    lims = (38500.0, 41500.0, A_LIM)
    rows = {}
    for nm, Th, t_hi in (("base_Th30", 30.0, None), ("Th15", 15.0, None), ("Th50", 50.0, None),
                         ("window_tend", 30.0, T_END)):
        tr = trajs[(Th, 0.01)]
        tr2 = Traj(tr.t, tr.d, tr.t_c if t_hi is None else t_hi, tr.peak, tr.t_on, tr.T_h, tr.rebound, tr.t_peak)
        m = measure2(tr2, Chain2(pivot=False, joint=Fault("stuck", t=float("nan"))), rng(), N_SENS, ref=False)
        drop = score_angle(m["peak"])
        rows[nm] = {f"{int(a)}": _rate(~drop & ~(m["motion_bad"] | (m["max_dec"] > a))) for a in lims}
    out["limit_sens"] = dict(limits=list(lims), rows=rows)
    return out


def derive(R) -> None:'''
s=s.replace(old,new)
old='''    r3["n_k_total"] = sw["n"]'''
new='''    r3["n_k_total"] = sw["n"]
    ls = r3["limit_sens"]["rows"]
    for a in ("38500", "41500", "50000"):
        r3["limit_sens"][f"range_{a}"] = [min(v[a]["p"] for v in ls.values()), max(v[a]["p"] for v in ls.values())]'''
assert s.count(old)==1; s=s.replace(old,new)
p.write_text(s)
t=Path('/workspace/sv-angle/scripts/angle_detector_risk.template.md'); x=t.read_text()
old="It is a draw-dependent maximum on a grid of {{r3.clean_one.unit|.2f}} °/s²; larger clean pool (round 3): {{r3_pool_one}}."
new="It is a draw-dependent maximum on a grid of {{r3.clean_one.unit|.2f}} °/s²; larger clean pool (round 3): {{r3_pool_one}}. The larger pool reached {{r3.clean_one.max_dec|.0f}} °/s² ({{r3.clean_one.max_units|.0f}} units), one unit above the round-2 maximum, so {{r3.clean_one.n_over_limit}} clean trials would have been flagged at {{r3.clean_one.limit|.0f}}. **Sensitivity to the limit** (stuck during the drop, one channel, n {{r2.assumptions.n_sens}} per row, rows base / T_h 15 / T_h 50 / freeze window to end of record): after-check misses {{r3.limit_sens.range_38500.0|.1%}}–{{r3.limit_sens.range_38500.1|.1%}} at 38,500; {{r3.limit_sens.range_41500.0|.1%}}–{{r3.limit_sens.range_41500.1|.1%}} at 41,500 (one grid unit above the larger pool's maximum); {{r3.limit_sens.range_50000.0|.1%}}–{{r3.limit_sens.range_50000.1|.1%}} at 50,000. The conclusion does not depend on which of these is used; the exact residual does."
assert x.count(old)==1; x=x.replace(old,new)
old="A maximum over a finite pool is not a bound: another set of draws can reach one grid unit higher (FC's round-2 draws once reached 41,199 °/s² on the one-channel chain, one unit above this script's maximum). The false-INVALID rate at the limit is small but not zero."
new="A maximum over a finite pool is not a bound: another set of draws can reach one grid unit higher (on the one-channel chain a larger pool did reach 41,199 °/s², one unit above the round-2 maximum, as FC's round-2 draws had; section 10.4). The false-INVALID rate at the limit is small but not zero."
assert x.count(old)==1; x=x.replace(old,new)
t.write_text(x)
