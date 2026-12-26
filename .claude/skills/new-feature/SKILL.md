---
name: new-feature
description: Takes one feature through analysis, design, architecture, tests, development, reviews and device check, with two approvals from the owner.
argument-hint: "[feature name or description]"
disable-model-invocation: true
---

# New feature: $ARGUMENTS

You lead. Follow `docs/WORKFLOW.md`. Keep a task list, tell the owner in plain words when a stage ends, and stop at both approvals.

1. **Prepare.** Read `docs/STATUS.md`. Make a branch `feature/<name>` and `docs/specs/<nnn-name>/`, using the next free number.
2. **Analysis:** `product-analyst` writes the spec.
3. **Design:** `ux-designer` fills in the Design section. Skip only if the runner sees and hears nothing new.
4. **Architecture:** `architect` fills in the Technical section and writes `tasks.md`.
5. **Early look:** `security-reviewer` reads the spec if it touches health data, location, sharing, storage or permissions.
6. **Approval 1, the owner:** show what the runner will be able to do, the screens in words, open questions with your recommendation, and anything on the "Ask the owner first" list. Do not write code before a yes.
7. **Build, task by task:** `test-engineer` writes the failing test, `swift-developer` makes it pass. Run tasks side by side only when marked `parallel`. After each: `scripts/check.sh core`, then a small commit.
8. **Whole check:** `/check-all`.
9. **Reviews, side by side:** code review (the `pr-review-toolkit` or `/code-review`), `security-reviewer`, `performance-reviewer`, and `ux-designer` on the built screens. Fix every `must fix`, then run the check again.
10. **Approval 2, the owner:** the device script from `test-engineer`, run with `/device-test`. The feature is done only when its `[device]` criteria are confirmed.
11. **Close:** update `docs/STATUS.md`, note any new decision as an ADR, and offer to merge. The owner merges.

If a stage finds that an earlier one was wrong, go back to that stage. Do not patch over it.
