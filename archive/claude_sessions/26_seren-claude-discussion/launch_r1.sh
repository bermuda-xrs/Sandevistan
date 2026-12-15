#!/bin/bash
cd /workspace/claude_sessions/26_seren-claude-discussion
date +"%Y-%m-%d %H:%M:%S %Z" > R1_launch_time.txt
date +%s > R1_launch_epoch.txt
CLAUDE_CODE_PRINT_BG_WAIT_CEILING_MS=0 /home/box/.local/bin/claude -p "$(cat R1_PROMPT.md)" --model claude-opus-5-5 --effort medium --restricted --strict-mcp-config --tools "Read,Grep,Glob" --permission-mode plan --add-dir /workspace --output-format json > R1_claude.json 2> R1_claude.err < /dev/null
echo "exit $?" > R1_claude.exit
date +%s > R1_end_epoch.txt
date +"%Y-%m-%d %H:%M:%S %Z" > R1_end_time.txt
