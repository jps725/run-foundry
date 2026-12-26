#!/usr/bin/env python3
"""PreToolUse on Bash: stop a commit that holds signing files, secrets or exported runs."""
import json
import os
import re
import subprocess
import sys

BAD_NAMES = re.compile(r"(\.(p8|p12|cer|mobileprovision|provisionprofile|gpx|fit|pem)|(^|/)\.env(\..+)?|(^|/)Local\.xcconfig)$", re.I)
BAD_TEXT = [
    ("a private key", re.compile(r"-----BEGIN [A-Z ]*PRIVATE KEY-----")),
    ("an API token", re.compile(r"\b(ghp_[A-Za-z0-9]{30,}|github_pat_[A-Za-z0-9_]{30,}|sk-ant-[A-Za-z0-9-]{20,}|AKIA[0-9A-Z]{16})\b")),
    ("an Apple team ID (it belongs in Config/Local.xcconfig)", re.compile(r"DEVELOPMENT_TEAM\"?\s*[=:]\s*\"?[A-Z0-9]{10}\b")),
]


def block(message):
    print(message, file=sys.stderr)
    sys.exit(2)


def git(cwd, *args):
    out = subprocess.run(("git", "-C", cwd) + args, capture_output=True, text=True, errors="replace", timeout=10)
    return out.stdout if out.returncode == 0 else ""


try:
    data = json.load(sys.stdin)
except ValueError:
    block("Commit check could not read its input, so it stopped the command.")

command = (data.get("tool_input") or {}).get("command") or ""
if not re.search(r"\bgit\b(\s+-[cC]\s+\S+)*\s+commit\b", command):
    sys.exit(0)
if "--no-verify" in command:
    block("Do not skip commit checks.")
if re.search(r"\bgit\b(\s+-[cC]\s+\S+)*\s+(add|stage)\b", command):
    block("Stage and commit in two separate commands, so the secret check can see what is staged.")

cwd = data.get("cwd") or os.getcwd()
names = set(filter(None, (git(cwd, "diff", "--cached", "--name-only", "--diff-filter=d", "-z")
                          + git(cwd, "diff", "--name-only", "--diff-filter=d", "-z")).split("\0")))
bad = sorted(n for n in names if BAD_NAMES.search(n))
if bad:
    block("These files must not be committed: " + ", ".join(bad))

added = "\n".join(line[1:] for line in (git(cwd, "diff", "--cached", "-U0") + git(cwd, "diff", "-U0")).splitlines()
                  if line.startswith("+") and not line.startswith("+++"))
for label, pattern in BAD_TEXT:
    if pattern.search(added):
        block("The changes seem to hold %s. Remove it before committing." % label)
sys.exit(0)
