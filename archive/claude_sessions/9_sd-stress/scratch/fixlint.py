p='/workspace/sv-sdstress/scripts/sd_stress.py'; s=open(p).read()
def r(a,b):
    global s
    assert s.count(a)==1,(a,s.count(a)); s=s.replace(a,b)
r('''ROW12_DOC = {"power": {10: 209, 20: 167, 30: 100, 40: 59, 80: 3}, "false_pass": {10: 12, 20: 6, 30: 0, 40: 0, 80: 0},
             "n": 250}''','''ROW12_DOC = {"power": {10: 209, 20: 167, 30: 100, 40: 59, 80: 3},
             "false_pass": {10: 12, 20: 6, 30: 0, 40: 0, 80: 0}, "n": 250}''')
r('''    return SampleSize.required_subjects(sd**2, 0.0, effect, 0.05, POWER_TARGET, 1, max_n) if effect > 0 else None''','''    if effect <= 0:
        return None
    return SampleSize.required_subjects(sd**2, 0.0, effect, 0.05, POWER_TARGET, 1, max_n)''')
r('''    out = dict(cfg=ci, lead=LEADS[li], k=int(p.sum()), m=int(p.size), sd=float(m.std(ddof=1)), mean=float(m.mean()))''','''    out = dict(cfg=ci, lead=LEADS[li], k=int(p.sum()), m=int(p.size), sd=float(m.std(ddof=1)),
               mean=float(m.mean()))''')
r('''    return dict(subject=float(np.sqrt(v_su)), session=float(np.sqrt(v_se)), trial=float(np.sqrt(v_tr)), sd_mean=sd,
                lo=''','''    return dict(subject=float(np.sqrt(v_su)), session=float(np.sqrt(v_se)), trial=float(np.sqrt(v_tr)),
                sd_mean=sd, lo=''')
r('''        true = p.map(score_true, [(c, i) for c in range(len(CONFIGS)) for i in range(len(LEADS))], chunksize=1)
    out = dict(synthetic=True, n_studies=a.studies, first=a.first, configs=CONFIGS, n_grid=N_GRID, n_boot=N_BOOT,
               gate_ms''','''        true = p.map(score_true, [(c, i) for c in range(len(CONFIGS)) for i in range(len(LEADS))],
                     chunksize=1)
    out = dict(synthetic=True, n_studies=a.studies, first=a.first, configs=CONFIGS, n_grid=N_GRID,
               n_boot=N_BOOT, gate_ms''')
r('''    L = [f"ALL SYNTHETIC. {D['n_studies']} studies per cell (ids {D['first']}-{D['first'] + D['n_studies'] - 1}), "
''','''    last = D["first"] + D["n_studies"] - 1
    L = [f"ALL SYNTHETIC. {D['n_studies']} studies per cell (ids {D['first']}-{last}), "
''')
r('''          "| SD subject/session/trial | Subject | Session | Trial | Subject-mean SD (95% CI) | Design | Mean offset (ms) |",''','''          "| SD subject/session/trial | Subject | Session | Trial | Subject-mean SD (95% CI) | Design "
          "| Mean offset (ms) |",''')
r('''            L.append(f"| {r} ms | {sim.fmt(x['raw']['k'], x['raw']['m'])} | {sim.fmt(x['unb']['k'], x['unb']['m'])} | "
''','''            L.append(f"| {r} ms | {sim.fmt(x['raw']['k'], x['raw']['m'])} | "
                     f"{sim.fmt(x['unb']['k'], x['unb']['m'])} | "
''')
r('''docs/row12_power_sim.md (SYNTHETIC; different seeds, two-sided Fisher p)", "",''','''docs/row12_power_sim.md "
          "(SYNTHETIC; different seeds, two-sided Fisher p)", "",''')
r('''          f"- Largest missed-trial fraction of a cell: {max(c['n_miss'] / c['n_trials'] for c in D['cells']):.5f}.",
          "- Bootstrap resamples whose fitted curve did not rise (counted as infinite): "
          f"{sum(c[t]['need'].get('boot_not_rising', 0) for c in D['cells'] if c['lead'] == P for t in ('raw', 'unb'))}."]
''','''          "- Largest missed-trial fraction of a cell: "
          f"{max(c['n_miss'] / c['n_trials'] for c in D['cells']):.5f}.",
          f"- Bootstrap resamples whose fitted curve did not rise (counted as infinite): {flat}."]
''')
r('''    L += [f"- Vectorised gate vs''','''    flat = sum(c[t]["need"].get("boot_not_rising", 0) for c in D["cells"] if c["lead"] == P
               for t in ("raw", "unb"))
    L += [f"- Vectorised gate vs''')
r('''    L += [f"- Probit fit chi2 over {df} df (points share subjects, so indicative): p < 0.01 in {len(bad)} of "
          f"{len(chi)} fits" + (": " + ", ".join(f"{cfg_name(x[1])} {x[2]} ms {x[3]} ({x[0]:.0f})" for x in bad)
                                if bad else "") + "."]''','''    names = ", ".join(f"{cfg_name(x[1])} {x[2]} ms {x[3]} ({x[0]:.0f})" for x in bad)
    L += [f"- Probit fit chi2 over {df} df (points share subjects, so indicative): p < 0.01 in {len(bad)} of "
          f"{len(chi)} fits" + (f": {names}" if bad else "") + "."]''')
r('''help="smoke tests only; the run uses the default")''','''help="smoke tests only")''')
open(p,'w').write(s)
p='/workspace/sv-sdstress/tests/test_sd_stress.py'; s=open(p).read()
r('''        lead = (69 + rng.normal(0, 8, (64, 1, 1)) + rng.normal(0, 6, (64, 3, 1)) + rng.normal(0, 10, (64, 3, 10))
                + rng.uniform(0, 10))''','''        lead = (69 + rng.uniform(0, 10) + rng.normal(0, 8, (64, 1, 1)) + rng.normal(0, 6, (64, 3, 1))
                + rng.normal(0, 10, (64, 3, 10)))''')
open(p,'w').write(s)
