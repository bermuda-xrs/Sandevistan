"""Diff FC r2 independent values (fc_r2_out.json) vs HE Rev B JSON (scratch rerun, identical to /workspace/exo copy)."""
import json
F = json.load(open("fc_r2_out.json")); d = json.load(open("scratch/SN5_DailyLiving_RevB_out.json")); R = d["R"]; D = d["DEFS"]
dm = {"human-only": "human", "without rotor": "no_rotor", "device + rotor": "full"}
pairs = []
for nm, hk in dm.items():
    for fk, hk2 in (("need", "need"), ("m10", "cap_margin"), ("SF10", "cap_SF"), ("m8", "ref8_margin"), ("prof", "prof_need"),
                    ("perk_hi", "perk_felt_hi"), ("perk_bd", "perk_felt_cl"), ("J", "J"), ("Mr", "Mr")):
        pairs.append(("%s %s" % (nm, fk), F["%s|%s" % (nm, fk)], D[hk][hk2]))
A = d["ANTH"]
sp = A.get("spread", {})
pairs += [("deLeva HE-def DR", F["dl|HE de Leva ("], A["rows"][1]["full"])]
for nm, hk in dm.items():
    vals = [r[hk] for r in A["rows"]]
    pairs += [(nm+" spread lo", F[nm+"|spread_lo"], min(vals)), (nm+" spread hi", F[nm+"|spread_hi"], max(vals)), (nm+" worst m10", F[nm+"|m10_worst"], 10-max(vals))]
S = d["SOLVE"]
pairs += [("span hi 10", F["span_hi_10"], R["span_allow_peak"]), ("span bd 10", F["span_bd_10"], R["span_bd_peak"]),
          ("span hi 8", F["span_hi_8"], R["span_allow_ref8"]), ("span bd 8", F["span_bd_8"], R["span_bd_ref8"]),
          ("dk rel", F["dk_rel"], R["dk_rel_allow_cap"]), ("dk khi", F["dk_khi"], R["dk_allow_khi"]), ("felt dk .0706", F["felt_dk0706"], R["felt_dkFC_klo"]),
          ("T shaft", F["Tsh"], R["T_sh"]), ("steel dreq", F["sh|steel 250|dreq"], R["shaft"]["steel"]["d_req"]), ("steel SF13", F["sh|steel 250|SF13"], R["shaft"]["steel"]["SF_car"]),
          ("Al241 dreq", F["sh|Al 241 (H|dreq"], R["shaft"]["al"]["d_req"]), ("Al241 SF13", F["sh|Al 241 (H|SF13"], R["shaft"]["al"]["SF_car"]),
          ("Al276 SF13", F["sh|Al 276 ty|SF13"], R["shaft"]["al_typ"]["SF_car"]), ("steel Sy break-even", F["Sy_be"], R["shaft"]["steel"]["Sy_min_for_dsel"]),
          ("speed SF", F["spd_SF"], R["spd_SF"]), ("motor pk SF", F["Tm_SF"], R["Tm_SF"]), ("prof P", F["prof_P"], R["prof_P"]), ("P coinc", F["P_coinc"], R["P_out"]),
          ("n_pass", F["n_pass"], d["n_pass"]), ("n_chk", F["n_chk"], d["n_chk"])]
bad = 0
for k, a, b in pairs:
    rel = abs(a-b)/max(abs(b), 1e-12); ok = rel < 1e-4; bad += not ok
    print("%-28s FC %-14.6f HE %-14.6f rel %.1e %s" % (k, a, b, rel, "OK" if ok else "DIFF"))
print("%d values, %d differ > 1e-4 rel" % (len(pairs), bad))
