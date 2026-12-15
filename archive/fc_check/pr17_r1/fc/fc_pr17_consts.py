"""Module-level constants of the three touched scripts, base vs head (imports the files; read-only)."""
import importlib.util, sys
R = "/workspace/fc_check/pr17_r1"
def load(p, n):
    s = importlib.util.spec_from_file_location(n, p); m = importlib.util.module_from_spec(s); sys.modules[n] = m; s.loader.exec_module(m); return m
for f in ("angle_detector_risk", "t10_protocol", "sd_stress"):
    b = load(f"{R}/wt_base/scripts/{f}.py", f + "_b"); h = load(f"{R}/wt_head/scripts/{f}.py", f + "_h")
    def consts(m): return {k: v for k, v in vars(m).items() if k.isupper() and isinstance(v, (int, float, str, tuple))}
    cb, ch = consts(b), consts(h)
    print(f"{f}: {len(cb)} base consts; added {sorted(set(ch)-set(cb))}; removed {sorted(set(cb)-set(ch))}; changed {[(k, cb[k], ch[k]) for k in cb if k in ch and cb[k] != ch[k]]}")
    for k in ("U_T_S", "GUARD_DEG", "W10_MIN_PR9", "FS_REQ", "Q_REQ", "GATE_MS", "LEADS", "SENS_MARGINS", "N_SUB", "QUIET_TOL", "SETTLE_TOL", "CONFIRM_LEVEL", "CONFIRM_MS", "K_NOISE", "MIN_STEP", "T10_PASS_MS", "FS"):
        if k in ch: print(f"   {k} = {ch[k]!r}")
