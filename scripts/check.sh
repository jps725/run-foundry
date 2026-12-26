#!/bin/bash
# Run every check this machine can run. Usage: scripts/check.sh [core|apps|all]
# Exits with an error if a check fails. A check that cannot run here is reported as SKIPPED, never as passed.
set -uo pipefail
cd "$(dirname "$0")/.." || exit 1
what="${1:-all}"
failed=0
skipped=0
phone="${PHONE_SIM:-iPhone 17}"
watch="${WATCH_SIM:-Apple Watch SE 3 (44mm)}"

case "$what" in core|apps|all) ;; *) echo "Usage: scripts/check.sh [core|apps|all]"; exit 2 ;; esac

step() {
  local name="$1"; shift
  echo "== $name"
  if "$@"; then echo "PASSED: $name"; else echo "FAILED: $name"; failed=1; fi
}
skip() { echo "SKIPPED: $1 ($2)"; skipped=1; }

if [ "$what" != "apps" ]; then
  step "training plan" python3 scripts/training_plan.py check
  if [ ! -f Packages/RunCore/Package.swift ]; then skip "RunCore tests" "not created yet"
  elif ! command -v swift >/dev/null; then skip "RunCore tests" "no Swift on this machine"
  else step "RunCore tests" swift test --package-path Packages/RunCore; fi
fi

if [ "$what" != "core" ]; then
  if [ ! -d App.xcodeproj ]; then skip "app tests" "App.xcodeproj not created yet"
  elif ! command -v xcodebuild >/dev/null; then skip "app tests" "needs a Mac with Xcode"
  else
    step "Phone tests" xcodebuild test -quiet -project App.xcodeproj -scheme Phone \
      -destination "platform=iOS Simulator,name=$phone" CODE_SIGNING_ALLOWED=NO
    step "Watch tests" xcodebuild test -quiet -project App.xcodeproj -scheme Watch \
      -destination "platform=watchOS Simulator,name=$watch" CODE_SIGNING_ALLOWED=NO
  fi
fi

[ "$skipped" = 1 ] && echo "Some checks were skipped. Say so when reporting."
[ "$failed" = 0 ] && echo "No check failed." || echo "At least one check failed."
exit "$failed"
