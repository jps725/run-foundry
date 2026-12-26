---
name: training-plan
description: Rules and data format for the 44-week Couch to 5K to 10K to half marathon plan. Read before changing training content, scheduling, missed-run handling or progression.
---

# Training plan

The plan is data. `scripts/training_plan.py` holds the tables and the safety rules, and writes `training/plan.json`. Never edit the JSON by hand.

## Format
- `weeks[].sessions[]`: three a week, slots A, B, C. C is the longest.
- `blocks`: a step `{kind, seconds, role?}` or a group `{repeat, steps}`. `kind` is `run` or `walk`.
- `stopAtMeters`: the run also ends at this distance, whichever comes first. Used for the first 5K, the first 10K and the race.
- No dates, no paces, no people in it.

## Scheduling
- Week 44 ends on race day. Count back from it. Default days are Tuesday, Thursday and Sunday; a runner may move them but keeps a day between runs.
- Each runner has their own start week and progress. Running together means starting the same session at the same moment, not sharing one record.

## When life happens
| What happened | What the app offers |
| :-- | :-- |
| One missed run | Carry on. Do not squeeze it in |
| Two or three missed in a week | Repeat the week |
| 7, 14 or 21 days off | Go back 1, 2 or 4 weeks |
| "Too hard" twice in a row | Repeat the week |
| Pain or dizziness | End the run, save it, suggest rest and a doctor if it lasts |
| Behind schedule | Skip weeks 27 and 28 first: they are there for this |
| Still behind | Say so plainly and offer more walk breaks for the race. Never compress the long runs |

The app offers, the runner decides. It never moves someone forward faster than the plan.

## Limits the checker enforces
A session is at most 10% longer than the longest of the last 30 days. A week is at most 12% bigger than the biggest of the last 3. A lighter week comes at least every fourth week. The last weeks taper. Reasons and sources: `docs/training-plan.md`.
