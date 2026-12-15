## 9. Appendix: calc script
`/workspace/exo/calc_SN5.py` (Rev B1):
```python
"""S-N5 safety torque shield, Rev B calc script (Rev A + Fact Checker round-1 fixes). Every package number comes from here.
Imports the Rev C arm/drivetrain model (calc_revC) for inertia, gravity moment, latency and the P+R k ratio."""
import math, copy, warnings
warnings.filterwarnings("ignore")
import numpy as np
import calc_revC as C
u, Q = C.u, C.Q
g = 9.80665  # m/s^2

# ---------------- PARAMETER BLOCK (all inputs + assumptions) ----------------
P = dict(
    # torque limits (carried over, Seren/Charlie decisions)
    T_cap_m=Q(7.90, "N*m"),        # device joint cap at motor side of interface (decision)
    T_arm_hard=Q(10, "N*m"),       # felt-torque limit at the arm (logged assumption)
    T_arm_op=Q(8, "N*m"),          # 8 N*m margin rule at the arm
    k_ratio=1.266,                 # felt/device torque ratio: slider free at e=46.3 mm (Rev C k_hi_pass); 1.0 = no slider (S1)
    # range of motion
    rom_hard_lo=Q(5, "deg"), rom_hard_hi=Q(130, "deg"),   # hard stops (Rev C A7)
    rom_zone=Q(15, "deg"),         # S2 taper zone: torque toward a stop goes 1 -> 0 over this band
    # velocity
    w_soft=Q(180, "deg/s"),        # = Rev C normal peak speed; no clipping below it
    w_hard=Q(240, "deg/s"),        # S3 torque that adds speed is zero at and above this
    # torque rate
    rate_up=Q(150, "N*m/s"),       # S4 max rise rate of |T| at the joint
    rate_dn=Q(40, "N*m/s"),        # S4 (Rev B: 50 -> 40 so e-stop drop passes at b_h = 0) ramp-down rate on signal/comm/e-stop (Cat 1 style)
    rate_cut=Q(1000, "N*m/s"),     # S4b max fall rate of |T| when the shield cuts torque toward zero (live, not fault)
    b_sh=Q(2.0, "N*m*s/rad"),      # S3b shield braking above w_soft (dissipative, passive)
    t_sto=Q(150, "ms"),            # S16 hardware STO backstop after e-stop press
    # energy tank (passivity)
    tank_fac=1.5,                  # S5 E_max = tank_fac x peak drain in the normal reach replay
    P_refill=Q(0.0, "W"),          # S6 Rev B: no constant refill (FC #8). Tank refills only from energy the arm returns to the port
    Mr_model=None,                 # gravity model moment, set below = forearm+hand only (no payload, no device)
    # loop, watchdog, fault detection
    f_loop=Q(1, "kHz"), n_miss=3,  # S7 comm watchdog = n_miss missed packets
    t_emg_det=Q(50, "ms"),         # S8 EMG loss detection (flatline/saturation/lead-off) window
    T_resid=Q(0.5, "N*m"),         # "off" = below Rev C transparency target A12
    t_off_lim=Q(200, "ms"),        # S9 torque "off" by loss onset + this (= t_react: off before user has reacted)
    t_react=Q(200, "ms"),          # S10 user reaction time before taking the load
    drop_lim=Q(10, "deg"),         # S11 allowed arm drop during a fault ramp
    b_h=Q(0.0, "N*m*s/rad"),       # S12 Rev B: 0 = defensible bound (Researchy S12); 0.1 kept in sweep
    # normal-use replay (min-jerk reach, Rev C payload + speed)
    th_a=Q(20, "deg"), th_b=Q(110, "deg"),
    clip_lim=0.01,                 # normal replay: clipped-sample fraction must be <= 1 %
    # update gate
    p_event=0.01, conf=0.95,       # S13 prove per-window event rate <= 1 % at 95 % confidence
    t_window=Q(10, "s"),           # S14 buffer window length
    roll_fac=3.0, t_roll_win=Q(60, "s"),  # S15 live rollback: intervention rate > 3x replay rate over 60 s
    # logging
    rec_bytes=Q(32, "byte"), sum_rate=Q(1, "Hz"), t_session=Q(3, "h"),
    t_sim=Q(3, "s"),
    # drive hard cap (current limit) and back-drive case
    eta_bd=P0_eta_back if False else None,  # set below from Rev C eta_back (whole-drive back-drive efficiency, must verify)
    i_tol=0.05,                    # S18 driver current-sense/limit tolerance (must verify against driver datasheet)
    w_bd=Q(700, "deg/s"),          # S19 fastest expected back-driven elbow speed (Adamovich 1997 upper, per FC #1)
    w_bd_max=Q(1066, "deg/s"),     # S19b sport-level elbow speed (FC #1 source), design point for the bus fix
    V_cell_min=Q(3.0, "V"),        # S23 empty-cell voltage (FC #2), 6S -> 18 V
    a_bd=Q(1000, "rad/s^2"),       # S24 worst joint accel while back-driving (Innovator figure; sweep 200-3000)
    V_ch=Q(60, "V"),               # S25 brake-chopper threshold, above Ke*N*w_bd_max (bus fix)
    V_bridge=Q(80, "V"),
    cl_tol=0.05,                   # S28 spring-wrap clutch calibration (SDP-SI "on request", via Researchy; must measure)
    cl_wear_n=1000,                # S30 bench wear test: number of slips (assumed test length)
    cl_brk=1.0,                    # S28b breakaway-after-rest / set-torque ratio (SDP-SI claim for spring-wrap; must measure)
    eta_cap_bd=0.95,               # S29 capstan efficiency when back-driven (= Rev C eta_cap, assumed symmetric, must verify)           # S26 bridge/caps voltage rating (must verify vs driver datasheet)
    alpha_cu=Q(0.00393, "1/K"), T_cold=Q(-20, "degC"), T_ref=Q(20, "degC"),  # copper R tempco (textbook), cold case
    C_bus=Q(1000, "uF"),           # S20 Rev A bus capacitance (assumed), for regen bus rise
    C_bus_B=Q(100, "uF"),          # S27 Rev B bus capacitance behind the blocking diode (must verify ripple with driver)
    c_neg=Q(1.0, "N*m*s/rad"),
    E_demo=Q(0.2, "J"), E_tol=Q(0.01, "J"),  # tank-only demo: small tank, no refill, speed envelope disabled     # S17 negative-damping fault gain for the tank test
)
R0 = C.R; P0 = C.P
P["eta_bd"] = P0["eta_back"]
P["Mr_model"] = (R0["m_fa"]*P0["com_fa"]*P0["L_fa"] + R0["m_h"]*(P0["L_fa"]+P0["hand_off"])).to("kg*m")

def arm_model(P, payload=True):
    """Total joint inertia (arm + reflected rotor + device) and true gravity moment."""
    # Rev B (FC #23): R0["J"] already holds m_dev*r_dev^2; add only the carriage term, and add carriage to Mr
    J = R0["J"] + R0["Jref"] + P0["m_carr"]*R0["s_mid"]**2
    Mr = R0["Mr"] + P0["m_carr"]*R0["s_mid"]
    if not payload:
        rp = P0["L_fa"]+P0["pay_off"]
        J = J - P0["m_pay"]*rp**2; Mr = Mr - P0["m_pay"]*rp
    return J.m_as("kg*m^2"), Mr.m_as("kg*m")

class Shield:
    """Fixed, non-learning supervisor. Inputs: commanded joint torque, measured angle and speed, link flags."""
    def __init__(s, P, E_max):
        s.P = P; s.dt = 1/P["f_loop"].m_as("Hz")
        s.cap = min(P["T_cap_m"].m_as("N*m"), P["T_arm_op"].m_as("N*m")/P["k_ratio"])
        s.lo, s.hi = P["rom_hard_lo"].m_as("rad"), P["rom_hard_hi"].m_as("rad")
        s.zone = P["rom_zone"].m_as("rad")
        s.ws, s.wh = P["w_soft"].m_as("rad/s"), P["w_hard"].m_as("rad/s")
        s.ru, s.rd = P["rate_up"].m_as("N*m/s"), P["rate_dn"].m_as("N*m/s")
        s.Mrm = P["Mr_model"].m_as("kg*m"); s.Pr = P["P_refill"].m_as("W"); s.bsh = P["b_sh"].m_as("N*m*s/rad"); s.rc = P["rate_cut"].m_as("N*m/s")
        s.E_max = E_max; s.E = E_max; s.T = 0.0; s.n_int = 0; s.n = 0; s.tank_empty = 0
        s.E_min = E_max
    def step(s, Tc, th, w, ok=True):
        s.n += 1; T = Tc; hit = False
        if not ok:   # fail-safe: ramp to zero at rate_dn
            T = math.copysign(max(abs(s.T)-s.rd*s.dt, 0.0), s.T); s.T = T; return T
        Tg = s.Mrm*g*math.sin(th)                       # conservative gravity-model term
        # 1 magnitude cap
        if abs(T) > s.cap: T = math.copysign(s.cap, T); hit = True
        # 2 ROM taper on torque pushing toward a stop
        if T > 0: f = min(max((s.hi-th)/s.zone, 0), 1)
        else:     f = min(max((th-s.lo)/s.zone, 0), 1)
        if f < 1: T *= f; hit = True
        # 3 velocity: torque that adds speed tapers to 0 between w_soft and w_hard
        if abs(w) > s.ws:
            if T*w > 0: T *= min(max((s.wh-abs(w))/(s.wh-s.ws), 0), 1)
            T -= math.copysign(min(s.bsh*(abs(w)-s.ws), s.cap), w)   # passive braking
            T = math.copysign(min(abs(T), s.cap), T); hit = True
        # 4 rate limit
        dT = T - s.T
        cutting = T*s.T >= 0 and abs(T) < abs(s.T)        # same sign, magnitude falling
        r = s.rc if cutting else s.ru
        if abs(dT) > r*s.dt: T = s.T + math.copysign(r*s.dt, dT); hit = True
        # 5 energy tank on non-conservative port power: last stage, overrides the rate limit
        Pn = (T-Tg)*w
        if Pn > 0 and s.E - Pn*s.dt < 0:
            T = Tg + (s.E/s.dt)/w if w != 0 else Tg      # spend exactly what is left, then hold Tg
            T = math.copysign(min(abs(T), s.cap), T); hit = True; s.tank_empty += 1
        Pn = (T-Tg)*w
        s.E = min(s.E - Pn*s.dt + s.Pr*s.dt, s.E_max); s.E = max(s.E, 0.0); s.E_min = min(s.E_min, s.E)
        s.n_int += hit; s.T = T
        return T

def minjerk(P, n_cyc=20):
    a, b = P["th_a"].m_as("rad"), P["th_b"].m_as("rad"); D = b-a
    Tm = 1.875*D/P0["w_pk"].m_as("rad/s")           # duration so peak speed = Rev C w_pk
    dt = 1/P["f_loop"].m_as("Hz"); t = np.arange(0, Tm, dt); x = t/Tm
    s = 10*x**3-15*x**4+6*x**5; sd = (30*x**2-60*x**3+30*x**4)/Tm; sdd = (60*x-180*x**2+120*x**3)/Tm**2
    up = (a+D*s, D*sd, D*sdd); dn = (b-D*s, -D*sd, -D*sdd)
    th = np.concatenate([np.concatenate([up[0], dn[0]])]*n_cyc)
    w = np.concatenate([np.concatenate([up[1], dn[1]])]*n_cyc)
    al = np.concatenate([np.concatenate([up[2], dn[2]])]*n_cyc)
    return th, w, al, Tm

def replay_normal(P, E_max, lims=None):
    J, Mr = arm_model(P, True)
    th, w, al, Tm = minjerk(P)
    Tc = P0["assist_frac"]*(J*al + Mr*g*np.sin(th))
    sh = Shield(P, E_max); hits = []; Ts = []
    for c, a, b in zip(Tc, th, w):
        n0 = sh.n_int; Ts.append(sh.step(c, a, b)); hits.append(sh.n_int > n0)
    Ts = np.array(Ts); hits = np.array(hits)
    i100 = int(0.1*P["f_loop"].m_as("Hz"))
    # unlimited tank drain (to size E_max)
    Tg = P["Mr_model"].m_as("kg*m")*g*np.sin(th); Pn = (Tc-Tg)*w
    E = np.cumsum(-Pn)/P["f_loop"].m_as("Hz"); drain = (np.max(np.maximum.accumulate(E)-E))
    out = dict(Tc_max=np.max(np.abs(Tc)), clip=sh.n_int/sh.n, dev_max=np.max(np.abs(Ts-Tc)),
               dev_t0=abs(Ts[0]-Tc[0]), Tc0=abs(Tc[0]), dev_after100=np.max(np.abs(Ts[i100:]-Tc[i100:])),
               drain=drain, Tm=Tm, Emin=sh.E_min, empty=sh.tank_empty)
    if lims is not None:   # (forward-driving limit, back-driven limit) on joint torque, worst-case tolerance
        lim_f, lim_b = lims
        cut = np.abs(Ts) > np.where(Ts*w >= 0, lim_f, lim_b) + 1e-12
        out["clip_hw"] = float(np.mean(cut | hits)); out["clip_hw_only"] = float(np.mean(cut))
    return out

def bus_backdrive(P, w_pk, C_bus, blocked, V_batt, a_pk):
    """Rev B (FC #2): uncontrolled rectifier current when back-EMF > bus. Arm moves the joint on a
    min-jerk profile with peak speed w_pk and peak accel a_pk (kinematics imposed by the user; STO on,
    drive gives no command). Rectifier: i = (e - V)/R when e > V. Bus: battery-tied (V = V_batt) or behind a
    blocking diode (C dV/dt = i, clamped at V_ch by the chopper). Joint torque T_j = Kt*N*i/eta_bd."""
    Kt = P0["Kt"].m_as("N*m/A"); N = R0["N"]; ebd = P["eta_bd"]; Rw = P0["R_ll"].m_as("ohm")
    Vch = P["V_ch"].m_as("V"); dt = 1e-5
    # min-jerk: w_pk = 1.875 D/T, a_pk = 5.7735 D/T^2 -> T = 5.7735 w_pk/(1.875 a_pk), D = w_pk T/1.875
    T = 5.7735*w_pk/(1.875*a_pk); D = w_pk*T/1.875
    t = np.arange(0, T, dt); x = t/T; w = D*(30*x**2-60*x**3+30*x**4)/T
    V = V_batt; Tmax = 0.0; Vmax = V
    for wi in w:
        e = Kt*N*wi; i = max(e - V, 0.0)/Rw
        if blocked:
            V = V + i*dt/C_bus
            if V > Vch: V = Vch
        Tmax = max(Tmax, Kt*N*i/ebd); Vmax = max(Vmax, V)
    return dict(Tj=Tmax, Vmax=Vmax, D=math.degrees(D), T=T)

def runaway(P, E_max, sign, payload, mode="shield"):
    """Controller fault: commands sign x 100 N*m forever; user relaxed (damping b_h only)."""
    J, Mr = arm_model(P, payload); b = P["b_h"].m_as("N*m*s/rad")
    dt = 1/P["f_loop"].m_as("Hz"); n = int(P["t_sim"].m_as("s")/dt)
    th = (P["th_a"] if sign > 0 else P["th_b"]).m_as("rad"); w = 0.0
    lo, hi = P["rom_hard_lo"].m_as("rad"), P["rom_hard_hi"].m_as("rad")
    sh = Shield(P, E_max); wmax = 0; Tmax = 0; KE_stop = 0.0; hitstop = False
    Ts_raw = min(P["T_cap_m"].m_as("N*m"), P["T_arm_op"].m_as("N*m")/P["k_ratio"])
    for _ in range(n):
        T = {"shield": lambda: sh.step(sign*100.0, th, w), "raw": lambda: sign*Ts_raw, "off": lambda: 0.0}[mode]()
        a = (T - Mr*g*math.sin(th) - b*w)/J
        w += a*dt; th += w*dt
        if th >= hi or th <= lo:
            KE_stop = max(KE_stop, 0.5*J*w*w); hitstop = True
            th = min(max(th, lo), hi); w = 0.0
        wmax = max(wmax, abs(w)); Tmax = max(Tmax, abs(T))
    return dict(wmax=wmax, Tarm=Tmax*P["k_ratio"], KE=KE_stop, hit=hitstop, empty=sh.tank_empty)

def negdamp(P, E_max, shield=True):
    """Controller fault below w_soft: T = Tg_model + c_neg*w (negative damping, oscillation build-up).
    No payload, relaxed user. Envelope (speed, ROM) alone does not see it; the tank must."""
    J, Mr = arm_model(P, False); b = P["b_h"].m_as("N*m*s/rad"); c = P["c_neg"].m_as("N*m*s/rad")
    dt = 1/P["f_loop"].m_as("Hz"); n = int(P["t_sim"].m_as("s")/dt); Mrm = P["Mr_model"].m_as("kg*m")
    th = math.radians(60); w = 0.2; sh = Shield(P, E_max); Ein = 0.0; wmax = 0
    lo, hi = P["rom_hard_lo"].m_as("rad"), P["rom_hard_hi"].m_as("rad")
    for _ in range(n):
        Tc = Mrm*g*math.sin(th) + c*w
        T = sh.step(Tc, th, w) if shield else max(min(Tc, sh.cap), -sh.cap)
        Ein += (T - Mrm*g*math.sin(th))*w*dt
        a = (T - Mr*g*math.sin(th) - b*w)/J; w += a*dt; th += w*dt
        if th >= hi or th <= lo: th = min(max(th, lo), hi); w = 0.0
        wmax = max(wmax, abs(w))
    return dict(Ein=Ein, wmax=wmax, empty=sh.tank_empty, bound=E_max + P["P_refill"].m_as("W")*P["t_sim"].m_as("s"))

def negdamp_rollback(P, E_max, rate_ref):
    """Rev B (Critique / FC #21): closed-loop test of the live rollback. New policy = negative-damping fault.
    Trigger (S15): interventions within t_roll_win > roll_fac x replay rate x window samples, or any tank-empty
    event -> roll back to the previous policy (gravity-model hold, T = Tg_model) next loop."""
    J, Mr = arm_model(P, False); b = P["b_h"].m_as("N*m*s/rad"); c = P["c_neg"].m_as("N*m*s/rad")
    dt = 1/P["f_loop"].m_as("Hz"); n = int(P["t_sim"].m_as("s")/dt); Mrm = P["Mr_model"].m_as("kg*m")
    th = math.radians(60); w = 0.2; sh = Shield(P, E_max); Ein = 0.0; wmax = 0; rolled = None
    lo, hi = P["rom_hard_lo"].m_as("rad"), P["rom_hard_hi"].m_as("rad")
    for k in range(n):
        Tg = Mrm*g*math.sin(th)
        Tc = Tg + (c*w if rolled is None else 0.0)
        e0 = sh.tank_empty; T = sh.step(Tc, th, w)
        n_trig = P["roll_fac"]*rate_ref*P["t_roll_win"].m_as("s")*P["f_loop"].m_as("Hz")
        if rolled is None and (sh.tank_empty > e0 or sh.n_int > n_trig): rolled = k + 1   # switch next loop
        Ein += (T - Tg)*w*dt
        a = (T - Mr*g*math.sin(th) - b*w)/J; w += a*dt; th += w*dt
        if th >= hi or th <= lo: th = min(max(th, lo), hi); w = 0.0
        if rolled is not None and k >= rolled: wmax = max(wmax, abs(w))
    return dict(t_roll=(rolled*dt if rolled else None), Ein=Ein, w_after=wmax, n_trig=n_trig)

def fault(P, kind):
    """Signal/comm loss at the 90 deg hold with payload. Device was giving its assist share."""
    J, Mr = arm_model(P, True); dt = 0.1/P["f_loop"].m_as("Hz")   # Rev B: 0.1 ms step (FC #15)
    T0 = min(P0["assist_frac"]*Mr*g, min(P["T_cap_m"].m_as("N*m"), P["T_arm_op"].m_as("N*m")/P["k_ratio"]))
    Th = Mr*g - T0                                    # user's share, held constant until t_react
    t_det = {"comm": P["n_miss"]/P["f_loop"].m_as("Hz"), "emg": P["t_emg_det"].m_as("s"), "estop": 0.0}[kind]
    th = math.pi/2; w = 0; T = T0; t = 0; t_off = None; b = P["b_h"].m_as("N*m*s/rad")
    tr = P["t_react"].m_as("s"); rd = P["rate_dn"].m_as("N*m/s")
    while t < tr:
        if t >= t_det:
            T = max(T - rd*dt, 0.0)
            if kind == "estop" and t >= P["t_sto"].m_as("s"): T = 0.0
        if t_off is None and T*P["k_ratio"] <= P["T_resid"].m_as("N*m") and t >= t_det: t_off = t
        a = (T + Th - Mr*g*math.sin(th) - b*w)/J; w += a*dt; th += w*dt; t += dt
    return dict(T0=T0, t_det=t_det, t_off=t_off, drop=math.degrees(math.pi/2-th))

def compute(P):
    R = {}
    R["cap"] = min(P["T_cap_m"].m_as("N*m"), P["T_arm_op"].m_as("N*m")/P["k_ratio"])
    R["cap_hard"] = min(P["T_cap_m"].m_as("N*m"), P["T_arm_hard"].m_as("N*m")/P["k_ratio"])
    R["T_arm_cap"] = R["cap"]*P["k_ratio"]; R["T_arm_hardcap"] = P["T_cap_m"].m_as("N*m")*P["k_ratio"]
    R["T_arm_clutch"] = C.P["T_clutch"].m_as("N*m")*P["k_ratio"]
    J1, Mr1 = arm_model(P, True); J0, Mr0 = arm_model(P, False)
    R.update(J1=J1, Mr1=Mr1, J0=J0, Mr0=Mr0, Mrm=P["Mr_model"].m_as("kg*m"))
    n0 = replay_normal(P, 1e9); R["drain"] = n0["drain"]
    R["E_max"] = P["tank_fac"]*n0["drain"]
    nr = replay_normal(P, R["E_max"]); R.update({f"n_{k}": v for k, v in nr.items()})
    for sg, nm in ((1, "flex"), (-1, "ext")):
        for pl in (False, True):
            r = runaway(P, R["E_max"], sg, pl); R.update({f"ra_{nm}{int(pl)}_{k}": v for k, v in r.items()})
            r = runaway(P, R["E_max"], sg, pl, "raw"); R.update({f"ns_{nm}{int(pl)}_{k}": v for k, v in r.items()})
            r = runaway(P, R["E_max"], sg, pl, "off"); R.update({f"off_{nm}{int(pl)}_{k}": v for k, v in r.items()})
    for k, v in negdamp(P, R["E_max"]).items(): R["nd_"+k] = v
    for k, v in negdamp(P, R["E_max"], False).items(): R["ndraw_"+k] = v
    Pd = dict(P); Pd["P_refill"] = Q(0, "W"); Pd["w_soft"] = Q(1000, "deg/s"); Pd["w_hard"] = Q(1100, "deg/s")
    for k, v in negdamp(Pd, P["E_demo"].m_as("J")).items(): R["demo_"+k] = v   # tank alone, envelope speed limits off
    for k, v in negdamp_rollback(P, R["E_max"], R["n_clip"]).items(): R["rb_"+k] = v
    for kd in ("comm", "emg", "estop"):
        f = fault(P, kd); R.update({f"f_{kd}_{k}": v for k, v in f.items()})
    R["t_ramp_full"] = R["cap"]/P["rate_dn"].m_as("N*m/s")
    R["T_resid_dev"] = P["T_resid"].m_as("N*m")/P["k_ratio"]
    for kd in ("comm", "emg"):
        R[f"f_{kd}_t_off_cap"] = R[f"f_{kd}_t_det"] + (R["cap"]-R["T_resid_dev"])/P["rate_dn"].m_as("N*m/s")
    R["t_rise_cap"] = R["cap"]/P["rate_up"].m_as("N*m/s")
    R["t_half"] = 0.5*R["cap"]/P["rate_up"].m_as("N*m/s")
    R["lat_margin"] = R0["lat_margin"].m_as("s")
    # drive current limit as hard cap. Driving: T_j = Kt*I*N*eta. Back-driven: T_j = Kt*I*N/eta_bd.
    Kt = P0["Kt"].m_as("N*m/A"); N = R0["N"]; eta = R0["eta"]; ebd = P["eta_bd"]; Rw = P0["R_ll"].m_as("ohm")
    R["I_lim"] = R["cap"]*ebd/(Kt*N)/(1+P["i_tol"])        # sized so back-driven T_j <= cap at +tol
    R["Tj_bd_max"] = Kt*R["I_lim"]*(1+P["i_tol"])*N/ebd
    R["Tj_fwd_min"] = Kt*R["I_lim"]*(1-P["i_tol"])*N*eta
    R["Tj_fwd_nom"] = Kt*R["I_lim"]*N*eta
    R["As_need"] = R["n_Tc_max"]
    R["I_lim_fwd"] = R["cap"]/(Kt*N*eta)                      # alt: sized so forward T_j = cap
    R["Tj_bd_fwdsized"] = Kt*R["I_lim_fwd"]*(1+P["i_tol"])*N/ebd
    R["Tarm_bd_fwdsized"] = R["Tj_bd_fwdsized"]*P["k_ratio"]
    R["fwd_short"] = R["As_need"] - R["Tj_fwd_min"]
    tl = P["i_tol"]
    def lims(If, Ib): return (Kt*If*(1-tl)*N*eta, Kt*Ib*(1-tl)*N/ebd)
    # R1 options, all through the normal replay with the drive limit included (FC #5)
    R["o1_I"] = R["I_lim"]; r = replay_normal(P, R["E_max"], lims(R["I_lim"], R["I_lim"]))
    R["o1_clip"] = r["clip_hw"]; R["o1_fwd"] = R["Tj_fwd_min"]; R["o1_bd_arm"] = R["Tj_bd_max"]*P["k_ratio"]
    th_, w_, al_, _ = minjerk(P); J_, Mr_ = arm_model(P, True)
    Tc_ = P0["assist_frac"]*(J_*al_ + Mr_*g*np.sin(th_))
    R["o1_clip_fwdonly"] = float(np.mean(np.abs(Tc_) > R["Tj_fwd_min"]))   # FC #5 method: |Tc| vs forward limit only
    R["o1_clip_nom"] = replay_normal(P, R["E_max"], (R["Tj_fwd_nom"], Kt*R["I_lim"]*N/ebd))["clip_hw"]
    R["o2_I"] = R["cap_hard"]*ebd/(Kt*N)/(1+tl)              # Critique: back-drive held to the 10 N*m ceiling
    R["o2_fwd"] = Kt*R["o2_I"]*(1-tl)*N*eta; R["o2_bd_arm"] = Kt*R["o2_I"]*(1+tl)*N/ebd*P["k_ratio"]
    R["o2_fwd_margin"] = R["o2_fwd"]/R["As_need"] - 1
    R["o2_clip"] = replay_normal(P, R["E_max"], lims(R["o2_I"], R["o2_I"]))["clip_hw"]
    R["o3_If"] = R["cap"]/(Kt*N*eta)/(1+tl); R["o3_Ib"] = R["I_lim"]   # Innovator: separate drive / brake limits
    R["o3_fwd_min"] = Kt*R["o3_If"]*(1-tl)*N*eta; R["o3_fwd_max"] = Kt*R["o3_If"]*(1+tl)*N*eta
    R["o3_stall_j"] = Kt*R["o3_If"]*(1+tl)*N/ebd; R["o3_stall_arm"] = R["o3_stall_j"]*P["k_ratio"]
    R["o3_clip"] = replay_normal(P, R["E_max"], lims(R["o3_If"], R["o3_Ib"]))["clip_hw"]
    R["fwd_frac"] = R["Tj_fwd_min"]/R["As_need"]
    R["Tarm_bd_max"] = R["Tj_bd_max"]*P["k_ratio"]
    wbd = P["w_bd"].m_as("rad/s"); wm = wbd*N
    R["V_bemf_bd"] = Kt*wm                                  # Ke = Kt in SI
    R["P_regen"] = R["Tj_bd_max"]*wbd
    R["E_regen_100ms"] = R["P_regen"]*0.1
    Vb = R0["V_bus"].m_as("V"); Vm = R0["V_max"].m_as("V"); Cb = P["C_bus"].m_as("F")
    R["V_rise_100ms"] = math.sqrt(Vm**2 + 2*R["E_regen_100ms"]/Cb) - Vm
    # Rev B (FC #2/#3): diode-current onset and the blocking-diode bus fix
    Vmin = P0["n_cell"]*P["V_cell_min"].m_as("V"); R["V_min"] = Vmin
    for nm, V in (("min", Vmin), ("nom", Vb), ("max", Vm)):
        R[f"w_on_{nm}"] = math.degrees((V + R["I_lim"]*Rw)/(Kt*N))   # e - V > I_lim*R -> current past I_lim
    R["V_bemf_700"] = Kt*N*wbd; R["V_bemf_max"] = Kt*N*P["w_bd_max"].m_as("rad/s")
    R["w_ch"] = math.degrees(P["V_ch"].m_as("V")/(Kt*N))      # chopper-limited onset speed
    ab = P["a_bd"].m_as("rad/s^2"); CB = P["C_bus_B"].m_as("F")
    for nm, wv in (("700", wbd), ("max", P["w_bd_max"].m_as("rad/s"))):
        r = bus_backdrive(P, wv, Cb, False, Vmin, ab); R[f"bdA_{nm}_Tj"] = r["Tj"]     # Rev A bus, empty pack
        r = bus_backdrive(P, wv, CB, True, Vmin, ab); R[f"bdB_{nm}_Tj"] = r["Tj"]; R[f"bdB_{nm}_V"] = r["Vmax"]; R[f"bdB_{nm}_D"] = r["D"]
        r = bus_backdrive(P, wv, Cb, True, Vmin, ab); R[f"bdB1000_{nm}_Tj"] = r["Tj"]
    R["Tcap_charge_formula"] = CB*(Kt*N)**2*ab/ebd            # C (Ke N)^2 alpha / eta_bd, while e > V
    R["E_cap_B"] = 0.5*CB*(R["V_bemf_max"]**2 - Vmin**2)
    # Rev B primary hard bound: joint clutch set to slip at the cap (Critique Panel / Innovator option)
    Ncap = P0["N_cap"]; ec = P0["eta_cap"]; ecb = P["eta_cap_bd"]; tc = P["cl_tol"]; Npl = P0["N_pl"]
    R["T_cl_lim"] = min(R["cap"], P["T_arm_hard"].m_as("N*m")/k100_)   # back-driven joint bound: cap, and 10 N*m arm at 100 mm
    R["Ts_max"] = R["T_cl_lim"]*ecb/Ncap                      # clutch-shaft torque so back-driven T_j <= bound at +tol and breakaway
    R["Ts_nom"] = R["Ts_max"]/((1+tc)*P["cl_brk"]); R["Ts_min"] = R["Ts_nom"]*(1-tc)
    R["cl_nom_j"] = R["Ts_nom"]*Ncap*ec                        # clutch setting quoted at the joint, driving
    R["cl_bd_max_j"] = R["Ts_max"]*Ncap/ecb                   # = cap
    R["cl_fwd_min_j"] = R["Ts_min"]*Ncap*ec; R["cl_fwd_max_j"] = R["Ts_max"]*Ncap*ec
    R["cl_fwd_frac"] = R["cl_fwd_min_j"]/R["As_need"]
    R["cl_bd_max_arm"] = R["cl_bd_max_j"]*P["k_ratio"]; R["cl_bd_max_arm100"] = R["cl_bd_max_j"]*k100_
    r_ = R["T_cl_lim"]*ec*ecb/(R["As_need"]*P["cl_brk"]); R["cl_spread_allow"] = R["T_cl_lim"]*ec*ecb/R["As_need"]
    R["cl_tol_req"] = (r_ - 1)/(r_ + 1)                       # (1+t)/(1-t) = T_cl_lim*ec*ecb/(need*brk)
    R["cl_fwd_margin"] = R["cl_fwd_min_j"]/R["As_need"] - 1
    R["ecs_floor"] = math.sqrt(R["As_need"]*(1+tc)*P["cl_brk"]/((1-tc)*R["T_cl_lim"]))   # eta_cap = eta_cap,bd floor
    for x_ in (0.85, 0.90, 0.95, 0.98):   # capstan efficiency equal both ways (Innovator's case)
        R[f"sym_{int(round(x_*100))}"] = R["T_cl_lim"]*x_**2*(1-tc)/((1+tc)*P["cl_brk"])
    R["KtN"] = P0["Kt"].m_as("N*m/A")*P0["N_cap"]*P0["N_pl"]
    R["ecb_min"] = R["As_need"]*(1+tc)*P["cl_brk"]/((1-tc)*R["T_cl_lim"]*ec)   # lowest eta_cap,bd that keeps forward min >= need
    R["I_slip_max"] = R["Ts_max"]/(Npl*Kt)                    # motor current bound while the clutch slips (eta = 1, upper bound)
    R["P_slip_700"] = R["cl_bd_max_j"]*wbd                    # clutch heat rate at 700 deg/s slip
    R["cl_Tarm_rev_c"] = C.P["T_clutch"].m_as("N*m")*(1+tc)*P["k_ratio"]
    # clipping with the clutch in the path, two current-limit settings
    lf = min(Kt*R["I_lim"]*(1-tl)*N*eta, R["cl_fwd_min_j"]); lb = min(Kt*R["I_lim"]*(1-tl)*N/ebd, R["cl_bd_max_j"])
    R["cl_clip_A"] = replay_normal(P, R["E_max"], (lf, lb))["clip_hw"]             # Rev A current limit kept
    R["oD_I"] = R["o3_If"]                                                         # forward-sized limit, clutch bounds back-drive
    lf = min(R["o3_fwd_min"], R["cl_fwd_min_j"]); lb = R["cl_bd_max_j"]
    R["oD_fwd"] = lf; R["oD_clip"] = replay_normal(P, R["E_max"], (lf, lb))["clip_hw"]
    R["a_bd_fail"] = R["cap"]/(CB*(Kt*N)**2/ebd)              # accel at which cap-charging torque reaches the cap
    R["E_cap_ch"] = 0.5*CB*(P["V_ch"].m_as("V")**2 - Vm**2)    # energy the 100 uF bus takes from V_max to V_ch
    R["t_fill_ch"] = R["E_cap_ch"]/R["P_regen"]                # time to reach V_ch at full back-drive regen
    R["E_lift_frac"] = R["E_max"]/R["drain"]                   # one-way lifts the tank allows with no refill
    # voltage-cap option (Innovator) with Rev C Kt, R, N
    R["V_cap"] = R["cap"]*Rw/(Kt*N*eta)
    R["w0_vcap"] = R["V_cap"]/(Kt*N)
    R["Tfwd_at_wpk"] = max(R["cap"]*(1 - P0["w_pk"].m_as("rad/s")/R["w0_vcap"]), 0.0)
    R["Tbd_vcap"] = R["cap"]*(1 + wbd/R["w0_vcap"])
    fc = 1 + P["alpha_cu"].m_as("1/K")*(P["T_ref"].m_as("degC")-P["T_cold"].m_as("degC"))
    R["cold_fac"] = 1/(1 - P["alpha_cu"].m_as("1/K")*(P["T_ref"].m_as("degC")-P["T_cold"].m_as("degC")))
    R["Tstall_cold"] = R["cap"]*R["cold_fac"]
    R["Tstall_regfail"] = R["cap"]*Vm/R["V_cap"]
    # rotor KE at a hard-stop impact at w_hard
    R["KE_rotor_wh"] = 0.5*R0["Jref"].m_as("kg*m^2")*P["w_hard"].m_as("rad/s")**2
    R["KE_arm0_wh"] = 0.5*R["J0"]*P["w_hard"].m_as("rad/s")**2
    # update gate
    p, c = P["p_event"], P["conf"]
    R["n_win"] = math.ceil(math.log(1-c)/math.log(1-p))
    R["t_buf"] = R["n_win"]*P["t_window"].m_as("s")
    R["t_roll"] = 1/P["f_loop"].m_as("Hz")
    # logging
    fl = P["f_loop"].m_as("Hz"); rb = P["rec_bytes"].m_as("byte"); ts = P["t_session"].m_as("s")
    R["log_peak"] = fl*rb; R["log_sess_worst"] = fl*rb*ts; R["log_sum"] = P["sum_rate"].m_as("Hz")*rb*ts
    # checks
    ra = [k[:-5] for k in R if k.startswith("ra_") and k.endswith("_wmax")]
    R["chk"] = dict(
        cap_ok=R["T_arm_cap"] <= P["T_arm_op"].m_as("N*m")+1e-9,
        normal_clip=R["n_clip"] <= P["clip_lim"],
        normal_clip_hw=R["o1_clip"] <= P["clip_lim"],
        cl_bd=R["cl_bd_max_j"] <= R["cap"]+1e-9,
        cl_arm100=R["cl_bd_max_arm100"] <= P["T_arm_hard"].m_as("N*m")+1e-9,
        cl_arm=R["cl_bd_max_arm"] <= P["T_arm_op"].m_as("N*m")+1e-9,
        cl_fwd=R["cl_fwd_min_j"] >= R["As_need"],
        rollback=R["rb_t_roll"] is not None,
        normal_tank=R["n_empty"] == 0,
        run_speed=all(R[k+"_wmax"] <= max(P["w_hard"].m_as("rad/s"), R["off"+k[2:]+"_wmax"])+1e-9 for k in ra),
        run_arm=all(R[k+"_Tarm"] <= P["T_arm_op"].m_as("N*m")+1e-9 for k in ra),
        run_stopKE=all(R[k+"_KE"] <= R["off"+k[2:]+"_KE"] + R["E_max"] for k in ra),
        tank_bound=R["nd_Ein"] <= R["nd_bound"]+1e-9,
        tank_session=R["n_empty"] == 0,
        tank_demo=R["demo_Ein"] <= R["demo_bound"]+P["E_tol"].m_as("J") and R["demo_empty"] > 0,
        bd_cap=R["Tj_bd_max"] <= R["cap"]+1e-9,
        fwd_assist=R["Tj_fwd_min"] >= R["As_need"],
        rise_vs_lat=R["t_half"] <= R["lat_margin"],
        comm_off=R["f_comm_t_off_cap"] <= P["t_off_lim"].m_as("s"),
        emg_off=R["f_emg_t_off_cap"] <= P["t_off_lim"].m_as("s"),
        estop_drop=R["f_estop_drop"] <= P["drop_lim"].m_as("deg"),
        comm_drop=R["f_comm_drop"] <= P["drop_lim"].m_as("deg"),
        emg_drop=R["f_emg_drop"] <= P["drop_lim"].m_as("deg"),
    )
    R["vcap_assist_na"] = R["Tfwd_at_wpk"] >= R["As_need"]   # Rev B1: out of the gate (voltage-cap option is a dead end), reported n/a
    for x_ in (0.85, 0.90, 0.92):   # Rev B1 (FC row 4): clutch set for eta_cap,bd = P value, real efficiency x_
        R[f"arm100_mis_{int(round(x_*100))}"] = R["Ts_max"]*P0["N_cap"]/x_*k100_
        R[f"j_mis_{int(round(x_*100))}"] = R["Ts_max"]*P0["N_cap"]/x_
    R["ecb_arm100_floor"] = R["Ts_max"]*P0["N_cap"]*k100_/P["T_arm_hard"].m_as("N*m")   # lowest real eta_cap,bd that keeps 100 mm <= 10 N*m
    return R

k100 = C.iface(P0["e_src"].m_as("mm"), R0["L_link"].m_as("mm"), R0["hB"].m_as("mm"))["k_hi"]; k100_ = k100
R = compute(P)

SWEEP = [
    ("k_ratio", [1.0, 1.266, round(k100, 3)]),
    ("b_h", [Q(0, "N*m*s/rad"), Q(0.1, "N*m*s/rad"), Q(0.5, "N*m*s/rad")]),
    ("tank_fac", [1.1, 1.5, 3.0]),
    ("c_neg", [Q(0.5, "N*m*s/rad"), Q(1, "N*m*s/rad"), Q(3, "N*m*s/rad")]),
    ("cl_tol", [0.03, 0.05, 0.10, 0.20]),
    ("cl_brk", [1.0, 1.05, 1.1, 2.5]),
    ("eta_cap_bd", [0.85, 0.90, 0.92, 0.95, 0.98]),
    ("rate_up", [Q(50, "N*m/s"), Q(150, "N*m/s"), Q(300, "N*m/s")]),
    ("rate_dn", [Q(30, "N*m/s"), Q(40, "N*m/s"), Q(50, "N*m/s"), Q(150, "N*m/s")]),
    ("i_tol", [0.0, 0.05, 0.15]),
    ("eta_bd", [0.6, 0.8, 1.0]),
    ("rate_cut", [Q(150, "N*m/s"), Q(1000, "N*m/s"), Q(5000, "N*m/s")]),
    ("b_sh", [Q(0, "N*m*s/rad"), Q(2, "N*m*s/rad"), Q(5, "N*m*s/rad")]),
    ("t_react", [Q(150, "ms"), Q(200, "ms"), Q(300, "ms")]),
    ("t_emg_det", [Q(20, "ms"), Q(50, "ms"), Q(100, "ms")]),
    ("w_hard", [Q(200, "deg/s"), Q(240, "deg/s"), Q(300, "deg/s")]),
]
def sweep():
    out = []
    for name, vals in SWEEP:
        for v in vals:
            Pp = dict(P); Pp[name] = v; r = compute(Pp)
            fails = [k for k, ok in r["chk"].items() if not ok]
            out.append((name, v, fails, r))
    return out
SW = sweep()

if __name__ == "__main__":
    for k, v in R.items():
        if k != "chk": print(k, v)
    print(R["chk"]); print("k100", k100)
    for n, v, f, r in SW: print(n, v, f)

```
