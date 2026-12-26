#!/usr/bin/env python3
"""PostToolUse on Edit and Write: format Swift, and check the training plan when it changes."""
import json
import os
import shutil
import subprocess
import sys

try:
    data = json.load(sys.stdin)
except ValueError:
    sys.exit(0)

root = os.environ.get("CLAUDE_PROJECT_DIR") or data.get("cwd") or os.getcwd()
path = (data.get("tool_input") or {}).get("file_path") or ""


def run(*cmd):
    try:
        return subprocess.run(cmd, cwd=root, capture_output=True, text=True, timeout=45)
    except (OSError, subprocess.TimeoutExpired):
        return None


if path.endswith(".swift") and os.path.isfile(path) and shutil.which("swift"):
    result = run("swift", "format", "format", "--in-place", path)
    if result is not None and result.returncode != 0 and "error:" in result.stderr:
        print("swift format could not read this file, so it probably does not compile:\n" + result.stderr[:1500], file=sys.stderr)
        sys.exit(2)
elif path.endswith("scripts/training_plan.py"):
    result = run("python3", "scripts/training_plan.py", "check")
    if result is not None and result.returncode != 0:
        print((result.stderr or result.stdout)[:1500], file=sys.stderr)
        sys.exit(2)
sys.exit(0)
