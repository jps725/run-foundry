# 1. Native Swift for iPhone and Watch

**Status:** accepted as the default, 2026-12-26. The owner can still change it before milestone 0.

**Decision:** Swift 6, SwiftUI, iOS 26 and watchOS 26. Rules in `RunCore` with no Apple frameworks, platform code in `RunPlatform`.

**Why:** the Watch app must be Swift in any case. Audio, workout sessions and phone-Watch transfer are Apple frameworks. `RunCore` can be tested on Linux.

**Turned down**
- Expo with a Swift Watch part: two languages, a bridge for every hard feature.
- A web app: no Watch, no reliable sound with the screen locked.
- Only plans for Apple's Workout app: reliable, but its sounds cannot be changed, and hearing the cue is the point.

**Cost:** Swift may be new to the owner. Agents write it, and specs and reviews are in plain words.
