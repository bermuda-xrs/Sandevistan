"""S-N5 side calc: joint-mounted spring-wrap pair (Innovator), Rev B1 params. Mass/envelope not computed (no vendor data)."""
import calc_SN5 as S
P, R = S.P, S.R
t = P["cl_tol"]; brk = P["cl_brk"]; need = R["As_need"]; k = P["k_ratio"]; k100 = S.k100_
Tcl = R["T_cl_lim"]                        # same joint bound: min(cap, 10/k100)
O = {}
O["pair_max"] = Tcl; O["u_max"] = Tcl/2
O["u_nom"] = O["u_max"]/((1+t)*brk); O["u_min"] = O["u_nom"]*(1-t)
O["pair_min"] = 2*O["u_min"]; O["fwd_margin"] = O["pair_min"]/need - 1
O["arm"] = Tcl*k; O["arm100"] = Tcl*k100
r = Tcl/(need*brk); O["tol_allow"] = (r-1)/(r+1)
O["one_broken_fwd"] = O["u_min"]; O["one_broken_frac"] = O["u_min"]/need      # one unit slips at ~0: assist loss
O["one_seized_cap"] = "none"                                                   # one unit seized: pair no longer slips, cap lost
O["u_vs_shaft"] = O["u_max"]/R["Ts_max"]                                       # per-unit torque vs Rev B clutch-shaft unit
O["P_slip_700"] = R["P_slip_700"]
for kk, vv in O.items(): print(kk, vv)
print("revB Ts_max", R["Ts_max"], "fwd_min", R["cl_fwd_min_j"], "oD_I", R["oD_I"], "oD_fwd", R["oD_fwd"], "oD_clip", R["oD_clip"])
# Innovator balanced setting: forward margin over need == margin under 10 N*m at 100 mm (closed form)
Th = P["T_arm_hard"].m_as("N*m"); a = (1-t)/((1+t)*brk)
Xb = 2/(a/need + k100/Th)
B = dict(pair_max=Xb, u_max=Xb/2, u_nom=Xb/2/((1+t)*brk), fwd_min=a*Xb, fwd_margin=a*Xb/need-1,
         arm100=Xb*k100, arm100_margin=1-Xb*k100/Th, arm=Xb*k, cap_ok=Xb <= R["cap"])
for kk, vv in B.items(): print("bal", kk, vv)
nom = Xb/((1+t)*brk)
for tt in (0.05, 0.08, 0.10):   # real calibration tolerance tt at the same nominal setting
    print("bal_tol", tt, "fwd", nom*(1-tt)/need-1, "arm100", nom*(1+tt)*brk*k100, "arm100_margin", 1-nom*(1+tt)*brk*k100/Th)
# --- Researchy SWC30 inputs (SDP-SI catalog) ---
import math
ozin = 0.00706155181                       # N*m per oz*in
U_lim = 480*ozin; t_stock = 50/480
L_u = 2.30*25.4; D_u = 3.00*25.4; Pdiss = 57.0; price = 836.31
bores = [0.625*25.4, 0.750*25.4, 0.875*25.4]
print("swc U_lim", U_lim, "t_stock", t_stock, "u_max/U_lim", Tcl/2/U_lim, "bal u_max/U_lim", Xb/4/U_lim*2)
print("swc axial_pair_mm", 2*L_u, "OD_mm", D_u, "cost_pair", 2*price, "diss_frac", R["P_slip_700"]/2/Pdiss)
# stock tolerance band at our two settings (max set to the bound, nominal derived)
for name, X in (("bound", Tcl), ("bal", Xb)):
    for tt in (0.05, t_stock):
        fmin = X*(1-tt)/((1+tt)*brk)
        print("tolcase", name, round(tt,4), "fwd_min", fmin, "fwd_margin", fmin/need-1, "arm100", X*k100)
# unmodified stock unit (set at upper limit) as a pair
Xs = 2*U_lim*(1+t_stock)
print("stock_pair_max", Xs, "vs bound", Tcl, "arm100", Xs*k100, "arm", Xs*k)
# shaft fit: solid round, keyed (Kt_key) at pair max torque; tau_allow assumed, swept
Kkey = 0.75
for tau in (40, 60, 100):
    d = (16*Tcl*Kkey**0 / (math.pi*tau*1e6*Kkey))**(1/3)*1000
    print("shaft tau", tau, "d_min_mm", d, "bores_ok", [round(b,2) for b in bores if b >= d])
for b in bores:
    tau_b = 16*Tcl/(math.pi*(b/1000)**3)/1e6
    print("bore", round(b,3), "tau_at_Tcl_MPa", tau_b, "keyed", tau_b/Kkey)
