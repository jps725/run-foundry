# 2. The app plays its own cues and lowers other audio

**Status:** proposed until the Cue Lab passes.

**Decision:** short prompts through a playback session that lowers music and pauses spoken audio, kept alive by a workout session. The Watch adds a tap and plays its own clip. Local notifications are the backup.

**Why:** notifications depend on Focus and the silent switch. Fully stopping other audio cannot be started from the background.

**Turned down:** notifications as the main cue, silent audio to stay alive, alarms, long-form audio on the Watch.

**Evidence:** links in the `interval-cues` skill, results in `docs/cue-lab.md`.
