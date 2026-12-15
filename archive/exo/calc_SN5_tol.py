"""Upstream (Rev B) clutch and joint pair at custom 5% vs SDP-SI stock 50/480 tolerance. Rev B1 params."""
import calc_SN5 as S
t_stock = 50/480
for tc in (0.05, t_stock):
    P = dict(S.P); P["cl_tol"] = tc
    R = S.compute(P)
    print("up", round(tc,4), "Ts_max", R["Ts_max"], "fwd_min_j", R["cl_fwd_min_j"], "need", R["As_need"],
          "margin", R["cl_fwd_margin"], "tol_req", R["cl_tol_req"], "pass", R["cl_fwd_min_j"] >= R["As_need"])
