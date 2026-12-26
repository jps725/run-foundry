---
name: start-project
description: Milestone 0. Walks the owner through creating the Xcode project and packages, then checks that both apps build, test and install.
disable-model-invocation: true
---

# Start the project

Work through these with the owner, one at a time. Skip what is already done. Update `docs/STATUS.md` at the end.

1. **Mac:** `sw_vers`, `xcodebuild -version`, `xcodebuild -showsdks`. Needs macOS Tahoe 26.6 and Xcode 27.2 or later with the iOS and watchOS platforms. If a platform is missing, the owner runs `xcodebuild -downloadPlatform watchOS` (large download).
2. **Decisions:** go through "Decisions for you" in `docs/PLAN.md`. The bundle ID must be settled now (`docs/adr/0004-name.md`). Write answers into the plan.
3. **Core package:** have `test-engineer`, then `swift-developer`, create `Packages/RunCore` with one type that reads `training/plan.json` and a test that every week loads. Run `scripts/check.sh core`.
4. **Xcode project:** the owner creates it in Xcode, because signing belongs to them: New Project, watchOS, App, "Watch App with New Companion iOS App", product name `App`, SwiftUI, Swift Testing, saved in the repo root. Then set the project format to JSON in the File inspector, rename the targets and schemes to `Phone` and `Watch`, move sources to `Apps/`, and use `Config/App.xcconfig` for both targets. Do the edits you can and give exact clicks for the rest.
5. **Settings from the xcconfig:** display name, bundle IDs, versions. The Watch app's ID is the phone app's plus `.watchkitapp`. Team ID goes in `Config/Local.xcconfig`, which the owner writes.
6. **Checks:** `scripts/check.sh`. Both test suites must run.
7. **Devices:** the owner turns on Developer Mode on phone and Watch and runs both apps from Xcode. Confirm both open.
8. **First commit** on a branch, after the owner has looked at it.

Next: `/new-feature cue-lab`. Nothing else is built before that is decided.
