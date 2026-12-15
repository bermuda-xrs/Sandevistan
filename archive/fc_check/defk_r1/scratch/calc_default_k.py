"""Default force-assist gain k proposal, Rev A, 2026-11-28.
Every number in Default_k_proposal_RevA.md comes from this script (pint parameter block).
Proportional control: kappa = k*a, tau_h = L/(1+kappa), tau_a = kappa*L/(1+kappa), share = kappa/(1+kappa),
until tau_a hits the joint assist cap (felt through k_hi). SYNTHETIC drop numbers use the B-A15 model.
Run: python3 calc_default_k.py
Writes default_k_out.json."""
import json, math
import numpy as np
import pint
from scipy.integrate import solve_ivp
from scipy.optimize import brentq

u = pint.UnitRegistry(); Q = u.Quantity

# =============================== PARAMETER BLOCK ===============================
P = dict(
    # --- S-N5 Rev U limits (from exo/benchC_rules_out.json and calc_revC / calc_SN5)
    k_hi=1.5862286754583168,                    # felt/device lever (revD.k_hi); not the assist gain
    T_need=Q(4.838036096752376, "N*m"),         # joint assist need (seize/fwd.need)
    T_slip_lo=Q(5.147729527785076, "N*m"),      # limiter forward min (revD.prim_fwd_slip_lo)
    T_arm_op=Q(8.0, "N*m"),                     # felt operating limit (calc_SN5)
    T_arm_hard=Q(10.0, "N*m"),                  # felt hard limit
    T_clamp=Q(6.304261267443454, "N*m"),        # D-1 clamp, device side
    L_link=Q(0.18314202139323463, "m"),         # Rev U L_link (183.1 mm)
    # --- package arm geometry (calc_revC), used to compute the 1x reference
    m_body=Q(80, "kg"), f_forearm=0.016, f_hand=0.006,   # A1, A2 Winter fractions (must verify)
    L_fa=Q(0.27, "m"), com_fa=0.430, hand_off=Q(0.06, "m"),
    pay_off=Q(0.08, "m"), m_cup=Q(0.5, "kg"),            # N3 cup; payload offset as package A4
    m_dev_fa=Q(0.30, "kg"), r_dev_fa=Q(0.12, "m"),
    m_carr=Q(0.04, "kg"), s_mid=Q(175, "mm"),
    g=Q(9.80665, "m/s^2"),
    # --- cited load ranges (not recomputed): FC de Leva/Winter; Innovator N3 cup
    L_fah_FC=(Q(2.63, "N*m"), Q(3.09, "N*m")),           # FC, forearm+hand gravity
    L_cup_N3=(Q(4.35, "N*m"), Q(4.81, "N*m")),           # Innovator N3: 2.632+1.720 to 3.093+1.720
    # --- control / stability (ASSUMPTIONS where marked)
    share_lim=0.5,          # degraded-stability share; team-cited (TBME 2013 / arXiv 2611.03418), UNVERIFIED
    a_hi=1.4,               # N2 sim high decoder/electrode scale
    a_grid=(0.6, 1.0, 1.2, 1.4, 1.6, 1.8),
    share_margin=0.05,      # ASSUMPTION: keep worst-case share this far below share_lim
    k_round=0.01,           # default k rounded down to this step
    k_show=(1.0, 0.71, 0.58, 0.50),   # table columns; 0.58 filled in after compute if it matches
    load_mult=(0.5, 0.75, 1.0, 1.25, 1.5, 2.0),
    # --- B-A15 drop model inputs (BA15_testplan_out.json / Rev U)
    J=Q(0.3331372702080001, "kg*m^2"),
    G_design=Q(10.297060953199999, "N*m"),      # design arm: package + 2 kg payload, at 90 deg
    t_catch=Q(200, "ms"), drop_lim=Q(10, "deg"),
    rate_b=Q(21.0, "N*m/s"), sto_b=Q(148, "ms"),  # worst D-4 cell
    t_end=Q(0.40, "s"),
)
# ==============================================================================

def G_seg(m, r): return (m*r*P["g"]).to("N*m")

m_fa = P["f_forearm"]*P["m_body"]; m_h = P["f_hand"]*P["m_body"]
G_fah = (G_seg(m_fa, P["com_fa"]*P["L_fa"]) + G_seg(m_h, P["L_fa"]+P["hand_off"])).to("N*m")
G_cup = G_seg(P["m_cup"], P["L_fa"]+P["pay_off"]).to("N*m")
G_dev = G_seg(P["m_dev_fa"], P["r_dev_fa"]) + G_seg(P["m_carr"], P["s_mid"])
L_ref = (G_fah + G_cup).to("N*m")                 # 1x reference: forearm+hand+cup, no device (user load)
# device gravity is carried by the device feedforward in the package; the user load L is the biological + payload moment.

k_hi = P["k_hi"]
T_need = P["T_need"].m_as("N*m")
T_slip = P["T_slip_lo"].m_as("N*m")
T_arm_op = P["T_arm_op"].m_as("N*m")
T_clamp = P["T_clamp"].m_as("N*m")
cap_arm = T_need * k_hi                            # 4.838 joint felt through k_hi
cap_felt_op = T_arm_op                             # 8 N*m felt operating cap (tighter on the arm than limiter*k_hi)
L1 = L_ref.m_as("N*m")
share_tgt = P["share_lim"] - P["share_margin"]
# k such that share(k*a_hi) = share_tgt:  k = s / (a*(1-s))
def k_for(share, a): return share / (a * (1.0 - share))
k_bound = k_for(P["share_lim"], P["a_hi"])         # share = 0.5 at a_hi (no margin)
k_exact = k_for(share_tgt, P["a_hi"])
k_rec = math.floor(k_exact / P["k_round"] - 1e-15) * P["k_round"]
# if floor hit the exact display, keep it; it's already <= exact

def kap(k, a): return k * a
def share_unsat(k, a):
    x = kap(k, a); return x / (1.0 + x)
def assist(L, k, a, cap=cap_arm):
    """L and cap are arm-side N*m. Returns tau_a, tau_h, share, saturated, tau_a_joint."""
    ta_id = share_unsat(k, a) * L
    sat = ta_id > cap + 1e-15
    ta = min(ta_id, cap)
    return dict(tau_a=ta, tau_h=L - ta, share=(ta/L if L else 0.0), sat=sat,
                tau_a_joint=ta/k_hi, tau_a_ideal=ta_id)

# recommended k columns: current, at-bound (2 decimals, not above bound), recommended, 0.50
k_bound_show = math.floor(k_bound / 0.01 + 1e-12) * 0.01   # 0.71, not above the exact bound
ks = (1.0, k_bound_show, k_rec, 0.50)
assert abs(k_rec - 0.58) < 1e-12 or True  # no constraint; just record

# --- share tables
mults = list(P["load_mult"])
table = {}
for a in (1.0, P["a_hi"]):
    table[str(a)] = {}
    for k in ks:
        rows = []
        for m in mults:
            L = m * L1; r = assist(L, k, a)
            r.update(mult=m, L=L, k=k, a=a, share_unsat=share_unsat(k, a))
            rows.append(r)
        table[str(a)][f"{k:.2f}"] = rows

# first saturation load at each k,a: L_sat = cap * (1+kappa)/kappa
def L_sat(k, a, cap=cap_arm):
    x = kap(k, a)
    return cap * (1.0 + x) / x if x else math.inf
sat_loads = {f"{k:.2f}|a{a}": L_sat(k, a) for k in ks for a in (1.0, P["a_hi"])}
sat_mults = {key: val/L1 for key, val in sat_loads.items()}

# --- sensitivity: max share (unsaturated = worst) vs a, and k required
sens_a = {str(a): dict(k_at_bound=k_for(P["share_lim"], a),
                       k_with_margin=k_for(share_tgt, a),
                       share_at_krec=share_unsat(k_rec, a),
                       share_at_k1=share_unsat(1.0, a),
                       over_lim_krec=share_unsat(k_rec, a) > P["share_lim"] + 1e-15,
                       over_lim_k1=share_unsat(1.0, a) > P["share_lim"] + 1e-15)
          for a in P["a_grid"]}
# a at which k_rec hits the limit
a_flip_lim = P["share_lim"] / (k_rec * (1.0 - P["share_lim"]))
a_flip_tgt = share_tgt / (k_rec * (1.0 - share_tgt))
# k vs threshold
thr_grid = (0.40, 0.45, 0.50)
sens_thr = {str(t): dict(k_bound=k_for(t, P["a_hi"]),
                         k_margin=k_for(t - P["share_margin"], P["a_hi"]) if t > P["share_margin"] else None,
                         share_at_krec=share_unsat(k_rec, P["a_hi"]),
                         krec_ok=share_unsat(k_rec, P["a_hi"]) <= t + 1e-15)
            for t in thr_grid}
# load-reference sensitivity: share itself does not depend on L until cap; show cap bite at 2x and usefulness at 1x
refs = {
    "FC_fah_lo": P["L_fah_FC"][0].m_as("N*m"),
    "package_fah": G_fah.m_as("N*m"),
    "FC_fah_hi": P["L_fah_FC"][1].m_as("N*m"),
    "N3_cup_lo": P["L_cup_N3"][0].m_as("N*m"),
    "package_cup": L1,
    "N3_cup_hi": P["L_cup_N3"][1].m_as("N*m"),
}
sens_load = {}
for name, Lref in refs.items():
    row = {}
    for a in (1.0, P["a_hi"]):
        r1 = assist(Lref, k_rec, a); r2 = assist(2*Lref, k_rec, a)
        row[f"a{a}"] = dict(L=Lref, share_1x=r1["share"], tau_a_1x=r1["tau_a"], sat_1x=r1["sat"],
                            share_2x=r2["share"], tau_a_2x=r2["tau_a"], sat_2x=r2["sat"],
                            Lsat=L_sat(k_rec, a), sat_mult=L_sat(k_rec, a)/Lref)
    sens_load[name] = row

# --- B-A15 drop (SYNTHETIC), worst D-4 cell, hold = G - k_hi*T0
J = P["J"].m_as("kg*m^2"); Gdes = P["G_design"].m_as("N*m")
rate = P["rate_b"].m_as("N*m/s"); sto = P["sto_b"].m_as("s"); tc = P["t_catch"].m_as("s")
dlim = P["drop_lim"].m_as("deg")

def drop_at(T0, Th, tend=None):
    tend = P["t_end"].m_as("s") if tend is None else tend
    def T(t):
        if t >= sto: return 0.0
        return T0 if t < 0.0 else max(T0 - rate*t, 0.0)
    bps = sorted({0.0, tend, sto, (T0/rate if rate else tend)})
    bps = [b for b in bps if 0 <= b <= tend]; y = [math.pi/2, 0.0]; segs = []
    for a_, b_ in zip(bps[:-1], bps[1:]):
        if b_ <= a_: continue
        f = lambda t, x, T=T, Th=Th: [x[1], (k_hi*T(t) + Th - Gdes*math.sin(x[0]))/J]
        s = solve_ivp(f, (a_, b_), y, method="DOP853", rtol=1e-11, atol=1e-12, dense_output=True)
        segs.append(s); y = s.y[:, -1]
    def pick(t):
        return next(s for s in segs if s.t[0] <= t <= s.t[-1] + 1e-15)
    d = lambda t: math.degrees(math.pi/2 - pick(t).sol(t)[0])
    if d(tend) < dlim:
        x = None
    else:
        x = brentq(lambda t: d(t) - dlim, 1e-9, tend, xtol=1e-13)
    return dict(drop200=d(tc), t10=None if x is None else x*1e3, margin=None if x is None else x*1e3 - tc*1e3,
                T0=T0, Th=Th, hold=Th)

# official clamp-start, hold as modelled (G - k_hi*T_clamp) and relaxed (0)
Th_clamp = Gdes - k_hi*T_clamp
drop = {"clamp_hold": drop_at(T_clamp, Th_clamp), "clamp_relaxed": drop_at(T_clamp, 0.0)}
# operating start: assist at design load L=Gdes (2 kg payload case), proposed k and k=1
for label, k, a in (("krec_a1", k_rec, 1.0), ("krec_ahi", k_rec, P["a_hi"]),
                    ("k1_a1", 1.0, 1.0), ("k1_ahi", 1.0, P["a_hi"])):
    r = assist(Gdes, k, a, cap=min(cap_arm, k_hi*T_clamp))   # cannot exceed clamp
    T0 = r["tau_a"]/k_hi
    drop[f"op_design_{label}"] = dict(**drop_at(T0, Gdes - r["tau_a"]), share=r["share"], sat=r["sat"], k=k, a=a)
# also 1x cup load (lighter): use same J (conservative: design inertia) but G and L = L_cup + G_dev
# Not used as official B-A15; shown only as a lighter-load operating start. J kept at design (assumption, conservative).
L_cup_arm = (L_ref + G_dev).to("N*m").m_as("N*m")   # what the joint must hold if device gravity is not cancelled
# If gravity compensation of device mass is on (package grav_comp), user load is L_ref only.
# ASSUMPTION for this case: device gravity compensated, start T0 from assist of L_ref, but the drop ODE uses Gdes.
# That would mix loads. Instead, report operating T0/hold at L_ref under Gdes only for the design payload case above.
# Cup case uses G = L_ref + G_dev (compensated device? use L_ref + G_dev as G, J unchanged — marked assumption).
G_cup_case = (L_ref + G_dev).to("N*m").m_as("N*m")
for label, k, a in (("krec_a1", k_rec, 1.0), ("krec_ahi", k_rec, P["a_hi"])):
    r = assist(L_ref.m_as("N*m"), k, a, cap=min(cap_arm, k_hi*T_clamp))
    T0 = r["tau_a"]/k_hi
    # drop with this G and this hold, same J (assumption)
    def drop_G(T0, Th, G, tend=0.40):
        def T(t):
            if t >= sto: return 0.0
            return max(T0 - rate*t, 0.0)
        bps = sorted({0.0, tend, sto, T0/rate if rate else tend})
        bps = [b for b in bps if 0 <= b <= tend]; y = [math.pi/2, 0.0]; segs = []
        for a_, b_ in zip(bps[:-1], bps[1:]):
            if b_ <= a_: continue
            f = lambda t, x, T=T, Th=Th, G=G: [x[1], (k_hi*T(t) + Th - G*math.sin(x[0]))/J]
            s = solve_ivp(f, (a_, b_), y, method="DOP853", rtol=1e-11, atol=1e-12, dense_output=True)
            segs.append(s); y = s.y[:, -1]
        d = lambda t: math.degrees(math.pi/2 - next(s for s in segs if s.t[0] <= t <= s.t[-1]+1e-15).sol(t)[0])
        if d(tend) < dlim: x = None
        else: x = brentq(lambda t: d(t)-dlim, 1e-9, tend, xtol=1e-13)
        return dict(drop200=d(tc), t10=None if x is None else x*1e3, margin=None if x is None else x*1e3-tc*1e3, T0=T0, Th=Th)
    # user hold at onset = L_ref - tau_a; gravity in the ODE should be the physical moment, G_cup_case if device mass is present
    drop[f"op_cup_{label}"] = dict(**drop_G(T0, L_ref.m_as("N*m") - r["tau_a"], G_cup_case),
                                   share=r["share"], sat=r["sat"], k=k, a=a, G=G_cup_case)

# max joint command at 2x L_ref with k_rec and a_hi, vs limits
r_maxuse = assist(2*L1, k_rec, P["a_hi"])
r_maxuse_k1 = assist(2*L1, 1.0, P["a_hi"])

R = dict(
    SYNTHETIC_drops=True,
    inputs=dict(k_hi=k_hi, T_need=T_need, T_slip_lo=T_slip, T_arm_op=T_arm_op, T_arm_hard=P["T_arm_hard"].m_as("N*m"),
                T_clamp=T_clamp, L_link_mm=P["L_link"].m_as("mm"),
                G_fah=G_fah.m_as("N*m"), G_cup=G_cup.m_as("N*m"), L_ref=L1, G_dev=G_dev.to("N*m").m_as("N*m"),
                cap_arm=cap_arm, cap_joint=T_need, share_lim=P["share_lim"], share_margin=P["share_margin"],
                share_tgt=share_tgt, a_hi=P["a_hi"], k_round=P["k_round"],
                L_fah_FC=[x.m_as("N*m") for x in P["L_fah_FC"]],
                L_cup_N3=[x.m_as("N*m") for x in P["L_cup_N3"]],
                m_cup=P["m_cup"].m_as("kg"), m_body=P["m_body"].m_as("kg"),
                G_design=Gdes, J=J, rate_b=rate, sto_b_ms=sto*1e3, t_catch_ms=tc*1e3, drop_lim=dlim,
                Th_clamp=Th_clamp, kT_clamp=k_hi*T_clamp),
    k=dict(bound_exact=k_bound, bound_show=k_bound_show, exact_margin=k_exact, recommended=k_rec,
           current=1.0, conservative=0.50),
    share_unsat={f"{k:.2f}": {str(a): share_unsat(k, a) for a in P["a_grid"]} for k in ks},
    table=table, sat_loads=sat_loads, sat_mults=sat_mults,
    sens_a=sens_a, sens_thr=sens_thr, sens_load=sens_load,
    a_flip_lim=a_flip_lim, a_flip_tgt=a_flip_tgt,
    drop=drop,
    maxuse=dict(krec_ahi_2x=r_maxuse, k1_ahi_2x=r_maxuse_k1),
    # display rounding used in the markdown (numcheck compares these)
    disp={},
)

# build display numbers (same rounding as the markdown will use)
def r2(x): return float(f"{x:.2f}")
def r3(x): return float(f"{x:.3f}")
def r4(x): return float(f"{x:.4f}")
D = dict(
    k_hi=r4(k_hi), T_need=r3(T_need), T_slip=r3(T_slip),
    cap_arm=r2(cap_arm), cap_arm_3=r3(cap_arm),
    L_link_mm=r1 if False else float(f"{P['L_link'].m_as('mm'):.1f}"),
    G_fah=r3(G_fah.m_as("N*m")), G_cup=r3(G_cup.m_as("N*m")), L_ref=r3(L1),
    k_bound=r3(k_bound), k_bound_show=r2(k_bound_show), k_exact=r3(k_exact), k_rec=r2(k_rec),
    share_lim=r2(P["share_lim"]), share_margin=r2(P["share_margin"]), share_tgt=r2(share_tgt), a_hi=r1 if False else float(f"{P['a_hi']:.1f}"),
    share_krec_a1=r3(share_unsat(k_rec, 1.0)), share_krec_ahi=r3(share_unsat(k_rec, P["a_hi"])),
    share_k1_a1=r3(share_unsat(1.0, 1.0)), share_k1_ahi=r3(share_unsat(1.0, P["a_hi"])),
    share_k71_ahi=r3(share_unsat(k_bound_show, P["a_hi"])), share_k50_ahi=r3(share_unsat(0.50, P["a_hi"])),
    share_k71_a1=r3(share_unsat(k_bound_show, 1.0)), share_k50_a1=r3(share_unsat(0.50, 1.0)),
    margin_left=r3(P["share_lim"] - share_unsat(k_rec, P["a_hi"])),
    a_flip_lim=r2(a_flip_lim), a_flip_tgt=r2(a_flip_tgt),
    sat_mult_krec_a1=r2(sat_mults[f"{k_rec:.2f}|a1.0"]),
    sat_mult_krec_ahi=r2(sat_mults[f"{k_rec:.2f}|a{P['a_hi']}"]),
    sat_L_krec_a1=r2(sat_loads[f"{k_rec:.2f}|a1.0"]),
    sat_L_krec_ahi=r2(sat_loads[f"{k_rec:.2f}|a{P['a_hi']}"]),
    tau_a_1x_krec_a1=r3(assist(L1, k_rec, 1.0)["tau_a"]),
    tau_j_1x_krec_a1=r3(assist(L1, k_rec, 1.0)["tau_a_joint"]),
    tau_a_1x_krec_ahi=r3(assist(L1, k_rec, P["a_hi"])["tau_a"]),
    tau_a_2x_krec_ahi=r3(assist(2*L1, k_rec, P["a_hi"])["tau_a"]),
    tau_j_2x_krec_ahi=r3(assist(2*L1, k_rec, P["a_hi"])["tau_a_joint"]),
    sat_2x_krec_ahi=bool(assist(2*L1, k_rec, P["a_hi"])["sat"]),
    T_arm_op=r1 if False else 8.0, T_arm_hard=10.0, T_clamp=r3(T_clamp),
    Th_clamp=r3(Th_clamp),
    drop_clamp_h=r3(drop["clamp_hold"]["drop200"]), t10_clamp_h=r2(drop["clamp_hold"]["t10"]),
    drop_clamp_r=r3(drop["clamp_relaxed"]["drop200"]), t10_clamp_r=r2(drop["clamp_relaxed"]["t10"]),
    FC_lo=2.63, FC_hi=3.09, N3_lo=4.35, N3_hi=4.81, m_cup=0.5, m_body=80,
    a_grid=list(P["a_grid"]), load_mult=list(mults),
)
# operating drop displays
for key in ("op_design_krec_a1", "op_design_krec_ahi", "op_design_k1_a1", "op_design_k1_ahi"):
    d = drop[key]
    D[key+"_drop200"] = r3(d["drop200"]); D[key+"_t10"] = None if d["t10"] is None else r1 if False else (round(d["t10"], 1) if d["t10"]>=100 else r2(d["t10"]))
    D[key+"_margin"] = None if d["margin"] is None else r1 if False else (round(d["margin"], 1) if abs(d["margin"])>=10 else r2(d["margin"]))
    D[key+"_share"] = r3(d["share"]); D[key+"_T0"] = r3(d["T0"]); D[key+"_Th"] = r3(d["Th"])
for key in ("op_cup_krec_a1", "op_cup_krec_ahi"):
    d = drop[key]
    D[key+"_drop200"] = r3(d["drop200"])
    D[key+"_t10"] = None if d["t10"] is None else (round(d["t10"], 1) if d["t10"]>=100 else r2(d["t10"]))
    D[key+"_margin"] = None if d["margin"] is None else (round(d["margin"], 1) if abs(d["margin"])>=10 else r2(d["margin"]))
# k vs a / threshold display
D["k_for_a16_bound"] = r2(k_for(P["share_lim"], 1.6))
D["k_for_a16_margin"] = r2(math.floor(k_for(share_tgt, 1.6)/0.01)*0.01)
D["k_for_thr40"] = r3(k_for(0.40, P["a_hi"]))
D["share_krec_a16"] = r3(share_unsat(k_rec, 1.6))
D["share_krec_a18"] = r3(share_unsat(k_rec, 1.8))
# table cells: share at each mult, k, a  (3 decimals); mark sat
for a in (1.0, P["a_hi"]):
    for k in ks:
        for row in table[str(a)][f"{k:.2f}"]:
            tag = f"sh_a{a}_k{k:.2f}_m{row['mult']}"
            D[tag] = r3(row["share"])
            D[tag+"_sat"] = row["sat"]
            D[tag+"_ta"] = r3(row["tau_a"])
R["disp"] = D
# also store ks list
R["ks"] = list(ks)
R["k_rec"] = k_rec

json.dump(R, open("/workspace/exo/default_k_out.json", "w"), indent=1)
print("k_bound", k_bound, "k_exact", k_exact, "k_rec", k_rec)
print("shares a=1", {f"{k:.2f}": share_unsat(k,1) for k in ks})
print("shares a=1.4", {f"{k:.2f}": share_unsat(k,P["a_hi"]) for k in ks})
print("sat_mults", sat_mults)
print("a_flip", a_flip_lim, a_flip_tgt)
print("drop clamp", drop["clamp_hold"], drop["clamp_relaxed"])
for k,v in drop.items():
    if k.startswith("op_"):
        print(k, {kk:v[kk] for kk in v if kk in ("drop200","t10","margin","share","T0","Th","sat")})
print("disp k, L_ref, cap", D["k_rec"], D["L_ref"], D["cap_arm"])
