"""SN5_DailyLiving_RevB calc script, Rev B, 2026-12-03 (Hardware Engineer). Fact Checker round-1 fixes on Rev A; this is FC round 2 of 3.
S-N5 sizing recomputed for the daily-living target (Charlie 2026-12-02 via Seren): 2 kg payload, 50 % assist,
180 deg/s, 1,000 deg/s^2, lever k = 1.0 .. k_hi (fitting rule, Charlie 2026-11-28), joint clamp 6.304 N*m, bench-only v1.
GOVERNING cuff torque cap (arm side, 100 mm placeholder axis) = 10 N*m (Charlie decision 2026-12-03 ~01:55 KST; a decision, NOT a sourced
limit). The 8 N*m figure is kept only as a reference comparison (Rev A felt cap), never counted in the pass count.
Felt-torque need is reported under three assist definitions side by side (human-only / without rotor / device + rotor); no pick (Charlie's call).
Every number in SN5_DailyLiving_Package_RevB.md comes from this file via SN5_DailyLiving_RevB_out.json.

Change log Rev A -> Rev B (FC round 1 row # -> change): #8 three assist definitions side by side, verdict conditional (and cap now 10 N*m);
#9 need without rotor computed, full need shown as labeled alternative; #10 anthropometry sensitivity (de Leva, payload offset, forearm length);
#15 back-driven span terms added; #17 lever-error sensitivity and allowable dk; #18 firmware-cap-versus-clamp k flagged; #22 steel yield labeled
unverified, SF margin shown; #23 aluminium on 241 MPa minimum-yield basis (unverified), 276 MPa kept as typical alternative, check count updated;
#24 'shafts pass' removed (torsion only); #25 lever stack relabeled not independent; #28 mass placeholder and not-included items; #29 cuff force
at both lever arms and cuff pressure vs an area assumption; #26 and #31 stay not computed.

Sources (read-only, never edited):
  calc_revC.py            imported: arm model inputs, drivetrain, interface lever range, clearance, stack, mass/cost (cross-checked)
  benchC_rules_out.json   read: Rev U limiter forward slip hi, k range, planetary spread, 141.3 mm rail stop
  SN5_RevV_out.json       read: old need 4.838 N*m, limiter low slip 5.148 N*m, clamp 6.304 N*m (cross-checked)
  calc_SN5.py             NOT imported (slow; its arm_model and min-jerk replay are re-implemented here and the old
                          4.838 N*m need is reproduced as a cross-check assert)
Frames: arm torque = k x joint torque (Rev U / Rev V basis). Need is computed ARM side; joint need = need / k.
Run: python3 calc_SN5_DailyLiving_RevB.py ; python3 render_SN5_DailyLiving_RevB_md.py ; python3 numcheck_SN5_DailyLiving_RevB.py
"""
import json, math, copy
from pathlib import Path
import numpy as np
import pint

u = pint.UnitRegistry(); Q = u.Quantity
ROOT = Path("/workspace/exo")
RU = json.loads((ROOT / "benchC_rules_out.json").read_text())
RV = json.loads((ROOT / "SN5_RevV_out.json").read_text())
g = Q(9.80665, "m/s^2")

# =============================== PARAMETER BLOCK ===============================
# tag: G = given by Charlie/Seren (2026-12-02 parameter block or earlier decision), C = carried from Rev C / Rev U / Rev V,
#      A = ASSUMPTION (unsourced, swept), V = value that must be verified against a datasheet or standard
P = dict(
    # ---- target (G)
    m_pay=Q(2.0, "kg"), assist=0.50, w_pk=Q(180, "deg/s"), a_pk=Q(1000, "deg/s^2"),
    T_cap=Q(10.0, "N*m"),     # GOVERNING arm-side cuff cap at 100 mm device axis: Charlie decision 2026-12-03, UNSOURCED placeholder
    T_ref8=Q(8.0, "N*m"),     # Rev A 'felt' cap, REFERENCE comparison only (not counted in the pass count), UNSOURCED placeholder
    k_lo=1.0,                                            # fitting rule: lever >= 1 over the whole ROM (Charlie 2026-11-28)
    T_clamp=Q(6.304261267443454, "N*m"),                 # joint clamp = 10 N*m / k_hi (Rev U D-1; equals T_cap / k_hi)
    m_arm_lim=Q(1.5, "kg"),   # m_arm_lim: UNSOURCED placeholder (A)
     T_amb_lo=Q(0, "degC"), T_amb_hi=Q(40, "degC"), e_axis=Q(100, "mm"),
    n_people_BA15=59,                                    # user-catch bench test, moved to a later version (G)
    # ---- arm model (C: Rev C A1-A4, calc_SN5 arm_model)
    m_body=Q(80, "kg"), f_forearm=0.016, f_hand=0.006, L_fa=Q(0.27, "m"), com_fa=0.430, rg_fa=0.303,
    hand_off=Q(0.06, "m"), pay_off=Q(0.08, "m"), m_dev_fa=Q(0.30, "kg"), r_dev_fa=Q(0.12, "m"),
    m_carr=Q(0.04, "kg"), s_mid=Q(175, "mm"),
    b_h=Q(0.0, "N*m*s/rad"),                             # C (calc_SN5 S12): relaxed-arm viscous term, 0 = defensible bound
    rom_lo=Q(5, "deg"), rom_hi=Q(130, "deg"), rom_step=Q(1, "deg"),
    # ---- drivetrain (C: Rev C A9/A10, required specs, not parts)
    N_pl=6, eta_pl=0.90, N_cap=5, eta_cap=0.95, J_rot=Q(0.5e-5, "kg*m^2"),
    Kt=Q(0.10, "N*m/A"), R_ll=Q(0.6, "ohm"), Tm_pk=Q(1.0, "N*m"), Tm_cont=Q(0.35, "N*m"),
    n_cell=6, V_cell_min=Q(3.0, "V"), V_cell=Q(3.6, "V"),
    # ---- limiter (C: Rev U / Rev V)
    lim_lo=Q(5.147729527785076, "N*m"), lim_hi=Q(5.689595793867717, "N*m"), spread=1.2246683189969385,
    k_hi=1.5862286754583168, k_lo_iface=0.4137713245416833, guard_dk=0.0471,
    T_need_old=Q(4.838036096752376, "N*m"),
    # ---- assumptions (A)
    lim_margin=1.05,       # A: limiter low slip >= 1.05 x joint need (no source; swept 1.00-1.10)
    ideal_link=True,       # A: lossless lever, so joint speed = k x elbow speed (power conserved)
    T_wmax=Q(125, "degC"), T_rate_amb=Q(25, "degC"), alpha_cu=Q(0.00393, "1/K"),  # A/V winding limit + rating ambient
    SF_motor=1.5, SF_speed=1.2, SF_therm=1.5, SF_shaft=3.0, SF_mass=1.0,
    Sy_steel=Q(250, "MPa"),  # A/V: UNVERIFIED generic steel yield placeholder, must be verified against datasheet (FC #22)
    Sy_al=Q(241, "MPa"),     # V: minimum-guaranteed yield basis FC cites for 6061-T6 (FC #23); UNVERIFIED by me, must be verified against datasheet/standard
    Sy_al_typ=Q(276, "MPa"), # C: Rev A typical-yield value, kept only as a labeled alternative
    d_carried=Q(13, "mm"),   # C: shaft diameter selected in Rev A (typical-yield basis), re-checked against the minimum-yield basis
    Kts=2.0,                 # A: torsional stress concentration at a keyway/flat (placeholder, must verify)
    d_step=Q(1, "mm"),       # shaft diameter rounded up to whole mm
    ds=Q(3.0, "mm"), dd=Q(0.5, "mm"),   # C (Rev V ASSUMPTION): lever measurement error bounds s and d (UNSOURCED, lever accuracy must be verified)
    s_stop=Q(141.32914737433347, "mm"), # C: rail lower stop on s (benchC_rules s_gov_postol_mm), asserted against the json
    dk_FC=0.0706,                       # A: FC round-1 #17 example lever error (true lever above measured lever)
    f_contact=0.5,                      # A: UNSOURCED fraction of the projected cuff area that carries load (swept 0.25-1.0)
    d_off=Q(0.02, "m"),                 # A: anthropometry sweep, +-2 cm on payload offset and on forearm length (FC #10)
    # de Leva (1996) male segment parameters as I recall them, tag V: MUST be verified against the table (FC to check)
    dl_f_forearm=0.0162, dl_com_fa=0.4574, dl_rg_fa=0.276, dl_f_hand=0.0061,
    clr_min=Q(10, "mm"), n_clr=1251, clr_tab_step=Q(25, "deg"),
    w_bd_old=Q(1066, "deg/s"),   # C: calc_SN5 S19b back-drive bus design speed (context only, not used)
    proof_fac=1.5, t_T4=Q(1, "s"),  # A: bench proof-torque factor and peak-torque dwell
    # Rev C clearance and hard-stop geometry (C)
    uc_dist=Q(60, "mm"), r_ua=Q(45, "mm"), r_fa=Q(40, "mm"), shell_t=Q(4, "mm"), r_cuff=Q(0.175, "m"), cuff_l=Q(0.15, "m"),
    stack=[("stop pin hole true position", 0.05), ("pin dia", 0.0125), ("stop face on link", 0.10), ("link bore to axis", 0.02)],
    r_stop=Q(20, "mm"), stop_ang_lim=Q(1.0, "deg"),
    # old min-jerk reach (C, calc_SN5 replay) used only to reproduce the old 4.838 N*m need
    th_a=Q(20, "deg"), th_b=Q(110, "deg"), f_loop=Q(1000, "Hz"),
    # rough cost (estimate only, Rev C cost items, USD)
    cost=dict(motor=150, gearbox=120, drive=150, emg_frontend=200, encoders=60, machined_parts=400, cuffs_straps=80,
              battery=120, clutch_bearings=60, rail_carriage_pivot=80, misc=100),
)
SWEEP = dict(
    m_pay=[0.0, 0.5, 1.0, 1.5, 2.0, 2.5, 3.0], assist=[0.30, 0.40, 0.50, 0.60, 0.70],
    k_lo=[0.4138, 0.6, 0.8, 0.9529, 1.0, 1.1, 1.2, 1.3],
    w_pk=[120, 150, 180, 210, 240], a_pk=[500, 750, 1000, 1250, 1500], T_cap=[8.0, 10.0],
    b_h=[0.0, 0.1, 0.5], m_body=[60, 80, 100], lim_margin=[1.00, 1.05, 1.10],
    Sy_steel=[200, 250, 350], Sy_al=[241, 276], Tm_pk=[0.8, 1.0, 1.2], Kts=[1.0, 2.0, 3.0], ideal_link=[True, False],
    V_cell_min=[3.0, 3.3, 3.6],
)
# ==============================================================================

def arm_model(P, payload=True, dev=True, rot=True):
    """calc_SN5 arm_model: J = Rev C J (arm + payload + device) + reflected rotor + carriage; Mr adds carriage."""
    m_fa = P["f_forearm"]*P["m_body"]; m_h = P["f_hand"]*P["m_body"]
    r_fa = P["com_fa"]*P["L_fa"]; r_h = P["L_fa"]+P["hand_off"]; r_p = P["L_fa"]+P["pay_off"]
    mp = P["m_pay"] if payload else Q(0, "kg")
    N = P["N_pl"]*P["N_cap"]
    md = P["m_dev_fa"] if dev else Q(0, "kg"); mc = P["m_carr"] if dev else Q(0, "kg"); Jr = P["J_rot"] if rot else Q(0, "kg*m^2")
    J = (m_fa*(r_fa**2 + (P["rg_fa"]*P["L_fa"])**2) + m_h*r_h**2 + mp*r_p**2 + md*P["r_dev_fa"]**2
         + Jr*N**2 + mc*P["s_mid"]**2).to("kg*m^2")
    Mr = (m_fa*r_fa + m_h*r_h + mp*r_p + md*P["r_dev_fa"] + mc*P["s_mid"]).to("kg*m")
    return J, Mr, m_fa.to("kg"), m_h.to("kg")

def minjerk(th0, D, Tm, dt):
    t = np.arange(0, Tm, dt); x = t/Tm
    s = 10*x**3-15*x**4+6*x**5; sd = (30*x**2-60*x**3+30*x**4)/Tm; sdd = (60*x-180*x**2+120*x**3)/Tm**2
    return th0 + D*s, D*sd, D*sdd

def old_need(P):
    """Reproduce calc_SN5 replay need: 0.5*(J*al + Mr*g*sin th) on the 20->110->20 deg min-jerk reach at Rev C 180 deg/s."""
    Pc = dict(P); Pc["m_pay"] = Q(2.0, "kg"); Pc["m_body"] = Q(80, "kg"); Pc["J_rot"] = Q(0.5e-5, "kg*m^2")
    J, Mr, _, _ = arm_model(Pc); J = J.m_as("kg*m^2"); Mr = Mr.m_as("kg*m")
    a, b = P["th_a"].m_as("rad"), P["th_b"].m_as("rad"); D = b-a
    Tm = 1.875*D/Q(180, "deg/s").m_as("rad/s"); dt = 1/P["f_loop"].m_as("Hz")
    up = minjerk(a, D, Tm, dt); dn = minjerk(b, -D, Tm, dt)
    th = np.concatenate([up[0], dn[0]]); al = np.concatenate([up[2], dn[2]])
    Tc = 0.5*(J*al + Mr*g.m*np.sin(th))
    return float(np.max(np.abs(Tc))), float(5.7735*D/Tm**2), Tm

def compute(P):
    R = {}; chk = {}; chk8 = {}       # chk = governing 10 N*m checks (counted); chk8 = 8 N*m reference checks (not counted)
    ndef = P.get("need_def", "full")      # 'full' = device + rotor (sizing basis), 'no_rotor', 'human' = human arm + payload only
    J, Mr, m_fa, m_h = arm_model(P, dev=(ndef != "human"), rot=(ndef == "full"))
    w = P["w_pk"].to("rad/s"); a = P["a_pk"].to("rad/s^2")
    th = np.radians(np.arange(P["rom_lo"].m_as("deg"), P["rom_hi"].m_as("deg") + 1e-9, P["rom_step"].m_as("deg")))
    # --- 3.1 coincident worst-case need (design basis): gravity max over ROM + peak accel + viscous at peak speed
    Tg = (Mr*g*np.sin(th)).to("N*m"); i_g = int(np.argmax(Tg.m))
    T_g = Tg[i_g]; T_in = (J*a/u.rad).to("N*m"); T_v = (P["b_h"]*w).to("N*m")
    T_req = T_g + T_in + T_v; need = (P["assist"]*T_req).to("N*m")
    T_hold = (P["assist"]*T_g).to("N*m")                       # static hold, forearm horizontal (continuous case)
    R.update(m_fa=m_fa.m, m_h=m_h.m, J=J.m, Mr=Mr.m, th_gmax=math.degrees(th[i_g]), T_g=T_g.m, T_in=T_in.m, T_v=T_v.m,
             T_req=T_req.m, need=need.m, T_hold=T_hold.m, w_rad=w.m, a_rad=a.m)
    # --- 3.2 profile check: min-jerk moves that hit both w_pk and a_pk, started at every ROM angle, both directions
    Tm = 5.7735*w.m/(1.875*a.m); D = w.m*Tm/1.875
    dt = 1/P["f_loop"].m_as("Hz"); prof_T = 0.0; prof_P = 0.0; prof_th = 0.0
    starts = np.arange(P["rom_lo"].m_as("rad"), P["rom_hi"].m_as("rad") - D + 1e-9, math.radians(1.0))
    for s0 in starts:
        for th0, dD in ((s0, D), (s0 + D, -D)):
            tt, ww, aa = minjerk(th0, dD, Tm, dt)
            Tc = P["assist"]*(J.m*aa + Mr.m*g.m*np.sin(tt) + P["b_h"].m_as("N*m*s/rad")*ww)
            j = int(np.argmax(np.abs(Tc)))
            if abs(Tc[j]) > prof_T: prof_T = float(abs(Tc[j])); prof_th = math.degrees(tt[j])
            prof_P = max(prof_P, float(np.max(Tc*ww)))
    R.update(prof_D=math.degrees(D), prof_Tm=Tm, prof_need=prof_T, prof_th=prof_th, prof_P=prof_P,
             prof_n=int(len(starts)), prof_ref8_margin=P["T_ref8"].m_as("N*m") - prof_T, prof_cap_margin=P["T_cap"].m_as("N*m") - prof_T,
             prof_j_klo=prof_T/P["k_lo"], prof_j_khi=prof_T/P["k_hi"], hold_j_khi=T_hold.m/P["k_hi"],
             start_arm=P["assist"]*T_in.m, start_j_klo=P["assist"]*T_in.m/P["k_lo"], start_j_khi=P["assist"]*T_in.m/P["k_hi"])
    # --- 3.3 lever frame: joint need over k
    k_lo, k_hi = P["k_lo"], P["k_hi"]; nd = need.m
    R.update(nj_klo=nd/k_lo, nj_khi=nd/k_hi, hold_j_klo=T_hold.m/k_lo, need_ratio_old=nd/P["T_need_old"].m_as("N*m"),
             need_delta_old=nd - P["T_need_old"].m_as("N*m"))
    Tf, Tp = P["T_ref8"].m_as("N*m"), P["T_cap"].m_as("N*m")      # Tf = 8 N*m REFERENCE only; Tp = 10 N*m GOVERNING cap
    R.update(ref8_margin=Tf - nd, ref8_over_pct=100*(nd/Tf - 1), peak_margin=Tp - nd, peak_SF=Tp/nd, ref8_SF=Tf/nd)
    chk["need <= 10 N*m cap (any k)"] = bool(nd <= Tp)
    chk8["need <= 8 N*m reference (any k)"] = bool(nd <= Tf)
    # --- 3.4 existing limiter and clamp vs new need
    lo, hi, cl = P["lim_lo"].m_as("N*m"), P["lim_hi"].m_as("N*m"), P["T_clamp"].m_as("N*m")
    r_band = hi/lo
    R.update(r_band=r_band, lim_k_min=nd/lo, clamp_k_min=nd/cl, lim_margin_klo=lo - nd/k_lo, clamp_margin_klo=cl - nd/k_lo,
             lim_hi_felt_khi=hi*k_hi, clamp_felt_khi=cl*k_hi, hold_margin_lim=lo - T_hold.m/k_lo,
             lim_ref8_k_over=Tf/hi, lim_cap_k_over=Tp/hi)
    chk["existing limiter low slip >= joint need at k_lo"] = bool(lo >= nd/k_lo)
    chk["existing clamp >= joint need at k_lo"] = bool(cl >= nd/k_lo)
    chk["existing limiter low slip >= static hold at k_lo"] = bool(lo >= T_hold.m/k_lo)
    chk["existing limiter high slip x k_hi <= 10 N*m cap"] = bool(hi*k_hi <= Tp)
    chk8["existing limiter high slip x k_hi <= 8 N*m reference"] = bool(hi*k_hi <= Tf)
    chk["existing clamp x k_hi <= 10 N*m cap"] = bool(cl*k_hi <= Tp + 1e-9)
    # --- 3.5 required limiter for new need (fixed, full range k_lo..k_hi) and per-k set limiter
    lo_req = P["lim_margin"]*nd/k_lo; hi_req = lo_req*r_band; cl_req = lo_req*P["spread"]
    span = k_hi/k_lo; span_allow_ref8 = Tf/(nd*P["lim_margin"]*r_band); span_allow_peak = Tp/(nd*P["lim_margin"]*r_band)
    span_bd_ref8 = Tf/(nd*P["lim_margin"]*P["spread"]); span_bd_peak = Tp/(nd*P["lim_margin"]*P["spread"])   # back-driven term (FC #15)
    R.update(lo_req=lo_req, hi_req=hi_req, cl_req=cl_req, felt_hi_khi=hi_req*k_hi, felt_cl_khi=cl_req*k_hi,
             span=span, span_allow_ref8=span_allow_ref8, span_allow_peak=span_allow_peak,
             span_bd_ref8=span_bd_ref8, span_bd_peak=span_bd_peak, span_gov_peak=min(span_allow_peak, span_bd_peak),
             khi_max_ref8=k_lo*span_allow_ref8, khi_max_peak=k_lo*span_allow_peak, khi_max_bd_peak=k_lo*span_bd_peak,
             klo_min_ref8=k_hi/span_allow_ref8, klo_min_peak=k_hi/span_allow_peak, klo_min_bd_peak=k_hi/span_bd_peak,
             need_max_fixed_ref8=Tf/(P["lim_margin"]*r_band*span), need_max_fixed_peak=Tp/(P["lim_margin"]*r_band*span),
             perk_felt_hi=nd*P["lim_margin"]*r_band, perk_felt_cl=nd*P["lim_margin"]*P["spread"])
    R.update(perk_cl_over=R["perk_felt_cl"] - Tp, lim_hi_ref8_margin=Tf - hi*k_hi, lim_hi_cap_margin=Tp - hi*k_hi, clamp_felt_margin=Tp - cl*k_hi,
             pl_rating_req=hi_req/(P["N_cap"]*P["eta_cap"]), T3_lim_j=Tp/k_hi, user_bd_j=Tp/k_lo)
    chk8["fixed limiter, full range, slip-hi x k_hi <= 8 N*m reference"] = bool(hi_req*k_hi <= Tf)
    chk["fixed limiter, full range, slip-hi x k_hi <= 10 N*m cap"] = bool(hi_req*k_hi <= Tp)
    chk["fixed limiter, full range, back-driven clamp x k_hi <= 10 N*m cap"] = bool(cl_req*k_hi <= Tp)
    chk8["per-k set limiter, slip-hi felt <= 8 N*m reference"] = bool(R["perk_felt_hi"] <= Tf)
    chk["per-k set limiter, slip-hi felt <= 10 N*m cap"] = bool(R["perk_felt_hi"] <= Tp)
    chk["per-k set limiter, back-driven felt <= 10 N*m cap"] = bool(R["perk_felt_cl"] <= Tp)
    # --- lever-accuracy sensitivity of the per-k limiter (FC #17): measured lever k_m, true lever k_m + dk; felt slip-hi = perk_felt_hi * (k_m + dk)/k_m
    R.update(dk_rel_allow_cap=Tp/R["perk_felt_hi"] - 1, dk_rel_allow_ref8=Tf/R["perk_felt_hi"] - 1,
             dk_allow_klo=k_lo*(Tp/R["perk_felt_hi"] - 1), dk_allow_khi=k_hi*(Tp/R["perk_felt_hi"] - 1),
             felt_dkFC_klo=R["perk_felt_hi"]*(k_lo + P["dk_FC"])/k_lo, felt_dkFC_khi=R["perk_felt_hi"]*(k_hi + P["dk_FC"])/k_hi,
             dk_FC=P["dk_FC"], cl_dk0=R["perk_felt_cl"])
    # --- firmware joint cap T_cap / k versus the fixed joint clamp (FC #18)
    R.update(fw_cap_klo=Tp/k_lo, fw_cap_khi=Tp/k_hi, fw_k_over_clamp=Tp/cl, fw_ref8_klo=Tf/k_lo, fw_ref8_k_over_clamp=Tf/cl)
    # guard band: fitted lever may read high by guard_dk, so true lever can be k_lo - guard
    k_g = k_lo - P["guard_dk"]
    R.update(k_guard=k_g, nj_guard=nd/k_g, lo_req_guard=P["lim_margin"]*nd/k_g,
             felt_hi_khi_guard=P["lim_margin"]*nd/k_g*r_band*k_hi)
    # lever measurement stack at s = d = device axis (k = 1)
    s0 = P["e_axis"].m_as("mm"); d0 = s0
    dk_wc = (s0 + P["ds"].m_as("mm"))/(d0 - P["dd"].m_as("mm")) - s0/d0
    dk_rss = math.hypot(P["ds"].m_as("mm")/d0, s0*P["dd"].m_as("mm")/d0**2)
    R.update(dk_wc=dk_wc, dk_rss=dk_rss)
    st_ = P["s_stop"].m_as("mm"); dsm = P["ds"].m_as("mm"); ddm = P["dd"].m_as("mm")
    def dk_at(s_, k_): d_ = s_/k_; return (s_ + dsm)/(d_ - ddm) - k_
    R.update(dk_stop_klo=dk_at(st_, k_lo), dk_stop_khi=dk_at(st_, k_hi), dk_s100_khi=dk_at(s0, k_hi), s_stop=st_,
             dk_stop_klo_ok=bool(dk_at(st_, k_lo) <= R["dk_rel_allow_cap"]*k_lo), dk_stop_khi_ok=bool(dk_at(st_, k_hi) <= R["dk_rel_allow_cap"]*k_hi),
             dk_wc_ok_allow=bool(dk_wc <= R["dk_allow_klo"]))
    chk["lever stack WC <= guard band (NOT independent, FC #25)"] = bool(dk_wc <= P["guard_dk"])
    # --- 3.6 drive: gear chain, torque, speed, power
    N = P["N_pl"]*P["N_cap"]; eta = P["eta_pl"]*P["eta_cap"]
    kspd = k_hi if P["ideal_link"] else 1.0
    wj = (w*kspd); aj = (a*kspd)
    T_j_pk = nd/k_lo; T_j_cont = T_hold.m/k_lo
    Tm_need = (Q(T_j_pk, "N*m")/(N*eta) + P["J_rot"]*aj*N/u.rad).to("N*m")
    Tm_cont_need = (Q(T_j_cont, "N*m")/(N*eta)).to("N*m")
    w_cap = (wj*P["N_cap"]).to("rpm"); w_m = (wj*N).to("rpm")
    I_pk = (Tm_need/P["Kt"]).to("A"); I_cont = (Tm_cont_need/P["Kt"]).to("A")
    dT_hot = (P["T_wmax"].to("K") - Q(20, "degC").to("K")).m
    R_hot = P["R_ll"]*(1 + P["alpha_cu"].m_as("1/K")*dT_hot)
    Ke = Q(P["Kt"].m_as("N*m/A"), "V*s/rad")
    V_min = P["n_cell"]*P["V_cell_min"]
    w_avail = ((V_min - I_pk*R_hot)/Ke).to("rpm")
    derate = math.sqrt((P["T_wmax"].m_as("degC") - P["T_amb_hi"].m_as("degC"))/(P["T_wmax"].m_as("degC") - P["T_rate_amb"].m_as("degC")))
    Tm_cont_40 = P["Tm_cont"]*derate
    P_out = (Q(nd, "N*m")*w/u.rad).to("W")
    P_in = (P_out/eta + I_pk**2*R_hot).to("W")
    R.update(N=N, eta=eta, kspd=kspd, wj_degs=wj.m_as("deg/s"), wj_rad=wj.m_as("rad/s"), w_cap=w_cap.m, w_m=w_m.m,
             T_j_pk=T_j_pk, T_j_cont=T_j_cont, T_j_pk_spec=T_j_pk*P["SF_motor"],
             Tm_need=Tm_need.m, Tm_cont_need=Tm_cont_need.m, Tm_pk_spec=Tm_need.m*P["SF_motor"],
             Tm_cont_spec_40=Tm_cont_need.m*P["SF_therm"], Tm_cont_spec_25=Tm_cont_need.m*P["SF_therm"]/derate,
             w_m_spec=w_m.m*P["SF_speed"], I_pk=I_pk.m, I_cont=I_cont.m, R_hot=R_hot.m, V_min=V_min.m,
             w_avail=w_avail.m, derate=derate, Tm_cont_40=Tm_cont_40.m,
             Tm_SF=P["Tm_pk"].m_as("N*m")/Tm_need.m, spd_SF=w_avail.m/w_m.m, therm_SF=Tm_cont_40.m/Tm_cont_need.m,
             P_out=P_out.m, P_in=P_in.m, P_m_spec=P_out.m/eta*P["SF_motor"],
             stall_j=P["Tm_pk"].m_as("N*m")*N*eta, firm_cap_j_klo=Tp/k_lo, firm_cap_j_khi=Tp/k_hi)
    chk["motor peak torque SF >= 1.5 (Rev C spec 1.0 N*m)"] = bool(R["Tm_SF"] >= P["SF_motor"])
    chk["motor speed SF >= 1.2 at k_hi, empty pack, hot winding"] = bool(R["spd_SF"] >= P["SF_speed"])
    chk["motor continuous SF >= 1.5 at 40 C (Rev C spec 0.35 N*m)"] = bool(R["therm_SF"] >= P["SF_therm"])
    chk["motor stall at joint > required limiter slip-hi (limiter, not motor, is the ceiling)"] = bool(R["stall_j"] > hi_req)
    # --- 3.7 shaft (joint output shaft, solid, torsion)
    T_sh = max(Tp/k_lo, cl_req, cl)       # user-imposed peak at k_lo, or the back-driven clamp, whichever is higher
    def d_req(Sy):
        tau = 0.577*Sy.m_as("MPa")
        return (16*T_sh*1e3*P["SF_shaft"]*P["Kts"]/(math.pi*tau))**(1/3)
    dst = P["d_step"].m_as("mm"); dcar = P["d_carried"].m_as("mm")
    shaft = {}
    for nm, Sy in (("steel", P["Sy_steel"]), ("al", P["Sy_al"]), ("al_typ", P["Sy_al_typ"])):
        dr = d_req(Sy); dc = math.ceil(dr/dst - 1e-9)*dst
        tau_c = 16*T_sh*1e3*P["Kts"]/(math.pi*dc**3); tau_car = 16*T_sh*1e3*P["Kts"]/(math.pi*dcar**3)
        shaft[nm] = dict(Sy=Sy.m_as("MPa"), d_req=dr, d_sel=dc, tau=tau_c, SF=0.577*Sy.m_as("MPa")/tau_c,
                         tau_car=tau_car, SF_car=0.577*Sy.m_as("MPa")/tau_car, SF_margin=0.577*Sy.m_as("MPa")/tau_c - P["SF_shaft"],
                         Sy_min_for_dsel=P["SF_shaft"]*tau_c/0.577, d_car=dcar)
    chk["shaft (steel, UNVERIFIED yield) SF >= 3 on torsional yield"] = bool(shaft["steel"]["SF"] >= P["SF_shaft"])
    chk["shaft (Al, 241 MPa min-yield basis, at carried 13 mm) SF >= 3 on torsional yield"] = bool(shaft["al"]["SF_car"] >= P["SF_shaft"])
    R.update(T_sh=T_sh, shaft=shaft)
    # --- 5 clearance through ROM (Rev C geometry, 0.1 deg steps) + hard-stop stack
    off_u = (P["r_ua"]+P["shell_t"]).m_as("mm"); off_f = (P["r_fa"]+P["shell_t"]).m_as("mm")
    fc_prox = (P["r_cuff"]-P["cuff_l"]/2).m_as("mm"); pu = np.array([off_u, P["uc_dist"].m_as("mm")])
    ths = np.radians(np.linspace(P["rom_lo"].m_as("deg"), P["rom_hi"].m_as("deg"), P["n_clr"]))
    dmin = np.array([np.linalg.norm(np.array([math.sin(t), -math.cos(t)])*fc_prox + np.array([math.cos(t), math.sin(t)])*off_f - pu) for t in ths])
    ic = int(np.argmin(dmin)); clr_tab = []
    for tdeg in np.arange(P["rom_lo"].m_as("deg"), P["rom_hi"].m_as("deg") + 1e-9, P["clr_tab_step"].m_as("deg")):
        t = math.radians(tdeg)
        clr_tab.append(dict(th=float(tdeg), clr=float(np.linalg.norm(np.array([math.sin(t), -math.cos(t)])*fc_prox + np.array([math.cos(t), math.sin(t)])*off_f - pu))))
    R.update(clr=float(dmin[ic]), clr_th=math.degrees(ths[ic]), clr_margin=float(dmin[ic]) - P["clr_min"].m_as("mm"),
             clr_static=float(dmin[0]), clr_tab=clr_tab, fc_prox=fc_prox)
    chk["cuff clearance >= 10 mm through full ROM"] = bool(R["clr_margin"] >= 0)
    tols = np.array([s[1] for s in P["stack"]]); wc = float(tols.sum()); rss = float(math.sqrt((tols**2).sum()))
    R.update(stack_wc=wc, stack_rss=rss, ang_wc=math.degrees(wc/P["r_stop"].m_as("mm")),
             ang_rss=math.degrees(rss/P["r_stop"].m_as("mm")))
    R["n_stack"] = len(P["stack"]); R["T_proof"] = T_sh*P["proof_fac"]
    R["stop_SF"] = P["stop_ang_lim"].m_as("deg")/R["ang_wc"]
    chk["hard-stop angle WC <= 1 deg"] = bool(R["stop_SF"] >= 1.0)
    # --- 4 mass and cost (Rev C budget; cost = estimate)
    L_link = math.hypot(P["s_mid"].m_as("m"), (P["r_fa"]+P["shell_t"]+Q(10, "mm")).m_as("m"))
    link_m = 0.008*0.025*L_link*2700
    mb = dict(motor=0.15, gearbox=0.12, capstan_joint=0.15, link_upper=link_m, link_fore=link_m, cuffs=0.30,
              rail_carriage_pivot=0.10, clutch=0.06, encoder_ft=0.05, drive_emg_amp=0.08, cabling=0.05)
    R.update(mass=mb, m_arm=sum(mb.values()), m_arm_margin=P["m_arm_lim"].m_as("kg") - sum(mb.values()),
             cost_total=sum(P["cost"].values()), L_link=L_link)
    chk["arm-borne mass <= 1.5 kg (UNSOURCED limit; larger limiter and shaft not in sum)"] = bool(R["m_arm"] <= P["m_arm_lim"].m_as("kg"))
    # --- cuff force and pressure (FC #29): F = T / lever arm; lever-arm basis is undefined in the sources, so both are shown
    La = P["e_axis"].m_as("m"); Ls = P["s_stop"].m_as("m")
    A_proj = P["cuff_l"].m_as("m")*2*P["r_fa"].m_as("m"); A_eff = A_proj*P["f_contact"]
    R.update(cuff_L100=La, cuff_Lstop=Ls, A_proj=A_proj, A_eff=A_eff,
             F_cap_100=Tp/La, F_ref8_100=Tf/La, F_cap_stop=Tp/Ls, F_ref8_stop=Tf/Ls, F_need_100=nd/La, F_need_stop=nd/Ls,
             p_cap_100=Tp/La/A_eff/1e3, p_ref8_100=Tf/La/A_eff/1e3, p_cap_stop=Tp/Ls/A_eff/1e3, p_ref8_stop=Tf/Ls/A_eff/1e3,
             p_need_100=nd/La/A_eff/1e3, p_need_stop=nd/Ls/A_eff/1e3,
             p_sweep=[dict(f=fc_, p_cap_100=Tp/La/(A_proj*fc_)/1e3, p_cap_stop=Tp/Ls/(A_proj*fc_)/1e3) for fc_ in (0.25, 0.5, 1.0)])
    R["chk"] = chk; R["chk8"] = chk8
    return R

R = compute(P)

# ---------------- cross-checks (fail loudly if a carried value drifted) ----------------
import calc_revC as C       # read-only import
old, old_a, old_Tm = old_need(P)
J0, Mr0, _, _ = arm_model(P)
XC = dict(old_need=old, old_apk_degs=math.degrees(old_a), old_Tm=old_Tm)
assert abs(old - P["T_need_old"].m_as("N*m")) < 1e-9, old
assert abs(old - RV["inputs"]["need"]) < 1e-9
assert abs(J0.m - (C.R["J"].m_as("kg*m^2") + C.R["Jref"].m_as("kg*m^2") + C.P["m_carr"].m_as("kg")*C.R["s_mid"].m_as("m")**2)) < 1e-12
assert abs(Mr0.m - (C.R["Mr"].m_as("kg*m") + C.P["m_carr"].m_as("kg")*C.R["s_mid"].m_as("m"))) < 1e-12
assert abs(P["k_hi"] - C.R["if_k_hi"]) < 1e-12 and abs(P["k_lo_iface"] - C.R["if_k_lo"]) < 1e-12
assert abs(P["k_hi"] - RU["revD"]["k_hi"]) < 1e-12 and abs(P["lim_hi"].m - RU["revD"]["prim_fwd_slip_hi"]) < 1e-12
assert abs(P["spread"] - RU["revC"]["spread_planet"]) < 1e-12 and abs(P["lim_hi"].m - RV["inputs"]["slip_hi"]) < 1e-9 and abs(P["k_hi"] - RV["inputs"]["k_hi"]) < 1e-12
assert abs(P["T_clamp"].m - RV["inputs"]["clamp"]) < 1e-9 and abs(P["T_clamp"].m - P["T_cap"].m/P["k_hi"]) < 1e-9
assert abs(P["s_stop"].m - RU["revC"]["s_gov_postol_mm"]) < 1e-9
assert abs(P["lim_lo"].m - RV["inputs"]["slip"]) < 1e-9 and abs(P["lim_lo"].m - P["T_clamp"].m/P["spread"]) < 1e-9
assert abs(R["m_arm"] - C.R["m_arm"].m_as("kg")) < 1e-9 and abs(R["L_link"] - C.R["L_link"].m_as("m")) < 1e-12
assert abs(R["clr"] - C.R["clr_min"].m_as("mm")) < 1e-9 and abs(R["stack_wc"] - C.R["stack_wc"].m_as("mm")) < 1e-12
assert R["cost_total"] == C.R["cost_total"]
assert abs(C.R["T_as"].m_as("N*m") - 0.5*(C.R["Tg_max"].m_as("N*m") + C.R["T_in"].m_as("N*m"))) < 1e-12
XC.update(revC_T_as=C.R["T_as"].m_as("N*m"), revC_J=C.R["J"].m_as("kg*m^2"), Jref=C.R["Jref"].m_as("kg*m^2"))
for kk, vv in (("m_pay", 2.0), ("assist_frac", 0.5)):
    assert abs((C.P[kk].m if hasattr(C.P[kk], "m") else C.P[kk]) - vv) < 1e-12

# ---------------- sensitivity sweeps ----------------
def setp(Pp, name, v):
    if isinstance(P[name], Q): Pp[name] = Q(v, P[name].units)
    else: Pp[name] = v
KEYS = ["need", "nj_klo", "prof_need", "perk_felt_hi", "felt_hi_khi", "Tm_SF", "spd_SF", "P_out"]
sweeps = {}; flips = []
for name, vals in SWEEP.items():
    rows = []
    for v in vals:
        Pp = copy.deepcopy(P); setp(Pp, name, v); r = compute(Pp)
        fl = [c for c in R["chk"] if r["chk"][c] != R["chk"][c]]
        rows.append(dict(v=v, **{k: r[k] for k in KEYS}, shaft_steel=r["shaft"]["steel"]["d_sel"], shaft_al=r["shaft"]["al"]["d_sel"], al_SF_car=r["shaft"]["al"]["SF_car"],
                         flips=[(c, "PASS->FAIL" if R["chk"][c] else "FAIL->PASS") for c in fl]))
        for c in fl: flips.append(dict(param=name, v=v, check=c, dir="PASS->FAIL" if R["chk"][c] else "FAIL->PASS"))
    sweeps[name] = rows

def solve(name, check_fn, lo, hi, n=60):
    """largest value of parameter `name` in [lo, hi] where check_fn(compute) holds (monotone assumed, bisection)."""
    for _ in range(n):
        mid = (lo+hi)/2; Pp = copy.deepcopy(P); setp(Pp, name, mid)
        lo, hi = (mid, hi) if check_fn(compute(Pp)) else (lo, mid)
    return lo
F, Pk = P["T_ref8"].m, P["T_cap"].m      # F = 8 N*m reference, Pk = 10 N*m governing cap
SOLVE = dict(
    assist_cap=solve("assist", lambda r: r["need"] <= Pk, 0.0, 1.0),
    pay_cap=solve("m_pay", lambda r: r["need"] <= Pk, 0.0, 6.0),
    a_cap=solve("a_pk", lambda r: r["need"] <= Pk, 0.0, 3000.0),
    assist_ref8=solve("assist", lambda r: r["need"] <= F, 0.0, 1.0),
    pay_ref8=solve("m_pay", lambda r: r["need"] <= F, 0.0, 5.0),
    a_ref8=solve("a_pk", lambda r: r["need"] <= F, 0.0, 3000.0),
    assist_fixed_ref8=solve("assist", lambda r: r["felt_hi_khi"] <= F, 0.0, 1.0),
    assist_fixed_peak=solve("assist", lambda r: r["felt_hi_khi"] <= Pk and r["felt_cl_khi"] <= Pk, 0.0, 1.0),
    assist_perk_ref8=solve("assist", lambda r: r["perk_felt_hi"] <= F, 0.0, 1.0),
    pay_fixed_peak=solve("m_pay", lambda r: r["felt_hi_khi"] <= Pk and r["felt_cl_khi"] <= Pk, 0.0, 5.0),
    w_speed=solve("w_pk", lambda r: r["spd_SF"] >= P["SF_speed"], 60.0, 400.0),
    Kt_speed=solve("Kt", lambda r: r["spd_SF"] >= P["SF_speed"], 0.03, 0.10),
    pay_perk_peak=solve("m_pay", lambda r: r["perk_felt_hi"] <= Pk and r["perk_felt_cl"] <= Pk, 0.0, 5.0),
    assist_perk_peak=solve("assist", lambda r: r["perk_felt_hi"] <= Pk and r["perk_felt_cl"] <= Pk, 0.0, 1.0),
    pay_therm=solve("m_pay", lambda r: r["therm_SF"] >= P["SF_therm"], 0.0, 5.0),
)
lever_rows = []
for k in (0.4138, 0.6, 0.8, 1.0, 1.1, 1.2, 1.3, 1.4, 1.5, P["k_hi"]):
    nj = R["need"]/k
    lever_rows.append(dict(k=k, nj=nj, lim_ok=bool(P["lim_lo"].m >= nj), clamp_ok=bool(P["T_clamp"].m >= nj),
                           felt_lim_hi=P["lim_hi"].m*k, felt_clamp=P["T_clamp"].m*k, firm_cap_j=Pk/k, firm_ref8_j=F/k,
                           over_clamp=bool(Pk/k > P["T_clamp"].m*(1 + 1e-9)), ref8_over_clamp=bool(F/k > P["T_clamp"].m*(1 + 1e-9)),
                           felt_perk_hi=R["perk_felt_hi"], wj=P["w_pk"].m*k))

# ---------------- three assist definitions side by side (FC #8, #9), each run through the whole compute() ----------------
DEF_LABEL = dict(human="human-only (human arm + payload; no device, carriage or rotor)",
                 no_rotor="without rotor (human + payload + device + carriage; motor carries its rotor)",
                 full="device + rotor (Rev A definition; sizing basis, largest of the three)")
DEFS = {}
for nm in ("human", "no_rotor", "full"):
    Pp = copy.deepcopy(P); Pp["need_def"] = nm; r = compute(Pp)
    DEFS[nm] = dict(label=DEF_LABEL[nm], need=r["need"], J=r["J"], Mr=r["Mr"], ref8_margin=r["ref8_margin"], ref8_pass=bool(r["need"] <= F),
                    cap_margin=r["peak_margin"], cap_SF=r["peak_SF"], cap_pass=bool(r["need"] <= Pk), prof_need=r["prof_need"],
                    prof_ref8_margin=r["prof_ref8_margin"], nj_klo=r["nj_klo"], nj_khi=r["nj_khi"], perk_felt_hi=r["perk_felt_hi"], perk_felt_cl=r["perk_felt_cl"],
                    span_allow_peak=r["span_allow_peak"], span_bd_peak=r["span_bd_peak"], span_allow_ref8=r["span_allow_ref8"],
                    span_bd_ref8=r["span_bd_ref8"], perk_hi_ok=bool(r["perk_felt_hi"] <= Pk), perk_cl_ok=bool(r["perk_felt_cl"] <= Pk))
assert abs(DEFS["full"]["need"] - R["need"]) < 1e-12

# ---------------- anthropometry sensitivity (FC #10) ----------------
def need_quick(Pp, ndef):
    J_, Mr_, _, _ = arm_model(Pp, dev=(ndef != "human"), rot=(ndef == "full"))
    th_ = np.radians(np.arange(Pp["rom_lo"].m_as("deg"), Pp["rom_hi"].m_as("deg") + 1e-9, Pp["rom_step"].m_as("deg")))
    Tg_ = float(np.max((Mr_*g*np.sin(th_)).to("N*m").m)); Tin_ = (J_*Pp["a_pk"]/u.rad).to("N*m").m; Tv_ = (Pp["b_h"]*Pp["w_pk"].to("rad/s")).to("N*m").m
    return Pp["assist"]*(Tg_ + Tin_ + Tv_)
assert abs(need_quick(P, "full") - R["need"]) < 1e-12
cases = []
def case(label, **kw):
    Pp = copy.deepcopy(P); Pp.update(kw); return label, Pp
cases = [case("base (Winter segment table, A1/A2)"),
         case("de Leva male segment parameters (V)", f_forearm=P["dl_f_forearm"], com_fa=P["dl_com_fa"], rg_fa=P["dl_rg_fa"], f_hand=P["dl_f_hand"]),
         case("payload offset - 2 cm", pay_off=P["pay_off"] - P["d_off"]), case("payload offset + 2 cm", pay_off=P["pay_off"] + P["d_off"]),
         case("forearm length - 2 cm", L_fa=P["L_fa"] - P["d_off"]), case("forearm length + 2 cm", L_fa=P["L_fa"] + P["d_off"])]
ANTH = dict(rows=[], spread={}, FC_deleva=8.162)
for lab, Pp in cases:
    row = dict(case=lab)
    for nm in ("human", "no_rotor", "full"):
        nd_ = need_quick(Pp, nm); row[nm] = nd_; row[nm + "_m8"] = F - nd_; row[nm + "_m10"] = Pk - nd_
    ANTH["rows"].append(row)
for nm in ("human", "no_rotor", "full"):
    v_ = [r_[nm] for r_ in ANTH["rows"]]
    ANTH["spread"][nm] = dict(lo=min(v_), hi=max(v_), width=max(v_) - min(v_), base_m8=ANTH["rows"][0][nm + "_m8"],
                              m10_worst=Pk - max(v_), flips8=bool(min(v_) <= F < max(v_)), flips10=bool(min(v_) <= Pk < max(v_)))

def mag(x):
    if isinstance(x, Q): return dict(v=float(x.m), unit=f"{x.units:~}")
    return x
# FC round-1 reported values, kept only for comparison text in the package (not inputs to any calculation)
FCREF = dict(al_d=13.149, al_SF=2.899)
O = dict(meta=dict(name="SN5_DailyLiving_RevB", rev="B", date="2026-12-03", author="Hardware Engineer"),
         P={k: mag(v) for k, v in P.items()}, R=R, XC=XC, sweeps=sweeps, flips=flips, SOLVE=SOLVE, lever_rows=lever_rows, DEFS=DEFS, ANTH=ANTH, FCREF=FCREF,
         n_chk=len(R["chk"]), n_pass=sum(R["chk"].values()), n_chk8=len(R["chk8"]), n_pass8=sum(R["chk8"].values()))
(ROOT / "SN5_DailyLiving_RevB_out.json").write_text(json.dumps(O, indent=1, default=float))
if __name__ == "__main__":
    print(json.dumps({k: v for k, v in R.items() if k not in ("clr_tab", "mass")}, indent=1, default=float))
    print("XC", XC); print("SOLVE", SOLVE)
    for f_ in flips: print("FLIP", f_)
