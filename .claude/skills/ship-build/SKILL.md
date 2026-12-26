---
name: ship-build
description: Prepares a build for the two runners or for friends, on a free or a paid Apple account. The owner does the upload.
disable-model-invocation: true
---

# Ship a build

1. Work tree clean, on `main`, `/check-all` passed, device checks confirmed for everything new.
2. `security-reviewer` answers "safe to go on?" with yes. `claude-security` can do a deeper scan before friends get it.
3. Raise `CURRENT_PROJECT_VERSION` in `Config/App.xcconfig`. A number is never used twice.
4. Write "What's new" in two or three plain sentences.

**Free account:** the owner installs from Xcode on each device. It stops opening after 7 days and must be installed again. At most 3 devices.

**Paid account:** the owner archives in Xcode and uploads. Do not upload for them. Partner and close friends can be internal testers (up to 100, each needs a role in the App Store Connect team). Other friends are external testers: the first build goes through Apple's review. A TestFlight build lasts 90 days, so note the end date in `docs/STATUS.md`.

**Before the first upload,** stop and confirm the bundle ID: it can never change after that.
