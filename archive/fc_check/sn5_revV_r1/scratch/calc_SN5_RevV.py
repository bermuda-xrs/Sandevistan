"""S-N5 Bench C rules, Rev V calc script, 2026-11-28 (Hardware Engineer).
Scope: need-basis fix only (FC round 2 on default-k Rev B) + Charlie's option 1 fitting rule (fitted lever k = s/d >= 1
over the whole range of motion) + the lever-measurement procedure. No part, limiter or clamp value is changed.
Option 2 (full-range S-N5 revision) is NOT done.

Sources (read-only):
  calc_SN5.py            imported (need As_need, clamp T_cl_lim, limiter forward min cl_fwd_min_j, k100, geometry via calc_revC)
  benchC_rules_out.json  read (Rev U outputs). calc_SN5_benchC_rules.py is NOT imported: importing it rewrites that JSON.
  default_k_out.json     read (default-k Rev B outputs: k 0.51, probe models, load references, B-A15 clamp drop)
Basis: arm torque = lever x joint torque (Rev U L192, L384). calc_SN5 l.141 need is arm side, so joint need = need / lever.
Run: python3 calc_SN5_RevV.py  -> SN5_RevV_out.json ; then python3 render_SN5_RevV_md.py ; python3 numcheck_SN5_RevV.py
"""
import json, math
from pathlib import Path
import numpy as np
import calc_SN5 as S          # read-only import; never edited

u, Q = S.u, S.Q
ROOT = Path("/workspace/exo")
RU = json.loads((ROOT / "benchC_rules_out.json").read_text())     # Rev U outputs
RB = json.loads((ROOT / "default_k_out.json").read_text())        # default-k Rev B outputs

# =============================== PARAMETER BLOCK ===============================
P = dict(
    # ---- S-N5 Rev U values (calc_SN5 import; cross-checked against the JSONs below)
    T_need_arm=Q(S.R["As_need"], "N*m"),          # calc_SN5 l.141 Tc = 0.5*(J*alpha + Mr*g*sin th): ARM side (FC r2)
    T_slip_lo=Q(S.R["cl_fwd_min_j"], "N*m"),      # limiter forward slip minimum, JOINT side
    T_slip_hi=Q(RU["revD"]["prim_fwd_slip_hi"], "N*m"),
    T_clamp=Q(S.R["T_cl_lim"], "N*m"),            # D-1 clamp = 10 N*m arm / k_hi, JOINT side (Rev U L206)
    T_arm_hard=S.P["T_arm_hard"].to("N*m"),       # 10 N*m, ARM side
    T_arm_op=S.P["T_arm_op"].to("N*m"),           # 8 N*m, ARM side
    k_hi=S.k100, k_lo=RU["revD"]["k_lo"], k_nom=S.P["k_ratio"],
    k_fit_min=1.0,                                # Charlie, option 1: fitted lever >= 1 everywhere in the ROM
    F_pinch=Q(RB["inputs"]["F_pinch"], "N"),      # Rule B 70 N (B-A3, humerus value)
    spread=RU["revC"]["spread_planet"],           # (1+t_c)*brk/((1-t_c)*eta_cap*eta_cap,bd) = 1.2247
    s_tol=RB["inputs"]["s_tol"],                  # -5 % force-point position tolerance (Rev U L186)
    rail_lo=Q(100, "mm"), rail_hi=Q(RU["revD"]["rail_hi_mm"], "mm"), s_stop=Q(RU["revD"]["stop_mm"], "mm"),
    L_link=S.R0["L_link"].to("mm"), hB=S.R0["hB"].to("mm"), e_env=S.P0["e_src"].to("mm"),
    e_cap_nostop=Q(RU["revD"]["e_cap_no_stop_mm"], "mm"),
    rom_lo=S.P["rom_hard_lo"].to("deg"), rom_hi=S.P["rom_hard_hi"].to("deg"),
    d_min_all=Q(RU["revD"]["d_min_all_mm"], "mm"),   # smallest link lever on the e_src 100 mm grid (Rev U §2c)
    # ---- Rev U items that used 4.838 joint-side (values carried, not recomputed)
    E_act_min=Q(RU["revD"]["E"]["act_min"], "N*m"), E_set=Q(RU["revD"]["E"]["set"], "N*m"),
    gate_lo=Q(RU["revE"]["slip_gate_req"]["gate_lo"], "N*m"), t_s=RU["revD"]["t_s_req"],
    geom_fwd=[(g["fL"], g["fh"], g["fwd_min"]) for g in RU["revB"]["geom_sens"] if not g["fwd_PASS"]],
    cons_s122=Q(RU["revB"]["cons_s122_fwd_min"], "N*m"), cons_s100=Q(RU["revB"]["cons_s100_fwd_min"], "N*m"),
    placement=RU["revB"]["placement"],
    fwd_I_clamp=[RU["revF"]["fwd_at_I_from_clamp"][0], RU["revF"]["fwd_at_I_from_clamp"][2]],
    G_design=Q(RB["inputs"]["G_design"], "N*m"),      # package + 2 kg payload at 90 deg, ARM side (Rev U L384)
    BA15=RB["drop"]["clamp_hold"],                    # 208.37 ms / 8.37 ms (clamp start, k_hi)
    # ---- default-k Rev B values
    k_def=RB["k"]["recommended"], k_probe_exact=RB["k"]["k_probe_exact"],
    probe_frac=RB["inputs"]["probe_frac"], probe_fixed=Q(RB["inputs"]["probe_fixed"], "N*m"),
    a_set=(1.0, RB["inputs"]["a_hi"]), mults=(1.0, 2.0),
    L_refs={"package": Q(RB["inputs"]["L_ref"], "N*m"), "N3_high": Q(RB["inputs"]["L_N3_hi_exact"], "N*m")},
    G_fah=Q(RB["inputs"]["G_fah"], "N*m"), G_cup=Q(RB["inputs"]["G_cup"], "N*m"), m_body=Q(RB["inputs"]["m_body"], "kg"),
    share_lim=RB["inputs"]["share_lim"],
    # ---- lever-measurement ASSUMPTIONS (no instrument chosen; sensitivity-swept below)
    ds=Q(3.0, "mm"),          # ASSUMPTION: s error bound (anatomical elbow-axis landmark + rail scale), worst case
    dd=Q(0.5, "mm"),          # ASSUMPTION: d error bound (device-axis to link-pivot, device geometry), worst case
    step=Q(10, "deg"),        # sweep step; end points taken at the 5 / 130 deg hard stops
    ang_tol=Q(2, "deg"),      # ASSUMPTION: interior sample angle error (widens the effective step)
    f_gauge=0.01,             # ASSUMPTION: functional cross-check force gauge error (no instrument spec)
    F_test=Q(20, "N"),        # ASSUMPTION: functional cross-check test force at the force point
    grid_e_step=Q(0.5, "mm"), grid_phi_step=Q(0.5, "deg"), grid_th_step=Q(1, "deg"), fine_phi_step=Q(0.1, "deg"),
    n_lever_grid=1001,
)
SWEEP = dict(
    ds_mm=[0.5, 1.0, 2.0, 3.0, 5.0, 7.5, 10.0], dd_mm=[0.1, 0.5, 1.0, 2.0], step_deg=[5, 10, 15, 20, 25],
    ang_tol_deg=[0, 2, 5], d_basis_mm=["d_min_all", "s_stop/k_acc"],
    T_need_pct=[-10, -5, 5, 6, 10], T_slip_pct=[-10, -6, -5, 5], a=[1.0, 1.2, 1.4, 1.5, 1.6, 1.8, 2.0],
    mult=[1.0, 1.5, 2.0, 2.05, 2.5], probe_frac=[0.1, 0.2, 0.25, 0.3], m_body_kg=[60, 70, 80, 82, 90, 100],
    s_tol=[0.90, 0.94, 0.95, 0.96, 1.0],
)
# ==============================================================================

need = P["T_need_arm"].m_as("N*m"); slip = P["T_slip_lo"].m_as("N*m"); clamp = P["T_clamp"].m_as("N*m")
arm_hard = P["T_arm_hard"].m_as("N*m"); arm_op = P["T_arm_op"].m_as("N*m")
k_hi, k_lo, k_nom, k1 = P["k_hi"], P["k_lo"], P["k_nom"], P["k_fit_min"]
F = P["F_pinch"].m_as("N"); spread = P["spread"]; s_tol = P["s_tol"]
L_mm, hB_mm = P["L_link"].m_as("mm"), P["hB"].m_as("mm")
stop_mm, rail_hi_mm = P["s_stop"].m_as("mm"), P["rail_hi"].m_as("mm")

# cross-checks against the carried JSONs (fail loudly if any source drifted)
assert abs(need - RB["inputs"]["T_need"]) < 1e-9 and abs(slip - RB["inputs"]["T_slip_lo"]) < 1e-9
assert abs(clamp - RB["inputs"]["T_clamp"]) < 1e-9 and abs(clamp - arm_hard / k_hi) < 1e-9
assert abs(k_hi - RU["revD"]["k_hi"]) < 1e-12 and abs(slip - clamp / spread) < 1e-9
assert abs(need - 0.5 * P["G_design"].m_as("N*m") * math.sin(math.radians(110))) < 1e-9

KEY = (("lever_1", k1), ("nominal", k_nom), ("k_hi", k_hi))
LG = np.linspace(k1, k_hi, P["n_lever_grid"])

# ---------------- 3a. joint need, limiter, clamp over lever 1 .. k_hi ----------------
def need_row(k):
    nj = need / k
    return dict(lever=k, joint_need=nj, lim_margin=slip - nj, lim_margin_pct=100 * (slip / nj - 1), lim_pass=bool(nj <= slip),
                clamp_margin=clamp - nj, clamp_margin_pct=100 * (clamp / nj - 1), clamp_pass=bool(nj <= clamp),
                arm_lim=slip * k, arm_lim_margin=slip * k - need, arm_clamp=clamp * k, arm_clamp_margin=clamp * k - need,
                arm_clamp_vs_hard=arm_hard - clamp * k, arm_lim_over_op=bool(slip * k > arm_op))
need_tab = {nm: need_row(k) for nm, k in KEY}
nj_grid = need / LG
grid_need = dict(lim_all_pass=bool(np.all(nj_grid <= slip)), clamp_all_pass=bool(np.all(nj_grid <= clamp)),
                 lim_margin_min=float(np.min(slip - nj_grid)), clamp_margin_min=float(np.min(clamp - nj_grid)),
                 arm_hard_ok=bool(np.all(clamp * LG <= arm_hard + 1e-12)))
lever_min = dict(limiter=need / slip, clamp=need / clamp)
arm_lim_over_op_from = arm_op / slip      # lever above which limiter slip (arm side) exceeds 8 N*m (Rev U, unchanged)

# ---------------- 3b. default k 0.51 + probe ----------------
def share_u(k, a): x = k * a; return x / (1 + x)
def demand(L, k, a, probe):
    sh = share_u(k, a); ta = sh * L; th = L - ta
    D = 0.0 if probe == "none" else (P["probe_frac"] * th if probe == "frac" else P["probe_fixed"].m_as("N*m"))
    return sh, ta, D, ta + D
kd = P["k_def"]
probe_rows = []
for ref, Lq in P["L_refs"].items():
    for m in P["mults"]:
        for a in P["a_set"]:
            for pr in ("frac", "fixed"):
                L = m * Lq.m_as("N*m"); sh, ta, D, pk = demand(L, kd, a, pr)
                row = dict(ref=ref, L1=Lq.m_as("N*m"), mult=m, L=L, a=a, probe=pr, share=sh, user_share=1 - sh, arm_assist=ta,
                           probe_Nm=D, arm_peak=pk, share_with_probe=pk / L, lever_min=pk / slip, arm_peak_vs_op=arm_op - pk)
                for nm, k in KEY:
                    row[f"joint_{nm}"] = pk / k; row[f"margin_{nm}"] = slip - pk / k
                row["pass_all"] = bool(pk / k1 <= slip)
                row["joint_assist_lever_1"] = ta / k1
                probe_rows.append(row)
# reproduce Rev B lever-1 2x peaks
for ref_json, ref in (("package_cup", "package"), ("N3_cup_hi", "N3_high")):
    for a in P["a_set"]:
        for pr in ("frac", "fixed"):
            r = next(x for x in probe_rows if x["ref"] == ref and x["mult"] == 2.0 and x["a"] == a and x["probe"] == pr)
            assert abs(r["joint_lever_1"] - RB["probe_peaks"][ref_json][f"{kd:.2f}"][str(a)][pr]["joint_peak"]) < 1e-9
worst_probe = max(probe_rows, key=lambda r: r["lever_min"])
probe_summary = dict(all_pass=all(r["pass_all"] for r in probe_rows), worst_lever_min=worst_probe["lever_min"],
                     worst_case=f'{worst_probe["ref"]} {worst_probe["mult"]}x a {worst_probe["a"]} {worst_probe["probe"]}',
                     worst_margin_lever_1=worst_probe["margin_lever_1"], worst_margin_pct=100 * worst_probe["margin_lever_1"] / slip,
                     worst_joint_lever_1=worst_probe["joint_lever_1"],
                     max_arm_peak=max(r["arm_peak"] for r in probe_rows),
                     share_a={str(a): share_u(kd, a) for a in P["a_set"]})

# ---------------- 3c. Rule B s_min re-derivation (Rev U L184-186) ----------------
s_min_RevU = need * spread * k_hi / F                  # literal Rev U (equals the lever-1 corner of the conservative model)
s_min_cons = {nm: need * spread * k_hi / (F * k) for nm, k in KEY}   # conservative model (pinch at k_hi), joint need at lever k
s_min_sc = need * spread / F                           # self-consistent: T_cl,B = 70 N*d = 70 N*s/k, joint need = need/k -> k cancels
smin = dict(RevU_m=s_min_RevU, RevU_tol_mm=1e3 * s_min_RevU / s_tol,
            cons_mm={nm: 1e3 * v for nm, v in s_min_cons.items()}, cons_tol_mm={nm: 1e3 * v / s_tol for nm, v in s_min_cons.items()},
            sc_mm=1e3 * s_min_sc, sc_tol_mm=1e3 * s_min_sc / s_tol,
            stop_mm=stop_mm, rail_hi_mm=rail_hi_mm,
            stop_minus_cons_lever1_mm=stop_mm - 1e3 * s_min_cons["lever_1"] / s_tol,
            stop_minus_sc_mm=stop_mm - 1e3 * s_min_sc / s_tol,
            all_within_rail=bool(max(1e3 * v / s_tol for v in s_min_cons.values()) <= rail_hi_mm and 1e3 * s_min_sc / s_tol <= rail_hi_mm),
            all_below_stop=bool(max(1e3 * v / s_tol for v in s_min_cons.values()) <= stop_mm + 1e-9),
            RevB_k_lo_tol_mm=1e3 * RB["need_basis"]["by_lever"]["k_lo"]["s_min_tol"])
assert abs(s_min_RevU - RU["revC"]["s_gov_nom_m"]) < 1e-12

# ---------------- 3d. Rev U items that used 4.838 joint-side ----------------
def at_levers(fn): return {nm: fn(k) for nm, k in KEY}
pl = P["placement"]
items = {}
items["L184_186_s_min"] = dict(fixed=True, lever1=1e3 * s_min_cons["lever_1"] / s_tol, nominal=1e3 * s_min_cons["nominal"] / s_tol,
                               k_hi=1e3 * s_min_cons["k_hi"] / s_tol, sc=1e3 * s_min_sc / s_tol)
items["L206_fwd_vs_need"] = dict(fixed=True, margin_pct=at_levers(lambda k: 100 * (slip * k / need - 1)), lever_min=need / slip)
g_lo = {f'{fL}|{fh}': dict(fwd=fw, lever_min=need / fw, margin_pct=at_levers(lambda k, fw=fw: 100 * (fw * k / need - 1))) for fL, fh, fw in P["geom_fwd"]}
items["L207_geom"] = dict(fixed=False, cases=g_lo, note="held by the unchanged L_link >= 183.1 mm spec")
items["L208_cons"] = dict(fixed="n/a (positions behind the 141.3 mm stop)",
                          s_pos_mm=[122, 100], s122=dict(fwd=P["cons_s122"].m_as("N*m"), lever_min=need / P["cons_s122"].m_as("N*m")),
                          s100=dict(fwd=P["cons_s100"].m_as("N*m"), lever_min=need / P["cons_s100"].m_as("N*m")))
items["L212_216_placement"] = {nm: dict(fwd=v["fwd_min"], Tcl_needed_RevU=v["T_cl_needed"],
                                        Tcl_needed=at_levers(lambda k, v=v: v["T_cl_needed"] / k),
                                        lever_min=v["T_cl_needed"] / clamp) for nm, v in pl.items()}
Ea = P["E_act_min"].m_as("N*m")
items["L241_254_E"] = dict(fixed=True, margin=at_levers(lambda k: Ea - need / k), RevU=RU["revD"]["E"]["margin_above_need"])
items["L314_324_gate"] = dict(fixed=True, gate_lo=P["gate_lo"].m_as("N*m"), guaranteed=need,
                              ratio=at_levers(lambda k: need / (need / k)), joint_need=at_levers(lambda k: need / k))
items["L377_clamp"] = dict(fixed=True, margin=at_levers(lambda k: clamp - need / k), RevU=RU["revG"]["clamp_margin_need"])
fl, fh_ = P["fwd_I_clamp"]
items["L378_drive"] = dict(fixed="condition stands", fwd_lo=fl, fwd_hi=fh_, lever_min_lo=need / fl, lever_min_hi=need / fh_)
ba = P["BA15"]; Gd = P["G_design"].m_as("N*m")
items["BA15_timing"] = dict(need_dependent=False, t10=ba["t10"], margin=ba["margin"], T0=ba["T0"], Th=ba["Th"],
                            T0_is_clamp=bool(abs(ba["T0"] - clamp) < 1e-12), Th_check=bool(abs(ba["Th"] - (Gd - k_hi * clamp)) < 1e-9))
assist_arm = 0.5 * Gd
items["B9_L386"] = dict(correct=True, assist_arm=assist_arm, joint=at_levers(lambda k: assist_arm / k),
                        lever1_over_slip=assist_arm - slip, RevU_T0=RU["revD"]["B9_drop"][0]["comm_T0"])
assert abs(assist_arm - RU["revD"]["B9_drop"][0]["comm_T0"]) < 1e-9

# ---------------- 3e. geometry: k(theta) from the Rev U interface model ----------------
def kgeo(e, phi):
    ex, ey = e * np.cos(phi), e * np.sin(phi)
    d = np.sqrt(L_mm ** 2 - (hB_mm - ey) ** 2); s = ex + d
    return s / d, s, d
# k'' and k' wrt elbow angle (theta shifts phi 1:1), worst over the full disc
phis = np.radians(np.arange(0, 360, P["fine_phi_step"].m_as("deg"))); h = phis[1] - phis[0]
def curv(e_max):
    M2 = 0.0; M1 = 0.0
    for e in np.linspace(0, e_max, 101):
        k, _, _ = kgeo(e, phis)
        k2 = (np.roll(k, -1) - 2 * k + np.roll(k, 1)) / h ** 2; k1d = (np.roll(k, -1) - np.roll(k, 1)) / (2 * h)
        M2 = max(M2, float(np.max(np.abs(k2)))); M1 = max(M1, float(np.max(np.abs(k1d))))
    return M2, M1
M2_env, M1_env = curv(P["e_env"].m_as("mm")); M2_cap, M1_cap = curv(P["e_cap_nostop"].m_as("mm"))
rom = (P["rom_lo"].m_as("deg"), P["rom_hi"].m_as("deg"))
def sample_angles(step):
    a = list(np.arange(rom[0], rom[1], step)); a.append(rom[1]); return np.array(a)
def gb_samp(step_deg, tol_deg, M2=M2_env):
    D = math.radians(step_deg + 2 * tol_deg); return M2 * D ** 2 / 8
# simulated worst shortfall (no angle error) at the chosen step, e <= e_env
def sim_shortfall(step_deg, e_max):
    th_f = np.radians(np.arange(rom[0], rom[1] + 1e-9, 0.1)); th_s = np.radians(sample_angles(step_deg))
    worst = 0.0
    for e in np.linspace(0, e_max, 51):
        for p0 in np.radians(np.arange(0, 360, 1.0)):
            kf, _, _ = kgeo(e, p0 - th_f); ks, _, _ = kgeo(e, p0 - th_s)
            worst = max(worst, float(ks.min() - kf.min()))
    return worst

# ---------------- 3f. measurement stack-up and acceptance ----------------
ds, dd = P["ds"].m_as("mm"), P["dd"].m_as("mm"); dbase = P["d_min_all"].m_as("mm")
def stack(ds_, dd_, db, step_deg, tol_deg, M2=M2_env):
    gwc = (ds_ + dd_) / db; grss = math.hypot(ds_, dd_) / db
    gwc_hi = (ds_ + k_hi * dd_) / db; grss_hi = math.hypot(ds_, k_hi * dd_) / db
    gs = gb_samp(step_deg, tol_deg, M2)
    lo = 1 + gwc + gs; hi = k_hi - gwc_hi - gs
    return dict(gb_wc=gwc, gb_rss=grss, gb_samp=gs, gb_tot=gwc + gs, k_acc_lo_exact=lo, k_acc_lo=math.ceil(lo * 1000 - 1e-9) / 1000,
                k_acc_lo_rss=1 + grss + gs, gb_hi_wc=gwc_hi, gb_hi_rss=grss_hi, k_acc_hi_exact=hi, k_acc_hi=math.floor(hi * 1000 + 1e-9) / 1000,
                k_acc_hi_rss=k_hi - grss_hi - gs, feasible=bool(lo < hi), nominal_passes=bool(math.ceil(lo * 1000 - 1e-9) / 1000 <= k_nom))
step, atol = P["step"].m_as("deg"), P["ang_tol"].m_as("deg")
ACC = stack(ds, dd, dbase, step, atol)
ACC["n_angles"] = len(sample_angles(step)); ACC["angles"] = [float(x) for x in sample_angles(step)]
ACC["M2_env"], ACC["M1_env"], ACC["M2_cap"], ACC["M1_cap"] = M2_env, M1_env, M2_cap, M1_cap
ACC["step_eff"] = step + 2 * atol
ACC["sim_shortfall"] = sim_shortfall(step, P["e_env"].m_as("mm"))
ACC["s_window_lo"] = stop_mm + ds; ACC["s_window_hi"] = rail_hi_mm - ds
ACC["d_basis"] = dbase
# per-point form: k_m >= 1 + (ds + dd)/d_m ; firmware lower bound
GBt = ACC["gb_tot"]
fw = dict(k_fw_formula="k_fw = k_m,min - gb_tot", gb_tot=GBt,
          at_threshold=dict(k_m_min=ACC["k_acc_lo"], k_fw=ACC["k_acc_lo"] - GBt, arm_cap=slip * (ACC["k_acc_lo"] - GBt)),
          at_nominal=dict(k_m_min=k_nom, k_fw=k_nom - GBt, arm_cap=slip * (k_nom - GBt)),
          need_fits_at_threshold=bool(slip * (ACC["k_acc_lo"] - GBt) >= need),
          probe_worst_fits=bool(slip * (ACC["k_acc_lo"] - GBt) >= worst_probe["arm_peak"]),
          share_if_kfw_used_for_frame={str(a): share_u(kd * k_hi / k1, a) for a in P["a_set"]},
          i_tol=S.P["i_tol"], act_hi=slip * (1 + S.P["i_tol"]), act_lo=slip * (1 - S.P["i_tol"]),
          read_hi=slip * (1 + S.P["i_tol"]) * (1 + P["t_s"]))
# functional cross-check (UNVERIFIED)
d_max_env = max(float(kgeo(e, phis)[2].max()) for e in np.linspace(0, P["e_env"].m_as("mm"), 101))
Ft = P["F_test"].m_as("N"); fg = P["f_gauge"]; ts = P["t_s"]
rel_wc = fg + ts + ds / stop_mm; rel_rss = math.sqrt(fg ** 2 + ts ** 2 + (ds / stop_mm) ** 2)
func = dict(F_test=Ft, f_gauge=fg, t_s=ts, rel_wc=rel_wc, rel_rss=rel_rss, k_func_acc=1 + rel_wc,
            d_max=d_max_env, Tj_max=Ft * 1e-3 * d_max_env, Tj_max_ok=bool(Ft * 1e-3 * d_max_env <= slip),
            arm_test_max=Ft * 1e-3 * rail_hi_mm, agree_tol=rel_wc + ACC["gb_wc"],
            pct=dict(rel_wc=100 * rel_wc, rel_rss=100 * rel_rss, agree=100 * (rel_wc + ACC["gb_wc"])))

# ---------------- 2. concept: fitting window (where k >= k_acc_lo over the whole ROM) ----------------
th = np.radians(np.arange(rom[0], rom[1] + 1e-9, P["grid_th_step"].m_as("deg")))
p0s = np.radians(np.arange(0, 360, P["grid_phi_step"].m_as("deg")))
def window(e):
    k, s, d = kgeo(e, p0s[:, None] - th[None, :])
    ok = (k.min(1) >= ACC["k_acc_lo"]) & (k.max(1) <= ACC["k_acc_hi"]) & (s.min(1) >= stop_mm) & (s.max(1) <= rail_hi_mm)
    return int(ok.sum()) * P["grid_phi_step"].m_as("deg")
es = np.arange(0, P["e_env"].m_as("mm") + 1e-9, P["grid_e_step"].m_as("mm"))
wins = [window(e) for e in es]
feas = [e for e, w in zip(es, wins) if w > 0]
ex_need_d = {"d_at_e0": math.sqrt(L_mm ** 2 - hB_mm ** 2)}
concept = dict(e_min=float(feas[0]) if feas else None, e_max=float(feas[-1]) if feas else None,
               sector_at_cap=window(P["e_cap_nostop"].m_as("mm")), sector_at_env=window(P["e_env"].m_as("mm")),
               sector_max=float(max(wins)), e_at_sector_max=float(es[int(np.argmax(wins))]),
               rom_span=rom[1] - rom[0], halfplane_sector=180 - (rom[1] - rom[0]),
               cos_half=math.cos(math.radians((rom[1] - rom[0]) / 2)), k_e0=1.0, s_e0=ex_need_d["d_at_e0"],
               e0_fails=bool(1.0 < ACC["k_acc_lo"]))

# ---------------- 3g. sensitivity ----------------
sens = {}
# measurement
sens["ds"] = {str(x): stack(x, dd, dbase, step, atol) for x in SWEEP["ds_mm"]}
sens["dd"] = {str(x): stack(ds, x, dbase, step, atol) for x in SWEEP["dd_mm"]}
sens["step"] = {str(x): stack(ds, dd, dbase, x, atol) for x in SWEEP["step_deg"]}
sens["ang_tol"] = {str(x): stack(ds, dd, dbase, step, x) for x in SWEEP["ang_tol_deg"]}
db_alt = stop_mm / ACC["k_acc_lo"]
sens["d_basis"] = {"d_min_all": stack(ds, dd, dbase, step, atol), "s_stop/k_acc": dict(d=db_alt, **stack(ds, dd, db_alt, step, atol))}
ds_flip_nominal = (k_nom - 1 - gb_samp(step, atol)) * dbase - dd      # ds at which the nominal 1.266 fit fails acceptance
# need / slip
sens["T_need"] = {str(p): dict(need=need * (1 + p / 100), lim_lever1=bool(need * (1 + p / 100) <= slip),
                               lever_min=need * (1 + p / 100) / slip) for p in SWEEP["T_need_pct"]}
sens["T_slip"] = {str(p): dict(slip=slip * (1 + p / 100), lim_lever1=bool(need <= slip * (1 + p / 100)),
                               lever_min=need / (slip * (1 + p / 100))) for p in SWEEP["T_slip_pct"]}
flip = dict(T_need_lim=slip, T_need_lim_pct=100 * (slip / need - 1), T_need_clamp=clamp, T_need_clamp_pct=100 * (clamp / need - 1),
            T_slip=need, T_slip_pct=100 * (need / slip - 1))
# probe check flips at lever 1, 2x, a 1.4, frac probe (Rev B worst cell)
a_hi = P["a_set"][1]; pf = P["probe_frac"]; LN3 = P["L_refs"]["N3_high"].m_as("N*m"); Lpk = P["L_refs"]["package"].m_as("N*m")
def peak(L, k=kd, a=a_hi, p=pf, mult=2.0):
    kap = k * a; return mult * L * (kap + p) / (1 + kap)
sens["a"] = {str(a): dict(peak=peak(LN3, a=a), pass_lever1=bool(peak(LN3, a=a) <= slip), lever_min=peak(LN3, a=a) / slip,
                          share=share_u(kd, a)) for a in SWEEP["a"]}
sens["mult"] = {str(m): dict(peak=peak(LN3, mult=m), pass_lever1=bool(peak(LN3, mult=m) <= slip), lever_min=peak(LN3, mult=m) / slip) for m in SWEEP["mult"]}
sens["probe_frac"] = {str(p): dict(peak=peak(LN3, p=p), pass_lever1=bool(peak(LN3, p=p) <= slip), lever_min=peak(LN3, p=p) / slip) for p in SWEEP["probe_frac"]}
Gf, Gc, mb = P["G_fah"].m_as("N*m"), P["G_cup"].m_as("N*m"), P["m_body"].m_as("kg")
sens["m_body"] = {str(m): dict(L=Gf * m / mb + Gc, peak=peak(Gf * m / mb + Gc), pass_lever1=bool(peak(Gf * m / mb + Gc) <= slip),
                               lever_min=peak(Gf * m / mb + Gc) / slip) for m in SWEEP["m_body_kg"]}
r_ = slip / (2 * LN3); kap_flip = (r_ - pf) / (1 - r_)
sh_N3 = share_u(kd, a_hi)
flip.update(a=kap_flip / kd, mult=slip / (LN3 * (kd * a_hi + pf) / (1 + kd * a_hi)),
            probe_frac=(slip - 2 * LN3 * sh_N3) / (2 * LN3 * (1 - sh_N3)),
            probe_fixed=slip - 2 * LN3 * sh_N3,
            L1x_frac=slip / (2 * (sh_N3 + pf * (1 - sh_N3))),
            m_body=mb * (slip / (2 * (sh_N3 + pf * (1 - sh_N3))) - Gc) / Gf,
            k=P["k_probe_exact"], ds_nominal=ds_flip_nominal,
            s_tol_cons=s_min_RevU * 1e3 / stop_mm, s_tol_sc=s_min_sc * 1e3 / stop_mm)
sens["s_tol"] = {str(t): dict(cons_lever1_mm=1e3 * s_min_cons["lever_1"] / t, cons_ok=bool(1e3 * s_min_cons["lever_1"] / t <= stop_mm + 1e-9),
                              sc_mm=1e3 * s_min_sc / t, sc_ok=bool(1e3 * s_min_sc / t <= stop_mm)) for t in SWEEP["s_tol"]}
flags = []
if flip["L1x_frac"] - LN3 < 0.05: flags.append("probe check: 1x load flip close to N3 high")
for k_, v in sens["a"].items():
    if not v["pass_lever1"]: flags.append(f"a {k_}")

O = dict(
    meta=dict(rev="V", date="2026-11-28", option1="fitted lever >= 1 over ROM", option2_done=False, parts_changed=False,
              cited=dict(fc_items=[1, 7, 16, 18], rev_u_open_risks=[0, 13], rev_u_lines=[184, 185, 186, 192, 206, 207, 208, 212, 216, 241, 254, 314, 324, 377, 378, 384, 386])),
    inputs=dict(need=need, slip=slip, slip_hi=P["T_slip_hi"].m_as("N*m"), clamp=clamp, arm_hard=arm_hard, arm_op=arm_op,
                k_hi=k_hi, k_lo=k_lo, k_nom=k_nom, k_fit_min=k1, F_pinch=F, spread=spread, s_tol=s_tol,
                rail_lo=P["rail_lo"].m_as("mm"), rail_hi=rail_hi_mm, stop=stop_mm, L_link=L_mm, hB=hB_mm,
                e_env=P["e_env"].m_as("mm"), e_cap=P["e_cap_nostop"].m_as("mm"), rom_lo=rom[0], rom_hi=rom[1], d_min_all=dbase,
                E_act_min=Ea, E_set=P["E_set"].m_as("N*m"), t_s=ts, gate_lo=P["gate_lo"].m_as("N*m"), G_design=Gd,
                k_def=kd, probe_frac=pf, probe_fixed=P["probe_fixed"].m_as("N*m"), a_set=list(P["a_set"]), mults=list(P["mults"]),
                L_package=Lpk, L_N3_high=LN3, G_fah=Gf, G_cup=Gc, m_body=mb, share_lim=P["share_lim"],
                ds=ds, dd=dd, step=step, ang_tol=atol, f_gauge=fg, F_test=Ft, n_lever_grid=P["n_lever_grid"],
                grid_e_step=P["grid_e_step"].m_as("mm"), grid_phi_step=P["grid_phi_step"].m_as("deg"),
                grid_th_step=P["grid_th_step"].m_as("deg"), fine_phi_step=P["fine_phi_step"].m_as("deg"),
                arm_lim_over_op_from=arm_lim_over_op_from),
    need_tab=need_tab, grid_need=grid_need, lever_min=lever_min, probe_rows=probe_rows, probe_summary=probe_summary,
    smin=smin, items=items, acc=ACC, fw=fw, func=func, concept=concept, sens=sens, flip=flip, flags=flags, sweep_def=SWEEP,
)
(ROOT / "SN5_RevV_out.json").write_text(json.dumps(O, indent=1, default=str))
if __name__ == "__main__":
    print("need_tab", json.dumps(need_tab, indent=1)); print("lever_min", lever_min, "grid", grid_need)
    print("probe", json.dumps(probe_summary, indent=1)); print("smin", json.dumps(smin, indent=1))
    print("acc", json.dumps({k: v for k, v in ACC.items() if k != "angles"}, indent=1)); print("fw", fw); print("func", func)
    print("concept", concept); print("flip", json.dumps(flip, indent=1)); print("flags", flags)
