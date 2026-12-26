---
paths:
  - "Packages/RunCore/**"
---

# RunCore rules

- Imports `Foundation` only. A hook refuses anything else.
- The same inputs always give the same result: no timers, no storage, no singletons.
- `SessionTimeline` answers "what is happening at this moment" from start date, steps and pauses.
- `CuePlanner` answers "which cues are due between the last look and now". When several were missed, only the newest is spoken and all are logged.
- Everything stored or sent between devices has a `schemaVersion`, is checked when read, and refuses a newer version with a clear message.
- Public types are `Sendable` and `Codable` where they cross a device.
