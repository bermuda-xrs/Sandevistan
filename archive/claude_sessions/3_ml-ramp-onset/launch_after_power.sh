#!/bin/bash
until grep -q ALLDONE /workspace/powersim/fix/run_fix.log; do sleep 30; done
cd /workspace/sv-s3 && exec /home/box/.local/lib/node_modules/@anthropic-ai/claude-code/node_modules/@anthropic-ai/claude-code-linux-x64/claude -p --session-id 44646826-ed71-42e9-b826-94f41f0ada5a --model opus --effort high --permission-mode bypassPermissions --output-format json "Follow /workspace/claude_sessions/3_ml-ramp-onset/TASK.md exactly." > /workspace/claude_sessions/3_ml-ramp-onset/claude.json 2>&1
