"""FC mutation tests for PR #7's tests/test_synthetic_source_seeds.py. Each mutant replaces the body of
SyntheticSource.__iter__ in a scratch copy of 524059c and runs the 9 new tests. SYNTHETIC ONLY."""
import os, re, shutil, subprocess, sys
ROOT = os.path.dirname(os.path.abspath(__file__)) + "/src_PR67"
BASE = ROOT + "/wt_pr7"; PY = ROOT + "/venv312/bin/python"
HEAD = "    def __iter__(self) -> Iterator[Trial]:\n"
TAIL = "    def _trial(self, rng, s, ss, t, offset_ms, gain) -> Trial:\n"
I = " " * 8
M = {
 "M0_old_list_seeding (504c035)": """
        for s in range(self.n_subjects):
            subj_off = np.random.default_rng([self.seed, s]).normal(0, self.subject_sd_ms)
            for ss in range(self.n_sessions):
                rng_s = np.random.default_rng([self.seed, s, ss])
                sess_off = rng_s.normal(0, self.session_sd_ms)
                gain = rng_s.uniform(0.7, 1.3)
                for t in range(self.n_trials):
                    rng = np.random.default_rng([self.seed, s, ss, t + 1])
                    yield self._trial(rng, s, ss, t, subj_off + sess_off, gain)
""",
 "M1_tree_subject_reuses_session0_stream": """
        for s, subject in enumerate(np.random.SeedSequence(self.seed).spawn(self.n_subjects)):
            subj_seed, *session_nodes = subject.spawn(1 + self.n_sessions)
            s0 = session_nodes[0].spawn(1)[0]
            subj_off = np.random.default_rng(np.random.SeedSequence(self.seed, spawn_key=s0.spawn_key)).normal(0, self.subject_sd_ms)
            for ss, session in enumerate(session_nodes):
                sess_seed, *trial_seeds = np.random.SeedSequence(self.seed, spawn_key=session.spawn_key).spawn(1 + self.n_trials)
                rng_s = np.random.default_rng(sess_seed)
                sess_off = rng_s.normal(0, self.session_sd_ms)
                gain = rng_s.uniform(0.7, 1.3)
                for t, trial_seed in enumerate(trial_seeds):
                    yield self._trial(np.random.default_rng(trial_seed), s, ss, t, subj_off + sess_off, gain)
""",
 "M2_trial_list_trailing_zero ([seed,s,ss,t] == padded [seed,s,ss])": """
        for s in range(self.n_subjects):
            subj_off = np.random.default_rng([self.seed, s, 99]).normal(0, self.subject_sd_ms)
            for ss in range(self.n_sessions):
                rng_s = np.random.default_rng([self.seed, s, ss])
                sess_off = rng_s.normal(0, self.session_sd_ms)
                gain = rng_s.uniform(0.7, 1.3)
                for t in range(self.n_trials):
                    rng = np.random.default_rng([self.seed, s, ss, t])
                    yield self._trial(rng, s, ss, t, subj_off + sess_off, gain)
""",
 "M3_cross_seed_overlap (subject tree rooted at seed+s)": """
        for s in range(self.n_subjects):
            subject = np.random.SeedSequence(self.seed + s)
            subj_seed, *session_nodes = subject.spawn(1 + self.n_sessions)
            subj_off = np.random.default_rng(subj_seed).normal(0, self.subject_sd_ms)
            for ss, session in enumerate(session_nodes):
                sess_seed, *trial_seeds = session.spawn(1 + self.n_trials)
                rng_s = np.random.default_rng(sess_seed)
                sess_off = rng_s.normal(0, self.session_sd_ms)
                gain = rng_s.uniform(0.7, 1.3)
                for t, trial_seed in enumerate(trial_seeds):
                    yield self._trial(np.random.default_rng(trial_seed), s, ss, t, subj_off + sess_off, gain)
""",
 "M4_trial_streams_shared_across_sessions": """
        for s, subject in enumerate(np.random.SeedSequence(self.seed).spawn(self.n_subjects)):
            subj_seed, *nodes = subject.spawn(1 + self.n_sessions + self.n_trials)
            session_nodes, trial_seeds = nodes[:self.n_sessions], nodes[self.n_sessions:]
            subj_off = np.random.default_rng(subj_seed).normal(0, self.subject_sd_ms)
            for ss, session in enumerate(session_nodes):
                rng_s = np.random.default_rng(session)
                sess_off = rng_s.normal(0, self.session_sd_ms)
                gain = rng_s.uniform(0.7, 1.3)
                for t, trial_seed in enumerate(trial_seeds):
                    yield self._trial(np.random.default_rng(trial_seed), s, ss, t, subj_off + sess_off, gain)
""",
 "M5_session_offset_from_subject_stream_2nd_draw (one rng, no reseed)": """
        for s, subject in enumerate(np.random.SeedSequence(self.seed).spawn(self.n_subjects)):
            subj_seed, *session_nodes = subject.spawn(1 + self.n_sessions)
            r = np.random.default_rng(subj_seed)
            subj_off = r.normal(0, self.subject_sd_ms)
            for ss, session in enumerate(session_nodes):
                sess_seed, *trial_seeds = session.spawn(1 + self.n_trials)
                rng_s = np.random.default_rng(subj_seed) if ss == 0 else np.random.default_rng(sess_seed)
                if ss == 0:
                    rng_s.normal()
                sess_off = rng_s.normal(0, self.session_sd_ms)
                gain = rng_s.uniform(0.7, 1.3)
                for t, trial_seed in enumerate(trial_seeds):
                    yield self._trial(np.random.default_rng(trial_seed), s, ss, t, subj_off + sess_off, gain)
""",
 "M6_trials_1..9_reuse_trial0_stream": """
        for s, subject in enumerate(np.random.SeedSequence(self.seed).spawn(self.n_subjects)):
            subj_seed, *session_nodes = subject.spawn(1 + self.n_sessions)
            subj_off = np.random.default_rng(subj_seed).normal(0, self.subject_sd_ms)
            for ss, session in enumerate(session_nodes):
                sess_seed, *trial_seeds = session.spawn(1 + self.n_trials)
                rng_s = np.random.default_rng(sess_seed)
                sess_off = rng_s.normal(0, self.session_sd_ms)
                gain = rng_s.uniform(0.7, 1.3)
                for t, trial_seed in enumerate(trial_seeds):
                    rng = np.random.default_rng(trial_seed) if t == 0 else np.random.default_rng(trial_seeds[0])
                    yield self._trial(rng, s, ss, t, subj_off + sess_off, gain)
""",
}
pat = re.compile(r"(\d+) (passed|failed|xfailed|error)")
for name, body in M.items():
    d = f"/tmp/fc_mut_{name.split('_')[0]}"; shutil.rmtree(d, ignore_errors=True)
    shutil.copytree(BASE + "/src", d + "/src"); shutil.copytree(BASE + "/tests", d + "/tests")
    p = d + "/src/emg_onset_lead/sources.py"; t = open(p).read()
    a, b = t.index(HEAD) + len(HEAD), t.index(TAIL)
    open(p, "w").write(t[:a] + body.lstrip("\n") + "\n" + t[b:])
    r = subprocess.run([PY, "-m", "pytest", "-q", "-p", "no:cacheprovider", "tests/test_synthetic_source_seeds.py", "-rf", "--tb=line"],
                       cwd=d, env=dict(os.environ, PYTHONPATH=d + "/src"), capture_output=True, text=True)
    fails = [l.split("::")[1].split(" ")[0] for l in r.stdout.splitlines() if l.startswith("FAILED")]
    print(f"{name}: {dict((k, v) for v, k in pat.findall(r.stdout.splitlines()[-1]))} failed={fails}")
