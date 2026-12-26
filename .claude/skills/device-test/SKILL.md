---
name: device-test
description: Guides the owner through checks on real iPhones and Watches and records the results. Use for the Cue Lab and for the device criteria of a feature.
argument-hint: "[cue-lab or feature name]"
disable-model-invocation: true
---

# Device test: $ARGUMENTS

1. Find the script: `docs/cue-lab.md` for the Cue Lab, otherwise `docs/specs/*/test-plan.md`.
2. Ask for the device facts once: phone and Watch models, system versions, headphones, build number.
3. Build and install with the owner. With a free Apple account the installed app stops opening after 7 days: say when that is.
4. Give one test at a time, short enough to read outdoors: set up, do, what counts as a pass. Ask for the answer before giving the next.
5. Write down exactly what the owner said, with the date and "runner 1" or "runner 2". This repo is public: no names, places or routes. Pass, fail or unsure. Unsure is not a pass. Do not fill in a row nobody ran.
6. A fail becomes a task with a test. A fail in the Cue Lab stops other work until the design is settled.
7. Finish with what is proven, what failed, what is still open, and update `docs/STATUS.md`.
