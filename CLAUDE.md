# Project guide for Claude

A run-walk training app for iPhone and Apple Watch, built for two runners going from Couch to 5K to 10K to a half marathon. It schedules, guides, tracks and logs runs. It is for personal use first and may be shared with friends later.

**The must-have:** every change of pace is heard outdoors, over music or a podcast, with the phone locked. If a choice trades this against anything else, this wins. Read the `interval-cues` skill before touching audio, haptics, background modes or the session clock.

## Where things are
- `docs/PLAN.md`: what we build, in which order, and what is still undecided
- `docs/STATUS.md`: where we are now. Update it at the end of every piece of work
- `docs/WORKFLOW.md`: stages, handoffs and gates
- `docs/cue-lab.md`: the audio proof and its results table
- `docs/training-plan.md`: training rules and sources. `training/plan.json` is the plan itself
- `docs/adr/`: decisions already made. `docs/specs/`: one folder per feature
- `Config/App.xcconfig`: the only place for the app's name and bundle ID (see `docs/adr/0004-name.md`)

## Shape of the code (created in milestones 0 and 1)
- `Packages/RunCore`: pure Swift. Plan, schedule, session timeline, cue decisions, progress rules, messages between devices. Imports only `Foundation`, so its tests also run on Linux
- `Packages/RunPlatform`: the only code that touches Apple frameworks for audio, HealthKit, location, storage and Watch connectivity, each behind a protocol
- `Apps/Phone` and `Apps/Watch`: SwiftUI screens. No business rules here
- `App.xcodeproj`, with schemes `Phone` and `Watch`. The project name is neutral on purpose

## Foundation
Swift 6 with strict concurrency, SwiftUI, SwiftData, Swift Testing. Minimum iOS 26 and watchOS 26. Xcode 27.2 or later on macOS Tahoe 26.6 or later. No server, no accounts, no analytics, no third-party runtime packages. A new dependency needs an ADR and the owner's yes.

## Commands
- `scripts/check.sh`: everything that can run on this machine. `scripts/check.sh core` is the quick one
- `python3 scripts/training_plan.py check|table|build|dates 2028-04-02`

## Team
You, the main session, are the lead. You talk to the owner, keep `docs/STATUS.md`, split work and hand it out. Agents do the work:

| Agent | Stage | Writes |
| :-- | :-- | :-- |
| `product-analyst` | analysis | specs, training rules |
| `ux-designer` | design | design section of a spec, copy |
| `architect` | architecture | technical section of a spec, ADRs, task list |
| `test-engineer` | test | tests and test scripts |
| `swift-developer` | development | app code |
| `security-reviewer` | security and privacy | nothing, reports only |
| `performance-reviewer` | speed, battery, cue timing | nothing, reports only |

Run features with `/new-feature`. Small fixes: `test-engineer` writes the failing test, `swift-developer` fixes it, then `/check-all`. Give an agent the spec path, the task number and the files it may touch, never "read everything". Only one agent edits a given file at a time. Our own flow comes first here: when `/new-feature` runs, do not also start the planning or build flow of superpowers or feature-dev. Their debugging and review skills are welcome. For general code review use the `pr-review-toolkit` or `/code-review`, not another agent of ours.

## Rules
1. **Look it up.** Apple's APIs changed a lot in iOS 26 and 27. Check Apple's documentation before using an API, and link the page in the spec or ADR. Add `.md` to a `developer.apple.com/documentation/...` address to get plain text.
2. **Tests first** in `RunCore`. A rule without a test does not exist.
3. **Time comes from dates.** A session is a start date, a list of steps and a list of pauses. Work out the current step from the clock on every tick. Never count ticks.
4. **Say what was checked and where.** Three levels: tested in code, seen in the Simulator, confirmed on a device by the owner. Only the owner can confirm the third. Sound, haptics, lock-screen behaviour, GPS and Watch transfers always need it.
5. **Plain words** in the app and in reports. Two people who have never run should understand every screen.
6. **Health claims:** the app gives general training information, not medical advice. Do not change `training/plan.json` limits without the owner's yes.
7. **This repo is public.** Never write names, real races, places, routes, health values, device owners, account or billing details, team IDs or signing files into files, commits, branches or pull requests. Tests use made-up values. Test results name "runner 1" and "runner 2".

## Ask the owner first
Anything that costs money, uploads a build, adds a dependency, permission or entitlement, changes the bundle ID, changes a training limit, sends data off the device, or pushes to `main`.
