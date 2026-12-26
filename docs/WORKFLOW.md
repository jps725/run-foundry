# How the team works

You talk to Claude in one chat. It leads and hands work to seven specialists.

| # | Stage | Who | Result | Goes on when |
| --: | :-- | :-- | :-- | :-- |
| 1 | Analysis | `product-analyst` | `spec.md` with criteria | each criterion can be answered yes or no |
| 2 | Design | `ux-designer` | screens, states, words | every state is described |
| 3 | Architecture | `architect` | technical section, `tasks.md`, ADRs | APIs checked in Apple's docs, files assigned |
| | **You approve** | you | | you say yes |
| 4 | Test first | `test-engineer` | failing tests, device script | tests fail for the right reason |
| 5 | Development | `swift-developer` | code, one task at a time | tests pass |
| 6 | Reviews, side by side | code review plugin, `security-reviewer`, `performance-reviewer`, `ux-designer` | findings | no "must fix" left |
| | **You test on devices** | you, with `/device-test` | results | device criteria confirmed |
| 7 | Close | the lead | status, decisions, merge offered | you merge |

Files are the handoff. An agent sees only what it is given, so everything that matters is in the spec folder: `spec.md`, `tasks.md`, `test-plan.md`.

## Commands you type
| Command | When |
| :-- | :-- |
| `/start-project` | once, to create the Xcode project |
| `/new-feature cue-lab` | for each feature in the plan |
| `/device-test cue-lab` | when something must be tried outdoors |
| `/check-all` | any time |
| `/ship-build` | to put a build on your devices or send it to friends |

For something small, just say it: "the countdown is too small on the Watch".

## What is automatic
- At the start of a session Claude sees `docs/STATUS.md` and this Mac's Xcode version.
- Signing files, secrets and exported runs cannot be committed. `RunCore` cannot import Apple frameworks.
- Swift files are formatted after each edit. The training plan is checked when its tables change.
- Claude asks you before it pushes, installs a tool, changes the bundle ID or touches the training limits.

## Keeping it affordable
All agents use Opus. To save usage, change `model: opus` to `model: sonnet` in `swift-developer` and `test-engineer` first; keep Opus for `architect`. Small fixes do not need `/new-feature`.
