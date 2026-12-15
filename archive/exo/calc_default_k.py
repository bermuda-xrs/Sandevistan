"""Default force-assist gain k proposal, Rev B, 2026-11-28.
Every number in Default_k_proposal_RevB.md comes from this script via default_k_out.json (pint parameter block).
Proportional control in the ARM frame: kappa = k*a, tau_h = L/(1+kappa), tau_a = kappa*L/(1+kappa), share = kappa/(1+kappa).
Arm torque = lever * joint torque (Rev U L192, L384). Joint demand = arm torque / lever, checked at lever = k_hi, nominal, 1, k_lo.
SYNTHETIC drop numbers use the B-A15 model. Rev B changes vs Rev A: see change log in the md.
Run: python3 calc_default_k.py   (then python3 render_default_k_md.py, python3 numcheck_default_k.py)
Writes default_k_out.json."""
import json, math
import pint
from scipy.integrate import solve_ivp
from scipy.optimize import brentq

u = pint.UnitRegistry(); Q = u.Quantity

# =============================== PARAMETER BLOCK ===============================
P = dict(
    # --- S-N5 Rev U limits (exo/benchC_rules_out.json, calc_revC, calc_SN5)
    k_hi=1.5862286754583168,                    # Rev U lever, arm = lever*joint (revD.k_hi); not the assist gain
    k_lo=0.4137713245416833,                    # Rev U lever grid low end (revD.k_lo, Rev U L503)
    k_nom=1.266,                                # calc_SN5 k_ratio (Rev C k_hi_pass), nominal lever
    k_aligned=1.0,                              # lever 1: arm = joint (k_lo + k_hi = 2)
    T_need=Q(4.838036096752376, "N*m"),         # S-N5 "need" (calc_SN5 As_need = n_Tc_max)
    T_slip_lo=Q(5.147729527785076, "N*m"),      # limiter forward min, joint side (revD.prim_fwd_slip_lo)
    T_slip_hi=Q(5.690, "N*m"),                  # Rev U L241 max healthy slip, joint side
    T_arm_op=Q(8.0, "N*m"),                     # felt operating limit at the arm (calc_SN5 L15)
    T_arm_hard=Q(10.0, "N*m"),                  # felt hard limit at the arm (Rev U L206)
    T_clamp=Q(6.304261267443454, "N*m"),        # D-1 clamp, joint side = 10 / k_hi (Rev U §2 L206)
    L_link=Q(0.18314202139323463, "m"),         # Rev U L_link (183.1 mm)
    F_pinch=Q(70.0, "N"), s_rail_max=Q(0.25, "m"), s_tol=0.95,   # Rev U L184-186, L192 (rail window 100-250 mm)
    # --- calc_SN5 need chain (l.141: Tc = assist_frac*(J*alpha + Mr*g*sin th)); used to reproduce 4.838
    assist_frac=0.5, theta_b=Q(110, "deg"),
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
    L_cup_N3_hi_exact=Q(4.813, "N*m"),                   # FC r1 N3 high used for the probe check (4.813)
    # --- control / stability (ASSUMPTIONS where marked)
    share_lim=0.5,          # soft share guideline; team-cited (TBME 2013 / arXiv 2611.03418), UNVERIFIED, not a hard limit
    a_hi=1.4,               # SIMULATION ASSUMPTION: N2 sims used a up to 1.4. No measured source.
    a_grid=(0.6, 1.0, 1.2, 1.4, 1.5, 1.6, 1.8, 2.0),   # Rev B: sweep extended to 2.0 (FC #11)
    share_margin=0.05,      # ASSUMPTION: keep worst-case share this far below share_lim
    k_round=0.01,           # default k rounded down to this step
    load_mult=(0.5, 0.75, 1.0, 1.25, 1.5, 2.0),
    # --- probe overlay (Innovator N3 idea 1)
    probe_frac=0.2,         # probe = 0.2 * tau_h (human torque without the probe)
    probe_fixed=Q(0.46, "N*m"),   # Innovator alternative: fixed 0.46 N*m
    lever_design=1.0,       # ASSUMPTION: aligned lever is the design corner (lowest listed lever where the S-N5 need passes the limiter)
    # --- B-A15 drop model inputs (BA15_testplan_out.json / Rev U L384)
    J=Q(0.3331372702080001, "kg*m^2"),
    G_design=Q(10.297060953199999, "N*m"),      # design arm: package + 2 kg payload, at 90 deg
    t_catch=Q(200, "ms"), drop_lim=Q(10, "deg"),
    rate_b=Q(21.0, "N*m/s"), sto_b=Q(148, "ms"),  # worst D-4 cell
    t_end=Q(0.40, "s"),
    cv_biceps=0.25,         # FC-cited between-day biceps EMG CV (PubMed 10228883), context for a, UNVERIFIED here
)
# ==============================================================================

def G_seg(m, r): return (m*r*P["g"]).to("N*m")

m_fa = P["f_forearm"]*P["m_body"]; m_h = P["f_hand"]*P["m_body"]
G_fah = (G_seg(m_fa, P["com_fa"]*P["L_fa"]) + G_seg(m_h, P["L_fa"]+P["hand_off"])).to("N*m")
G_cup = G_seg(P["m_cup"], P["L_fa"]+P["pay_off"]).to("N*m")
G_dev = G_seg(P["m_dev_fa"], P["r_dev_fa"]) + G_seg(P["m_carr"], P["s_mid"])
L_ref = (G_fah + G_cup).to("N*m")                 # 1x reference: forearm+hand+cup (user load, arm side)

k_hi, k_lo, k_nom, k_al = P["k_hi"], P["k_lo"], P["k_nom"], P["k_aligned"]
T_need = P["T_need"].m_as("N*m"); T_slip = P["T_slip_lo"].m_as("N*m"); T_slip_hi = P["T_slip_hi"].m_as("N*m")
T_clamp = P["T_clamp"].m_as("N*m"); T_arm_op = P["T_arm_op"].m_as("N*m"); T_arm_hard = P["T_arm_hard"].m_as("N*m")
L1 = L_ref.m_as("N*m"); Gdes = P["G_design"].m_as("N*m")
share_tgt = P["share_lim"] - P["share_margin"]
a_hi = P["a_hi"]; pf = P["probe_frac"]; pfix = P["probe_fixed"].m_as("N*m")
LEVERS = (("k_hi", k_hi), ("nominal", k_nom), ("aligned", k_al), ("k_lo", k_lo))

def k_for(share, a): return share / (a * (1.0 - share))
def a_for(share, k): return share / (k * (1.0 - share))
def share_unsat(k, a): x = k*a; return x/(1.0+x)
def floor_k(x): return math.floor(x/P["k_round"] + 1e-9) * P["k_round"]

def demand(L, k, a, lever, probe=None):
    """Arm-frame controller: arm assist = share*L; joint = arm/lever. Probe rides on top of the assist."""
    sh = share_unsat(k, a); ta = sh*L; th = L - ta
    D = 0.0 if probe is None else (pf*th if probe == "frac" else pfix)
    return dict(share=sh, arm_assist=ta, probe=D, arm_peak=ta+D, joint_peak=(ta+D)/lever, joint_assist=ta/lever)

def steady(L, k, a, lever):
    """Assist without probe, held to the joint slip minimum and the 8 N*m felt limit."""
    sh = share_unsat(k, a); ta_id = sh*L
    cap_slip = T_slip*lever; cap = min(cap_slip, T_arm_op)
    ta = min(ta_id, cap)
    return dict(share=ta/L, arm=ta, joint=ta/lever, ideal=ta_id, ideal_joint=ta_id/lever,
                sat=bool(ta_id > cap + 1e-12), binder=("slip" if cap_slip <= T_arm_op else "felt8"))

def mult_sat(k, a, lever, limit, probe=False, L=None):
    """Load multiple of L1 at which joint demand first exceeds `limit` (joint N*m). frac probe if probe."""
    kp = k*a; f = (kp + (pf if probe else 0.0)) / (1.0 + kp)
    return limit*lever/(f*L1)

# ---------------- need basis (S-N5), decided in code ----------------
G = Gdes; thb = P["theta_b"].m_as("rad")
need_recalc = P["assist_frac"] * G * math.sin(thb)        # inertial term is 0 at the end of the min-jerk move
assert abs(need_recalc - T_need) < 1e-9, (need_recalc, T_need)
spread = T_clamp / T_slip                                  # Rev U spread_planet 1.2247 (limiter forward min = clamp/spread)
need_basis = {}
for nm, lv in LEVERS:
    nj = T_need/lv
    sm = nj*spread*k_hi/P["F_pinch"].m_as("N")
    need_basis[nm] = dict(lever=lv, joint_need=nj, margin_slip=T_slip/nj - 1.0, pass_slip=bool(nj <= T_slip),
                          pass_clamp=bool(nj <= T_clamp), arm_deliverable_slip=T_slip*lv, arm_deliverable_clamp=T_clamp*lv,
                          s_min=sm, s_min_tol=sm/P["s_tol"], s_min_over_rail=bool(sm/P["s_tol"] > P["s_rail_max"].m_as("m")))
lever_min_slip = T_need/T_slip
lever_min_clamp = T_need/T_clamp
frac_grid_fail_slip = (lever_min_slip - k_lo)/(k_hi - k_lo)
frac_grid_fail_clamp = (lever_min_clamp - k_lo)/(k_hi - k_lo)
s_min_RevU = T_need*spread*k_hi/P["F_pinch"].m_as("N")    # Rev U L186 literal (0.1343 m)
lever_rail = s_min_RevU/P["s_tol"]/P["s_rail_max"].m_as("m")   # s_min/0.95 exceeds the 250 mm rail window below this lever

# ---------------- pick k ----------------
k_stab_exact = k_for(share_tgt, a_hi)                      # 0.45 at a_hi, arm frame
k_bound = k_for(P["share_lim"], a_hi)
k_stab = floor_k(k_stab_exact)
def probe_cross(Lref, probe="frac", a=a_hi, lever=P["lever_design"], limit=T_slip, mult=2.0):
    f = lambda k: demand(mult*Lref, k, a, lever, probe)["joint_peak"] - limit
    return brentq(f, 1e-4, 5.0, xtol=1e-13)
refs = {
    "FC_fah_lo": P["L_fah_FC"][0].m_as("N*m"), "package_fah": G_fah.m_as("N*m"), "FC_fah_hi": P["L_fah_FC"][1].m_as("N*m"),
    "N3_cup_lo": P["L_cup_N3"][0].m_as("N*m"), "package_cup": L1, "N3_cup_hi": P["L_cup_N3_hi_exact"].m_as("N*m"),
}
kx_pkg_slip = probe_cross(L1); kx_pkg_need = probe_cross(L1, limit=T_need)
kx_n3_slip = probe_cross(refs["N3_cup_hi"])
kx_fixed_slip = probe_cross(L1, "fixed"); kx_fixed_need = probe_cross(L1, "fixed", limit=T_need)
kx_pkg_slip_a1 = probe_cross(L1, a=1.0)
k_probe_exact = min(kx_pkg_slip, kx_n3_slip)
k_rec = floor_k(min(k_stab_exact, k_probe_exact))
assert k_rec < k_stab
KS = (1.0, k_stab, k_rec)         # k = 1 (current), Rev A pick, Rev B pick

# ---------------- share tables across the lever range (steady assist, k_rec) ----------------
mults = list(P["load_mult"])
tab = {}
for a in (1.0, a_hi):
    tab[str(a)] = {nm: [dict(mult=m, L=m*L1, **steady(m*L1, k_rec, a, lv)) for m in mults] for nm, lv in LEVERS}
# where each lever saturates (multiple of L1 where joint demand first exceeds slip min), k = 1 / Rev A / Rev B, a = 1, 1.4
satm = {}
for k in KS:
    for a in (1.0, a_hi):
        for probe in (False, True):
            satm[f"{k:.2f}|a{a}|probe{int(probe)}"] = {nm: dict(slip=mult_sat(k, a, lv, T_slip, probe), need=mult_sat(k, a, lv, T_need, probe),
                                                              clamp=mult_sat(k, a, lv, T_clamp, probe)) for nm, lv in LEVERS}
# arm felt-limit multiple (8 N*m) for 0.58 and k_rec, a_hi with probe
felt_mult = {f"{k:.2f}": mult_sat(k, a_hi, 1.0, T_arm_op, True) for k in KS}
# probe peaks at 2x, lever design, a in (1, a_hi), per load reference, for Rev A and Rev B picks
probe_peaks = {}
for name, Lr in refs.items():
    probe_peaks[name] = {f"{k:.2f}": {str(a): dict(frac=demand(2*Lr, k, a, k_al, "frac"), fixed=demand(2*Lr, k, a, k_al, "fixed"))
                                      for a in (1.0, a_hi)} for k in KS}
# probe peaks per lever at 2x package, a_hi, k_rec and Rev A pick
probe_lever = {f"{k:.2f}": {nm: demand(2*L1, k, a_hi, lv, "frac") for nm, lv in LEVERS} for k in KS}
# lowest lever where the 2x, a_hi, probe peak fits the slip minimum, for k_rec (N3 high load)
lever_min_probe = {f"{k:.2f}": demand(2*refs["N3_cup_hi"], k, a_hi, 1.0, "frac")["arm_peak"]/T_slip for k in KS}
lever_min_noprobe = {f"{k:.2f}": demand(2*refs["N3_cup_hi"], k, a_hi, 1.0)["arm_peak"]/T_slip for k in KS}
# max arm peak anywhere (felt-limit check), 2x N3 high, a_hi, probe, per k
arm_peak_max = {f"{k:.2f}": demand(2*refs["N3_cup_hi"], k, a_hi, 1.0, "frac")["arm_peak"] for k in KS}

# ---------------- a sweep and thresholds ----------------
sweep = {f"{k:.2f}": {str(a): share_unsat(k, a) for a in P["a_grid"]} for k in KS}
a_cross = {f"{k:.2f}": dict(a050=a_for(0.50, k), a045=a_for(share_tgt, k)) for k in KS}
a_cross["0.71"] = dict(a050=a_for(0.50, 0.71), a045=a_for(share_tgt, 0.71))
sens_thr = {f"{t:.2f}": dict(k_bound=k_for(t, a_hi), k_margin=k_for(t - P["share_margin"], a_hi)) for t in (0.40, 0.45, 0.50)}
cv = P["cv_biceps"]; a_cv_hi = 1.0*(1+cv)

# ---------------- controller frame (#16) ----------------
k_fb_exact = k_for(share_tgt, a_hi*k_hi)                  # uncompensated firmware: kappa_eff = k*a*lever, worst lever k_hi
k_fb = floor_k(k_fb_exact)
frame = {}
for k in (k_stab, k_rec, k_fb):
    frame[f"{k:.2f}"] = {nm: {str(a): share_unsat(k*lv, a) for a in (1.0, a_hi)} for nm, lv in LEVERS}
fb_probe = {nm: demand(2*L1, k_fb*lv, a_hi, lv, "frac")["joint_peak"] for nm, lv in LEVERS}   # joint peak, uncompensated, at 2x

# ---------------- B-A15 drop (SYNTHETIC), worst D-4 cell ----------------
J = P["J"].m_as("kg*m^2"); rate = P["rate_b"].m_as("N*m/s"); sto = P["sto_b"].m_as("s"); tc = P["t_catch"].m_as("s")
dlim = P["drop_lim"].m_as("deg")
def drop_at(T0, Th, lever):
    tend = P["t_end"].m_as("s")
    def T(t): return 0.0 if t >= sto else max(T0 - rate*t, 0.0)
    bps = sorted({0.0, tend, sto, T0/rate}); bps = [b for b in bps if 0 <= b <= tend]; y = [math.pi/2, 0.0]; segs = []
    for a_, b_ in zip(bps[:-1], bps[1:]):
        if b_ <= a_: continue
        f = lambda t, x: [x[1], (lever*T(t) + Th - Gdes*math.sin(x[0]))/J]
        s = solve_ivp(f, (a_, b_), y, method="DOP853", rtol=1e-11, atol=1e-12, dense_output=True)
        segs.append(s); y = s.y[:, -1]
    d = lambda t: math.degrees(math.pi/2 - next(s for s in segs if s.t[0] <= t <= s.t[-1] + 1e-15).sol(t)[0])
    x = None if d(tend) < dlim else brentq(lambda t: d(t) - dlim, 1e-9, tend, xtol=1e-13)
    return dict(drop200=d(tc), t10=None if x is None else x*1e3, margin=None if x is None else x*1e3 - tc*1e3, T0=T0, Th=Th, lever=lever)
Th_clamp = Gdes - k_hi*T_clamp
drop = {"clamp_hold": drop_at(T_clamp, Th_clamp, k_hi), "clamp_relaxed": drop_at(T_clamp, 0.0, k_hi)}
for label, k, a, lv in (("k1_ahi", 1.0, a_hi, k_hi), ("krecA_ahi", k_stab, a_hi, k_hi), ("krec_ahi", k_rec, a_hi, k_hi),
                        ("krec_a1", k_rec, 1.0, k_hi), ("krec_ahi_lever1", k_rec, a_hi, k_al)):
    r = steady(Gdes, k, a, lv)
    drop[f"op_{label}"] = dict(**drop_at(r["arm"]/lv, Gdes - r["arm"], lv), share=r["share"], k=k, a=a)

R = dict(
    SYNTHETIC_drops=True,
    inputs=dict(k_hi=k_hi, k_lo=k_lo, k_nom=k_nom, k_aligned=k_al, T_need=T_need, T_slip_lo=T_slip, T_slip_hi=T_slip_hi,
                T_arm_op=T_arm_op, T_arm_hard=T_arm_hard, T_clamp=T_clamp, L_link_mm=P["L_link"].m_as("mm"),
                G_fah=G_fah.m_as("N*m"), G_cup=G_cup.m_as("N*m"), L_ref=L1, G_dev=G_dev.to("N*m").m_as("N*m"),
                share_lim=P["share_lim"], share_margin=P["share_margin"], share_tgt=share_tgt, a_hi=a_hi,
                k_round=P["k_round"], probe_frac=pf, probe_fixed=pfix, lever_design=P["lever_design"],
                L_fah_FC=[x.m_as("N*m") for x in P["L_fah_FC"]], L_cup_N3=[x.m_as("N*m") for x in P["L_cup_N3"]],
                L_N3_hi_exact=refs["N3_cup_hi"], m_cup=P["m_cup"].m_as("kg"), m_body=P["m_body"].m_as("kg"),
                G_design=Gdes, J=J, rate_b=rate, sto_b_ms=sto*1e3, t_catch_ms=tc*1e3, drop_lim=dlim, Th_clamp=Th_clamp,
                kT_clamp=k_hi*T_clamp, cap_arm_HE_derived=T_need*k_hi, ten_over_khi=T_arm_hard/k_hi, cv_biceps=cv, cv_pct=cv*100,
                F_pinch=P["F_pinch"].m_as("N"), s_rail_max_mm=P["s_rail_max"].m_as("m")*1e3, s_tol=P["s_tol"],
                theta_b_deg=P["theta_b"].m_as("deg"), assist_frac=P["assist_frac"], spread=spread),
    k=dict(bound_exact=k_bound, stab_exact=k_stab_exact, stab=k_stab, probe_exact_pkg=kx_pkg_slip, probe_exact_n3=kx_n3_slip,
           probe_exact_pkg_need=kx_pkg_need, probe_fixed_slip=kx_fixed_slip, probe_fixed_need=kx_fixed_need,
           probe_exact_pkg_a1=kx_pkg_slip_a1, recommended=k_rec, current=1.0, fallback_uncomp=k_fb, fallback_exact=k_fb_exact,
           k_probe_exact=k_probe_exact),
    need_basis=dict(recalc=need_recalc, by_lever=need_basis, lever_min_slip=lever_min_slip, lever_min_clamp=lever_min_clamp,
                    frac_grid_fail_slip=frac_grid_fail_slip, frac_grid_fail_clamp=frac_grid_fail_clamp,
                    s_min_RevU=s_min_RevU, lever_rail=lever_rail),
    table=tab, satm=satm, felt_mult=felt_mult, probe_peaks=probe_peaks, probe_lever=probe_lever,
    lever_min_probe=lever_min_probe, lever_min_noprobe=lever_min_noprobe, arm_peak_max=arm_peak_max,
    sweep=sweep, a_cross=a_cross, sens_thr=sens_thr, a_cv_hi=a_cv_hi,
    frame=frame, fb_probe=fb_probe, drop=drop,
    share_unsat={f"{k:.2f}": {str(a): share_unsat(k, a) for a in P["a_grid"]} for k in KS},
    a_grid=list(P["a_grid"]), load_mult=list(mults), KS=list(KS),
    levers={nm: lv for nm, lv in LEVERS},
)
R["pct"] = dict(margin_slip={nm: 100*v["margin_slip"] for nm, v in need_basis.items()},
                frac_grid_fail_slip=100*frac_grid_fail_slip, frac_grid_fail_clamp=100*frac_grid_fail_clamp,
                share_k_rec_a1=100*share_unsat(k_rec, 1.0), share_k_rec_ahi=100*share_unsat(k_rec, a_hi),
                user_share_k_rec_a1=1.0 - share_unsat(k_rec, 1.0), user_share_k1_a1=1.0 - share_unsat(1.0, 1.0),
                user_share_k_rec_a06=1.0 - share_unsat(k_rec, 0.6), margin_to_lim_k_rec=P["share_lim"] - share_unsat(k_rec, a_hi),
                margin_to_lim_k_stab=P["share_lim"] - share_unsat(k_stab, a_hi))
json.dump(R, open("/workspace/exo/default_k_out.json", "w"), indent=1)
print("k_stab", k_stab, "k_probe_exact", k_probe_exact, "k_rec", k_rec, "k_fb", k_fb)
print("need_recalc", need_recalc, "lever_min_slip", lever_min_slip, "lever_min_clamp", lever_min_clamp)
for nm, v in need_basis.items(): print(nm, {kk: (round(x, 4) if isinstance(x, float) else x) for kk, x in v.items()})
print("kx", kx_pkg_slip, kx_pkg_need, kx_n3_slip, kx_fixed_slip, kx_fixed_need)
print("a_cross", a_cross)
for k, v in drop.items(): print(k, {kk: (round(x, 3) if isinstance(x, float) else x) for kk, x in v.items()})
print("lever_min_probe", lever_min_probe, "arm_peak_max", arm_peak_max)
