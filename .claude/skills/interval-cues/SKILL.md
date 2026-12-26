---
name: interval-cues
description: How run and walk cues work on iPhone and Apple Watch, what Apple allows, and what is proven. Read before any work on audio, haptics, background modes, workout sessions or the session clock.
---

# Interval cues

Goal: both runners notice every change outdoors, over music or a podcast, with the phone locked.

## What Apple allows and what it does not
| We can | We cannot |
| :-- | :-- |
| Lower other apps' music while our cue plays ([duckOthers](https://developer.apple.com/documentation/avfaudio/avaudiosession/categoryoptions-swift.struct/duckothers)) | Turn up the volume. Only the person can; we can read it and warn ([outputVolume](https://developer.apple.com/documentation/avfaudio/avaudiosession/outputvolume)) |
| Pause podcasts and audiobooks during the cue, and let them go on after ([interruptSpokenAudioAndMixWithOthers](https://developer.apple.com/documentation/avfaudio/avaudiosession/categoryoptions-swift.struct/interruptspokenaudioandmixwithothers)). It works for apps that mark their audio as spoken | Fully pause music from a locked phone. That needs a "nonmixable" session, and starting one in the background is an error ([cannotInterruptOthers](https://developer.apple.com/documentation/coreaudiotypes/avaudiosession/errorcode/cannotinterruptothers)) |
| Play with the silent switch on and the screen locked ([playback](https://developer.apple.com/documentation/avfaudio/avaudiosession/category-swift.struct/playback) with the Audio background mode) | Talk over a phone call. A call has priority: use haptics and the screen |
| Play short clips on the Watch during a workout session, wrist down ([running workout sessions](https://developer.apple.com/documentation/healthkit/running-workout-sessions)) | Play Watch audio in the background with no workout session |

Focus and Do Not Disturb silence notifications, not audio our running app plays. That is why notifications are only the backup.

## Phone recipe
1. Start an `HKWorkoutSession` with a live builder (on iPhone since iOS 26) and location updates when the run starts. Background modes: Audio and Location updates. Apple's page describes Workout processing for the Watch; check in [Apple's iPhone sample](https://developer.apple.com/documentation/healthkit/building-a-workout-app-for-iphone-and-ipad) whether the phone needs it too. Whether this keeps the app running for a whole locked run is test P1 in the Cue Lab.
2. Set the session once: category `.playback`, mode [`.voicePrompt`](https://developer.apple.com/documentation/avfaudio/avaudiosession/mode-swift.struct/voiceprompt), options `[.duckOthers, .interruptSpokenAudioAndMixWithOthers]`.
3. For each cue: make the session active, wait about 0.3 s for the music to drop, play tone and words, then make it inactive with `.notifyOthersOnDeactivation`. Apple's guide for workout apps says to be active only while a prompt plays, and never for more than a few seconds.
4. Always make it inactive again, also after an error, or the music stays quiet.
5. A cue cut off by a call is not replayed late. Say the current step when the call ends.

## Watch recipe
1. `HKWorkoutSession` with Workout processing and Audio background modes.
2. Haptic first, then sound: [`WKInterfaceDevice.play`](https://developer.apple.com/documentation/watchkit/wkinterfacedevice/play%28_:%29) works with the wrist down only during a workout session.
3. Short clips with `AVAudioPlayer` and the default routing policy. They come out of the Watch's speaker, or out of headphones connected to the Watch.
4. Do not use the `longFormAudio` policy for cues: it can pull the headphones away from the phone and stop its music, and [developers report](https://developer.apple.com/forums/thread/806976) that the music does not come back by itself.

## Who speaks
Both devices run the same timeline from the same start date and pauses, so each knows the next change without waiting for a message.

| Situation | Sound | Always also |
| :-- | :-- | :-- |
| Phone carried, headphones on the phone | Phone, in the headphones | Watch haptic and screen |
| Phone carried, no headphones | Phone speaker and Watch speaker | Watch haptic and screen |
| Watch only, headphones on the Watch | Watch, in the headphones | Watch haptic and screen |
| Watch only, no headphones | Watch speaker | Watch haptic and screen |

If the devices lose each other, both go on by themselves. Two cues are better than none.

## Making it loud enough
- Cue files are made loud: peaks just under full scale, energy where ears and small speakers do best (about 1 to 4 kHz), no quiet lead-in.
- RUN rises, WALK falls, so they differ without words. Then the words: "Run. Three minutes."
- Three short beeps before a change, then the change itself. Halfway and last-interval cues can be switched off.
- **Sound check** on the start screen: plays both cues over the music now playing, shows the output (AirPods, speaker), and warns when the volume is low. This is the honest answer to "loud enough": the runner confirms it before leaving.
- Settings: voice and tone, tone only, repeat the cue once. No setting turns off everything without a clear warning.

## Backup
Schedule local notifications for the next changes with the same tones (files must be under 30 seconds), about 2 seconds late. Remove each one when the app's own cue has played. They sound only if the app was stopped. Focus or the silent switch can mute them.

## Proven so far
- Nothing yet. All of the above is unproven until `docs/cue-lab.md` has results. Never write "works" without a row there.

## Turned down
- AlarmKit alarms: made for alarms that a person must dismiss, not for 40 changes in a run.
- Sending intervals to Apple's Workout app with WorkoutKit: reliable, but we cannot choose its sounds. Kept as a fallback for the Watch if the Cue Lab fails.
- Playing silence to stay alive: the workout session does that job properly.
