#!/usr/bin/env python3
import json
import subprocess
import sys
from pathlib import Path

data = json.load(sys.stdin)  # Claude Code sends event details as JSON on stdin

event = data.get("hook_event_name")
if event == "PostToolUse":
    tool = data.get("tool_name")
    file_path = data.get("tool_input", {}).get("file_path")
    # e.g. run a formatter, log the change, run tests on file_path...
    log_file = Path(__file__).resolve().parents[1] / "tmp" / "claude_hook.log"  # .claude/tmp/
    with open(log_file, "a") as f:
        f.write(f"{tool} -> {file_path}\n")
elif event == "Stop":
    # Claude finished responding: play a sound.
    # play_sound.py lives in the project root: hooks/ -> .claude/ -> hook-setup/
    play_sound = Path(__file__).resolve().parents[2] / "play_sound.py"
    subprocess.run([sys.executable, str(play_sound)], check=False)

sys.exit(0)  # 0 = success, carry on normally