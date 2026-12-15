COMMON RULES (Sandevistan, repo bermuda-xrs/Sandevistan, default branch main @ afafe8b):
- Do NOT change protected values (68.67 ms gate, proportional mode, 30 ms hold, 6 ms margin, 10% miss cap, 1.0 s/12-SD baseline, 2000/150 Hz defaults, 16x3 PLANNED_SHAPE). Label every simulated number SYNTHETIC.
- Every number in a report/doc must come from code you ran (cite script + output file); every external claim needs a citation; never invent sources. Label anything unsourced as ASSUMPTION.
- NEVER MERGE. NEVER force-push (no rebase of pushed branches). Do not touch figshare. Do not read ~/.claude.json or ~/.claude/.credentials.json.
- GITHUB_TOKEN is in the environment: NEVER print/echo/log it. Push with:
  H="Authorization: Basic $(printf "x-access-token:%s" "$GITHUB_TOKEN" | base64 -w0)"; git -c credential.helper= -c "http.extraheader=$H" push origin <local>:<remote>
  PRs via GitHub REST API (curl -H "Authorization: Bearer $GITHUB_TOKEN" ...), CI via the checks API.
- No shell call over 5 minutes: background long jobs with setsid nohup and poll.
- The box can be replaced: folders named out, dist, build, target, coverage, .cache and /tmp are WIPED then. Keep results in folders with other names (e.g. results/, raw-data/). /tmp/venv-ci-3.12 is gone: make a venv at /workspace/venvs/py312 (or reuse if present; another session may be creating it, use flock /workspace/venvs/.lock).
- Several sessions run in parallel on 8 cores: be reasonable with processes.
- Check the dead-end log /workspace/exo-failures.md before trying any new approach; don't retry anything listed there.
- STANDING RULE: if something is hard, multi-round, or a big bottleneck, STOP: write BLOCKED.md (what, why, options, cost) and DONE.txt first line "PAUSED <reason>", then end.
- Finish: REPORT.md (PR URLs, head SHAs, CI check names+results, every number with source, assumptions, open items) and DONE.txt (first line DONE, then a 5-line summary).
