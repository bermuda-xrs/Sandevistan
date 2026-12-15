"""S-N5 Fitting-trial protocol, Rev A, 2026-11-29 (Hardware Engineer). Protocol numbers only; no human testing has happened.
Reads (read-only): SN5_RevV_out.json (Rev V outputs), feas_RevW_quick.json (full-range limiter feasibility).
Does NOT import calc_SN5_RevV.py (importing it reruns Rev V and rewrites its JSON).
Run: python3 calc_fittrial_RevA.py -> fittrial_RevA_out.json ; python3 render_fittrial_RevA_md.py ; python3 numcheck_fittrial_RevA.py
All quantities are pint quantities; every number in the md comes from fittrial_RevA_out.json.
"""
import json, math, os
from pathlib import Path
import numpy as np
import pint
from scipy import stats

u = pint.UnitRegistry()
Q = u.Quantity
ROOT = Path("/workspace/exo")
V = json.loads((ROOT / "SN5_RevV_out.json").read_text())      # Rev V outputs
W = json.loads((ROOT / "feas_RevW_quick.json").read_text())   # Rev W quick feasibility

# =============================== PARAMETER BLOCK ===============================
# Group A: carried from Rev V files (read from JSON, not retyped)
# Group B: given by Seren / FC (typed once here, labelled)
# Group C: ASSUMPTION (trial design choices; each is swept in section S)
P = dict(
    # ---- A. carried from Rev V / Rev W files
    T_need_arm=Q(V["inputs"]["need"], "N*m"),            # arm-side need (calc_SN5 l.141)
    T_arm_cap=Q(V["inputs"]["arm_op"], "N*m"),           # 8 N*m arm operating cap
    T_arm_hard=Q(V["inputs"]["arm_hard"], "N*m"),        # 10 N*m arm hard limit
    k_hi=V["inputs"]["k_hi"], k_lo=V["inputs"]["k_lo"], k_nom=V["inputs"]["k_nom"], k_fit_min=V["inputs"]["k_fit_min"],
    L_link=Q(V["inputs"]["L_link"], "mm"), hB=Q(V["inputs"]["hB"], "mm"), e_env=Q(V["inputs"]["e_env"], "mm"),
    s_stop=Q(V["inputs"]["stop"], "mm"),
    d_basis=Q(V["acc"]["d_basis"], "mm"),                # Rev V A-V4: smallest link lever on the Rev U grid
    ds_RevV=Q(V["inputs"]["ds"], "mm"), dd_RevV=Q(V["inputs"]["dd"], "mm"),   # Rev V A-V2, A-V3 (bounds)
    gb_wc_RevV=V["acc"]["gb_wc"], gb_samp_RevV=V["acc"]["gb_samp"], gb_tot_RevV=V["acc"]["gb_tot"],
    k_acc_lo=V["acc"]["k_acc_lo"], k_acc_hi=V["acc"]["k_acc_hi"],
    angles=[Q(a, "deg") for a in V["acc"]["angles"]],    # Rev V 14 angles
    ang_tol=Q(V["inputs"]["ang_tol"], "deg"),            # Rev V interior angle error
    W_span=W["lever_span_ratio"], W_window_cap8=W["arm_window_ratio_cap8"], W_klo_min_given_khi=W["k_lo_min_given_khi_cap8"],
    # ---- B. given by Seren / FC (task brief, Charlie-approved scope)
    ds_limit=Q(7.0, "mm"),            # pass: delta_s SD < 7.0 mm (Seren, approved by Charlie)
    GB_FC=0.0471,                     # FC Rev V minor #21: guard band >= 0.0471 -> used as the drift pass limit (see section 1)
    FC_palp_sd=Q(10.0, "mm"),         # FC-cited (Brinckmann 2007 as cited by FC; NOT verified by me): palpation SD ~1 cm
    FC_shift=Q(20.0, "mm"),           # FC estimate: in-use centre shift ~2 cm under activation
    FC_dk_lo=0.057, FC_dk_hi=0.20,    # FC estimate of the resulting delta-k range
    # ---- C. ASSUMPTIONS (trial design)
    conf=0.95,                        # one-sided confidence of the SD upper bound
    power=0.80,                       # probability the trial passes if the true SD equals sigma_design
    sigma_design=Q(4.0, "mm"),        # ASSUMED true SD of a trained operator with the fitting procedure (57 % of the limit)
    repeats=3,                        # independent re-palpations per subject (ASSUMPTION: re-located from scratch, blinded)
    n_subj_min_diversity=10,          # ASSUMPTION: minimum subjects for anatomy diversity
    p_cov=0.90, C_cov=0.90,           # drift: zero-exceedance binomial, >= p of subjects within limit at confidence C (pilot level)
    p_cov_strict=0.95, C_cov_strict=0.95,   # confirmatory level (listed, not planned)
    bias_lim=Q(3.0, "mm"),            # ASSUMPTION: mean-bias limit = Rev V delta_s bound (3.0 mm); two-sided CI of mean must lie inside
    res_ratio=10,                     # ASSUMPTION: instrument resolution <= tolerance / 10
    ref_ratio=3,                      # ASSUMPTION: reference method uncertainty <= delta_s limit / 3
    load_fracs=[0.5, 1.0],            # ASSUMPTION: loaded levels as fraction of the 4.838 N*m need (plus 0 = unloaded reference)
    load_tol_frac=0.05,               # ASSUMPTION: load target tolerance +-5 % of need
    warn_frac_cap=0.8,                # ASSUMPTION: warning at 80 % of the 8 N*m cap
    mvc_frac_max=0.8,                 # ASSUMPTION: target never above 80 % of subject MVC at that angle
    drift_repeats=2,                  # ASSUMPTION: repeats per angle x level x direction
    hold=Q(4, "s"), rest=Q(30, "s"),  # ASSUMPTION: isometric hold and rest between contractions
    session_max=Q(45, "min"),         # ASSUMPTION: max contraction time per session
    grid_e_step=0.5, grid_phi_step=0.5, k_match_tol=0.002,
    qty=dict(position=1, markers=2, fixture=1, torque=1, stop=1, angle=1, display=1, estop=2, logger=1, mvc=1, firstaid=1),   # ASSUMPTION: equipment counts
    unit_mm=1.0,                      # unit shift used for the per-mm conversion
)

# =============================== helpers ===============================
def mm(x): return float(x.m_as("mm"))
def nm(x): return float(x.m_as("N*m"))
def dg(x): return float(x.m_as("deg"))

# ---------------- 1. geometry: Rev U interface model (same formula as calc_SN5_RevV kgeo) ----------------
L, hB, E = mm(P["L_link"]), mm(P["hB"]), mm(P["e_env"])
es = np.arange(0.0, E + 1e-9, P["grid_e_step"]); phis = np.radians(np.arange(0, 360, P["grid_phi_step"]))
EE, PH = np.meshgrid(es, phis, indexing="ij")
ex, ey = EE * np.cos(PH), EE * np.sin(PH)
D = np.sqrt(L ** 2 - (hB - ey) ** 2); S = ex + D; K = S / D
geo = dict(k_max_grid=float(K.max()), k_min_grid=float(K.min()), d_min_grid=float(D.min()), d_max_grid=float(D.max()),
           s_min_grid=float(S.min()), s_max_grid=float(S.max()),
           matches_RevV=dict(k_hi=abs(K.max() - P["k_hi"]) < 1e-6, k_lo=abs(K.min() - P["k_lo"]) < 1e-6,
                             d_basis=abs(D.min() - mm(P["d_basis"])) < 1e-6))
assert all(geo["matches_RevV"].values()), geo
points = {}
for name, kt in [("k_lo", P["k_lo"]), ("k_fit_min", P["k_fit_min"]), ("k_nom", P["k_nom"]), ("k_hi", P["k_hi"])]:
    m = np.abs(K - kt) <= P["k_match_tol"]
    if name in ("k_lo", "k_hi"):                       # extreme: the single extremal grid point(s)
        m = np.abs(K - kt) <= 1e-9
    i_min = np.where(m, D, np.inf).argmin(); i_max = np.where(m, D, -np.inf).argmax()
    a, b = np.unravel_index(i_min, D.shape), np.unravel_index(i_max, D.shape)
    points[name] = dict(k=float(kt), n_pts=int(m.sum()),
                        d_at_dmin=float(D[a]), s_at_dmin=float(S[a]), k_at_dmin=float(K[a]), e_at_dmin=float(EE[a]), phi_at_dmin_deg=float(np.degrees(PH[a])),
                        d_at_dmax=float(D[b]), s_at_dmax=float(S[b]), k_at_dmax=float(K[b]))
geo["points"] = points

# ---------------- 2. delta-s / drift (mm) -> delta-k ----------------
# k = s/d. dk = (ds - k*dd)/d. Rail-axis (s) error only: dk = ds/d. Vector shift of size r in the (s,d) plane, worst direction: dk <= r*sqrt(1+k^2)/d.
dk_conv = {}
test_mm = {"ds_RevV_3mm": mm(P["ds_RevV"]), "ds_limit_7mm": mm(P["ds_limit"]), "unit_1mm": P["unit_mm"],
           "FC_shift_20mm": mm(P["FC_shift"]), "bias_lim": mm(P["bias_lim"])}
for name, pt in points.items():
    row = {}
    for tag, x in test_mm.items():
        row[tag] = dict(dk_s_only_dmin=x / pt["d_at_dmin"], dk_s_only_dmax=x / pt["d_at_dmax"],
                        dk_vec_dmin=x * math.sqrt(1 + pt["k_at_dmin"] ** 2) / pt["d_at_dmin"],
                        dk_vec_dmax=x * math.sqrt(1 + pt["k_at_dmax"] ** 2) / pt["d_at_dmax"])
    dk_conv[name] = row
dB = mm(P["d_basis"])
dk_basis = {tag: x / dB for tag, x in test_mm.items()}            # Rev V convention: all at d_basis

# ---------------- 3. guard band and drift limit ----------------
GBFC = P["GB_FC"]
gb = dict(GB_FC=GBFC, gb_wc_RevV=P["gb_wc_RevV"], gb_samp=P["gb_samp_RevV"], gb_tot_RevV=P["gb_tot_RevV"],
          shortfall_vs_FC=GBFC - P["gb_tot_RevV"],
          ds_dk_limit_at_dbasis=mm(P["ds_limit"]) / dB,
          ds_limit_exceeds_GB_FC=bool(mm(P["ds_limit"]) / dB > GBFC))
# delta_s bound the 0.0471 band covers with Rev V's delta_d and sampling terms kept
gb["ds_covered_mm"] = (GBFC - P["gb_samp_RevV"]) * dB - mm(P["dd_RevV"])
gb["GB_needed_at_ds_limit"] = (mm(P["ds_limit"]) + mm(P["dd_RevV"])) / dB + P["gb_samp_RevV"]
gb["k_acc_lo_at_ds_limit"] = 1 + gb["GB_needed_at_ds_limit"]
gb["k_acc_lo_at_GB_FC"] = 1 + GBFC
gb["GB_stacked_ds_limit_plus_drift"] = gb["GB_needed_at_ds_limit"] + GBFC          # if drift also eats guard band
gb["window_ok_at_ds_limit"] = bool(gb["k_acc_lo_at_ds_limit"] < P["k_acc_hi"])
# drift limit in mm
drift = dict(dk_limit=GBFC,
             s_only_at_dbasis_mm=GBFC * dB,
             s_only_at_dmax_mm=GBFC * geo["d_max_grid"])
vec = GBFC * D / np.sqrt(1 + K ** 2)                                  # mm limit at every grid geometry
iv = np.unravel_index(vec.argmin(), vec.shape)
drift.update(vec_min_mm=float(vec.min()), vec_min_d=float(D[iv]), vec_min_k=float(K[iv]), vec_min_s=float(S[iv]),
             vec_at_dbasis_k_hi_mm=GBFC * dB / math.sqrt(1 + P["k_hi"] ** 2))
drift["limit_mm_adopted"] = drift["vec_min_mm"]
drift["limit_mm_screen_s_only"] = drift["s_only_at_dbasis_mm"]
drift["FC_shift_dk_at_dbasis"] = dk_basis["FC_shift_20mm"]
drift["FC_shift_dk_at_dmax"] = mm(P["FC_shift"]) / geo["d_max_grid"]
drift["FC_shift_exceeds_limit_x"] = mm(P["FC_shift"]) / drift["limit_mm_adopted"]
drift["FC_dk_lo_implied_d_for_20mm"] = mm(P["FC_shift"]) / P["FC_dk_lo"]
drift["FC_dk_hi_implied_d_for_20mm"] = mm(P["FC_shift"]) / P["FC_dk_hi"]
drift["FC_dk_lo_reproduced"] = bool(geo["d_min_grid"] <= drift["FC_dk_lo_implied_d_for_20mm"] <= geo["d_max_grid"])
drift["FC_dk_hi_reproduced_at_dbasis"] = abs(dk_basis["FC_shift_20mm"] - P["FC_dk_hi"]) < 0.005

# ---------------- 4. delta-s sample size: one-sided chi-square upper bound on the SD ----------------
def ub_factor(df, conf): return math.sqrt(df / stats.chi2.ppf(1 - conf, df))     # UB = s * factor
def s_crit(df, conf, lim): return lim / ub_factor(df, conf)                      # pass iff observed SD <= s_crit
def power_pass(df, conf, lim, sig):                                              # P(observed SD <= s_crit | true SD = sig)
    return float(stats.chi2.cdf(df * (s_crit(df, conf, lim) / sig) ** 2, df))
def n_min_events(conf, pw, lim, sig, nmax=2000):
    for N in range(3, nmax):
        if power_pass(N - 1, conf, lim, sig) >= pw: return N
    return None
lim_ds, sig = mm(P["ds_limit"]), mm(P["sigma_design"])
N_min = n_min_events(P["conf"], P["power"], lim_ds, sig)
r = P["repeats"]
n_ds_subj = max(math.ceil(N_min / r), P["n_subj_min_diversity"])
n_drift_zero = math.ceil(math.log(1 - P["C_cov"]) / math.log(P["p_cov"]))
n_drift_zero_strict = math.ceil(math.log(1 - P["C_cov_strict"]) / math.log(P["p_cov_strict"]))
n_subj = max(n_ds_subj, n_drift_zero)
N_ev = n_subj * r; df = N_ev - 1
ds = dict(method="one-sided chi-square upper confidence bound on the SD of delta_s (signed error of one independent palpation event), df = N-1",
          conf=P["conf"], power=P["power"], sigma_design=sig, limit=lim_ds, N_min_events=N_min, repeats=r,
          n_ds_subj_from_N_min=n_ds_subj, n_diversity_min=P["n_subj_min_diversity"],
          n_drift_zero_fail=n_drift_zero, n_drift_zero_fail_strict=n_drift_zero_strict,
          n_subj=n_subj, N_events=N_ev, df=df,
          chi2_crit_lower=float(stats.chi2.ppf(1 - P["conf"], df)),
          ub_factor=ub_factor(df, P["conf"]), s_crit=s_crit(df, P["conf"], lim_ds),
          s_crit_ratio=s_crit(df, P["conf"], lim_ds) / lim_ds,
          power_at_design=power_pass(df, P["conf"], lim_ds, sig),
          power_at_FC_sd=power_pass(df, P["conf"], lim_ds, mm(P["FC_palp_sd"])),
          UB_if_s_equals_design=sig * ub_factor(df, P["conf"]),
          UB_if_s_equals_FC_sd=mm(P["FC_palp_sd"]) * ub_factor(df, P["conf"]),
          sd_at_50pct_pass=None)
# true SD where pass probability = 50 %
lo_, hi_ = 1.0, 40.0
for _ in range(80):
    mid = (lo_ + hi_) / 2
    if power_pass(df, P["conf"], lim_ds, mid) > 0.5: lo_ = mid
    else: hi_ = mid
ds["sd_at_50pct_pass"] = (lo_ + hi_) / 2
ds["p_flip"] = 0.5
ds["z_two_sided_95"] = float(stats.norm.ppf(0.975))
ds["two_sided_95_halfwidth_at_limit"] = ds["z_two_sided_95"] * lim_ds       # +-1.96 sigma at SD = limit
ds["bias_ci_halfwidth_at_design"] = float(stats.t.ppf(1 - (1 - P["conf"]) / 2, df)) * sig / math.sqrt(N_ev)
ds["bias_ci_ok_at_design"] = bool(ds["bias_ci_halfwidth_at_design"] < mm(P["bias_lim"]))
ds["bias_pass_rule_mm"] = mm(P["bias_lim"])
# table: UB vs N when observed SD equals design
ds["table"] = []
for Nn in sorted({10, 20, 30, N_min, N_ev, 100}):
    d_ = Nn - 1
    ds["table"].append(dict(N=Nn, df=d_, ub_factor=ub_factor(d_, P["conf"]), UB_at_design=sig * ub_factor(d_, P["conf"]),
                            s_crit=s_crit(d_, P["conf"], lim_ds), power=power_pass(d_, P["conf"], lim_ds, sig)))

# ---------------- 5. resolution / reference requirements ----------------
res = dict(ratio=P["res_ratio"],
           pos_for_ds_mm=lim_ds / P["res_ratio"],
           pos_for_drift_mm=drift["limit_mm_adopted"] / P["res_ratio"],
           pos_required_mm=min(lim_ds, drift["limit_mm_adopted"]) / P["res_ratio"],
           angle_tol_deg=dg(P["ang_tol"]), angle_res_deg=dg(P["ang_tol"]) / P["res_ratio"],
           load_tol_Nm=P["load_tol_frac"] * nm(P["T_need_arm"]), load_res_Nm=P["load_tol_frac"] * nm(P["T_need_arm"]) / P["res_ratio"],
           ref_unc_mm=lim_ds / P["ref_ratio"], ref_ratio=P["ref_ratio"],
           ref_unc_for_drift_mm=drift["limit_mm_adopted"] / P["ref_ratio"],
           ref_unc_required_mm=min(lim_ds, drift["limit_mm_adopted"]) / P["ref_ratio"])

# ---------------- 6. load levels ----------------
T_need = nm(P["T_need_arm"]); T_cap = nm(P["T_arm_cap"]); T_hard = nm(P["T_arm_hard"])
loads = dict(need=T_need, cap=T_cap, hard=T_hard, levels=[])
for f in P["load_fracs"]:
    loads["levels"].append(dict(frac_need=f, Nm=f * T_need, frac_cap=f * T_need / T_cap, below_cap=bool(f * T_need <= T_cap)))
loads["tol_Nm"] = res["load_tol_Nm"]
loads["warn_Nm"] = P["warn_frac_cap"] * T_cap
loads["abort_Nm"] = T_cap
loads["max_frac_need_under_cap"] = T_cap / T_need
loads["mvc_frac_max"] = P["mvc_frac_max"]
loads["top_level_plus_tol_Nm"] = (max(P["load_fracs"]) + P["load_tol_frac"]) * T_need
loads["top_level_plus_tol_frac_cap"] = loads["top_level_plus_tol_Nm"] / T_cap
loads["joint_need_if_fixture_were_device_k_lo"] = T_need / P["k_lo"]            # info: why the fixture has no limiter
loads["joint_need_if_fixture_were_device_k_hi"] = T_need / P["k_hi"]

# ---------------- 7. protocol size and time ----------------
nA = len(P["angles"]); nL = len(P["load_fracs"]); nDir = 2; rd = P["drift_repeats"]
contr_per_subj = nA * nL * nDir * rd
ref_per_subj = nA * rd                       # unloaded reference holds, one per angle per repeat (positioning, no torque)
t_contr_min = contr_per_subj * float((P["hold"] + P["rest"]).m_as("s")) / 60.0
n_sessions = math.ceil(t_contr_min / float(P["session_max"].m_as("min")))
proto = dict(n_angles=nA, n_levels=nL, n_dirs=nDir, drift_repeats=rd, contractions_per_subject=contr_per_subj,
             reference_holds_per_subject=ref_per_subj, hold_s=float(P["hold"].m_as("s")), rest_s=float(P["rest"].m_as("s")),
             contraction_time_min=t_contr_min, session_max_min=float(P["session_max"].m_as("min")), sessions_per_subject=n_sessions,
             contractions_total=contr_per_subj * n_subj, palpation_events_total=N_ev, n_subj=n_subj,
             angles_deg=[dg(a) for a in P["angles"]])

# ---------------- 8. Rev W context ----------------
revW = dict(span=P["W_span"], allowed=P["W_window_cap8"], k_lo_min_given_khi=P["W_klo_min_given_khi"])
revW["example_lo"] = 0.959          # Seren's example lower end (typed once; she noted it has no margin)
revW["example_ratio"] = P["k_hi"] / revW["example_lo"]
revW["example_margin"] = P["W_window_cap8"] - revW["example_ratio"]
revW["example_has_margin"] = bool(revW["example_margin"] > 1e-3)

# ---------------- S. sensitivity sweep ----------------
sw = {}
# S1: delta-s criterion design (N_min, planned N power) over confidence, power, sigma_design, limit, repeats
rows = []
def ds_row(conf=P["conf"], pw=P["power"], sg=sig, lim=lim_ds, rep=r, tag=""):
    Nm = n_min_events(conf, pw, lim, sg)
    if Nm is None:   # true SD at/above the limit: no N reaches the power target
        return dict(tag=tag, conf=conf, power=pw, sigma=sg, limit=lim, repeats=rep, N_min="not achievable", n_subj="not achievable",
                    N_events="not achievable", power_at_baseline_N=power_pass(N_ev - 1, conf, lim, sg), plan_still_ok=False, s_crit="not computed")
    nsub = max(math.ceil(Nm / rep), P["n_subj_min_diversity"], n_drift_zero)
    Nact = nsub * rep
    return dict(tag=tag, conf=conf, power=pw, sigma=sg, limit=lim, repeats=rep, N_min=Nm, n_subj=nsub, N_events=Nact,
                power_at_baseline_N=power_pass(N_ev - 1, conf, lim, sg),
                plan_still_ok=bool(power_pass(N_ev - 1, conf, lim, sg) >= pw),
                s_crit=s_crit(Nact - 1, conf, lim))
for c in (0.90, 0.95, 0.99): rows.append(ds_row(conf=c, tag="confidence"))
for pw in (0.70, 0.80, 0.90): rows.append(ds_row(pw=pw, tag="power"))
for sg in (3.0, 4.0, 5.0, 6.0, 7.0): rows.append(ds_row(sg=sg, tag="sigma_design"))
for lim in (5.0, 7.0, 10.0): rows.append(ds_row(lim=lim, tag="limit"))
for rep in (2, 3, 4, 5): rows.append(ds_row(rep=rep, tag="repeats"))
sw["ds_design"] = rows
# S2: pass probability vs true SD at planned N
sw["pass_prob_vs_sd"] = [dict(sd=s_, p_pass=power_pass(df, P["conf"], lim_ds, s_)) for s_ in (3.0, 4.0, 5.0, 5.5, 6.0, 6.5, 7.0, 8.0, 10.0)]
# S3: drift limit mm vs guard band and d basis; which hypothetical drifts pass
alt_d = mm(P["s_stop"]) / P["k_acc_lo"]                      # Rev V alternative d basis (s_stop / k_acc)
hyp = [2.0, 4.0, 5.0, 6.0, 10.0, 20.0]
rows = []
for gtag, g in (("RevV GB_tot", P["gb_tot_RevV"]), ("FC minimum", GBFC), ("RevV GB_wc only", P["gb_wc_RevV"])):
    for dtag, dd_ in (("d_basis", dB), ("d_alt s_stop/k_acc", alt_d)):
        lim_s = g * dd_
        lim_v = g * dd_ / math.sqrt(1 + P["k_hi"] ** 2)
        rows.append(dict(guard=gtag, g=g, basis=dtag, d=dd_, limit_s_only_mm=lim_s, limit_vec_k_hi_mm=lim_v,
                         pass_s_only={str(h): bool(h <= lim_s) for h in hyp}))
sw["drift_limit"] = rows
sw["drift_hyp_mm"] = hyp
sw["drift_limit_adopted_mm"] = drift["limit_mm_adopted"]
sw["drift_adopted_pass"] = {str(h): bool(h <= drift["limit_mm_adopted"]) for h in hyp}
# S4: resolution ratio
sw["resolution"] = [dict(ratio=rt, pos_mm=min(lim_ds, drift["limit_mm_adopted"]) / rt, angle_deg=dg(P["ang_tol"]) / rt,
                         torque_Nm=P["load_tol_frac"] * T_need / rt) for rt in (5, 10, 20)]
# S5: load level vs cap
sw["load"] = [dict(frac_need=f, Nm=f * T_need, frac_cap=f * T_need / T_cap, below_cap=bool(f * T_need <= T_cap),
                   below_warn=bool(f * T_need <= loads["warn_Nm"])) for f in (0.25, 0.5, 1.0, 1.25, 1.5, 1.65, 1.75)]
# S6: drift zero-failure subjects
sw["drift_n"] = [dict(p=p_, C=c_, n=math.ceil(math.log(1 - c_) / math.log(p_))) for p_ in (0.80, 0.90, 0.95, 0.99) for c_ in (0.80, 0.90, 0.95)]
# S7: delta_s guard band consistency: delta-k of the limit at several d bases, vs GB_FC
sw["ds_vs_GB"] = [dict(basis=t_, d=d_, dk_ds_limit=lim_ds / d_, exceeds_GB_FC=bool(lim_ds / d_ > GBFC), ds_covered_mm=(GBFC - P["gb_samp_RevV"]) * d_ - mm(P["dd_RevV"]))
                  for t_, d_ in (("d_basis", dB), ("d_alt s_stop/k_acc", alt_d), ("d_max grid", geo["d_max_grid"]))]
# S8: trial count/time vs levels and repeats
sw["time"] = []
for nl in (1, 2, 3):
    for rdp in (1, 2, 3):
        c_ = nA * nl * nDir * rdp; tm = c_ * float((P["hold"] + P["rest"]).m_as("s")) / 60
        sw["time"].append(dict(levels=nl, repeats=rdp, contractions=c_, minutes=tm, sessions=math.ceil(tm / float(P["session_max"].m_as("min")))))
# one-line effect summary used in section 0
sw["flip_summary"] = dict(
    conf_99_plan_ok=[x for x in sw["ds_design"] if x["tag"] == "confidence" and x["conf"] == 0.99][0]["plan_still_ok"],
    sigma_5_plan_ok=[x for x in sw["ds_design"] if x["tag"] == "sigma_design" and x["sigma"] == 5.0][0]["plan_still_ok"],
    sigma_6_plan_ok=[x for x in sw["ds_design"] if x["tag"] == "sigma_design" and x["sigma"] == 6.0][0]["plan_still_ok"],
    limit_5_plan_ok=[x for x in sw["ds_design"] if x["tag"] == "limit" and x["limit"] == 5.0][0]["plan_still_ok"],
    power_90_plan_ok=[x for x in sw["ds_design"] if x["tag"] == "power" and x["power"] == 0.90][0]["plan_still_ok"],
    repeats_2_N=[x for x in sw["ds_design"] if x["tag"] == "repeats" and x["repeats"] == 2][0]["N_events"],
    repeats_5_N=[x for x in sw["ds_design"] if x["tag"] == "repeats" and x["repeats"] == 5][0]["N_events"],
)

# ---------------- must-verify register ----------------
must_verify = [
    f"MV1 Reference method: functional (sphere/circle-fit or helical) axis from motion capture reproduces the true elbow centre within {res['ref_unc_for_drift_mm']:.2f} mm (drift) and {res['ref_unc_mm']:.2f} mm (delta_s), including under load.",
    f"MV2 sigma_design {sig:.1f} mm is an assumption; the trial result replaces it.",
    f"MV3 Palpation SD of about {mm(P['FC_palp_sd']):.0f} mm (Brinckmann 2007): FC-cited, not verified by the Hardware Engineer.",
    "MV4 Drift measured on the rigid device-equivalent fixture represents drift with the real device and cuff stiffness.",
    f"MV5 Soft-tissue and marker artefact under biceps/triceps load is small against the {res['pos_required_mm']:.3f} mm position requirement.",
    f"MV6 Guard band {GBFC:.4f} (FC minor #21) is the intended drift limit, and the conflict with the {lim_ds:.1f} mm delta_s limit (open risk 1) is resolved by Seren/Charlie.",
    f"MV7 Load levels ({100*P['load_fracs'][0]:.0f} % and {100*P['load_fracs'][1]:.0f} % of the {T_need:.3f} N·m need) are reachable at every angle within {100*P['mvc_frac_max']:.0f} % of subject MVC.",
    "MV8 Independence of the repeat palpations (blinded, re-located from scratch) holds.",
    "MV9 Ethics approval, informed consent, supervision and medical screening exist before any run.",
    "MV10 The Rev V lever model (A-V1) matches the real device geometry.",
    "MV11 Torque sensor, position system and goniometer meet the section 3f resolutions and are calibrated before each session.",
    f"MV12 Fixture torque stop at the {T_cap:.0f} N·m arm cap and both e-stops are tested without a person present before first use.",
]

OUT = dict(
    meta=dict(title="S-N5 Fitting-trial protocol", rev="A", date="2026-11-29", human_testing_done=False,
              sources=["SN5_RevV_out.json", "calc_SN5_RevV.py (read, not imported)", "SN5_BenchC_rules_RevV.md", "feas_RevW_quick.json"]),
    inputs=dict(
        need=T_need, arm_cap=T_cap, arm_hard=T_hard, k_lo=P["k_lo"], k_nom=P["k_nom"], k_hi=P["k_hi"], k_fit_min=P["k_fit_min"],
        L_link=L, hB=hB, e_env=E, s_stop=mm(P["s_stop"]), d_basis=dB, d_alt=alt_d,
        ds_RevV=mm(P["ds_RevV"]), dd_RevV=mm(P["dd_RevV"]), ds_limit=lim_ds, GB_FC=GBFC,
        gb_wc_RevV=P["gb_wc_RevV"], gb_samp=P["gb_samp_RevV"], gb_tot_RevV=P["gb_tot_RevV"], k_acc_lo=P["k_acc_lo"], k_acc_hi=P["k_acc_hi"],
        FC_palp_sd=mm(P["FC_palp_sd"]), FC_shift=mm(P["FC_shift"]), FC_dk_lo=P["FC_dk_lo"], FC_dk_hi=P["FC_dk_hi"],
        conf=P["conf"], power=P["power"], sigma_design=sig, repeats=r, n_diversity=P["n_subj_min_diversity"],
        p_cov=P["p_cov"], C_cov=P["C_cov"], p_cov_strict=P["p_cov_strict"], C_cov_strict=P["C_cov_strict"],
        bias_lim=mm(P["bias_lim"]), res_ratio=P["res_ratio"], ref_ratio=P["ref_ratio"], load_fracs=P["load_fracs"],
        load_tol_frac=P["load_tol_frac"], warn_frac_cap=P["warn_frac_cap"], mvc_frac_max=P["mvc_frac_max"],
        drift_repeats=rd, hold_s=float(P["hold"].m_as("s")), rest_s=float(P["rest"].m_as("s")), session_max_min=float(P["session_max"].m_as("min")),
        ang_tol=dg(P["ang_tol"]), n_angles=nA, qty=P["qty"], unit_mm=P["unit_mm"], grid_e_step=P["grid_e_step"], grid_phi_step=P["grid_phi_step"], k_match_tol=P["k_match_tol"], angles_deg=[dg(a) for a in P["angles"]]),
    geometry=geo, dk_conv=dk_conv, dk_basis=dk_basis, guard=gb, drift=drift, ds=ds, resolution=res, loads=loads,
    protocol=proto, revW=revW, sweep=sw, must_verify=must_verify,
)
Path(os.environ.get("FITTRIAL_OUT", str(ROOT / "fittrial_RevA_out.json"))).write_text(json.dumps(OUT, indent=1, default=lambda o: o.item() if hasattr(o, "item") else str(o)))
print("N_min", N_min, "n_subj", n_subj, "N_events", N_ev, "s_crit", ds["s_crit"], "drift mm", drift["limit_mm_adopted"], drift["s_only_at_dbasis_mm"])
