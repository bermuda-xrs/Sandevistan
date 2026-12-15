p='/workspace/sv-sdstress/scripts/sd_stress.py'; s=open(p).read()
a='''    for c in D["configs"]:
        c = tuple(c)
        t, tn = T[(c, P)], T[(c, Q)]
'''
assert s.count(a)==1
new='''    L += _summary(D, C, T)
'''
s=s.replace(a,new+a)
fn='''def _summary(D: dict, C: dict, T: dict) -> list[str]:
    """Compact config x rise tables of the headline numbers (the long tables follow)."""
    P, Q = LEADS
    head = "| SD subject/session/trial | " + " | ".join(f"{r} ms rise" for r in RISES) + " | no detector |"
    rule = "|---|" + "---|" * (len(RISES) + 1)

    def short(k, m):
        return f"{k / m:.3f}"

    def need(d):
        if not d["reachable"]:
            return "not reachable"
        if not (np.isfinite(d["n80"]) and d["n80"] <= max(N_GRID)):
            return f"> {max(N_GRID)}"
        return f"{d['n80']:.1f} ({_num(d['lo'])}–{_num(d['hi'])})"

    L = []
    for title, fn in (
        (f"Power at {N_SUB} subjects, with bias (true lead {P} ms)",
         lambda c, r: short(C[(c, r, P)]["raw"]["k"], C[(c, r, P)]["raw"]["m"])),
        (f"Power at {N_SUB} subjects, bias removed (oracle)",
         lambda c, r: short(C[(c, r, P)]["unb"]["k"], C[(c, r, P)]["unb"]["m"])),
        (f"Subjects for {POWER_TARGET} power, with bias (95% CI)", lambda c, r: need(C[(c, r, P)]["raw"]["need"])),
        (f"Subjects for {POWER_TARGET} power, bias removed (95% CI)",
         lambda c, r: need(C[(c, r, P)]["unb"]["need"])),
        (f"False pass at {Q} ms, with bias (nominal 0.05)",
         lambda c, r: short(C[(c, r, Q)]["raw"]["k"], C[(c, r, Q)]["raw"]["m"])),
        (f"False pass at {Q} ms, bias removed (oracle)",
         lambda c, r: short(C[(c, r, Q)]["unb"]["k"], C[(c, r, Q)]["unb"]["m"])),
    ):
        L += ["", f"### Summary: {title} (SYNTHETIC)", "", head, rule]
        for c in D["configs"]:
            c = tuple(c)
            row = [fn(c, r) for r in RISES]
            if "Power at" in title and "removed" in title:
                tt = T[(c, P)]
                row.append(short(tt["k"], tt["m"]))
            elif "Subjects" in title and "removed" in title:
                row.append(need(T[(c, P)]["need"]))
            elif "False pass" in title and "removed" in title:
                tt = T[(c, Q)]
                row.append(short(tt["k"], tt["m"]))
            else:
                row.append("—")
            L.append(f"| {cfg_name(c)}" + (" (design)" if c == DESIGN else "") + " | " + " | ".join(row) + " |")
    return L + [""]


'''
b='def cmd_report(a):'
assert s.count(b)==1
s=s.replace(b,fn+b)
open(p,'w').write(s)
