#!/usr/bin/env python3
"""Independent recomputation of PR #5 doc numbers from FC r3/r3b raw JSONs.
Read-only. Writes analysis_pr5_r1.txt (and prints the same).
"""
from __future__ import annotations

import ast
import hashlib
import json
import subprocess
from pathlib import Path

import numpy as np
from scipy import stats

REPO = Path("/tmp/fc_pr5")
R3B = Path("/workspace/fc_check/pr4/r3b")
R3 = Path("/workspace/fc_check/pr4/r3")
OUT = Path("/workspace/fc_check/pr5/analysis_pr5_r1.txt")
SHA = "5faa14c47ca641adda19862cf9bba0a27bec34f9"
BASE = "67c4845f51612306084d1a3c106b04fcc2673730"
PR4HEAD = "014a70c400088817610d20cb9301f6283f32d04e"


def git(*args: str) -> str:
    return subprocess.check_output(["git", "-C", str(REPO), *args], text=True)


def show(rev: str, path: str) -> str:
    return git("show", f"{rev}:{path}")


def section(title: str, lines: list[str]) -> None:
    lines.append("")
    lines.append("=" * 72)
    lines.append(title)
    lines.append("=" * 72)


def main() -> None:
    L: list[str] = []
    L.append("PR #5 independent recomputation (Fact Checker, round 1)")
    L.append(f"HEAD requested: {SHA}")
    L.append(f"repo HEAD: {git('rev-parse', 'HEAD').strip()}")
    L.append(f"base (main): {BASE}")

    # --- 1. Scope / AST ---
    section("1. DIFF SCOPE AND DETECT.PY AST", L)
    names = git("diff", "--name-status", f"{BASE}..{SHA}").strip().splitlines()
    L.append("files vs 67c4845:")
    for n in names:
        L.append(f"  {n}")
    names2 = git("diff", "--name-status", f"{PR4HEAD}..{SHA}").strip().splitlines()
    L.append("files vs 014a70c (same set expected):")
    for n in names2:
        L.append(f"  {n}")
    L.append(f"stat vs base: {git('diff', '--stat', f'{BASE}..{SHA}').strip()}")

    src_base = show(BASE, "src/emg_onset_lead/detect.py")
    src_head = show(SHA, "src/emg_onset_lead/detect.py")
    tree_base = ast.dump(ast.parse(src_base), include_attributes=False)
    tree_head = ast.dump(ast.parse(src_head), include_attributes=False)
    L.append(f"detect.py AST identical (comments stripped by ast.parse): {tree_base == tree_head}")
    L.append(f"detect.py raw identical: {src_base == src_head}")
    L.append(f"detect.py bytes base={len(src_base)} head={len(src_head)}")

    # factor and gate
    for rev, label in [(BASE, "base"), (SHA, "head"), (PR4HEAD, "pr4head")]:
        det = show(rev, "src/emg_onset_lead/detect.py")
        has_16 = "short_burst_peak: float = 1.6" in det
        L.append(f"{label}: short_burst_peak: float = 1.6 present: {has_16}")
        # no 1.5 default
        if "short_burst_peak: float = 1.5" in det:
            L.append(f"  WARNING: 1.5 default still present at {label}")
        for p in ("src/emg_onset_lead/cli.py", "src/emg_onset_lead/latency.py"):
            txt = show(rev, p)
            n68 = txt.count("68.67")
            L.append(f"  {p} 68.67 count={n68}")

    # all other files identical
    other = git("diff", "--name-only", f"{BASE}..{SHA}", "--", ".", ":!README.md", ":!PLAN.md", ":!src/emg_onset_lead/detect.py").strip()
    L.append(f"any other file changed vs base: {bool(other)} {other!r}")

    # --- 2a. noise 31.5/47 ---
    section("2a. +20% NOISE: 31.5/h OF 47/h, ABOUT 67%", L)

    def noise_stats(path: Path) -> dict:
        d = json.loads(path.read_text())
        events = [e for seg in d["logs"] for e in seg]
        T = float(d["hours_scanned"])
        above = [e for e in events if e[0]]
        peaks = np.array([e[1] for e in events if not e[0]], dtype=float)
        out = {
            "path": str(path),
            "level": d["level"],
            "seed": d["seed"],
            "T": T,
            "n_events": len(events),
            "n_above": len(above),
            "above_per_h": len(above) / T,
        }
        for fac in (1.5, 1.6):
            k = len(above) + int((peaks >= fac).sum())
            out[f"k_{fac}"] = k
            out[f"rate_{fac}"] = k / T
            out[f"share_above_{fac}"] = (len(above) / T) / (k / T) if k else None
        if peaks.size:
            out["max_decayed_peak"] = float(peaks.max())
        else:
            out["max_decayed_peak"] = None
        return out

    # prefer r3b, also confirm r3 identity where present
    for label, root in ("r3b", R3B), ("r3", R3):
        p120 = root / "raw" / "noise_l120_s4.json"
        p110 = root / "raw" / "noise_l110_s3.json"
        p100s1 = root / "raw" / "noise_l100_s1.json"
        p100s2 = root / "raw" / "noise_l100_s2.json"
        # r3b has them; r3 too
        if not p120.exists():
            L.append(f"{label}: missing {p120}")
            continue
        s120 = noise_stats(p120)
        s110 = noise_stats(p110)
        L.append(f"{label} level 1.2 ( +20% ): T={s120['T']:.10f} h, n_above={s120['n_above']}, "
                 f"above/h={s120['above_per_h']:.6f}, k1.5={s120['k_1.5']} rate1.5={s120['rate_1.5']:.6f}, "
                 f"k1.6={s120['k_1.6']} rate1.6={s120['rate_1.6']:.6f}, "
                 f"share_above_at_1.6={s120['share_above_1.6']:.6f}, max_decayed={s120['max_decayed_peak']}")
        L.append(f"  31.5 claim: above/h rounded={s120['above_per_h']:.2f}  (exact {s120['above_per_h']})")
        L.append(f"  47/h claim: rate1.6 rounded={s120['rate_1.6']:.0f}     (exact {s120['rate_1.6']})")
        L.append(f"  63/h claim: rate1.5 rounded={s120['rate_1.5']:.0f}     (exact {s120['rate_1.5']})")
        L.append(f"  67% claim:  100*share={100*s120['share_above_1.6']:.4f}%")
        L.append(f"{label} level 1.1 ( +10% ): T={s110['T']:.10f} h, n_above={s110['n_above']}, "
                 f"above/h={s110['above_per_h']:.6f}, k1.5={s110['k_1.5']} rate1.5={s110['rate_1.5']:.6f}, "
                 f"k1.6={s110['k_1.6']} rate1.6={s110['rate_1.6']:.6f}, "
                 f"share_above_at_1.6={s110['share_above_1.6']:.6f}")
        # baseline two seeds if present
        if p100s1.exists() and p100s2.exists():
            # combined 1.5 / 1.6 rates
            parts = [json.loads(p.read_text()) for p in (p100s1, p100s2)]
            T = sum(p["hours_scanned"] for p in parts)
            ev = [e for p in parts for seg in p["logs"] for e in seg]
            above = [e for e in ev if e[0]]
            peaks = np.array([e[1] for e in ev if not e[0]], dtype=float)
            L.append(f"{label} level 1.0 combined: T={T:.4f} h, n_above={len(above)}, max_decayed={peaks.max() if peaks.size else None}")
            for fac in (1.5, 1.6):
                k = len(above) + int((peaks >= fac).sum())
                L.append(f"  factor {fac}: k={k} rate={k/T:.6f}/h  (doc 0.016 and 0.008)")

    # r3 vs r3b byte identity for noise files
    for fn in ("noise_l100_s1.json", "noise_l100_s2.json", "noise_l110_s3.json", "noise_l120_s4.json"):
        a = (R3 / "raw" / fn).read_bytes()
        b = (R3B / "raw" / fn).read_bytes()
        L.append(f"r3 vs r3b identical {fn}: {a == b} sha256_r3b={hashlib.sha256(b).hexdigest()[:16]}")

    # --- 2b. peaks ---
    section("2b. PEAK MINIMUM 2.696x AND 2.3/1.2 AT SNR 3 / 40 ms", L)
    peaks = json.loads((R3B / "raw" / "peaks.json").read_text())
    # confirmation forced = fac 0
    forced = [o for o in peaks if o["fac"] == 0.0]
    L.append(f"peaks.json n records={len(peaks)} forced(fac=0)={len(forced)}")

    def fmt(o):
        return (f"snr={o['snr']} dur={o['dur']*1e3:.0f}ms mode={o['mode']} fac={o['fac']} "
                f"det={o['det']} n_peaks={o['n_peaks']} min={o['min']} med={o['med']}")

    rng1_ge5 = [o for o in forced if o["mode"] == "rng1" and o["snr"] >= 5 and o["dur"] in (0.04, 0.06, 0.08)]
    mins = [(o["min"], o) for o in rng1_ge5]
    mins.sort(key=lambda x: x[0])
    lowest, lowo = mins[0]
    L.append(f"rng1, SNR>=5, 40-80 ms, fac=0: n_cells={len(rng1_ge5)}")
    L.append(f"  LOWEST min={lowest}  rounded 3dp={lowest:.3f}  (doc 2.696x)")
    L.append(f"  cell: {fmt(lowo)}")
    split_ge5 = [o for o in forced if o["mode"] == "split" and o["snr"] >= 5]
    split_min = min(o["min"] for o in split_ge5)
    L.append(f"  other stream (split) min at SNR>=5: {split_min:.6f} (r3 cited 2.41x)")

    for o in forced:
        if o["mode"] == "rng1" and o["snr"] == 3.0 and abs(o["dur"] - 0.04) < 1e-12:
            L.append(f"SNR3/40ms rng1 fac=0: min={o['min']} rounded1={o['min']:.1f} (doc 1.2x); "
                     f"med={o['med']} rounded1={o['med']:.1f} (doc 2.3x); det={o['det']} n_peaks={o['n_peaks']}")

    # factor independence: peaks at 0/1.5/1.6 should match where all trials kept
    L.append("factor-independence (min/med equal at fac 0, 1.5, 1.6 when n_peaks match):")
    groups = {}
    for o in peaks:
        groups.setdefault((o["snr"], o["dur"], o["mode"]), []).append(o)
    mismatches = 0
    for key, recs in groups.items():
        recs = {r["fac"]: r for r in recs}
        if 0.0 in recs and 1.5 in recs and 1.6 in recs:
            a, b, c = recs[0.0], recs[1.5], recs[1.6]
            # only compare when all trials kept (n_peaks equal and ==60, or equal counts)
            if a["n_peaks"] == b["n_peaks"] == c["n_peaks"] and a["n_peaks"] == 60:
                same = (a["min"] == b["min"] == c["min"]) and (a["med"] == b["med"] == c["med"])
                if not same:
                    mismatches += 1
                    L.append(f"  MISMATCH {key}: {a['min']}/{b['min']}/{c['min']}")
    L.append(f"  mismatches in full-kept cells: {mismatches}")

    # --- 2c. seeds 0-9 and bound ---
    section("2c. SEEDS 0-9: 107-121/150; 65% GUARD; 70% PASS; FALSE-FAIL", L)
    tg = json.loads((R3B / "raw" / "testgen_r3.json").read_text())
    cells = [o for o in tg if o["n"] == 150 and o["snr"] == 3.0 and abs(o["dur"] - 0.04) < 1e-12]
    cells = sorted(cells, key=lambda o: o["seed"])
    ks = [o["k"] for o in cells]
    L.append(f"n seed-cells={len(cells)} seeds={[o['seed'] for o in cells]}")
    L.append(f"k list={ks}")
    L.append(f"min k={min(ks)} max k={max(ks)}  (doc 107-121)")
    L.append(f"test seed 9 k={next(o['k'] for o in cells if o['seed']==9)} (doc 121)")
    total_k = sum(ks)
    ntot = 150 * len(cells)
    p_hat = total_k / ntot
    L.append(f"pooled {total_k}/{ntot} = {p_hat:.6f}")

    # testgen_all should agree
    tg_all = json.loads((R3B / "raw" / "testgen_all.json").read_text())
    cells2 = [o for o in tg_all if o["snr"] == 3.0 and abs(o["dur"] - 0.04) < 1e-12]
    cells2 = sorted(cells2, key=lambda o: o["seed"])
    ks2 = [o["k"] for o in cells2]
    L.append(f"testgen_all same 40ms/SNR3 ks={ks2} identical_to_testgen_r3={ks==ks2}")

    # binomial: bound is 65% of 150 -> 97.5, so fail if X < 98, pass if X >= 98
    n, cut = 150, 98  # fail if k < 98
    L.append(f"bound 65% of 150 = {0.65*150} so pass requires k >= {cut} (k < {cut} fails)")

    def p_fail(p, n=n, cut=cut):
        # P(X < cut) = cdf(cut-1)
        return float(stats.binom.cdf(cut - 1, n, p))

    def p_pass(p):
        return 1.0 - p_fail(p)

    ff = p_fail(p_hat)
    L.append(f"false-fail P(X<{cut} | n={n}, p={p_hat:.6f}) = {ff:.6e}  (doc ~2.1e-4)")
    L.append(f"  scientific 2 dp: {ff:.2e}")

    for p in (0.80, 0.776, p_hat, 0.70, 0.65, 0.60, 0.55, 0.50):
        L.append(f"  p={p:.4f}: P(pass)=P(X>={cut})={p_pass(p):.6f}  P(fail)={p_fail(p):.6e}")

    L.append("doc: '70% still passes ~91%' and 'catches a drop to about 60% or below'")
    L.append(f"  at 70%: pass={p_pass(0.70):.4f} ({100*p_pass(0.70):.2f}%)")
    L.append(f"  at 65%: pass={p_pass(0.65):.4f} (bound is near the median)")
    L.append(f"  at 60%: pass={p_pass(0.60):.4f} fail={p_fail(0.60):.4f}")
    L.append(f"  at 55%: pass={p_pass(0.55):.4f} fail={p_fail(0.55):.4f}")

    # 4.6 SD check (PR4 body / test docstring, pre-existing)
    seed9 = next(o["k"] for o in cells if o["seed"] == 9)
    sd_pool = (n * p_hat * (1 - p_hat)) ** 0.5
    sd_seed = (n * (seed9 / n) * (1 - seed9 / n)) ** 0.5
    L.append(f"SD below test seed 121: (121-98)/sd_pooled={ (seed9-cut)/sd_pool :.4f}  "
             f"(121-98)/sd_seed={ (seed9-cut)/sd_seed :.4f}  (doc ~4.6)")

    # PLAN 71-81%
    L.append(f"107/150={107/150:.6f} 121/150={121/150:.6f}  (PLAN 71-81%)")

    # --- other numbers in changed lines that were already verified in r3 ---
    section("2x. OTHER NUMBERS IN CHANGED DOC LINES (re-stated from this recompute + r3 raw)", L)
    L.append("Unchanged-but-adjacent in the edited README/detect hunks: 0.016/h, 0.008/h, ~1.73x,")
    L.append("246->234 of 300, 499 h, 0.60/h, 0.28/h, 63/h, 47/h, 2.3x, 1.2x, short_burst_peak=1.6")
    # 1.73 from max peak
    # already printed max_decayed for level 1.0

    # --- 4. leftover phrases ---
    section("4. LEFTOVER PHRASE SCAN", L)
    repo_files = {
        "README.md": show(SHA, "README.md"),
        "PLAN.md": show(SHA, "PLAN.md"),
        "detect.py": show(SHA, "src/emg_onset_lead/detect.py"),
    }
    pr4 = Path("/workspace/fc_check/pr5/raw/pr4_body.md").read_text()
    pr5 = Path("/workspace/fc_check/pr5/raw/pr5_body.md").read_text()
    import re
    pats = {
        "about half": r"about half",
        ">=2.7x": r">=\s*2\.7x|≥\s*2\.7x|2\.7x",
        "53/60": r"53/60",
        "1.57x": r"1\.57x",
        "seen once ~10 h": r"seen once|~\s*10\s*h|10 h of",
        "67%": r"67%",
        "31.5": r"31\.5",
        "2.696": r"2\.696",
        "107-121": r"107[-–]121",
    }
    for label, text in list(repo_files.items()) + [("PR4 body", pr4), ("PR5 body", pr5)]:
        L.append(f"--- {label} ---")
        for name, pat in pats.items():
            hits = list(re.finditer(pat, text, flags=re.I))
            if hits:
                # show context
                for h in hits:
                    i = h.start()
                    ctx = text[max(0, i-60):i+80].replace("\n", " ")
                    L.append(f"  HIT {name} @{i}: ...{ctx}...")
            else:
                L.append(f"  no {name}")

    # merge commit parents
    section("0. MERGE COMMIT 67c4845", L)
    L.append(git("log", "-1", "--format=H=%H%nP=%P%nsubj=%s%nci=%ci%nai=%ai", BASE).strip())
    L.append(f"parent1={git('rev-parse', BASE+'^1').strip()}")
    L.append(f"parent2={git('rev-parse', BASE+'^2').strip()}")

    text = "\n".join(L) + "\n"
    OUT.write_text(text)
    print(text)


if __name__ == "__main__":
    main()
