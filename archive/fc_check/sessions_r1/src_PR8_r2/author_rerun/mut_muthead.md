# Mutation check of tests/test_synthetic_source_seeds.py (SYNTHETIC)

Unmutated: 11 of 11 pass.

| Mutant of sources.py | Failing tests |
|---|---|
| M0 seeding before #7 (session 0 reads the subject stream) | 5: variance_components_match_design, no_stream_overlaps_another_within_or_across_seeds[SyntheticSource], no_stream_overlaps_another_within_or_across_seeds[MinJerkSource], no_output_value_repeats[SyntheticSource], no_output_value_repeats[MinJerkSource] |
| M1 subject reads session 0's stream | 5: variance_components_match_design, no_stream_overlaps_another_within_or_across_seeds[SyntheticSource], no_stream_overlaps_another_within_or_across_seeds[MinJerkSource], no_output_value_repeats[SyntheticSource], no_output_value_repeats[MinJerkSource] |
| M2 trial list seed with a trailing zero | 4: no_stream_overlaps_another_within_or_across_seeds[SyntheticSource], no_stream_overlaps_another_within_or_across_seeds[MinJerkSource], no_output_value_repeats[SyntheticSource], no_output_value_repeats[MinJerkSource] |
| M3 subject tree rooted at seed + subject (cross-seed reuse) | 5: variance_components_match_design, no_stream_overlaps_another_within_or_across_seeds[SyntheticSource], no_stream_overlaps_another_within_or_across_seeds[MinJerkSource], no_output_value_repeats[SyntheticSource], no_output_value_repeats[MinJerkSource] |
| M4 trial streams shared across sessions | 6: gain_onset_and_noise_match_design[SyntheticSource], gain_onset_and_noise_match_design[MinJerkSource], no_stream_overlaps_another_within_or_across_seeds[SyntheticSource], no_stream_overlaps_another_within_or_across_seeds[MinJerkSource], no_output_value_repeats[SyntheticSource], no_output_value_repeats[MinJerkSource] |
| M5 session 0 reads the subject stream from its 2nd draw (one-draw offset) | 4: no_stream_overlaps_another_within_or_across_seeds[SyntheticSource], no_stream_overlaps_another_within_or_across_seeds[MinJerkSource], every_draw_comes_from_a_recorded_stream[SyntheticSource], every_draw_comes_from_a_recorded_stream[MinJerkSource] |
| M5b as M5, skipping with advance(1) instead of a draw | 2: no_stream_overlaps_another_within_or_across_seeds[SyntheticSource], no_stream_overlaps_another_within_or_across_seeds[MinJerkSource] |
| M6 trials 1-9 read trial 0's stream | 7: variance_components_match_design, gain_onset_and_noise_match_design[SyntheticSource], gain_onset_and_noise_match_design[MinJerkSource], no_stream_overlaps_another_within_or_across_seeds[SyntheticSource], no_stream_overlaps_another_within_or_across_seeds[MinJerkSource], no_output_value_repeats[SyntheticSource], no_output_value_repeats[MinJerkSource] |
| M7 trial t reads trial 0's stream from draw t (one-draw offsets) | 4: no_stream_overlaps_another_within_or_across_seeds[SyntheticSource], no_stream_overlaps_another_within_or_across_seeds[MinJerkSource], no_output_value_repeats[SyntheticSource], no_output_value_repeats[MinJerkSource] |
| M8 seed truncated to 32 bits (cross-seed reuse) | 2: no_stream_overlaps_another_within_or_across_seeds[SyntheticSource], no_stream_overlaps_another_within_or_across_seeds[MinJerkSource] |
| M9 gain drawn once per subject | 6: gain_onset_and_noise_match_design[SyntheticSource], gain_onset_and_noise_match_design[MinJerkSource], every_draw_comes_from_a_recorded_stream[SyntheticSource], every_draw_comes_from_a_recorded_stream[MinJerkSource], no_output_value_repeats[SyntheticSource], no_output_value_repeats[MinJerkSource] |
| M10 gain reads the session-offset stream again | 2: no_stream_overlaps_another_within_or_across_seeds[SyntheticSource], no_stream_overlaps_another_within_or_across_seeds[MinJerkSource] |
| M11 gain range 0.8-1.2 | 2: gain_onset_and_noise_match_design[SyntheticSource], gain_onset_and_noise_match_design[MinJerkSource] |
| M12 EMG noise the same in every trial | 6: gain_onset_and_noise_match_design[SyntheticSource], gain_onset_and_noise_match_design[MinJerkSource], no_stream_overlaps_another_within_or_across_seeds[SyntheticSource], no_stream_overlaps_another_within_or_across_seeds[MinJerkSource], no_output_value_repeats[SyntheticSource], no_output_value_repeats[MinJerkSource] |
| M13 angle noise reuses the EMG noise (copied generator) | 6: gain_onset_and_noise_match_design[SyntheticSource], gain_onset_and_noise_match_design[MinJerkSource], every_draw_comes_from_a_recorded_stream[SyntheticSource], every_draw_comes_from_a_recorded_stream[MinJerkSource], no_output_value_repeats[SyntheticSource], no_output_value_repeats[MinJerkSource] |
| M14 angle noise the same in every trial (critically damped only) | 3: gain_onset_and_noise_match_design[SyntheticSource], no_stream_overlaps_another_within_or_across_seeds[SyntheticSource], no_output_value_repeats[SyntheticSource] |
| M15 angle noise the same in every trial (minimum jerk only) | 3: gain_onset_and_noise_match_design[MinJerkSource], no_stream_overlaps_another_within_or_across_seeds[MinJerkSource], no_output_value_repeats[MinJerkSource] |
| M16 flat spawn: streams depend on the study size | 2: trials_do_not_depend_on_study_size[SyntheticSource], trials_do_not_depend_on_study_size[MinJerkSource] |
| M17 EMG noise SD 1.05 | 2: gain_onset_and_noise_match_design[SyntheticSource], gain_onset_and_noise_match_design[MinJerkSource] |
| M18 onset time ignores the seed (cross-seed reuse) | 6: gain_onset_and_noise_match_design[SyntheticSource], gain_onset_and_noise_match_design[MinJerkSource], no_stream_overlaps_another_within_or_across_seeds[SyntheticSource], no_stream_overlaps_another_within_or_across_seeds[MinJerkSource], no_output_value_repeats[SyntheticSource], no_output_value_repeats[MinJerkSource] |
| M19 subject tree rooted at seed + 8 x subject (cross-seed, stride 8) | 3: variance_components_match_design, no_stream_overlaps_another_within_or_across_seeds[SyntheticSource], no_stream_overlaps_another_within_or_across_seeds[MinJerkSource] |
| M20 subject tree rooted at seed + 64 x subject (cross-seed, stride 64) | 2: no_stream_overlaps_another_within_or_across_seeds[SyntheticSource], no_stream_overlaps_another_within_or_across_seeds[MinJerkSource] |
| M21 seed reduced modulo 10**6 (cross-seed) | 2: no_stream_overlaps_another_within_or_across_seeds[SyntheticSource], no_stream_overlaps_another_within_or_across_seeds[MinJerkSource] |

| Test | Mutants it fails for |
|---|---|
| test_variance_components_match_design | 5: M0, M1, M3, M6, M19 |
| test_gain_onset_and_noise_match_design[SyntheticSource] | 9: M4, M6, M9, M11, M12, M13, M14, M17, M18 |
| test_gain_onset_and_noise_match_design[MinJerkSource] | 9: M4, M6, M9, M11, M12, M13, M15, M17, M18 |
| test_no_stream_overlaps_another_within_or_across_seeds[SyntheticSource] | 17: M0, M1, M2, M3, M4, M5, M5b, M6, M7, M8, M10, M12, M14, M18, M19, M20, M21 |
| test_no_stream_overlaps_another_within_or_across_seeds[MinJerkSource] | 17: M0, M1, M2, M3, M4, M5, M5b, M6, M7, M8, M10, M12, M15, M18, M19, M20, M21 |
| test_every_draw_comes_from_a_recorded_stream[SyntheticSource] | 3: M5, M9, M13 |
| test_every_draw_comes_from_a_recorded_stream[MinJerkSource] | 3: M5, M9, M13 |
| test_no_output_value_repeats[SyntheticSource] | 12: M0, M1, M2, M3, M4, M6, M7, M9, M12, M13, M14, M18 |
| test_no_output_value_repeats[MinJerkSource] | 12: M0, M1, M2, M3, M4, M6, M7, M9, M12, M13, M15, M18 |
| test_trials_do_not_depend_on_study_size[SyntheticSource] | 1: M16 |
| test_trials_do_not_depend_on_study_size[MinJerkSource] | 1: M16 |

Mutants that get through: none. Tests that never fail: none.
