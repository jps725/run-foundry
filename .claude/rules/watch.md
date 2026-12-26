---
paths:
  - "Apps/Watch/**"
  - "Packages/RunPlatform/**"
---

# Watch and platform rules

- The Watch app does a whole run without the phone. The phone is a bonus.
- One active workout session at a time: watchOS ends ours if another app starts one. Tell the runner and keep what we have.
- Playing sound or haptics with the wrist down needs a running workout session and the Audio background mode.
- Keep haptics short and few: heart rate reading stops while the haptic engine runs, and calls closer than 100 ms cut each other off.
- Recover the session after a crash with `recoverActiveWorkoutSession`.
- Messages: latest plan with `updateApplicationContext`, finished runs with `transferUserInfo`. Each run has an ID, so receiving it twice does no harm. The Simulator does not support `transferUserInfo`.
- Every Apple framework sits behind a protocol with a fake for tests and previews.
