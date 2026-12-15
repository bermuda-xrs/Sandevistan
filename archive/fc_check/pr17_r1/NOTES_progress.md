# PR17 r1 progress (00:50 KST 2 Dec)
- Head suite 311/7 (py3.13 167.7 s, py3.12 161.5 s); base 303/7. ruff clean both. CI 4/4 success (07:44-07:45 KST 1 Dec).
- FC independent 41-k sweep (fc/fc_pr17_sweep_out.txt): coarse 4/41 0.16094210; fine 5/41 same ks, max 0.16121149 @1.2257; |FC-author| <= 5.3e-9 ms all rows; no row fine<coarse; 4001%401=392 (not nested).
- t10 mutants (fc/fc_pr17_t10_mut_out.txt): 22 -> 20 survive; 2 baseline killed, each by one test; 3rd test kills none of 22.
- sd mutants (fc/fc_pr17_sd_mut_out.txt): 4/4 killed at head, 4/4 survive on base tests; 4 new tests pass unmutated.
- Author probes + mutants scripts rerun byte-identical (runs/author_*).
- Text/protected/scope: fc/fc_pr17_check_out.txt, fc/fc_pr17_consts_out.txt: all clean.
- Findings: "finer grid can only raise a maximum" MISLEADING nit; DIAG acceptance relayed UNVERIFIABLE info; 12 of 22 survivors named (nit).
- Pending: author --check (runs/author_check.*), started 00:04 KST.
- DONE 01:16 KST: verdict, sha256, room_post.md written; --check OK
