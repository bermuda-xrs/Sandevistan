# ---------------------------------------------------------------- fix round 2 (FC round 1 on PR #14)
# Two-channel chain (forearm = joint - pivot), per-channel and common-mode faults, frozen-count and
# second-reading checks. ALL SYNTHETIC. ASSUMPTIONS for this part are listed in R2_ASSUMPTIONS.
K_LO_CAP, K_HI_CAP = 0.7344681196147431, 1.2655318803852569  # 46.3 mm disc extremes (pr.e_cap, round 1)
N_R2 = 2000  # trials per fault row
N_SENS = 4000  # trials per stuck-sensitivity row
N_BUDGET = 200000  # trials for the two-channel budget check
RUN_LIM = 0.010  # s: frozen-count check, longest run of identical raw counts after onset (ASSUMPTION)
XCHK_TOL = 0.05  # deg: second-reading cross-check tolerance on the peak drop (ASSUMPTION)
R2_ASSUMPTIONS = dict(run_lim_ms=RUN_LIM * 1e3, xchk_tol_deg=XCHK_TOL, n_r2=N_R2, n_sens=N_SENS,
                      n_budget=N_BUDGET, t_end_s=T_END, glitch_window_s=0.3)


@dataclass
class Fault:
    """kind: stuck (hold from t), intermittent (hold for ``size`` s episodes at ``rate`` per s), slip (step of
    ``size`` deg at t, sign that makes the forearm drop read low), backlash (play of width ``size`` deg, random
    start inside the play), drift (``size`` deg/s, forearm drop read low), gain (scale error ``size``).
    t = nan: uniform over [0, t_c] per trial."""
    kind: str
    size: float = 0.0
    t: float = float("nan")
    rate: float = 0.0


@dataclass
class Chain2:
    k: float = 1.0
    pivot: bool = True
    fs: float = FS_REQ
    q: float = Q_REQ
    q_pivot: float | None = None
    lat: float = ENC_LAT_S
    skew_uniform: float = TRIG_SKEW_S + REL_SKEW_S
    sigma_counts: float = 1.0  # noise per channel, in counts
    joint: Fault | None = None
    piv: Fault | None = None
    common: Fault | None = None  # applied to both device channels (and to the reference if common_ref)
    common_ref: bool = False
    a_lim: float = A_LIM


def _play(x, b, rng):
    """Backlash (play) operator, width b, random initial position inside the play."""
    y = np.empty_like(x)
    cur = x[:, 0] + rng.uniform(-b / 2, b / 2, x.shape[0])
    for j in range(x.shape[1]):
        cur = np.clip(cur, x[:, j] - b / 2, x[:, j] + b / 2)
        y[:, j] = cur
    return y


def _hold(v, mask):
    """Hold the last value before each True run of ``mask`` (row-wise)."""
    idx = np.where(mask, 0, np.arange(v.shape[1])[None, :])
    idx = np.maximum.accumulate(idx, axis=1)
    return np.take_along_axis(v, idx, axis=1)


def _longest_run(c, post):
    """Longest run (in samples) of identical values in c where post is True."""
    same = np.zeros(c.shape, bool)
    same[:, 1:] = (c[:, 1:] == c[:, :-1]) & post[:, 1:] & post[:, :-1]
    ar = np.arange(c.shape[1])[None, :]
    last = np.maximum.accumulate(np.where(~same, ar, 0), axis=1)
    return (ar - last).max(axis=1)


def measure2(tr: Traj, ch: Chain2, rng: np.random.Generator, n: int, ref: bool = True, chunk: int = 500):
    outs = [_measure2(tr, ch, rng, min(chunk, n - i), ref) for i in range(0, n, chunk)]
    return {k: np.concatenate([o[k] for o in outs]) for k in outs[0]}


def _measure2(tr, ch, rng, n, ref):
    nper = int(round((T_END - BASE_WIN[0]) * ch.fs))
    phase = rng.uniform(0.0, 1.0 / ch.fs, n)
    ts = BASE_WIN[0] + phase[:, None] + np.arange(nper)[None, :] / ch.fs
    skew = rng.uniform(-ch.skew_uniform, ch.skew_uniform, n)
    tm = ts - skew[:, None]
    ang = -tr.drop(ts - ch.lat)
    t_c = tr.t_c if math.isfinite(tr.t_c) else tr.t_peak

    def ftime(f):
        return rng.uniform(0.0, t_c, n) if math.isnan(f.t) else np.full(n, f.t)

    def channel(x, q, f, sign, common):
        """x: true channel angle; sign +1 if a positive reading error makes the forearm drop read low."""
        for flt in (f, common):
            if flt is None:
                continue
            if flt.kind == "gain":
                x = (1 + flt.size) * x
            elif flt.kind == "drift":
                x = x + sign * flt.size * (ts - BASE_WIN[0])
            elif flt.kind == "backlash":
                x = _play(x, flt.size, rng)
        x = x + rng.normal(0.0, ch.sigma_counts * q, x.shape) if ch.sigma_counts > 0 else x
        mount = rng.uniform(0.0, q, (n, 1))
        v = np.floor((x + mount) / q) * q
        for flt, tt in ((f, None), (common, common_t)):
            if flt is None:
                continue
            if flt.kind == "stuck":
                t_s = ftime(flt) if tt is None else tt
                v = _hold(v, ts >= t_s[:, None])
            elif flt.kind == "intermittent":
                starts = rng.uniform(BASE_WIN[0], T_END, (n, max(1, int(rng.poisson(flt.rate * (T_END - BASE_WIN[0])))
                                                                    + 1)))
                ep = np.zeros(ts.shape, bool)
                for s0 in starts.T:
                    ep |= (ts >= s0[:, None]) & (ts < s0[:, None] + flt.size)
                v = _hold(v, ep)
            elif flt.kind == "slip":
                t_s = ftime(flt) if tt is None else tt
                v = v + sign * flt.size * (ts >= t_s[:, None])
        return v

    common_t = ftime(ch.common) if ch.common is not None and ch.common.kind in ("stuck", "slip") else None
    vj = channel(ch.k * ang, ch.q, ch.joint, +1.0, ch.common)
    if ch.pivot:
        vp = channel((ch.k - 1.0) * ang, ch.q_pivot or ch.q, ch.piv, -1.0, ch.common)
        val = vj - vp
    else:
        vp, val = None, vj
    base_m = (tm >= BASE_WIN[0]) & (tm < BASE_WIN[1])
    base = np.where(base_m, val, 0).sum(1) / base_m.sum(1)
    dm = base[:, None] - val
    post = tm >= 0
    peak = np.where(post, dm, -np.inf).max(1)
    rows = np.arange(n)
    hit = (dm >= DROP_LIM) & post
    i10 = np.argmax(hit, 1)
    t10 = np.where(hit.any(1), tm[rows, i10], np.nan)
    i200 = (tm <= CATCH_MS / 1e3).sum(1) - 1
    d200 = dm[rows, i200]
    i100 = (tm <= MOTION_T).sum(1) - 1
    motion_bad = dm[rows, i100] < MOTION_FRAC * free_fall_drop(MOTION_T)
    Wc = max(1, int(round(1e-3 * ch.fs)))
    vc = (dm[:, Wc:] - dm[:, :-Wc]) * ch.fs / Wc
    max_dec = (-(vc[:, Wc:] - vc[:, :-Wc]) * ch.fs / Wc).max(1)
    run_j = _longest_run(vj, post) / ch.fs
    run_p = _longest_run(vp, post) / ch.fs if vp is not None else np.zeros(n)
    out = dict(peak=peak, t10=t10, d200=d200, motion_bad=motion_bad, max_dec=max_dec, run=np.maximum(run_j, run_p),
               skew=skew, phase=phase)
    if ref:  # second, independent forearm reading: own quantizer, mount, noise; shares only the common fault
        x = ang + rng.normal(0.0, ch.sigma_counts * ch.q, ang.shape) if ch.sigma_counts > 0 else ang
        vr = np.floor((x + rng.uniform(0.0, ch.q, (n, 1))) / ch.q) * ch.q
        if ch.common_ref and ch.common is not None and ch.common.kind == "stuck":
            vr = _hold(vr, ts >= common_t[:, None])
        br = np.where(base_m, vr, 0).sum(1) / base_m.sum(1)
        out["ref_peak"] = np.where(post, br[:, None] - vr, -np.inf).max(1)
    return out


def _cp(x, n, conf=0.95):
    from scipy.stats import beta
    a = (1 - conf) / 2
    lo = 0.0 if x == 0 else float(beta.ppf(a, x, n - x + 1))
    hi = 1.0 if x == n else float(beta.ppf(1 - a, x + 1, n - x))
    return [lo, hi]


def _rate(mask):
    return dict(p=float(mask.mean()), ci=_cp(int(mask.sum()), mask.size), n=int(mask.size))


def fault_row(m, a_lim, run_lim=RUN_LIM, tol=XCHK_TOL):
    drop = score_angle(m["peak"])
    base = m["motion_bad"] | (m["max_dec"] > a_lim)
    run = base | (m["run"] > run_lim)
    xchk = run | (np.abs(m["peak"] - m["ref_peak"]) > tol)
    return dict(drop=_rate(drop), missed=_rate(~drop), missed_base=_rate(~drop & ~base),
                missed_run=_rate(~drop & ~run), missed_xchk=_rate(~drop & ~xchk),
                flagged_base=float(base.mean()), flagged_run=float(run.mean()), flagged_xchk=float(xchk.mean()))


def budget_two_channel(k, rng, n=N_BUDGET, fs=FS_REQ, q=Q_REQ, q_pivot=None, lat=ENC_LAT_S,
                       skew=-(TRIG_SKEW_S + REL_SKEW_S), interp=False, pivot=True, chunk=5000):
    """Free-fall governing cell, skew at the edge that makes times read late: worst crossing error (ms) and
    worst drop-at-200 ms error (deg) over n random phase/mount draws. Joint - pivot when ``pivot``."""
    tr = free_fall_traj()
    ff = free_fall_points()
    t10, d200 = ff["t10_ms"] / 1e3, ff["drop200_deg"]
    js = np.arange(int(0.235 * fs), int(0.262 * fs))
    qp = q_pivot or q
    wt, wd = -np.inf, np.inf
    for _ in range(0, n, chunk):
        ph = rng.uniform(0, 1 / fs, chunk)
        ts = BASE_WIN[0] + ph[:, None] + js[None, :] / fs
        tm = ts - skew
        ang = -tr.drop(ts - lat)
        m1 = rng.uniform(0, q, (chunk, 1))
        v = np.floor((k * ang + m1) / q) * q
        base = np.floor(m1 / q) * q
        if pivot:
            m2 = rng.uniform(0, qp, (chunk, 1))
            v = v - np.floor(((k - 1) * ang + m2) / qp) * qp
            base = base - np.floor(m2 / qp) * qp
        dm = (base - v) / (k if not pivot else 1.0)
        rows = np.arange(chunk)
        i1 = np.argmax(dm >= DROP_LIM, 1)
        if interp:
            d0, d1 = dm[rows, i1 - 1], dm[rows, i1]
            fr = np.where(d1 > d0, (DROP_LIM - d0) / np.where(d1 > d0, d1 - d0, 1), 1.0)
            tcr = tm[rows, i1 - 1] + fr / fs
        else:
            tcr = tm[rows, i1]
        i2 = (tm <= CATCH_MS / 1e3).sum(1) - 1
        if interp:
            fr2 = (CATCH_MS / 1e3 - tm[rows, i2]) * fs
            dd = dm[rows, i2] + fr2 * (dm[rows, i2 + 1] - dm[rows, i2])
        else:
            dd = dm[rows, i2]
        wt = max(wt, float(((tcr - t10) * 1e3).max()))
        wd = min(wd, float((dd - d200).min()))
    return dict(t10_err_max_ms=wt, d200_err_min_deg=wd, t10_ok=bool(wt <= U_T_S * 1e3),
                d200_ok=bool(-wd <= GUARD_DEG))


def free_fall_traj():
    if "tr" not in _FF_CACHE:
        _FF_CACHE["tr"] = simulate()
    return _FF_CACHE["tr"]


def exact_single_channel(n_phase=2001, n_mount=1001):
    """Brute-force worst case of the one-channel requirement chain over sampling phase x mount phase, at
    both skew edges (the sup of a 400-trial MC is a lower bound only)."""
    tr = free_fall_traj()
    ff = free_fall_points()
    t10, d200 = ff["t10_ms"] / 1e3, ff["drop200_deg"]
    fs, q, lat = FS_REQ, Q_REQ, ENC_LAT_S
    js = np.arange(int(0.235 * fs), int(0.262 * fs))
    mn = np.linspace(0, q, n_mount, endpoint=False)[:, None]
    res = {}
    for sk in (-(TRIG_SKEW_S + REL_SKEW_S), TRIG_SKEW_S + REL_SKEW_S):
        wt_hi, wt_lo, wd_lo, wd_hi = -np.inf, np.inf, np.inf, -np.inf
        for p in np.linspace(0, 1 / fs, n_phase, endpoint=False):
            ts = BASE_WIN[0] + p + js / fs
            tm = ts - sk
            dm = np.floor(mn / q) * q - np.floor((-tr.drop(ts - lat)[None, :] + mn) / q) * q
            i1 = np.argmax(dm >= DROP_LIM, 1)
            e = (tm[i1] - t10) * 1e3
            i2 = int((tm <= CATCH_MS / 1e3).sum()) - 1
            ed = dm[:, i2] - d200
            wt_hi, wt_lo = max(wt_hi, e.max()), min(wt_lo, e.min())
            wd_lo, wd_hi = min(wd_lo, ed.min()), max(wd_hi, ed.max())
        res["neg" if sk < 0 else "pos"] = dict(t10_lo=float(wt_lo), t10_hi=float(wt_hi), d200_lo=float(wd_lo),
                                              d200_hi=float(wd_hi))
    wt = max(max(abs(v["t10_lo"]), abs(v["t10_hi"])) for v in res.values())
    wd = max(max(abs(v["d200_lo"]), abs(v["d200_hi"])) for v in res.values())
    ffp = free_fall_points()
    w10 = ffp["w10_dps"]
    # lattice-free bound: every timing term at its edge plus one count at the crossing speed (PR #9's sum)
    lf_t = (ENC_LAT_S + TRIG_SKEW_S + REL_SKEW_S + 1 / FS_REQ) * 1e3 + Q_REQ / w10 * 1e3
    return dict(edges=res, t10_abs_max_ms=float(wt), d200_abs_max_deg=float(wd),
                u_t_room_ms=U_T_S * 1e3 - float(wt), guard_room_deg=GUARD_DEG - float(wd),
                lattice_free_t10_ms=lf_t, lattice_free_room_ms=U_T_S * 1e3 - lf_t, n_phase=n_phase,
                n_mount=n_mount)


def round2(rng, trajs) -> dict:
    out: dict = dict(assumptions=R2_ASSUMPTIONS, pr9_head="335d4e586dd51cf818e0153672a31d0e37d90ea0")
    # item 6: exact worst case of the one-channel chain
    out["exact"] = exact_single_channel()
    # items 1 and 5: joint - pivot through PR #9's chain; options that would pass (none chosen)
    bud = {}
    for nm, kk in (("k_lo", K_LO_CAP), ("k_1", 1.0001), ("k_hi", K_HI_CAP), ("k_hi_100mm", K_HI)):
        bud[nm] = budget_two_channel(kk, rng())
    bud["one_channel"] = budget_two_channel(1.0, rng(), pivot=False)
    opts = dict(pivot_18bit=dict(q_pivot=Q_REQ / 2), both_18bit=dict(q=Q_REQ / 2),
                fs_20k=dict(fs=20000.0), lat_0=dict(lat=0.0), interp=dict(interp=True))
    bud["options"] = {}
    for nm, kw in opts.items():
        rows = {kn: budget_two_channel(kk, rng(), n=N_BUDGET // 4, **kw)
                for kn, kk in (("k_lo", K_LO_CAP), ("k_1", 1.0001), ("k_hi", K_HI_CAP))}
        rows["passes_all"] = all(r["t10_ok"] and r["d200_ok"] for r in rows.values())
        bud["options"][nm] = rows
    # option 6 (Charlie's call, loosens thresholds): add one pivot count to the budget terms
    bud["loosen"] = dict(u_t_ms=U_T_S * 1e3 + Q_REQ / free_fall_points()["w10_dps"] * 1e3,
                         guard_deg=GUARD_DEG + Q_REQ)
    bud["two_count_bound_deg"] = 2 * Q_REQ
    out["budget"] = bud
    # healthy joint - pivot peak error (true 10.000 deg), many trials: the bound is 2 counts
    m = measure2(trajs[(T_ARREST_MAIN, 0.0)], Chain2(k=K_LO_CAP, sigma_counts=0.0), rng(), 4000, ref=False)
    out["jp_peak_err"] = _stats(m["peak"] - DROP_LIM)
    # items 2 and 4: fault rows (k_lo, true peak 10.01, T_h 30, 1 count noise per channel)
    tr_f = trajs[(T_ARREST_MAIN, 0.01)]
    clean = [measure2(trajs[(Th, 0.0)], Chain2(k=kk), rng(), 1000) for Th in T_ARREST
             for kk in (K_LO_CAP, 1.0001, K_HI_CAP)]
    cmax = float(max(c["max_dec"].max() for c in clean))
    a_tight = math.ceil(cmax / 500.0) * 500.0
    out["clean"] = dict(max_dec=cmax, a_lim_tight=a_tight, max_run_ms=float(max(c["run"].max() for c in clean)) * 1e3,
                        flagged_base=float(np.mean([((c["motion_bad"]) | (c["max_dec"] > a_tight)).mean()
                                                     for c in clean])),
                        flagged_run=float(np.mean([((c["motion_bad"]) | (c["max_dec"] > a_tight)
                                                    | (c["run"] > RUN_LIM)).mean() for c in clean])),
                        flagged_xchk=float(np.mean([((c["motion_bad"]) | (c["max_dec"] > a_tight)
                                                     | (c["run"] > RUN_LIM)
                                                     | (np.abs(c["peak"] - c["ref_peak"]) > XCHK_TOL)).mean()
                                                    for c in clean])),
                        n=int(sum(c["peak"].size for c in clean)))
    U = float("nan")
    rows_def = {
        "clean": Chain2(k=K_LO_CAP),
        "joint_stuck_during": Chain2(k=K_LO_CAP, joint=Fault("stuck", t=U)),
        "pivot_stuck_onset": Chain2(k=K_LO_CAP, piv=Fault("stuck", t=0.0)),
        "pivot_stuck_during": Chain2(k=K_LO_CAP, piv=Fault("stuck", t=U)),
        "joint_intermittent_5ms": Chain2(k=K_LO_CAP, joint=Fault("intermittent", size=0.005, rate=20.0)),
        "pivot_intermittent_5ms": Chain2(k=K_LO_CAP, piv=Fault("intermittent", size=0.005, rate=20.0)),
        "joint_slip_0p03": Chain2(k=K_LO_CAP, joint=Fault("slip", size=0.03, t=U)),
        "joint_slip_0p1": Chain2(k=K_LO_CAP, joint=Fault("slip", size=0.1, t=U)),
        "pivot_slip_0p03": Chain2(k=K_LO_CAP, piv=Fault("slip", size=0.03, t=U)),
        "joint_backlash_0p05": Chain2(k=K_LO_CAP, joint=Fault("backlash", size=0.05)),
        "joint_backlash_0p2": Chain2(k=K_LO_CAP, joint=Fault("backlash", size=0.2)),
        "joint_drift_0p2dps": Chain2(k=K_LO_CAP, joint=Fault("drift", size=0.2)),
        "pivot_drift_0p2dps": Chain2(k=K_LO_CAP, piv=Fault("drift", size=0.2)),
        "common_daq_freeze": Chain2(k=K_LO_CAP, common=Fault("stuck", t=U)),
        "common_daq_freeze_incl_ref": Chain2(k=K_LO_CAP, common=Fault("stuck", t=U), common_ref=True),
        "common_gain_m0p5pct": Chain2(k=K_LO_CAP, common=Fault("gain", size=-0.005)),
        "pivot_stuck_onset_noise0": Chain2(k=K_LO_CAP, piv=Fault("stuck", t=0.0), sigma_counts=0.0),
        "joint_stuck_during_noise0": Chain2(k=K_LO_CAP, joint=Fault("stuck", t=U), sigma_counts=0.0),
    }
    out["faults"] = {nm: fault_row(measure2(tr_f, ch, rng(), N_R2), a_tight) for nm, ch in rows_def.items()}
    # pivot stuck at k_hi over-reads: false DROP on an arm truly at 9.95 deg
    m = measure2(trajs[(T_ARREST_MAIN, -0.05)], Chain2(k=K_HI_CAP, piv=Fault("stuck", t=0.0)), rng(), N_R2)
    fr = fault_row(m, a_tight)
    out["faults"]["pivot_stuck_onset_khi_false_drop"] = dict(false_drop=fr["drop"], flagged_run=fr["flagged_run"],
                                                             flagged_xchk=fr["flagged_xchk"])
    # frozen-count check vs noise: clean max run and stuck min run (one channel, k 1, T_h 30)
    sep = []
    for sc in (0.0, 0.25, 0.5, 1.0):
        c = measure2(trajs[(T_ARREST_MAIN, 0.0)], Chain2(pivot=False, sigma_counts=sc), rng(), 1000, ref=False)
        s = measure2(tr_f, Chain2(pivot=False, sigma_counts=sc, joint=Fault("stuck", t=U)), rng(), 1000, ref=False)
        sep.append(dict(sigma_counts=sc, clean_max_run_ms=float(c["run"].max() * 1e3),
                        stuck_min_run_ms=float(s["run"].min() * 1e3),
                        clean_flag_rate=float((c["run"] > RUN_LIM).mean()),
                        separated=bool(c["run"].max() < s["run"].min())))
    out["run_sep"] = sep
    # item 3: stuck-during-drop sensitivity, one channel (as round 1), n = N_SENS, 95 % CP intervals
    sens = {}

    def stuck_case(tr, t_hi, sigma_counts=0.0):
        ch = Chain2(pivot=False, sigma_counts=sigma_counts, joint=Fault("stuck", t=float("nan")))
        tr2 = Traj(tr.t, tr.d, t_hi, tr.peak, tr.t_on, tr.T_h, tr.rebound, tr.t_peak)  # freeze window U[0, t_hi]
        m = measure2(tr2, ch, rng(), N_SENS, ref=False)
        drop = score_angle(m["peak"])
        res = dict(missed=_rate(~drop))
        for nm, al in (("a50k", A_LIM), ("a_tight", a_tight)):
            res[f"after_{nm}"] = _rate(~drop & ~(m["motion_bad"] | (m["max_dec"] > al)))
        res["after_tight_run"] = _rate(~drop & ~(m["motion_bad"] | (m["max_dec"] > a_tight) | (m["run"] > RUN_LIM)))
        miss = ~drop & ~(m["motion_bad"] | (m["max_dec"] > A_LIM))
        res["share_gross_lt5"] = float((m["peak"][miss] < 5.0).mean()) if miss.any() else 0.0
        return res

    base_tr = trajs[(T_ARREST_MAIN, 0.01)]
    sens["base"] = stuck_case(base_tr, base_tr.t_c)
    sens["base_noise1"] = stuck_case(base_tr, base_tr.t_c, 1.0)
    for dl in (0.1, 1.0, 3.0):
        tr = simulate(t_on_for_peak(DROP_LIM + dl, T_ARREST_MAIN), T_ARREST_MAIN)
        sens[f"delta_{dl:g}"] = stuck_case(tr, tr.t_c)
    for Th in (15.0, 20.0, 50.0):
        tr = trajs[(Th, 0.01)]
        sens[f"Th_{Th:g}"] = stuck_case(tr, tr.t_c)
    sens["window_t10"] = stuck_case(base_tr, float(base_tr.t[np.argmax(base_tr.d >= DROP_LIM)]))
    sens["window_tend"] = stuck_case(base_tr, T_END)
    a50 = [v["after_a50k"]["p"] for v in sens.values()]
    sens["range_after_a50k"] = [min(a50), max(a50)]
    sens["round1_ci_n400"] = _cp(105, 400)  # round 1: 26.2 % = 105 / 400
    out["stuck_sens"] = sens
    return out
