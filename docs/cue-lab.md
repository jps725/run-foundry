# Cue Lab: prove the cues before building the app

A tiny app for phone and Watch with one button. It plays a run-walk session with short steps and writes down when each cue was due and when it played. Nothing else is built until this passes.

Build it with `/new-feature cue-lab`. Run the tests with `/device-test cue-lab`.

## What it has
- Start and stop, step lengths of 20 s, 60 s or 3 min, and the sound check
- The real phone and Watch recipes from the `interval-cues` skill, and three pairs of tones to compare
- A log per cue: due, played, how late, output (speaker or headphones), volume, locked or not

## Tests
Both runners do each test that fits their gear, outdoors, next to a road. "Pass" needs all of it.

| # | Setup | Pass |
| :-- | :-- | :-- |
| P1 | Phone locked in a belt or pocket, headphones, music, 40 changes over 40 minutes | All 40 heard, each within 1 s, music lowers and comes back every time |
| P2 | Same with a podcast app you use | The podcast pauses for the cue and goes on by itself |
| P3 | Same with your music app, silent switch on and a Focus on | Same as P1 |
| P4 | Phone speaker, no headphones, in the pocket you run with | Every cue noticed without waiting for it |
| P5 | A phone call comes in, is declined, and one is taken | Cues go on after the call, music comes back |
| P6 | App killed on purpose halfway | The backup notification sounds, and the run can go on |
| W1 | Watch only, phone at home, no headphones, wrist down, 40 changes | Every haptic felt, sound heard next to a road |
| W2 | Watch only, headphones on the Watch, music from the Watch | Same as P1 |
| W3 | Watch with Silent Mode on | Write down what is still heard. Apple's pages do not say |
| B1 | Started on the Watch, phone carried, headphones on the phone | The phone speaks, the Watch taps, both within 1 s, never two voices |
| B2 | Same, then walk away from the phone for two changes | Both go on, and agree again when back together |
| T1 | Pick a pair of tones while running | Both runners tell run from walk without the words |

## Results
Only from real tests. This repo is public, so write "runner 1" or "runner 2" and no places. Device test history belongs here, not in someone's memory.

| # | Date | Runner | Phone or Watch, system version | Headphones | Result | Notes |
| :-- | :-- | :-- | :-- | :-- | :-- | :-- |

## Decision
- **P1 to P5 and W1 pass:** go on to milestone 2.
- **Phone passes, Watch sound is too quiet (W1):** likely enough outdoors. The Watch taps, and sound comes from headphones. Say so in the app.
- **Phone cues are missed while locked:** fix this first. Try location updates alone, then the workout session alone, and compare the logs.
- **Music does not come back in one app:** note the app, tell the runner in the sound check.
- **Watch cannot do it on its own:** send the intervals to Apple's Workout app and accept its sounds.
