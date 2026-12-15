# Mutation check of tests/test_synthetic_source_seeds.py (SYNTHETIC)

Unmutated: 9 of 9 pass.

| Mutant of sources.py | Failing tests |
|---|---|
| M0 seeding before #7 (session 0 reads the subject stream) | 6: variance_components_match_design, no_stream_is_used_twice[0], no_stream_is_used_twice[1], no_stream_is_used_twice[7], no_stream_is_used_twice[4294967295], no_stream_is_used_twice[1099511627776] |
| M1 subject reads session 0's stream | 6: variance_components_match_design, no_stream_is_used_twice[0], no_stream_is_used_twice[1], no_stream_is_used_twice[7], no_stream_is_used_twice[4294967295], no_stream_is_used_twice[1099511627776] |
| M2 trial list seed with a trailing zero | 4: no_stream_is_used_twice[0], no_stream_is_used_twice[1], no_stream_is_used_twice[7], no_stream_is_used_twice[4294967295] |
| M3 subject tree rooted at seed + subject (cross-seed reuse) | 1: variance_components_match_design |
| M4 trial streams shared across sessions | 5: no_stream_is_used_twice[0], no_stream_is_used_twice[1], no_stream_is_used_twice[7], no_stream_is_used_twice[4294967295], no_stream_is_used_twice[1099511627776] |
| M5 session 0 reads the subject stream from its 2nd draw (one-draw offset) | 0:  |
| M5b as M5, skipping with advance(1) instead of a draw | 0:  |
| M6 trials 1-9 read trial 0's stream | 6: variance_components_match_design, no_stream_is_used_twice[0], no_stream_is_used_twice[1], no_stream_is_used_twice[7], no_stream_is_used_twice[4294967295], no_stream_is_used_twice[1099511627776] |
| M7 trial t reads trial 0's stream from draw t (one-draw offsets) | 5: no_stream_is_used_twice[0], no_stream_is_used_twice[1], no_stream_is_used_twice[7], no_stream_is_used_twice[4294967295], no_stream_is_used_twice[1099511627776] |
| M8 seed truncated to 32 bits (cross-seed reuse) | 0:  |
| M9 gain drawn once per subject | 0:  |
| M10 gain reads the session-offset stream again | 0:  |
| M11 gain range 0.8-1.2 | 0:  |
| M12 EMG noise the same in every trial | 0:  |
| M13 angle noise reuses the EMG noise (copied generator) | 0:  |
| M14 angle noise the same in every trial (critically damped only) | 0:  |
| M15 angle noise the same in every trial (minimum jerk only) | 0:  |
| M16 flat spawn: streams depend on the study size | 1: trials_do_not_depend_on_study_size |
| M17 EMG noise SD 1.05 | 0:  |
| M18 onset time ignores the seed (cross-seed reuse) | 0:  |
| M19 subject tree rooted at seed + 8 x subject (cross-seed, stride 8) | 1: variance_components_match_design |
| M20 subject tree rooted at seed + 64 x subject (cross-seed, stride 64) | 0:  |
| M21 seed reduced modulo 10**6 (cross-seed) | 0:  |

| Test | Mutants it fails for |
|---|---|
| test_variance_components_match_design | 5: M0, M1, M3, M6, M19 |
| test_no_stream_is_used_twice[0] | 6: M0, M1, M2, M4, M6, M7 |
| test_no_stream_is_used_twice[1] | 6: M0, M1, M2, M4, M6, M7 |
| test_no_stream_is_used_twice[7] | 6: M0, M1, M2, M4, M6, M7 |
| test_no_stream_is_used_twice[4294967295] | 6: M0, M1, M2, M4, M6, M7 |
| test_no_stream_is_used_twice[1099511627776] | 5: M0, M1, M4, M6, M7 |
| test_legacy_seeding_fails_these_checks | 0:  |
| test_numpy_pads_short_seed_lists_with_zeros | 0:  |
| test_trials_do_not_depend_on_study_size | 1: M16 |

Mutants that get through: ['M5 session 0 reads the subject stream from its 2nd draw (one-draw offset)', 'M5b as M5, skipping with advance(1) instead of a draw', 'M8 seed truncated to 32 bits (cross-seed reuse)', 'M9 gain drawn once per subject', 'M10 gain reads the session-offset stream again', 'M11 gain range 0.8-1.2', 'M12 EMG noise the same in every trial', 'M13 angle noise reuses the EMG noise (copied generator)', 'M14 angle noise the same in every trial (critically damped only)', 'M15 angle noise the same in every trial (minimum jerk only)', 'M17 EMG noise SD 1.05', 'M18 onset time ignores the seed (cross-seed reuse)', 'M20 subject tree rooted at seed + 64 x subject (cross-seed, stride 64)', 'M21 seed reduced modulo 10**6 (cross-seed)']. Tests that never fail: ['test_legacy_seeding_fails_these_checks', 'test_numpy_pads_short_seed_lists_with_zeros'].
