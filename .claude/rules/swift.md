---
paths:
  - "**/*.swift"
---

# Swift rules

- Swift 6 language mode, strict concurrency, no warnings. `@Observable`, not `ObservableObject`. `async`/`await`, not callbacks, except where Apple only offers a delegate.
- Values first: `struct` and `enum`. Make wrong states impossible to express.
- No force unwraps or `try!` outside tests. Handle errors where the runner can be told something useful.
- Views stay small and hold no rules. They read a model from `RunCore` through a view model.
- Every text the runner sees goes in the String Catalog. Units follow the runner's setting.
- Log with `Logger`, never `print`. Health values, routes and places are never logged.
- Pass in the clock, the calendar and the time zone. Never call `Date()` inside `RunCore`.
