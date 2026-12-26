# App plan

Facts were looked up on 26 December 2026 and are linked where they stand. "I expect" and "probably" mark what is still a guess.

## In short
A native iPhone and Apple Watch app that knows this week's three runs, talks you through each one over your music, and keeps a log. Everything stays on your own devices. The first thing we build is a small sound test, because the whole app depends on it.

## Foundation
**Swift and SwiftUI, for iOS 26 and watchOS 26 or later, built with Xcode 27.2 or later.**

- The Watch app has to be Swift anyway, and the hard parts (sound over music, staying alive while locked, workouts) are Apple features. One language for both halves is simpler than a cross-platform app with a Swift Watch part added on.
- iOS 26 is the first version where an iPhone can run a [live workout session](https://developer.apple.com/documentation/healthkit/hkliveworkoutbuilder) by itself.
- watchOS 26 keeps older Watches in: [watchOS 27 dropped](https://www.macrumors.com/2026/06/08/watchos-27-drops-support-for-apple-watch-series-9-ultra-se-2/) Series 8 and older, SE 2 and the first Ultra.
- No server, no login, no outside code in the app.
- The rules (plan, timer, cues, progress) sit in a package without Apple parts, so most tests also run on free Linux machines.

Working rules from the start: time comes from the clock and never from counting, music is lowered and not mixed over, and only a person with a phone in hand can confirm sound.

## How the cues work
Rising tone and "Run, three minutes". Falling tone and "Walk, ninety seconds". Three beeps lead up to each change. The Watch taps your wrist at the same moment.

**What Apple does not allow, and what we do instead**
| Not possible | Instead |
| :-- | :-- |
| An app cannot raise the volume | Cues are made as loud as a file can be, the music drops under them, and a sound check before the run warns when the volume is low |
| Music cannot be fully stopped from a locked phone | Music is lowered. Podcasts and audiobooks pause and go on, if their app marks its audio as speech |
| Cues cannot talk over a phone call | Watch taps, and the current step is spoken after the call |
| Notifications can be muted by Focus or the silent switch | The app plays the sound itself, which neither mutes. Notifications are only the backup |
| Only one app can run a workout on the Watch | Starting Apple's Workout app at the same time ends ours. The app says so |

A Watch without headphones plays through its own small speaker. Next to traffic the tap on the wrist will probably do more than the sound. The Cue Lab tells us.

Details and links: `.claude/skills/interval-cues/SKILL.md`. Test list: `docs/cue-lab.md`.

## The training plan
44 weeks, three runs a week, stored as data and checked by a script. It counts back from race day, with two spare weeks in the middle. The first two weeks are walks, so you can start before the app exists. Missed a week, felt pain, went on holiday: the app offers to repeat or step back, and never pushes you ahead. See `docs/training-plan.md`.

## Screens
**Phone**
1. **Today:** the next run in one sentence, a Start button, the sound check. On rest days, what is next.
2. **Run:** RUN or WALK very large, time left, next step, elapsed time and distance. Pause, and hold to finish. The same on the Lock Screen.
3. **Done:** time, distance, how it felt (easy, right, too hard), pain yes or no, a note.
4. **Plan:** all weeks, move a run to another day, repeat a week.
5. **Log:** past runs, weekly minutes, longest run, the road to race day.
6. **Settings:** race date, voice, tones, units, walk breaks, reminders.

**Watch**
1. **Today:** the run and Start. 2. **Run:** the same big word, countdown ring, heart rate. 3. **Controls:** pause, finish, skip. 4. **Done:** saved, and how it felt.

## Two runners
Each phone and Watch belongs to one runner, with their own plan, progress and Apple Health. To run together, both press Start on the same session. Later, one tap starts both and each sees that the other has done today's run. Sharing progress without a server of our own needs Apple's CloudKit, which needs the paid account.

## Free or paid Apple account
| | Free | Apple Developer Program, [99 USD a year](https://developer.apple.com/programs/enroll/) |
| :-- | :-- | :-- |
| Watch app, Apple Health, background sound | [Yes](https://developer.apple.com/help/account/reference/supported-capabilities-watchos) | Yes |
| How long an installed app works | [7 days](https://developer.apple.com/support/compare-memberships/), then reinstall from the Mac | TestFlight builds 90 days |
| Devices | [Up to 3](https://developer.apple.com/support/compare-memberships/). Two phones and two Watches make 4, if each counts, which I expect | Enough for both of you |
| Friends | Only by plugging in their phone | TestFlight: [100 internal, 10,000 external testers](https://developer.apple.com/testflight/); outside testers wait for Apple's review |
| CloudKit, push, notifications that break through Focus | No | Yes |

Free is enough for the Cue Lab on one phone and one Watch. The paid account is worth it once you both run with the app every week.

## Where tests run
| Where | Cost | What for |
| :-- | :-- | :-- |
| Your own Mac | free, no limit | everything, including the Simulators. Needs macOS Tahoe 26.6 ([M1 and later](https://support.apple.com/en-us/122867)) |
| GitHub, public repo (this one) | [free and unlimited](https://docs.github.com/en/actions/reference/runners/github-hosted-runners) on standard machines, Macs with Xcode 27 included | every pull request |
| GitHub, private repo | [12 USD of free use a month](https://docs.github.com/en/billing/concepts/product-billing/github-actions) on the Free plan: about 190 minutes on a Mac at [0.062 USD a minute](https://docs.github.com/en/billing/reference/actions-runner-pricing), or 2,000 on Linux | only if this repo goes private |
| Xcode Cloud | [25 hours a month](https://developer.apple.com/xcode-cloud/) included in the paid account | app tests and TestFlight builds |
| Real devices | free | sound, taps, lock screen, GPS. No Simulator can prove these |

So: yes, free in the cloud while this repo is public. The workflow is ready in `.github/workflows/ci.yml`: the plan check and core tests run on every pull request, and the phone and Watch tests join in once the Xcode project exists. If the repo goes private again, Mac minutes count against a small monthly allowance.

## Milestones
| # | You get | Done when |
| --: | :-- | :-- |
| 0 | Empty phone and Watch app on your devices | both open, tests run |
| 1 | **Cue Lab** | you both hear and feel every change outdoors: go or no-go |
| 2 | First real run: Today, Run, Done, on phone and on Watch alone | one interval session each, saved to Apple Health |
| 3 | The whole plan, moving runs, missed weeks, log | two weeks of real use |
| 4 | Phone and Watch act as one, runs arrive on the phone, Lock Screen | a run started on either is right on both |
| 5 | Look and feel, accessibility, reminders, friends | a friend manages a first run without help |

A long-run test of battery and cues belongs before week 29.

## Decisions for you
Defaults are in place, so only the first two hold anything up.

1. **Bundle ID.** The app's permanent ID, before the first install. I suggest something without the app's name, like `io.github.yourhandle.runapp`. It will be visible here. See `docs/adr/0004-name.md`.
2. **Which Watches and phones do you both have?** Default: anything that runs watchOS 26 and iOS 26.
3. **Paid Apple account now or later?** Default: free for the Cue Lab, paid from milestone 2.
4. **Race and start.** You set your race day in the app, and the start follows from it: 43 weeks before race week. Nothing about a real race belongs in this repo.
5. **Music lowered or podcast paused:** both are on by default. Voice and tone by default too.
6. **Name.** Run Foundry for now. Changing it is one line. Look it up in the App Store before you share the app.

Later, if you want: seeing each other's progress, strength sessions, a race-day mode with course and splits.
