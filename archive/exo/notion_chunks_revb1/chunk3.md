Dependency `/workspace/exo/calc_revC.py` (Rev C, unchanged):
```python
"""EMG elbow exoskeleton, Rev C calc script. Every package number comes from here."""
import math, copy, json, warnings
warnings.filterwarnings("ignore")
import numpy as np
import pint
u = pint.UnitRegistry()
Q = u.Quantity
g = Q(9.80665, "m/s^2")

# ---------------- PARAMETER BLOCK (all inputs + assumptions) ----------------
P = dict(
    m_body=Q(80, "kg"),               # A1 user mass (95th-ish adult male assumed)
    f_forearm=0.016, f_hand=0.006,     # A2 segment mass fractions (Winter tables, must verify)
    L_fa=Q(0.27, "m"),                 # A3 elbow-to-wrist length
    com_fa=0.430, rg_fa=0.303,         # A2 forearm COM and radius of gyration, fraction of L_fa
    hand_off=Q(0.06, "m"),             # hand COM beyond wrist
    m_pay=Q(2.0, "kg"), pay_off=Q(0.08, "m"),  # A4 payload in hand, beyond wrist
    assist_frac=0.50,                  # A5 device supplies 50 % of required joint torque
    w_pk=Q(180, "deg/s"), a_pk=Q(1000, "deg/s^2"),  # A6 peak elbow speed / accel
    rom_min=Q(5, "deg"), rom_max=Q(130, "deg"),     # A7 device ROM (flexion)
    T_cap=Q(10, "N*m"), T_clutch=Q(15, "N*m"),      # A8 software cap, slip clutch
    N_pl=6, eta_pl=0.90, N_cap=5, eta_cap=0.95, eta_back=0.80,  # A9 drivetrain
    Kt=Q(0.10, "N*m/A"), R_ll=Q(0.6, "ohm"), J_rot=Q(0.5e-5, "kg*m^2"),  # Rev B: J_rot spec cut for transparency
    Tm_pk=Q(1.0, "N*m"), Tm_cont=Q(0.35, "N*m"), T_fric_m=Q(0.0065, "N*m"),  # Rev C: friction spec tightened  # A10 motor (must verify)
    n_cell=6, V_cell=Q(3.6, "V"), V_cell_max=Q(4.2, "V"),  # 6S Li-ion; bus derived
    m_dev_fa=Q(0.30, "kg"), r_dev_fa=Q(0.12, "m"),  # device mass carried on forearm side
    T_rms_joint=Q(5.0, "N*m"),         # A11 RMS assist torque over a session
    T_transp_lim=Q(0.5, "N*m"),        # A12 transparency target, felt torque
    fric_comp=0.5, grav_comp=0.9, fric_comp_lo=0.4, grav_comp_lo=0.8,  # Rev C: degraded-comp design case       # Rev B: device own-mass gravity feedforward cancels 0.9 (must verify)
                        # A12b fraction of drivetrain friction cancelled by feedforward comp
    r_cuff=Q(0.175, "m"), cuff_w=Q(0.11, "m"), cuff_l=Q(0.15, "m"),
    uc_w=Q(0.11, "m"), uc_l=Q(0.18, "m"),  # Rev B: upper cuff contact, starts at uc_dist
    pl_rating=Q(5.0, "N*m"),           # Rev B: planetary output torque rating spec (must verify)
    p_sus=Q(20, "mmHg"),               # Rev C A13: sustained cuff pressure, Schiele 2009 optimum (per checker)
    p_lim=Q(20, "kPa"),                # Rev C A13b: short fault-peak limit, UNSOURCED placeholder
    e_src=Q(100, "mm"),                # Rev C A14: axis offset during motion, Schiele 2009 lower bound (>±10 cm)
    rail_lo=Q(100, "mm"), rail_hi=Q(250, "mm"),  # Rev C: forearm rail window, distance from elbow along forearm
    rail_h=Q(10, "mm"),                # Rev C: rail + carriage height above cuff shell
    mu_rail=0.01,                      # Rev C: ball-guide friction coefficient (must verify)
    m_carr=Q(0.04, "kg"),              # Rev C: carriage + pivot moving mass (estimate)
    k_tissue=Q(2000, "N/m"),
    P_avg=Q(12, "W"), P_elec=Q(3, "W"), t_use=Q(3, "h"), e_cell=Q(200, "W*h/kg"),
    dod=0.8, pack_over=1.3,            # A15 battery
    cycles_day=2000, days_yr=365, life_yr=3,  # A16 duty / design life
    Sy=Q(276, "MPa"), E=Q(68.9, "GPa"), b=Q(8, "mm"), h=Q(25, "mm"),
    C_brg=Q(4000, "N"), s_brg=Q(20, "mm"), a_brg=Q(30, "mm"),  # A17 bearing (must verify C)
    Sp_bolt=Q(580, "MPa"), As_M4=Q(8.78, "mm^2"), n_bolt=2,
    f_pwm=Q(25, "kHz"), f_emg_hi=Q(450, "Hz"), f_aaf=Q(500, "Hz"), n_aaf=4,
    t_win=Q(100, "ms"), t_proc=Q(5, "ms"), t_comm=Q(2, "ms"), f_bw=Q(30, "Hz"),
    t_lat_lim=Q(100, "ms"),            # A18 end-to-end latency target
    t_ramp=Q(0.3, "s"),
    # clearance sweep geometry (anterior cuff shell edges)
    uc_dist=Q(60, "mm"), r_ua=Q(45, "mm"), r_fa=Q(40, "mm"),
    shell_t=Q(4, "mm"), clr_min=Q(10, "mm"),
    # hard-stop stack-up: (name, nominal mm, +/- tol mm)
    stack=[("stop pin hole true position", 0.0, 0.05), ("pin dia", 0.0, 0.0125),
           ("stop face on link", 0.0, 0.10), ("link bore to axis", 0.0, 0.02)],
    r_stop=Q(20, "mm"), stop_ang_lim=Q(1.0, "deg"),
    d_pin=Q(8, "mm"), L_pin=Q(6, "mm"), t_stop=Q(6, "mm"), Sy_pin=Q(400, "MPa"),  # Rev C: stop pin (steel grade must verify)
    r_drum=Q(50, "mm"), pre_frac=0.5, cable_SF=5, Dd_min=20,  # Rev C: capstan drum, pretension, rope rules (must verify)
    SF_req=1.5,
)

def iface(e_mm, L_mm, hB_mm):
    """P(along forearm)+R forearm interface. Offset e anywhere in a disc of radius e (forearm frame:
    x along forearm, y perpendicular toward B). Pivot B lies on the rail line y=hB at |B-D|=L.
    Returns carriage position sB range, link lever d_par range, link-to-rail angle range, torque ratio range."""
    r = np.linspace(0, e_mm, 41)[:, None]; ph = np.linspace(0, 2*np.pi, 721)[None, :]
    ex, ey = r*np.cos(ph), r*np.sin(ph)
    d = np.sqrt(L_mm**2 - (hB_mm-ey)**2); sB = ex + d
    ang = np.degrees(np.arcsin((hB_mm-ey)/L_mm)); ratio = sB/d
    return dict(s_lo=sB.min(), s_hi=sB.max(), d_lo=d.min(), d_hi=d.max(),
                a_lo=ang.min(), a_hi=ang.max(), k_lo=ratio.min(), k_hi=ratio.max())

def compute(P):
    R = {}
    V_bus = P["n_cell"]*P["V_cell"]; V_max = P["n_cell"]*P["V_cell_max"]
    hB = P["r_fa"]+P["shell_t"]+P["rail_h"]; s_mid = (P["rail_lo"]+P["rail_hi"])/2
    L_link = np.sqrt(s_mid**2 + hB**2).to("m")
    R.update(V_bus=V_bus.to("V"), V_max=V_max.to("V"), hB=hB.to("mm"), s_mid=s_mid.to("mm"), L_link=L_link)
    m_fa = P["f_forearm"]*P["m_body"]; m_h = P["f_hand"]*P["m_body"]
    r_fa = P["com_fa"]*P["L_fa"]; r_h = P["L_fa"]+P["hand_off"]; r_p = P["L_fa"]+P["pay_off"]
    th = np.radians(np.linspace(P["rom_min"].m_as("deg"), P["rom_max"].m_as("deg"), 126))
    Mr = (m_fa*r_fa + m_h*r_h + P["m_pay"]*r_p + P["m_dev_fa"]*P["r_dev_fa"])
    Tg = (Mr*g*np.sin(th)).to("N*m")
    Tg_max = Tg.max(); th_gmax = Q(np.degrees(th[np.argmax(Tg.m)]), "deg")
    J = (m_fa*(r_fa**2 + (P["rg_fa"]*P["L_fa"])**2) + m_h*r_h**2 + P["m_pay"]*r_p**2
         + P["m_dev_fa"]*P["r_dev_fa"]**2).to("kg*m^2")
    a = P["a_pk"].to("rad/s^2"); w = P["w_pk"].to("rad/s")
    T_in = (J*a/u.rad).to("N*m")
    T_req = Tg_max + T_in
    T_as = P["assist_frac"]*T_req
    R.update(m_fa=m_fa, m_h=m_h, Mr=Mr.to("kg*m"), Tg_max=Tg_max, th_gmax=th_gmax, J=J,
             T_in=T_in, T_req=T_req, T_as=T_as, cap_margin=(P["T_cap"]-T_as).to("N*m"),
             cap_SF=(P["T_cap"]/T_as).to(""))
    N = P["N_pl"]*P["N_cap"]; eta = P["eta_pl"]*P["eta_cap"]
    Jref = (P["J_rot"]*N**2).to("kg*m^2")
    Tm_need = (P["T_cap"]/(N*eta) + P["J_rot"]*a*N/u.rad).to("N*m")
    wm = (w*N).to("rpm")
    I_pk = (Tm_need/P["Kt"]).to("A")
    Ke = Q(P["Kt"].m_as("N*m/A"), "V*s/rad")  # Ke = Kt numerically in SI units
    w_avail = ((V_bus-I_pk*P["R_ll"])/Ke).to("rpm")
    T_pl_slip = (P["T_clutch"]/(P["N_cap"]*P["eta_cap"])).to("N*m")  # planetary output torque when clutch slips
    R.update(T_pl_slip=T_pl_slip, T_pl_slip_ideal=(P["T_clutch"]/P["N_cap"]).to("N*m"),
             pl_SF=(P["pl_rating"]/T_pl_slip).to(""))
    R.update(N=N, eta=eta, Jref=Jref, Jratio=(Jref/J).to(""), Tm_need=Tm_need,
             Tm_SF=(P["Tm_pk"]/Tm_need).to(""), wm=wm, I_pk=I_pk, w_avail=w_avail,
             spd_SF=(w_avail/wm).to(""),
             P_mech=(P["T_cap"]*w/u.rad).to("W"), P_cu_pk=(I_pk**2*P["R_ll"]).to("W"))
    Tm_rms = (P["T_rms_joint"]/(N*eta)).to("N*m"); I_rms = (Tm_rms/P["Kt"]).to("A")
    R.update(Tm_rms=Tm_rms, therm_SF=(P["Tm_cont"]/Tm_rms).to(""), P_cu_rms=(I_rms**2*P["R_ll"]).to("W"))
    T_fric_j = (P["T_fric_m"]*N/P["eta_back"]).to("N*m")
    T_inertia_felt = (Jref*a/u.rad).to("N*m")
    T_felt = T_fric_j + T_inertia_felt
    R.update(T_fric_j=T_fric_j, T_inertia_felt=T_inertia_felt, T_felt=T_felt,
             transp_ok=bool(T_felt + (P["m_dev_fa"]*P["r_dev_fa"]**2*a/u.rad) + P["m_dev_fa"]*g*P["r_dev_fa"] <= P["T_transp_lim"]),
             fric_comp_needed=(T_felt-P["T_transp_lim"]).to("N*m"))
    J_dev = (P["m_dev_fa"]*P["r_dev_fa"]**2 + P["m_carr"]*s_mid**2).to("kg*m^2")   # Rev C: carriage added
    T_dev_in = (J_dev*a/u.rad).to("N*m")
    T_dev_g = ((P["m_dev_fa"]*P["r_dev_fa"] + P["m_carr"]*s_mid)*g).to("N*m")   # worst pose, forearm horizontal
    T_felt_raw = (T_felt + T_dev_in + T_dev_g).to("N*m")   # Rev B: device forearm mass counted
    T_felt_c = (T_fric_j*(1-P["fric_comp"]) + T_inertia_felt + T_dev_in + T_dev_g*(1-P["grav_comp"])).to("N*m")
    T_felt_lo = (T_fric_j*(1-P["fric_comp_lo"]) + T_inertia_felt + T_dev_in + T_dev_g*(1-P["grav_comp_lo"])).to("N*m")
    # friction spec that just meets SF 1.2 at degraded comp
    rest = T_inertia_felt + T_dev_in + T_dev_g*(1-P["grav_comp_lo"])
    Tf_spec_max = ((P["T_transp_lim"]/1.2 - rest)*P["eta_back"]/(N*(1-P["fric_comp_lo"]))).to("N*m")
    R.update(T_felt_lo=T_felt_lo, transp_lo_SF=(P["T_transp_lim"]/T_felt_lo).to(""), Tf_spec_max=Tf_spec_max)
    R.update(J_dev=J_dev, T_dev_in=T_dev_in, T_dev_g=T_dev_g, T_felt_raw=T_felt_raw,
             T_felt_c=T_felt_c, transp_c_SF=(P["T_transp_lim"]/T_felt_c).to(""))
    # Rev C forearm interface (replaces donning adjust + slider)
    I = iface(P["e_src"].m_as("mm"), L_link.m_as("mm"), hB.m_as("mm"))
    I0 = iface(0.0, L_link.m_as("mm"), hB.m_as("mm"))
    def fits(e):
        J2 = iface(e, L_link.m_as("mm"), hB.m_as("mm"))
        return J2["s_lo"] >= P["rail_lo"].m_as("mm") and J2["s_hi"] <= P["rail_hi"].m_as("mm")
    lo_e, hi_e = 0.0, 300.0
    for _ in range(40):
        mid = (lo_e+hi_e)/2
        lo_e, hi_e = (mid, hi_e) if fits(mid) else (lo_e, mid)
    e_cap = Q(lo_e, "mm")
    d_nom = Q(I0["d_lo"], "mm"); d_min = Q(I["d_lo"], "mm")
    R.update(if_s_lo=Q(I["s_lo"], "mm"), if_s_hi=Q(I["s_hi"], "mm"), if_stroke=Q(I["s_hi"]-I["s_lo"], "mm"),
             rail_len=(P["rail_hi"]-P["rail_lo"]).to("mm"),
             if_a_lo=Q(I["a_lo"], "deg"), if_a_hi=Q(I["a_hi"], "deg"), if_k_lo=I["k_lo"], if_k_hi=I["k_hi"],
             d_nom=d_nom, d_min=d_min, e_cap=e_cap, if_SF=(e_cap/P["e_src"]).to(""),
             e_pass=(e_cap/P["SF_req"]).to("mm"))
    Ip = iface(R["e_pass"].m_as("mm"), L_link.m_as("mm"), hB.m_as("mm"))
    R.update(k_hi_pass=Ip["k_hi"], T_h_cap_pass=(P["T_cap"]*Ip["k_hi"]).to("N*m"),
             T_h_cl_pass=(P["T_clutch"]*Ip["k_hi"]).to("N*m"),
             d_min_pass=Q(Ip["d_lo"], "mm"))
    F_B_cl = (P["T_clutch"]/d_min).to("N"); F_B_cap = (P["T_cap"]/d_min).to("N")
    R.update(F_B_cl=F_B_cl, F_par_fric=(P["mu_rail"]*F_B_cl).to("N"),
             T_h_cap=(P["T_cap"]*I["k_hi"]).to("N*m"), T_h_cl=(P["T_clutch"]*I["k_hi"]).to("N*m"))
    A = (P["cuff_w"]*P["cuff_l"]).to("m^2")
    F_cuff_cap = F_B_cap; F_cuff_cl = F_B_cl
    F_sus = (P["T_rms_joint"]/d_nom).to("N"); p_sus_fa = (F_sus/A).to("kPa")
    p_cap = (F_cuff_cap/A).to("kPa"); p_cl = (F_cuff_cl/A).to("kPa")
    A_uc = (P["uc_w"]*P["uc_l"]).to("m^2"); r_uc = (P["uc_dist"]+P["uc_l"]/2).to("m")
    F_uc = (P["T_clutch"]/r_uc).to("N"); p_uc = (F_uc/A_uc).to("kPa")
    F_uc_sus = (P["T_rms_joint"]/r_uc).to("N"); p_uc_sus = (F_uc_sus/A_uc).to("kPa")
    R.update(A_uc=A_uc, r_uc=r_uc, F_uc=F_uc, p_uc=p_uc, p_uc_SF=(P["p_lim"]/p_uc).to(""),
             p_sus_kPa=P["p_sus"].to("kPa"), F_sus=F_sus, p_sus_fa=p_sus_fa,
             p_sus_fa_SF=(P["p_sus"]/p_sus_fa).to(""), F_uc_sus=F_uc_sus, p_uc_sus=p_uc_sus,
             p_uc_sus_SF=(P["p_sus"]/p_uc_sus).to(""))
    R.update(A_cuff=A, F_cuff_cap=F_cuff_cap, F_cuff_cl=F_cuff_cl, p_cap=p_cap, p_cl=p_cl,
             p_SF_cl=(P["p_lim"]/p_cl).to(""))
    E_use = ((P["P_avg"]+P["P_elec"])*P["t_use"]).to("W*h")
    E_pack = (E_use/P["dod"]).to("W*h")
    m_cells = (E_pack/P["e_cell"]).to("kg"); m_pack = m_cells*P["pack_over"]
    R.update(E_use=E_use, E_pack=E_pack, m_cells=m_cells, m_pack=m_pack)
    Iz = (P["b"]*P["h"]**3/12).to("mm^4"); c = P["h"]/2
    sig = (P["T_clutch"]*c/Iz).to("MPa")
    F_tip = (P["T_clutch"]/L_link).to("N")
    dfl = (F_tip*L_link**3/(3*P["E"]*Iz)).to("mm")
    R.update(Iz=Iz, sig=sig, link_SF=(P["Sy"]/sig).to(""), F_tip=F_tip, dfl=dfl)
    T_load = (P["T_clutch"]/P["r_drum"]).to("N"); T_pre = (P["pre_frac"]*P["T_cap"]/P["r_drum"]).to("N")
    T_cab = T_load + T_pre; MBS_req = P["cable_SF"]*T_cab
    r_pin = P["r_drum"]/P["N_cap"]; d_cab_max = (2*r_pin/P["Dd_min"]).to("mm")
    F_cab = (T_cab + T_pre).to("N")   # tight + slack strand, both toward pinion (conservative, parallel)
    R.update(T_load=T_load, T_pre=T_pre, T_cab=T_cab, MBS_req=MBS_req.to("N"), r_pin=r_pin.to("mm"),
             d_cab_max=d_cab_max, F_cab=F_cab)
    F_br = (F_cuff_cl*(P["a_brg"]+P["s_brg"]/2)/P["s_brg"] + F_cab).to("N")   # Rev C: cable resultant added
    rev_day = P["cycles_day"]*2*((P["rom_max"]-P["rom_min"])/Q(360, "deg")).to("")
    rev_life = rev_day*P["days_yr"]*P["life_yr"]
    L10 = ((P["C_brg"]/F_br).to("")**3*1e6)
    R.update(F_br=F_br, rev_day=rev_day, rev_life=rev_life, L10=L10, brg_SF=L10/rev_life)
    tau = (F_cuff_cl/(P["n_bolt"]*P["As_M4"])).to("MPa"); tau_allow = 0.6*P["Sp_bolt"]
    R.update(tau=tau, tau_allow=tau_allow, bolt_SF=(tau_allow/tau).to(""))
    att = 10*math.log10(1+(P["f_pwm"]/P["f_aaf"]).to("").m**(2*P["n_aaf"]))
    att_band = 10*math.log10(1+(P["f_emg_hi"]/P["f_aaf"]).to("").m**(2*P["n_aaf"]))
    R.update(att_pwm=Q(att, "dB"), att_band=Q(att_band, "dB"))
    t_rise = (0.35/P["f_bw"]).to("ms")
    t_tot = P["t_win"]/2 + P["t_proc"] + P["t_comm"] + t_rise
    R.update(t_rise=t_rise, t_tot=t_tot.to("ms"), lat_margin=(P["t_lat_lim"]-t_tot).to("ms"))
    # clearance sweep: anterior shell edge points; upper arm along -y (vertical), forearm rotates by flexion
    off_u = P["r_ua"]+P["shell_t"]; off_f = P["r_fa"]+P["shell_t"]
    ths = np.radians(np.linspace(P["rom_min"].m_as("deg"), P["rom_max"].m_as("deg"), 1251))
    pu = np.array([off_u.m_as("mm"), P["uc_dist"].m_as("mm")])  # Rev C: upper arm along +y (unfolded)
    fc_prox = (P["r_cuff"]-P["cuff_l"]/2).to("mm"); R["fc_prox"] = fc_prox
    dmin = []
    for t in ths:
        # forearm axis direction at flexion t: 0 deg = pointing down (-y), flexes toward +x (anterior)
        d = np.array([math.sin(t), -math.cos(t)])
        nrm = np.array([math.cos(t), math.sin(t)])  # anterior normal of forearm
        pf = d*fc_prox.m_as("mm") + nrm*off_f.m_as("mm")
        dmin.append(np.linalg.norm(pf-pu))
    dmin = np.array(dmin); i = int(np.argmin(dmin))
    R.update(clr_min=Q(dmin[i], "mm"), clr_th=Q(math.degrees(ths[i]), "deg"),
             clr_margin=Q(dmin[i], "mm")-P["clr_min"])
    tols = np.array([s[2] for s in P["stack"]])
    wc = Q(tols.sum(), "mm"); rss = Q(math.sqrt((tols**2).sum()), "mm")
    R.update(stack_wc=wc, stack_rss=rss,
             ang_wc=Q(math.degrees((wc/P["r_stop"]).to("").m), "deg"),
             ang_rss=Q(math.degrees((rss/P["r_stop"]).to("").m), "deg"))
    R["stop_SF"] = (P["stop_ang_lim"]/R["ang_wc"]).to("")
    F_st_cap = (P["T_cap"]/P["r_stop"]).to("N"); F_st_cl = (P["T_clutch"]/P["r_stop"]).to("N")
    A_pin = math.pi*P["d_pin"]**2/4
    tau_pin = (F_st_cl/A_pin).to("MPa"); sig_pin = (32*F_st_cl*P["L_pin"]/(math.pi*P["d_pin"]**3)).to("MPa")
    sig_brg = (F_st_cl/(P["d_pin"]*P["t_stop"])).to("MPa")
    R.update(F_st_cap=F_st_cap, F_st_cl=F_st_cl, tau_pin=tau_pin, sig_pin=sig_pin, sig_brg=sig_brg,
             pin_tau_SF=(0.577*P["Sy_pin"]/tau_pin).to(""), pin_sig_SF=(P["Sy_pin"]/sig_pin).to(""),
             pin_brg_SF=(P["Sy"]/sig_brg).to(""))
    # fault ramp: torque slew rate
    R["ramp_rate"] = (P["T_cap"]/P["t_ramp"]).to("N*m/s")
    # mass budget (kg), arm-borne
    mb = dict(motor=0.15, gearbox=0.12, capstan_joint=0.15,
              link_upper=(P["b"]*P["h"]*L_link*Q(2700, "kg/m^3")).to("kg").m,
              link_fore=(P["b"]*P["h"]*L_link*Q(2700, "kg/m^3")).to("kg").m,
              cuffs=0.30, rail_carriage_pivot=0.10, clutch=0.06, encoder_ft=0.05, drive_emg_amp=0.08, cabling=0.05)
    R["mass_items"] = mb; R["m_arm"] = Q(sum(mb.values()), "kg")
    cost = dict(motor=150, gearbox=120, drive=150, emg_frontend=200, encoders=60,
                machined_parts=400, cuffs_straps=80, battery=120, clutch_bearings=60, rail_carriage_pivot=80, misc=100)
    R["cost_items"] = cost; R["cost_total"] = sum(cost.values())
    R["checks"] = {
        "assist demand within cap (coverage, not strength)": bool(R["cap_SF"] >= 1.0),
        "motor peak torque SF>=1.5": bool(R["Tm_SF"] >= P["SF_req"]),
        "motor speed SF>=1.2": bool(R["spd_SF"] >= 1.2),
        "motor thermal SF>=1.5": bool(R["therm_SF"] >= P["SF_req"]),
        "transparency (uncompensated)": R["transp_ok"],
        "transparency (with friction comp)": bool(R["T_felt_c"] <= P["T_transp_lim"]),
        "forearm cuff fault peak vs unsourced 20 kPa SF>=1.5": bool(R["p_SF_cl"] >= P["SF_req"]),
        "upper cuff fault peak vs unsourced 20 kPa SF>=1.5": bool(R["p_uc_SF"] >= P["SF_req"]),
        "planetary rating at clutch slip SF>=1.5": bool(R["pl_SF"] >= P["SF_req"]),
        "transparency (comp) SF>=1.2": bool(R["transp_c_SF"] >= 1.2),
        "transparency (degraded comp 0.8/0.4) SF>=1.2": bool(R["transp_lo_SF"] >= 1.2),
        "interface absorbs sourced offset SF>=1.5": bool(R["if_SF"] >= P["SF_req"]),
        "forearm cuff sustained pressure SF>=1.5": bool(R["p_sus_fa_SF"] >= P["SF_req"]),
        "upper cuff sustained pressure SF>=1.5": bool(R["p_uc_sus_SF"] >= P["SF_req"]),
        "stop pin shear SF>=3": bool(R["pin_tau_SF"] >= 3),
        "stop pin bending SF>=3": bool(R["pin_sig_SF"] >= 3),
        "stop pin bearing on Al SF>=3": bool(R["pin_brg_SF"] >= 3),
        "link yield SF>=3": bool(R["link_SF"] >= 3),
        "bearing life SF>=2": bool(R["brg_SF"] >= 2),
        "bolt shear SF>=3": bool(R["bolt_SF"] >= 3),
        "latency within target": bool(R["lat_margin"].m >= 0),
        "cuff clearance >= min": bool(R["clr_margin"].m >= 0),
        "hard-stop angle WC <= limit": bool(R["stop_SF"] >= 1.0),
        "arm-borne mass <= 1.5 kg": bool(R["m_arm"] <= Q(1.5, "kg")),
    }
    return R

R = compute(P)

# ---------------- SENSITIVITY SWEEP ----------------
sweep = {"m_body": [60, 100, 120], "m_pay": [0.0, 3.0, 4.0], "assist_frac": [0.3, 0.7, 0.9],
         "a_pk": [500, 2000, 3000], "e_src": [20, 30, 40, 50, 150], "J_rot": [0.25e-5, 1e-5, 2e-5],
         "Kt": [0.05, 0.15], "T_rms_joint": [3, 8, 10],
         "P_avg": [6, 20, 30], "p_lim": [10, 15, 30], "C_brg": [2000, 6000], "fric_comp": [0.0, 0.25, 0.8], "grav_comp": [0.0, 0.5, 0.7], "pl_rating": [3.5, 4.0], "T_fric_m": [0.005, 0.008, 0.01], "mu_rail": [0.05, 0.1]}
base = R["checks"]; flips = []
for k, vals in sweep.items():
    for v in vals:
        P2 = copy.deepcopy(P)
        P2[k] = Q(v, P[k].units) if isinstance(P[k], Q) else v
        c2 = compute(P2)["checks"]
        for name in base:
            if base[name] != c2[name]:
                flips.append((k, f"{v} {P[k].units if isinstance(P[k], Q) else ''}".strip(), name,
                              "PASS->FAIL" if base[name] else "FAIL->PASS"))

if __name__ == "__main__":
    def f(x, d=2):
        if isinstance(x, Q): return f"{x.m:.{d}f} {x.units:~P}"
        if isinstance(x, float): return f"{x:.{d}f}"
        return str(x)
    out = {k: f(v) for k, v in R.items() if k not in ("mass_items", "cost_items", "checks")}
    print(json.dumps(out, indent=1)); print(json.dumps(R["checks"], indent=1))
    print(json.dumps(R["mass_items"])); print(R["cost_items"], R["cost_total"])
    for fl in flips: print("FLIP", fl)

```

`/workspace/exo/calc_SN5_qdd.py` (§3.5e QDD vs 30:1 side table):
```python
"""S-N5 Rev B add-on: (1) Innovator 1.985 A option on Rev B chain, (2) sec 3.5e 30:1 vs QDD on Researchy datasheet values."""
import math, numpy as np, pint
import calc_SN5 as S
u = pint.UnitRegistry(); Q = u.Quantity
P = S.P; P0 = S.P0; R0 = S.R0
R = S.compute(P)
Kt = P0["Kt"].m_as("N*m/A"); N = R0["N"]; eta = R0["eta"]; ebd = P["eta_bd"]; tl = P["i_tol"]; k = P["k_ratio"]
need = R["As_need"]; Rw = P0["R_ll"].m_as("ohm")
O = {}
# ---- (1) Innovator 1.985 A
I = 1.985
O["I_in"] = I
O["in_fwd_min"] = Kt*I*(1-tl)*N*eta; O["in_fwd_nom"] = Kt*I*N*eta; O["in_fwd_max"] = Kt*I*(1+tl)*N*eta
O["in_fwd_margin"] = O["in_fwd_min"]/need - 1
O["in_stall_j"] = Kt*I*(1+tl)*N/ebd; O["in_stall_arm"] = O["in_stall_j"]*k; O["in_stall_arm100"] = O["in_stall_j"]*S.k100_ if hasattr(S,"k100_") else None
O["cl_fwd_min"] = R["cl_fwd_min_j"]; O["cl_fwd_max"] = R["cl_fwd_max_j"]; O["cl_bd_max"] = R["cl_bd_max_j"]
O["in_eff_fwd_min"] = min(O["in_fwd_min"], R["cl_fwd_min_j"])
lf = O["in_eff_fwd_min"]; lb = min(Kt*I*(1-tl)*N/ebd, R["cl_bd_max_j"])
O["in_clip"] = S.replay_normal(P, R["E_max"], (lf, lb))["clip_hw"]
O["in_clip_nocl"] = S.replay_normal(P, R["E_max"], (O["in_fwd_min"], Kt*I*(1-tl)*N/ebd))["clip_hw"]
# does the clutch slip in normal use? fraction of assist samples with |Tc| above clutch min
th, w, al, _ = S.minjerk(P); J, Mr = S.arm_model(P, True)
Tc = P0["assist_frac"]*(J*al + Mr*9.80665*np.sin(th))
O["slip_frac_clmin"] = float(np.mean(np.abs(Tc) > R["cl_fwd_min_j"]))
O["slip_frac_clnom"] = float(np.mean(np.abs(Tc) > R["cl_nom_j"]))
O["Tc_peak"] = float(np.max(np.abs(Tc)))
O["motor_over_clmin"] = O["in_fwd_max"] > R["cl_fwd_min_j"]
O["stall_over_cap"] = O["in_stall_j"] > R["cap"]     # current limit alone no longer bounds back-drive
O["I_for_need"] = need/(Kt*N*eta*(1-tl))            # lowest limit with fwd min >= need, Rev B chain
# ---- (2) sec 3.5e side table, Researchy inputs (Kt motor-side, R phase-phase), each check at its own worst-case Kt*N
V = {"min": R["V_min"], "nom": R0["V_bus"].m_as("V"), "max": R0["V_max"].m_as("V")}
w_sport = P["w_bd_max"].m_as("deg/s")
KtN_lo_ratio = (18/22.3)/(0.105*9)     # AK80-9 peak-torque/peak-current Kt*N over listed Kt*N; applied to all three (ASSUMED same spread)
eta_q_lo = 0.90                        # ASSUMED QDD gear efficiency, pessimistic end of 0.90-0.98 sweep
A = {
 "AK80-9 KV100": dict(Kt=0.105, N=9, R=0.170, Vr="48", Vr_v=[48], Tpk=18, Trat=9, Irat=10.3),
 "AK70-10":      dict(Kt=0.095, N=10, R=0.272, Vr="24/48", Vr_v=[24, 48], Tpk=24.8, Trat=8.3, Irat=8.8),
 "AK60-6 V1.1":  dict(Kt=0.078, N=6, R=0.202, Vr="24", Vr_v=[24], Tpk=9, Trat=3, Irat=6.5),
}
for nm, a in A.items():
    hi = a["Kt"]*a["N"]; lo = hi*KtN_lo_ratio; a["KtN_hi"] = hi; a["KtN_lo"] = lo
    for vn, v in V.items(): a[f"w_{vn}"] = math.degrees(v/hi)          # onset worst at highest Kt*N
    a["sport_margin_min"] = a["w_min"]/w_sport - 1
    a["b_ps"] = hi**2/a["R"]                                             # same convention as Rev C (Kt*N)^2/R_ll; worst at highest Kt*N
    a["I_need"] = need/(lo*eta_q_lo)                                     # worst at lowest Kt*N and eta
    a["I_need_best"] = need/(hi*0.98)
    a["T_ok"] = need <= a["Trat"]; a["I_ok"] = a["I_need"] <= a["Irat"]
    a["need_T_frac"] = need/a["Trat"]; a["need_I_frac"] = a["I_need"]/a["Irat"]
    a["bus_ok"] = all(V["max"] <= vr for vr in a["Vr_v"][:1]) or 24 in a["Vr_v"] and V["max"] <= 24
    a["Vmax_over_24"] = V["max"]/24 - 1; a["Vnom_over_rated"] = V["nom"]/max(a["Vr_v"]) 
    a["pk_over_cap"] = a["Tpk"]/R["cap"]; a["clutch_needed"] = a["Tpk"] > R["cap"]
RC = dict(KtN=Kt*N, w=[math.degrees(v/(Kt*N)) for v in V.values()], b=(Kt*N)**2/Rw, I=need/(Kt*N*eta))
RC["sport_margin_min"] = RC["w"][0]/w_sport - 1
O["A"] = A; O["RC"] = RC; O["KtN_lo_ratio"] = KtN_lo_ratio
if __name__ == "__main__":
    for kk, vv in O.items():
        if kk != "A": print(kk, vv)
    for nm, a in A.items(): print(nm, {kk: (round(float(vv),4) if isinstance(vv,(float,np.floating)) else vv) for kk, vv in a.items()})
    print("RC", RC, "lo_ratio", KtN_lo_ratio)
    print({kk: R[kk] for kk in R if kk.startswith(("arm100_mis","j_mis","ecb_arm100"))}, R["vcap_assist_na"], R["chk"].get("vcap_assist"))
    print("need", need, "cap", R["cap"], "w_sport", w_sport, "V", V, "eta", eta)
```
