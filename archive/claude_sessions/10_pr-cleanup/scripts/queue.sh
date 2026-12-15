#!/bin/bash
# second job slot: starts after the mutation check ends (2 processes at most)
cd /workspace/claude_sessions/10_pr-cleanup
while pgrep -f scripts/mutate_synthetic_source.py >/dev/null; do sleep 3; done
P=/tmp/venv-ci-3.12/bin/python
$P /workspace/sv-s5/scripts/refine_wait_sd.py --out out/refine_wait_sd.md > out/refine_wait_sd.log 2>&1
for t in 31bf3c4 afafe8b; do $P -I scripts/snr_gap_same_seeds.py /workspace/claude_sessions/10_pr-cleanup/trees/$t > out/snr_gap_$t.txt 2>&1; done
(cd /workspace/claude_sessions/6_latency-budget && python3 -E -P t10_protocol.py out > /workspace/claude_sessions/10_pr-cleanup/out/t10_protocol_run.log 2>&1)
echo done > out/queue_done.txt
