"""S-N5 decision-free checks: F6 (Rev C current like-for-like), H8 (shaft allowable), H9 (fit envelope), clutch-pair mass/inertia."""
import math, pint
u = pint.UnitRegistry(); Q = u.Quantity
import calc_SN5 as S, calc_revC as C
P, P0, R0 = S.P, S.P0, S.R0; R = S.compute(P)
need = Q(R["As_need"], "N*m"); KtN = Q(P0["Kt"].m_as("N*m/A")*R0["N"], "N*m/A")
eta = R0["eta"]; tl = P["i_tol"]
lo_ratio = (18/22.3)/(0.105*9)                     # FC/HE 3.5e assumed Kt*N spread (AK80-9 derived)
O = {}
O["I_nom_table"]  = (need/(KtN*eta)).to("A")                       # what 3.5e showed
O["I_lfl_FC"]     = (need/(KtN*lo_ratio*0.90)).to("A")             # same basis as QDD rows
O["I_lfl_own"]    = (need/(KtN*lo_ratio*eta)).to("A")              # same spread, Rev C's own eta
O["I_own_tol"]    = (need/(KtN*eta*(1-tl))).to("A")                # Rev C own i_tol basis
# H8: ASME shaft-code allowable (static torsion), keyway derate 0.75; AISI 1045 cold drawn
Sy, Sut = Q(530, "MPa"), Q(625, "MPa")  # MatWeb 1045 cold drawn Sut (FC r2 H8)
tau_all = min(0.30*Sy, 0.18*Sut); tau_key = 0.75*tau_all
Tcl = Q(R["T_cl_lim"], "N*m")
O["tau_all"] = tau_all; O["tau_key"] = tau_key
O["d_min"] = ((16*Tcl/(math.pi*tau_key))**(1/3)).to("mm")
for b in (15.875, 19.05, 22.225):
    t = (16*Tcl/(math.pi*Q(b, "mm")**3)).to("MPa")
    O[f"SF_bore_{b}"] = (tau_key/t).to("").m
# mass and inertia
mb = dict(C.R["mass_items"]) if "mass_items" in C.R else None
m_base = Q(sum(mb.values()), "kg"); m_clutch_old = Q(mb["clutch"], "kg")
m_pair = 2*Q(0.993, "kg"); m_brk = Q(0.15, "kg")                  # bracket ASSUMED
O["m_arm_revC"] = m_base
O["m_arm_pair"] = m_base - m_clutch_old + m_pair + m_brk
O["m_budget"] = Q(1.5, "kg"); O["m_over"] = O["m_arm_pair"] - O["m_budget"]
O["m_pair_only_over"] = m_pair - O["m_budget"]
J_pair = (0.5*m_pair*(Q(76.2, "mm")/2)**2).to("kg*m^2")          # upper bound: whole pair spins coaxial
J_limb = Q(0.3331, "kg*m^2")
O["J_pair_max"] = J_pair; O["J_frac"] = (J_pair/J_limb).to("")
O["L_pair"] = Q(2*58.42, "mm")
for k, v in O.items(): print(k, v)
