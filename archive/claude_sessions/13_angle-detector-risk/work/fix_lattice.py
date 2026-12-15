from pathlib import Path
p=Path('/workspace/sv-angle/scripts/angle_detector_risk.py'); s=p.read_text()
i=s.index('def lattice_bound('); j=s.index('\ndef clean_pool', i)
new='''def lattice_bound(fs=FS_REQ, q_j=Q_REQ, q_p=Q_REQ, lat=ENC_LAT_S, pivot=True):
    """Lattice-aware bound on the crossing error (ms): every timing term at its edge, plus the time the arm
    needs, at the 10 deg crossing speed, to cover the extra drop after which a quantized reading is
    guaranteed to be at or above 10 deg. One channel: the reading is a multiple of q_j above d - q_j, so it
    is >= n q_j (n = ceil(10 / q_j)) once d >= n q_j. Two channels: the reading is a multiple of the finer
    step L above d - (q_j + q_p), so it is >= n L once d >= (n - 1) L + q_j + q_p (equal steps: (n + 1) q)."""
    w10 = free_fall_points()["w10_dps"]
    tpart = (1.0 / fs + lat + TRIG_SKEW_S + REL_SKEW_S) * 1e3
    if pivot:
        step = min(q_j, q_p)
        n = math.ceil(DROP_LIM / step - 1e-12)
        need = (n - 1) * step + q_j + q_p
    else:
        n = math.ceil(DROP_LIM / q_j - 1e-12)
        need = n * q_j
    return tpart + (need - DROP_LIM) / w10 * 1e3

'''
s=s[:i]+new+s[j:]
p.write_text(s)
