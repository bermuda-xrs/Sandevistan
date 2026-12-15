"""SN5_DailyLiving_RevA calc script, Rev A, 2026-12-02 (Hardware Engineer).
S-N5 sizing recomputed for the daily-living target (Charlie 2026-12-02 via Seren): 2 kg payload, 50 % assist,
180 deg/s, 1,000 deg/s^2, lever k = 1.0 .. k_hi (fitting rule, Charlie 2026-11-28), arm caps 8 N*m felt / 10 N*m peak
(UNSOURCED placeholder), joint clamp 6.304 N*m, bench-only v1.
Every number in SN5_DailyLiving_Package_RevA.md comes from this file via SN5_DailyLiving_RevA_out.json.

Sources (read-only, never edited):
  calc_revC.py            imported: arm model inputs, drivetrain, interface lever range, clearance, stack, mass/cost (cross-checked)
  benchC_rules_out.json   read: Rev U limiter forward slip hi, k range, planetary spread
  SN5_RevV_out.json       read: old need 4.838 N*m, limiter low slip 5.148 N*m, clamp 6.304 N*m (cross-checked)
  calc_SN5.py             NOT imported (slow; its arm_model and min-jerk replay are re-implemented here and the old
                          4.838 N*m need is reproduced as a cross-check assert)
Frames: arm torque = k x joint torque (Rev U / Rev V basis). Need is computed ARM side; joint need = need / k.
Run: python3 calc_SN5_DailyLiving_RevA.py ; python3 render_SN5_DailyLiving_RevA_md.py ; python3 numcheck_SN5_DailyLiving_RevA.py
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
    T_felt=Q(8.0, "N*m"), T_peak=Q(10.0, "N*m"),        # arm-side caps at 100 mm device axis (UNSOURCED placeholder)
    k_lo=1.0,                                            # fitting rule: lever >= 1 over the whole ROM (Charlie 2026-11-28)
    T_clamp=Q(6.304261267443454, "N*m"),                 # joint clamp = 10 N*m / k_hi (Rev U D-1)
    m_arm_lim=Q(1.5, "kg"), T_amb_lo=Q(0, "degC"), T_amb_hi=Q(40, "degC"), e_axis=Q(100, "mm"),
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
    Sy_steel=Q(250, "MPa"),  # A/V generic low-end steel yield placeholder
    Sy_al=Q(276, "MPa"),     # C (Rev C Sy) / V aluminium yield placeholder
    Kts=2.0,                 # A: torsional stress concentration at a keyway/flat (placeholder, must verify)
    d_step=Q(1, "mm"),       # shaft diameter rounded up to whole mm
    ds=Q(3.0, "mm"), dd=Q(0.5, "mm"),   # C (Rev V ASSUMPTION): lever measurement error bounds s and d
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
    w_pk=[120, 150, 180, 210, 240], a_pk=[500, 750, 1000, 1250, 1500], T_felt=[8.0, 10.0],
    b_h=[0.0, 0.1, 0.5], m_body=[60, 80, 100], lim_margin=[1.00, 1.05, 1.10],
    Sy_steel=[200, 250, 350], Tm_pk=[0.8, 1.0, 1.2], Kts=[1.0, 2.0, 3.0], ideal_link=[True, False],
    V_cell_min=[3.0, 3.3, 3.6],
)
# ==============================================================================

def arm_model(P, payload=True):
    """calc_SN5 arm_model: J = Rev C J (arm + payload + device) + reflected rotor + carriage; Mr adds carriage."""
    m_fa = P["f_forearm"]*P["m_body"]; m_h = P["f_hand"]*P["m_body"]
    r_fa = P["com_fa"]*P["L_fa"]; r_h = P["L_fa"]+P["hand_off"]; r_p = P["L_fa"]+P["pay_off"]
    mp = P["m_pay"] if payload else Q(0, "kg")
    N = P["N_pl"]*P["N_cap"]
    J = (m_fa*(r_fa**2 + (P["rg_fa"]*P["L_fa"])**2) + m_h*r_h**2 + mp*r_p**2 + P["m_dev_fa"]*P["r_dev_fa"]**2
         + P["J_rot"]*N**2 + P["m_carr"]*P["s_mid"]**2).to("kg*m^2")
    Mr = (m_fa*r_fa + m_h*r_h + mp*r_p + P["m_dev_fa"]*P["r_dev_fa"] + P["m_carr"]*P["s_mid"]).to("kg*m")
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
    R = {}; chk = {}
    J, Mr, m_fa, m_h = arm_model(P)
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
             prof_n=int(len(starts)), prof_felt_margin=P["T_felt"].m_as("N*m") - prof_T,
             prof_j_klo=prof_T/P["k_lo"], prof_j_khi=prof_T/P["k_hi"], hold_j_khi=T_hold.m/P["k_hi"],
             start_arm=P["assist"]*T_in.m, start_j_klo=P["assist"]*T_in.m/P["k_lo"], start_j_khi=P["assist"]*T_in.m/P["k_hi"])
    # --- 3.3 lever frame: joint need over k
    k_lo, k_hi = P["k_lo"], P["k_hi"]; nd = need.m
    R.update(nj_klo=nd/k_lo, nj_khi=nd/k_hi, hold_j_klo=T_hold.m/k_lo, need_ratio_old=nd/P["T_need_old"].m_as("N*m"),
             need_delta_old=nd - P["T_need_old"].m_as("N*m"))
    Tf, Tp = P["T_felt"].m_as("N*m"), P["T_peak"].m_as("N*m")
    R.update(felt_margin=Tf - nd, felt_over_pct=100*(nd/Tf - 1), peak_margin=Tp - nd, peak_SF=Tp/nd, felt_SF=Tf/nd)
    chk["need <= felt cap (any k)"] = bool(nd <= Tf)
    chk["need <= peak cap (any k)"] = bool(nd <= Tp)
    # --- 3.4 existing limiter and clamp vs new need
    lo, hi, cl = P["lim_lo"].m_as("N*m"), P["lim_hi"].m_as("N*m"), P["T_clamp"].m_as("N*m")
    r_band = hi/lo
    R.update(r_band=r_band, lim_k_min=nd/lo, clamp_k_min=nd/cl, lim_margin_klo=lo - nd/k_lo, clamp_margin_klo=cl - nd/k_lo,
             lim_hi_felt_khi=hi*k_hi, clamp_felt_khi=cl*k_hi, hold_margin_lim=lo - T_hold.m/k_lo,
             lim_felt_k_over8=Tf/hi)
    chk["existing limiter low slip >= joint need at k_lo"] = bool(lo >= nd/k_lo)
    chk["existing clamp >= joint need at k_lo"] = bool(cl >= nd/k_lo)
    chk["existing limiter low slip >= static hold at k_lo"] = bool(lo >= T_hold.m/k_lo)
    chk["existing limiter high slip x k_hi <= felt cap"] = bool(hi*k_hi <= Tf)
    chk["existing clamp x k_hi <= peak cap"] = bool(cl*k_hi <= Tp + 1e-9)
    # --- 3.5 required limiter for new need (fixed, full range k_lo..k_hi) and per-k set limiter
    lo_req = P["lim_margin"]*nd/k_lo; hi_req = lo_req*r_band; cl_req = lo_req*P["spread"]
    span = k_hi/k_lo; span_allow_felt = Tf/(nd*P["lim_margin"]*r_band); span_allow_peak = Tp/(nd*P["lim_margin"]*r_band)
    R.update(lo_req=lo_req, hi_req=hi_req, cl_req=cl_req, felt_hi_khi=hi_req*k_hi, felt_cl_khi=cl_req*k_hi,
             span=span, span_allow_felt=span_allow_felt, span_allow_peak=span_allow_peak,
             khi_max_felt=k_lo*span_allow_felt, khi_max_peak=k_lo*span_allow_peak,
             klo_min_felt=k_hi/span_allow_felt, klo_min_peak=k_hi/span_allow_peak,
             need_max_fixed_felt=Tf/(P["lim_margin"]*r_band*span), need_max_fixed_peak=Tp/(P["lim_margin"]*r_band*span),
             perk_felt_hi=nd*P["lim_margin"]*r_band, perk_felt_cl=nd*P["lim_margin"]*P["spread"])
    R.update(perk_cl_over=R["perk_felt_cl"] - Tp, lim_hi_felt_margin=Tf - hi*k_hi, clamp_felt_margin=Tp - cl*k_hi,
             pl_rating_req=hi_req/(P["N_cap"]*P["eta_cap"]), T3_lim_j=Tp/k_hi, user_bd_j=Tp/k_lo)
    chk["fixed limiter, full range, slip-hi x k_hi <= felt cap"] = bool(hi_req*k_hi <= Tf)
    chk["fixed limiter, full range, slip-hi x k_hi <= peak cap"] = bool(hi_req*k_hi <= Tp)
    chk["fixed limiter, full range, back-driven clamp x k_hi <= peak cap"] = bool(cl_req*k_hi <= Tp)
    chk["per-k set limiter, slip-hi felt <= felt cap"] = bool(R["perk_felt_hi"] <= Tf)
    chk["per-k set limiter, slip-hi felt <= peak cap"] = bool(R["perk_felt_hi"] <= Tp)
    chk["per-k set limiter, back-driven felt <= peak cap"] = bool(R["perk_felt_cl"] <= Tp)
    # guard band: fitted lever may read high by guard_dk, so true lever can be k_lo - guard
    k_g = k_lo - P["guard_dk"]
    R.update(k_guard=k_g, nj_guard=nd/k_g, lo_req_guard=P["lim_margin"]*nd/k_g,
             felt_hi_khi_guard=P["lim_margin"]*nd/k_g*r_band*k_hi)
    # lever measurement stack at s = d = device axis (k = 1)
    s0 = P["e_axis"].m_as("mm"); d0 = s0
    dk_wc = (s0 + P["ds"].m_as("mm"))/(d0 - P["dd"].m_as("mm")) - s0/d0
    dk_rss = math.hypot(P["ds"].m_as("mm")/d0, s0*P["dd"].m_as("mm")/d0**2)
    R.update(dk_wc=dk_wc, dk_rss=dk_rss)
    chk["lever stack WC <= guard band"] = bool(dk_wc <= P["guard_dk"])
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
             stall_j=P["Tm_pk"].m_as("N*m")*N*eta, firm_cap_j_klo=Tf/k_lo, firm_cap_j_khi=Tf/k_hi)
    chk["motor peak torque SF >= 1.5 (Rev C spec 1.0 N*m)"] = bool(R["Tm_SF"] >= P["SF_motor"])
    chk["motor speed SF >= 1.2 at k_hi, empty pack, hot winding"] = bool(R["spd_SF"] >= P["SF_speed"])
    chk["motor continuous SF >= 1.5 at 40 C (Rev C spec 0.35 N*m)"] = bool(R["therm_SF"] >= P["SF_therm"])
    chk["motor stall at joint > required limiter slip-hi (limiter, not motor, is the ceiling)"] = bool(R["stall_j"] > hi_req)
    # --- 3.7 shaft (joint output shaft, solid, torsion)
    T_sh = max(Tp/k_lo, cl_req, cl)       # user-imposed peak at k_lo, or the back-driven clamp, whichever is higher
    def d_req(Sy):
        tau = 0.577*Sy.m_as("MPa")
        return (16*T_sh*1e3*P["SF_shaft"]*P["Kts"]/(math.pi*tau))**(1/3)
    dst = P["d_step"].m_as("mm")
    shaft = {}
    for nm, Sy in (("steel", P["Sy_steel"]), ("al", P["Sy_al"])):
        dr = d_req(Sy); dc = math.ceil(dr/dst - 1e-9)*dst
        tau_c = 16*T_sh*1e3*P["Kts"]/(math.pi*dc**3)
        shaft[nm] = dict(Sy=Sy.m_as("MPa"), d_req=dr, d_sel=dc, tau=tau_c, SF=0.577*Sy.m_as("MPa")/tau_c)
        chk[f"shaft ({nm}) SF >= 3 on torsional yield"] = bool(shaft[nm]["SF"] >= P["SF_shaft"])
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
    chk["arm-borne mass <= 1.5 kg"] = bool(R["m_arm"] <= P["m_arm_lim"].m_as("kg"))
    R["chk"] = chk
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
assert abs(P["T_clamp"].m - RV["inputs"]["clamp"]) < 1e-9 and abs(P["T_clamp"].m - P["T_peak"].m/P["k_hi"]) < 1e-9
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
        rows.append(dict(v=v, **{k: r[k] for k in KEYS}, shaft_steel=r["shaft"]["steel"]["d_sel"],
                         flips=[(c, "PASS->FAIL" if R["chk"][c] else "FAIL->PASS") for c in fl]))
        for c in fl: flips.append(dict(param=name, v=v, check=c, dir="PASS->FAIL" if R["chk"][c] else "FAIL->PASS"))
    sweeps[name] = rows

def solve(name, check_fn, lo, hi, n=60):
    """largest value of parameter `name` in [lo, hi] where check_fn(compute) holds (monotone assumed, bisection)."""
    for _ in range(n):
        mid = (lo+hi)/2; Pp = copy.deepcopy(P); setp(Pp, name, mid)
        lo, hi = (mid, hi) if check_fn(compute(Pp)) else (lo, mid)
    return lo
F, Pk = P["T_felt"].m, P["T_peak"].m
SOLVE = dict(
    assist_felt=solve("assist", lambda r: r["need"] <= F, 0.0, 1.0),
    pay_felt=solve("m_pay", lambda r: r["need"] <= F, 0.0, 5.0),
    a_felt=solve("a_pk", lambda r: r["need"] <= F, 0.0, 3000.0),
    assist_fixed_felt=solve("assist", lambda r: r["felt_hi_khi"] <= F, 0.0, 1.0),
    assist_fixed_peak=solve("assist", lambda r: r["felt_hi_khi"] <= Pk and r["felt_cl_khi"] <= Pk, 0.0, 1.0),
    assist_perk_felt=solve("assist", lambda r: r["perk_felt_hi"] <= F, 0.0, 1.0),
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
                           felt_lim_hi=P["lim_hi"].m*k, felt_clamp=P["T_clamp"].m*k, firm_cap_j=F/k,
                           felt_perk_hi=R["perk_felt_hi"], wj=P["w_pk"].m*k))

def mag(x):
    if isinstance(x, Q): return dict(v=float(x.m), unit=f"{x.units:~}")
    return x
O = dict(meta=dict(name="SN5_DailyLiving_RevA", rev="A", date="2026-12-02", author="Hardware Engineer"),
         P={k: mag(v) for k, v in P.items()}, R=R, XC=XC, sweeps=sweeps, flips=flips, SOLVE=SOLVE, lever_rows=lever_rows,
         n_chk=len(R["chk"]), n_pass=sum(R["chk"].values()))
(ROOT / "SN5_DailyLiving_RevA_out.json").write_text(json.dumps(O, indent=1, default=float))
if __name__ == "__main__":
    print(json.dumps({k: v for k, v in R.items() if k not in ("clr_tab", "mass")}, indent=1, default=float))
    print("XC", XC); print("SOLVE", SOLVE)
    for f_ in flips: print("FLIP", f_)
