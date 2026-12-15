"""FC mutation tests of PR #8's tests/test_synthetic_source_seeds.py, ROUND 2 (head e8c52e22). SYNTHETIC ONLY.
Same 23 FC mutants as check_PR8_mut.py (round 1, e1792cb), unchanged text, plus probes P1-P4
(out-of-list cross-seed reuse; a benign draw-method change named in the count-test docstring). Run in a pool of 3.
FC's own mutants: F0-F6 are the check_PR67_mut.py set (re-typed), N* are new ones aimed at the new tests'
blind spots (stream coverage of seeds, bypassing default_rng, false positives on a correct refactor).
Each mutant replaces SyntheticSource.__iter__ (or one line of _trial / _angle) in a scratch copy."""
import os, re, shutil, subprocess
HERE = os.path.dirname(os.path.abspath(__file__))
BASE = "/workspace/sv-r2minors"; PY = "/workspace/fc_check/sessions_r1/src_PR8/venv312/bin/python"
HEAD = "    def __iter__(self) -> Iterator[Trial]:\n"; TAIL = "    def _trial(self, rng, s, ss, t, offset_ms, gain) -> Trial:\n"
TREE = """
        for s, subject in enumerate({root}):
            subj_seed, *session_nodes = subject.spawn(1 + self.n_sessions)
            subj_off = {subj}.normal(0, self.subject_sd_ms)
            for ss, session in enumerate(session_nodes):
                sess_seed, *trial_seeds = session.spawn(1 + self.n_trials)
                rng_s = {sess}
                {pre}sess_off = rng_s.normal(0, self.session_sd_ms)
                gain = rng_s.uniform(0.7, 1.3)
                for t, trial_seed in enumerate(trial_seeds):
                    rng = {trial}
                    yield self._trial(rng, s, ss, t, subj_off + sess_off, gain)
"""
def tree(root="np.random.SeedSequence(self.seed).spawn(self.n_subjects)", subj="np.random.default_rng(subj_seed)",
         sess="np.random.default_rng(sess_seed)", trial="np.random.default_rng(trial_seed)", pre=""):
    return TREE.format(root=root, subj=subj, sess=sess, trial=trial, pre=pre)
LEG = """
        for s in range(self.n_subjects):
            subj_off = np.random.default_rng([self.seed, s{sx}]).normal(0, self.subject_sd_ms)
            for ss in range(self.n_sessions):
                rng_s = {mk}([self.seed, s, ss]{mk2})
                sess_off = rng_s.normal(0, self.session_sd_ms)
                gain = rng_s.uniform(0.7, 1.3)
                for t in range(self.n_trials):
                    rng = np.random.default_rng([self.seed, s, ss, t{tx}])
                    yield self._trial(rng, s, ss, t, subj_off + sess_off, gain)
"""
M = {
 "F0 old list seeding (504c035)": LEG.format(sx="", mk="np.random.default_rng", mk2="", tx=" + 1"),
 "F1 subject reuses session 0's stream (tree form)": tree(subj="np.random.default_rng(np.random.SeedSequence(self.seed, spawn_key=(s, 1, 0)))"),
 "F2 trial list [seed,s,ss,t] == padded session list": LEG.format(sx=", 99", mk="np.random.default_rng", mk2="", tx=""),
 "F3 cross-seed: subject tree rooted at seed+s": tree(root="[np.random.SeedSequence(self.seed + k) for k in range(self.n_subjects)]"),
 "F4 trial streams shared across sessions": tree(trial="np.random.default_rng(np.random.SeedSequence(self.seed, spawn_key=(s, 1, 1 + t)))"),
 "F5 session 0 = subject stream from its 2nd draw": tree(sess="np.random.default_rng(sess_seed if ss else subj_seed)", pre="if ss == 0:\n                    rng_s.normal()\n                "),
 "F6 trials 1..9 reuse trial 0's stream": tree(trial="np.random.default_rng(trial_seeds[0])"),
 # --- new ---
 "N1 cross-seed stride 8 (seed k subject s == seed k+8 subject s-1; no pair inside STREAM_SEEDS)": tree(root="[np.random.SeedSequence(self.seed + 8 * k) for k in range(self.n_subjects)]"),
 "N2 cross-seed stride 64 (pairs only outside 0..63 and STREAM_SEEDS)": tree(root="[np.random.SeedSequence(self.seed + 64 * k) for k in range(self.n_subjects)]"),
 "N3 old collision, generators built with Generator(PCG64(..)) (bypasses default_rng)": LEG.format(sx="", mk="np.random.Generator(np.random.PCG64", mk2=")", tx=" + 1"),
 "N4 correct tree, generators built with Generator(PCG64(..)) (benign refactor)": tree(subj="np.random.Generator(np.random.PCG64(subj_seed))", sess="np.random.Generator(np.random.PCG64(sess_seed))", trial="np.random.Generator(np.random.PCG64(trial_seed))"),
 "N5 correct tree, default_rng imported by name (benign refactor)": tree(subj="_drng(subj_seed)", sess="_drng(sess_seed)", trial="_drng(trial_seed)").replace("        for s,", "        from numpy.random import default_rng as _drng\n        for s,", 1),
 "N6 gain from subject stream 2nd draw (offset reuse, gain only)": tree(pre="").replace("gain = rng_s.uniform(0.7, 1.3)", "_g = np.random.default_rng(subj_seed); _g.normal(); gain = _g.uniform(0.7, 1.3)"),
 "N7 seed reduced mod 2**31 (cross-seed, seeds >= 2**31)": tree(root="np.random.SeedSequence(self.seed % 2**31).spawn(self.n_subjects)"),
 "N8 seed reduced mod 10**6 (cross-seed; no two STREAM_SEEDS are equal mod 1e6)": tree(root="np.random.SeedSequence(self.seed % 10**6).spawn(self.n_subjects)"),
 "N13 session 0 of subject s reads subject s-1's stream from its 2nd draw (cross-node one-draw offset)": tree(sess="np.random.default_rng(sess_seed if (ss or s == 0) else prev_subj)", pre="if ss == 0 and s:\n                    rng_s.bit_generator.advance(1)\n                ").replace("            subj_off =", "            prev_subj, _cur = (_cur if s else None), subj_seed\n            subj_off =", 1).replace("        for s,", "        _cur = None\n        for s,", 1),
 "T2 list seeding with +1 offsets: [seed,s], [seed,s,ss+1], [seed,s,ss+1,t+1] (no collision; benign)": LEG.format(sx="", mk="np.random.default_rng", mk2="", tx=" + 1").replace("[self.seed, s, ss]", "[self.seed, s, ss + 1]").replace("[self.seed, s, ss, t + 1]", "[self.seed, s, ss + 1, t + 1]"),
 "T3 as T2 but trial list [seed,s,ss+1,t] from t=0 (trial 0 == padded session list)": LEG.format(sx="", mk="np.random.default_rng", mk2="", tx="").replace("[self.seed, s, ss]", "[self.seed, s, ss + 1]").replace("[self.seed, s, ss, t]", "[self.seed, s, ss + 1, t]"),
}
pat = re.compile(r"::(\S+) (PASSED|FAILED)")
def run(name, text):
    d = "/tmp/fc8r2m_" + name.split()[0]; shutil.rmtree(d, ignore_errors=True)
    shutil.copytree(BASE + "/src", d + "/src", ignore=shutil.ignore_patterns("__pycache__"))
    shutil.copy(BASE + "/tests/test_synthetic_source_seeds.py", d)
    open(d + "/src/emg_onset_lead/sources.py", "w").write(text)
    r = subprocess.run([PY, "-m", "pytest", "-v", "--tb=no", "-p", "no:cacheprovider", "test_synthetic_source_seeds.py"],
                       cwd=d, env=dict(os.environ, PYTHONPATH=d + "/src", PYTHONDONTWRITEBYTECODE="1"), capture_output=True, text=True)
    res = pat.findall(r.stdout); assert res, r.stdout + r.stderr
    f = [n for n, v in res if v == "FAILED"]
    return f"{name}: {len(f)}/{len(res)} fail: " + ", ".join(x.removeprefix('test_') for x in f)
src = open(BASE + "/src/emg_onset_lead/sources.py").read()
a, b = src.index(HEAD) + len(HEAD), src.index(TAIL)
JOBS = [("BASE unmutated", src)]
for name, body in M.items():
    JOBS.append((name, src[:a] + body.lstrip("\n") + "\n" + src[b:]))
# N9: in _trial, the angle uses a generator restarted from the trial's seed (needs the seed: pass via attribute)
t9 = src.replace("                    rng = np.random.default_rng(trial_seed)\n",
                 "                    rng = np.random.default_rng(trial_seed)\n                    self.__dict__['_ts'] = trial_seed\n")
t9 = t9.replace("angle = self._angle(ti, t_move, rng)", "angle = self._angle(ti, t_move, np.random.default_rng(self.__dict__['_ts']))")
assert t9.count("_ts") == 2; JOBS.append(("N9 angle noise restarts the trial stream", t9))
# N10: EMG noise drawn from the session generator (no stream reuse; structure change only, not a bug)
t10 = src.replace("yield self._trial(rng, s, ss, t, subj_off + sess_off, gain)", "self.__dict__['_rs'] = rng_s\n                    yield self._trial(rng, s, ss, t, subj_off + sess_off, gain)")
t10 = t10.replace("emg = amp * rng.normal(0, 1, te.size)", "emg = amp * self.__dict__['_rs'].normal(0, 1, te.size)")
assert t10.count("_rs") == 2; JOBS.append(("N10 EMG noise continues the session stream (independent draws; benign)", t10))
# N11: EMG noise from a generator restarted at the trial seed (reuses the jitter/onset words, offset 0)
t11 = src.replace("                    rng = np.random.default_rng(trial_seed)\n",
                  "                    rng = np.random.default_rng(trial_seed)\n                    self.__dict__['_ts'] = trial_seed\n")
t11 = t11.replace("emg = amp * rng.normal(0, 1, te.size)", "emg = amp * np.random.default_rng(self.__dict__['_ts']).normal(0, 1, te.size)")
assert t11.count("_ts") == 2; JOBS.append(("N11 EMG noise restarts the trial stream (reuses jitter/onset words)", t11))
# N12: angle noise from the trial stream restarted and advanced 2 words (= the EMG noise words, one-pass offset)
t12 = t11.replace("emg = amp * np.random.default_rng(self.__dict__['_ts']).normal(0, 1, te.size)", "emg = amp * rng.normal(0, 1, te.size)")
t12 = t12.replace("angle = self._angle(ti, t_move, rng)", "_r = np.random.default_rng(self.__dict__['_ts']); _r.bit_generator.advance(2)\n        angle = self._angle(ti, t_move, _r)")
assert t12.count("_ts") == 2; JOBS.append(("N12 angle noise reads the EMG-noise words (trial stream advanced 2)", t12))
# N14: gain reuses the session-offset word via a copied generator taken before the offset draw (no new generator made)
t14 = src.replace("                sess_off = rng_s.normal(0, self.session_sd_ms)\n                gain = rng_s.uniform(0.7, 1.3)",
                  "                import copy\n                _c = copy.deepcopy(rng_s)\n                sess_off = rng_s.normal(0, self.session_sd_ms)\n                gain = _c.uniform(0.7, 1.3)")
assert t14 != src; JOBS.append(("N14 gain reuses the session-offset word (deep-copied generator)", t14))

# --- round-2 probes ---
for nm, rt in (("P1 cross-seed stride 16 (no pair of STREAM_SEEDS differs by 16j, j<16; outside the list)", "[np.random.SeedSequence(self.seed + 16 * k) for k in range(self.n_subjects)]"),
               ("P2 seed reduced mod 10**7 (no two STREAM_SEEDS equal mod 1e7; outside the list)", "np.random.SeedSequence(self.seed % 10**7).spawn(self.n_subjects)"),
               ("P3 cross-seed stride 100 (outside the list)", "[np.random.SeedSequence(self.seed + 100 * k) for k in range(self.n_subjects)]")):
    JOBS.append((nm, src[:a] + tree(root=rt).lstrip("\n") + "\n" + src[b:]))
p4 = src.replace("emg = amp * rng.normal(0, 1, te.size)", "emg = amp * rng.standard_normal(te.size)")
assert p4 != src; JOBS.append(("P4 EMG noise via rng.standard_normal (identical values; benign; docstring says count test fails)", p4))
if __name__ == "__main__":
    from multiprocessing import Pool
    with Pool(2) as pool:
        for line in pool.starmap(run, JOBS):
            print(line, flush=True)
