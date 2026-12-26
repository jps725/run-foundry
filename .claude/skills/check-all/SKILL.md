---
name: check-all
description: Runs every check this machine can run and reports passed, failed and skipped honestly. Use before saying work is finished and before a commit that ends a task.
---

# Check everything

1. Run `scripts/check.sh`. On a Mac it also runs the phone and Watch tests in the Simulator. If the named simulators are missing, list them with `xcrun simctl list devices available` and set `PHONE_SIM` and `WATCH_SIM`.
2. For a failure, read the first real error, not the last line. Fix the cause and run it again. Do not change a test to match wrong behaviour.
3. Look at screens that changed: render the preview or take a Simulator screenshot at the largest text size too.
4. Report three lists: passed, failed, skipped with the reason. Then name what only a device can confirm.

"It builds" is not "it works". A skipped check is not a passed one.
