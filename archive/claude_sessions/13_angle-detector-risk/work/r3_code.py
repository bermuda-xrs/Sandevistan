# ---------------------------------------------------------------- fix round 3 (FC round 2 on PR #14)
# Grid brute force of the two-channel chain per k (the sup over sampling phase x both mount phases), the
# lattice-aware bound, k-rounding sensitivity, options on the same footing, the loosening figure on PR #9's
# w10_min basis, and the draw dependence of the "just above the clean maximum" limits. ALL SYNTHETIC.
W10_MIN_PR9 = 160.37267871298388  # deg/s, PR #9 docs/ba15_numbers.json syn.hw.budget.w10_min (main, 335d4e5)
K_ROUNDED = (0.7345, 1.2655)  # the rounded k values quoted in round 1 and in FC's run
N_K_SWEEP = 41  # k values across the 46.3 mm range


def exact_worst(k, fs=FS_REQ, q_j=Q_REQ, q_p=Q_REQ, lat=ENC_LAT_S, nph=2001, nm=128, pivot=True, interp=False):
    """Grid brute force over sampling phase (nph) x joint mount (nm) x pivot mount (nm), skew fixed at the edge
    that reads times late: worst (largest) crossing error in ms and worst (lowest) drop-at-200 ms error in deg
    of the free-fall governing cell. A grid maximum is a lower bound of the supremum, within the grid spacing."""
    tr = free_fall_traj()
    ff = free_fall_points()
    t10, d200 = ff["t10_ms"] / 1e3, ff["drop200_deg"]
    skew = TRIG_SKEW_S + REL_SKEW_S  # times read late by this much
    m1 = np.linspace(0.0, q_j, nm, endpoint=False)[:, None, None]
    m2 = np.linspace(0.0, q_p, nm, endpoint=False)[None, :, None] if pivot else np.zeros((1, 1, 1))
    base = np.floor(m1 / q_j) * q_j - (np.floor(m2 / q_p) * q_p if pivot else 0.0)
    j0 = int(math.floor((t10 - 0.0004 - BASE_WIN[0]) * fs))
    jc = np.arange(j0, j0 + int(0.001 * fs) + 3)
    wt, wd = -np.inf, np.inf

    def dm_at(p, js):
        ts = BASE_WIN[0] + p + js / fs
        ang = -tr.drop(ts - lat)[None, None, :]
        v = np.floor((k * ang + m1) / q_j) * q_j
        if pivot:
            v = v - np.floor(((k - 1.0) * ang + m2) / q_p) * q_p
            return ts + skew, base - v
        return ts + skew, (base - v) / k

    for p in np.linspace(0.0, 1.0 / fs, nph, endpoint=False):
        tm, dm = dm_at(p, jc)
        hit = dm >= DROP_LIM
        assert hit.any(axis=2).all()
        i1 = np.argmax(hit, axis=2)
        if interp:
            d0 = np.take_along_axis(dm, np.maximum(i1 - 1, 0)[..., None], 2)[..., 0]
            d1 = np.take_along_axis(dm, i1[..., None], 2)[..., 0]
            fr = np.where(d1 > d0, (DROP_LIM - d0) / np.where(d1 > d0, d1 - d0, 1.0), 1.0)
            tc = tm[np.maximum(i1 - 1, 0)] + fr / fs
        else:
            tc = tm[i1]
        wt = max(wt, float(((tc - t10) * 1e3).max()))
        i2 = int(math.floor((CATCH_MS / 1e3 - skew - BASE_WIN[0] - p) * fs))
        tm2, dm2 = dm_at(p, np.array([i2, i2 + 1]))
        if interp:
            dd = dm2[..., 0] + (CATCH_MS / 1e3 - tm2[0]) * fs * (dm2[..., 1] - dm2[..., 0])
        else:
            dd = dm2[..., 0]
        wd = min(wd, float((dd - d200).min()))
    return dict(t10_err_max_ms=wt, d200_err_min_deg=wd, t10_ok=bool(wt <= U_T_S * 1e3),
                d200_ok=bool(-wd <= GUARD_DEG))


def lattice_bound(fs=FS_REQ, q_j=Q_REQ, q_p=Q_REQ, lat=ENC_LAT_S, pivot=True):
    """Lattice-aware bound on the crossing error (ms): every timing term at its edge plus the time the arm
    needs, at the 10 deg crossing speed, to cover the largest amount by which a quantized reading can lag the
    true drop when the lattice is taken into account (n+1 counts of q_j for two channels, n for one)."""
    w10 = free_fall_points()["w10_dps"]
    tpart = (1.0 / fs + lat + TRIG_SKEW_S + REL_SKEW_S) * 1e3
    q = max(q_j, q_p) if pivot else q_j
    n_up = math.ceil(DROP_LIM / q)
    over = ((n_up + 1) * q - DROP_LIM) if pivot else (n_up * q - DROP_LIM)
    return tpart + over / w10 * 1e3


def clean_pool(trajs, rng, two_channel, per, limit):
    """Clean (no fault) trials with 1 count of noise per channel over the four arrest torques: where the
    largest measured deceleration falls on its grid, and how often the limit would flag a clean trial."""
    unit = Q_REQ * FS_REQ**2 / max(1, int(round(1e-3 * FS_REQ))) ** 2  # deg/s^2 per count of second difference
    mx, flagged, run_flag, motion, n = 0.0, 0, 0, 0, 0
    ks = (K_LO_CAP, 1.0001, K_HI_CAP) if two_channel else (1.0,)
    for Th in T_ARREST:
        for kk in ks:
            m = measure2(trajs[(Th, 0.0)], Chain2(k=kk, pivot=two_channel), rng(), per, ref=False)
            mx = max(mx, float(m["max_dec"].max()))
            flagged += int((m["max_dec"] > limit).sum())
            run_flag += int((m["run"] > RUN_LIM).sum())
            motion += int(m["motion_bad"].sum())
            n += m["peak"].size
    return dict(n=n, max_dec=mx, unit=unit, max_units=mx / unit, limit=limit, limit_units=limit / unit,
                n_over_limit=flagged, over_limit=_rate(np.arange(n) < flagged), n_run_flag=run_flag,
                n_motion_flag=motion)


def round3(rng, trajs) -> dict:
    out: dict = dict(pr9_merge="335d4e586dd51cf818e0153672a31d0e37d90ea0", pr9_merge_commit_on_main="a7b41e0",
                     w10_min_pr9=W10_MIN_PR9)
    # 1. two-channel grid brute force at the key k values (FC items 1, 7)
    rows = {}
    for nm, kk in (("k_lo", K_LO_CAP), ("k_lo_rounded", K_ROUNDED[0]), ("k_1", 1.0001), ("k_hi", K_HI_CAP),
                   ("k_hi_rounded", K_ROUNDED[1]), ("k_hi_100mm", K_HI)):
        rows[nm] = dict(k=kk, **exact_worst(kk))
    rows["one_channel"] = dict(k=1.0, **exact_worst(1.0, pivot=False))
    out["exact"] = rows
    # 2. sweep over k across the 46.3 mm range (coarser grid)
    ks = np.linspace(K_LO_CAP, K_HI_CAP, N_K_SWEEP)
    sw = [dict(k=float(kk), **exact_worst(float(kk), nph=401, nm=64)) for kk in ks]
    worst = max(sw, key=lambda r: r["t10_err_max_ms"])
    out["sweep"] = dict(n=len(sw), grid="401 phases x 64 x 64 mounts", t10_max_ms=worst["t10_err_max_ms"],
                        t10_max_k=worst["k"], t10_min_ms=min(r["t10_err_max_ms"] for r in sw),
                        n_t10_fail=sum(not r["t10_ok"] for r in sw),
                        fail_ks=[r["k"] for r in sw if not r["t10_ok"]],
                        d200_min_deg=min(r["d200_err_min_deg"] for r in sw),
                        d200_max_deg=max(r["d200_err_min_deg"] for r in sw), rows=sw)
    out["lattice_bound_ms"] = dict(two_channel=lattice_bound(), one_channel=lattice_bound(pivot=False))
    # 3. k rounding: the crossing sup depends on where k*d and (k-1)*d fall on the count grid
    out["k_sens"] = {f"{dk:+.0e}": dict(k=K_LO_CAP + dk, **exact_worst(K_LO_CAP + dk, nph=401, nm=64))
                     for dk in (0.0, 1e-6, 1e-5, 3.2e-5, 1e-4)}
    # 4. options on the same footing (grid brute force at k_lo / 1.0001 / k_hi)
    opts = dict(pivot_18bit=dict(q_p=Q_REQ / 2), both_18bit=dict(q_j=Q_REQ / 2, q_p=Q_REQ / 2),
                fs_20k=dict(fs=20000.0), lat_0=dict(lat=0.0), interp=dict(interp=True))
    oo = {}
    for nm, kw in opts.items():
        r = {kn: exact_worst(kk, nph=1001, nm=96, **kw)
             for kn, kk in (("k_lo", K_LO_CAP), ("k_1", 1.0001), ("k_hi", K_HI_CAP))}
        r["t10_max_ms"] = max(v["t10_err_max_ms"] for v in r.values() if isinstance(v, dict))
        r["d200_min_deg"] = min(v["d200_err_min_deg"] for v in r.values() if isinstance(v, dict))
        r["passes_all"] = bool(r["t10_max_ms"] <= U_T_S * 1e3 and -r["d200_min_deg"] <= GUARD_DEG)
        oo[nm] = r
    out["options"] = oo
    out["lattice_bound_options_ms"] = dict(
        both_18bit=lattice_bound(q_j=Q_REQ / 2, q_p=Q_REQ / 2), fs_20k=lattice_bound(fs=20000.0),
        lat_0=lattice_bound(lat=0.0), pivot_18bit=lattice_bound(q_p=Q_REQ / 2))
    # 5. loosening on both bases
    w10 = free_fall_points()["w10_dps"]
    out["loosen"] = dict(u_t_gov_ms=U_T_S * 1e3 + Q_REQ / w10 * 1e3, u_t_pr9_basis_ms=U_T_S * 1e3 + Q_REQ / W10_MIN_PR9 * 1e3,
                         guard_deg=GUARD_DEG + Q_REQ, w10_gov=w10)
    # 6. the "just above the clean maximum" limits are draw-dependent maxima on a grid
    out["clean_two"] = clean_pool(trajs, rng, True, 2000, 58000.0)
    out["clean_one"] = clean_pool(trajs, rng, False, 4000, 38500.0)
    # 7. Rev C "<= 0.1 deg": read as a step (this model) or as an accuracy bound (not modelled)
    out["revc"] = dict(step_deg=REVC_JOINT_RES_DEG, ratio_to_guard=REVC_JOINT_RES_DEG / GUARD_DEG)
    return out
