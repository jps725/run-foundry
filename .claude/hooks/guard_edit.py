#!/usr/bin/env python3
"""PreToolUse on Edit and Write: keep signing files out, RunCore pure and the plan built from its tables."""
import json
import os
import re
import sys

ALLOWED_IN_CORE = {"Foundation", "FoundationEssentials"}


def block(message):
    print(message, file=sys.stderr)
    sys.exit(2)


try:
    data = json.load(sys.stdin)
except ValueError:
    block("Edit check could not read its input, so it stopped the edit.")

tool = data.get("tool_input") or {}
root = os.path.realpath(os.environ.get("CLAUDE_PROJECT_DIR") or data.get("cwd") or os.getcwd())
path = os.path.relpath(os.path.realpath(tool.get("file_path") or root), root).replace(os.sep, "/")
text = tool.get("content") or tool.get("new_string") or ""

if re.search(r"\.(p8|p12|cer|mobileprovision|provisionprofile)$", path, re.I):
    block("Signing files are made by Xcode and never written here.")
if path == "training/plan.json":
    block("plan.json is generated. Change the tables in scripts/training_plan.py, then run: python3 scripts/training_plan.py build")
if re.search(r"(^|/)Packages/RunCore/Sources/.*\.swift$", path):
    found = re.findall(r"^\s*(?:@\w+(?:\([^)]*\))?\s+)*(?:(?:public|internal|package|private|fileprivate)\s+)?import\s+(?:(?:struct|class|enum|protocol|func|typealias|let|var)\s+)?(\w+)", text, re.M)
    extra = sorted(set(found) - ALLOWED_IN_CORE)
    if extra:
        block("RunCore may only import Foundation, so its tests run anywhere. Put code that needs %s in Packages/RunPlatform." % ", ".join(extra))
sys.exit(0)
