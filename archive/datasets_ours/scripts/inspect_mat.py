"""Inspect Lucchetti .mat: EMGfreq, KinFreq, EMG vs Marker lengths, biceps row. Usage: python3 -I inspect_mat.py FILE..."""
import sys
import numpy as np
import scipy.io as sio


def s(x):
    return [str(np.asarray(v).squeeze()) for v in np.asarray(x).ravel()]


for path in sys.argv[1:]:
    print("=" * 10, path)
    try:
        m = sio.loadmat(path, squeeze_me=True, struct_as_record=False)
    except NotImplementedError:
        print("v7.3 (HDF5) file - needs h5py"); continue
    st = m["s"]
    print("fields:", st._fieldnames)
    for f in st._fieldnames:
        v = getattr(st, f)
        if not hasattr(v, "_fieldnames") and np.ndim(v) == 0:
            print(f" {f} = {v}")
    def g(o, *ns):
        for n in ns:
            if hasattr(o, n): return getattr(o, n)
        raise AttributeError(ns)
    emg_fs, kin_fs = float(g(st, "EMGfreq", "EmgFreq")), float(st.KinFreq)
    for side in [f for f in st._fieldnames if f.startswith("DataUL")]:
        tasks = np.atleast_1d(getattr(st, side))
        print(f"-- {side}: {len(tasks)} tasks; task fields {tasks[0]._fieldnames}")
        for t in tasks:
            emg, mk = np.atleast_2d(g(t, "EMG", "Emg")), np.atleast_2d(g(t, "Marker", "Markers"))
            ratio = emg.shape[1] / mk.shape[1]
            names = s(g(t, "EmgVarName", "EMGVarName"))
            bic = [i for i, n in enumerate(names) if "bic" in n.lower()]
            ev = getattr(t, "Events", None)
            start = np.atleast_1d(ev.Start)[:3] if ev is not None else None
            print(f"  {t.TaskCode}: EMG {emg.shape} Marker {mk.shape} ratio={ratio:.4f} "
                  f"(expect {emg_fs/kin_fs:.4f}) biceps_row0={bic} Start[:3]={start}")
        print("  EmgVarName:", names)
