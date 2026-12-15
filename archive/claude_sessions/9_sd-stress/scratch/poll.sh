#!/bin/bash
P=$(pgrep -fo "sd_stress.py run"); [ -n "$P" ] && timeout 285 tail --pid=$P -f /dev/null
date +%T; tail -1 /workspace/claude_sessions/9_sd-stress/out/run.log; ls /workspace/claude_sessions/9_sd-stress/out/raw | grep -vc tmp
