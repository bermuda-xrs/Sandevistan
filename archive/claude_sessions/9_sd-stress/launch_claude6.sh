#!/bin/bash
set -euo pipefail
D=/workspace/claude_sessions/9_sd-stress
cd "$D"
if pgrep -af e2a1c384-ae57-4fc2-8061-90646385e787 >/dev/null; then
  echo "ALREADY_ALIVE"
  pgrep -af e2a1c384-ae57-4fc2-8061-90646385e787 || true
  exit 1
fi
echo "NO_PROC_CONFIRMED"
CLAUDE=/home/box/.local/lib/node_modules/@anthropic-ai/claude-code/node_modules/@anthropic-ai/claude-code-linux-x64/claude
PROMPT=$(cat "$D/resume_prompt6.txt")
export CLAUDE_CODE_PRINT_BG_WAIT_CEILING_MS=0
setsid nohup "$CLAUDE" -p "$PROMPT" --resume e2a1c384-ae57-4fc2-8061-90646385e787 --model claude-sonnet-5-5 --effort high --permission-mode bypassPermissions --output-format json > "$D/claude6.json" 2> "$D/claude6.err" < /dev/null &
echo "LAUNCHED pid $!"
disown || true
sleep 3
echo "======= pgrep ======="
pgrep -af e2a1c384 || echo "NOT_YET_VISIBLE"
echo "======= outputs ======="
ls -l --time-style=long-iso "$D/claude6.json" "$D/claude6.err"
echo "======= err (if any) ======="
cat "$D/claude6.err" || true

