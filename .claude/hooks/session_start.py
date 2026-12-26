#!/usr/bin/env python3
"""SessionStart: tell Claude where the project stands and what this machine can do."""
import os
import shutil
import subprocess
import sys

root = os.environ.get("CLAUDE_PROJECT_DIR") or os.getcwd()


def first_line(*cmd):
    try:
        out = subprocess.run(cmd, capture_output=True, text=True, timeout=5)
        return out.stdout.strip().splitlines()[0] if out.returncode == 0 and out.stdout.strip() else None
    except (OSError, subprocess.TimeoutExpired):
        return None


try:
    with open(os.path.join(root, "docs", "STATUS.md"), encoding="utf-8") as f:
        print("".join(f.readlines()[:60]))
except OSError:
    print("docs/STATUS.md is missing: create it before starting work.")

if sys.platform == "darwin":
    macos, xcode = first_line("sw_vers", "-productVersion"), first_line("xcodebuild", "-version")
    print("This Mac: macOS %s, %s." % (macos or "unknown", xcode or "Xcode not found or not selected"))
else:
    swift = "has Swift: `scripts/check.sh core` works" if shutil.which("swift") else "has no Swift: only the plan check runs"
    print("Not a Mac. App and Simulator tests cannot run here. This machine %s." % swift)

try:
    with open(os.path.join(root, "Config", "App.xcconfig"), encoding="utf-8") as f:
        if "com.example." in f.read():
            print("The bundle ID is still the placeholder. Settle it with the owner before the first install (docs/adr/0004-name.md).")
except OSError:
    pass
