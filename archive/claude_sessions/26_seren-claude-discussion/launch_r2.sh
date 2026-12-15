#!/bin/bash
cd /workspace/claude_sessions/26_seren-claude-discussion
date +"%Y-%m-%d %H:%M:%S %Z" > R2_launch_time.txt
date +%s > R2_launch_epoch.txt
CLAUDE_CODE_PRINT_BG_WAIT_CEILING_MS=0 /home/box/.local/bin/claude -p "$(cat R2_PROMPT.md)" --resume e2ca6f5e-41fb-4588-ab04-40fe210c2977 --model claude-opus-5-5 --effort medium --restricted --strict-mcp-config --tools "Read,Grep,Glob" --permission-mode plan --add-dir /workspace --output-format json > R2_claude.json 2> R2_claude.err < /dev/null
echo "exit $?" > R2_claude.exit
date +%s > R2_end_epoch.txt
date +"%Y-%m-%d %H:%M:%S %Z" > R2_end_time.txt
