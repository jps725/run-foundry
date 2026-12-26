# Training plan

44 weeks, three runs a week, from walking to a half marathon. It is our own schedule, built from the common pattern of published beginner plans, not a copy of one. **It is general information, not medical advice.** Anyone with a heart, joint or other health concern, or who has been inactive for long, should ask a doctor first.

Race week is week 44, so week 1 starts 43 weeks before it. `python3 scripts/training_plan.py dates <race day>` lists every week.

| Part | Weeks | Ends with |
| :-- | :-- | :-- |
| Walk first | 1 to 2 | short jogs |
| Couch to 5K | 3 to 18 | first 5K |
| 5K to 10K | 19 to 26 | first 10K |
| Hold and catch up | 27 to 28 | spare weeks, first to go if you fall behind |
| 10K to half | 29 to 44 | race day |

## How it was made
- **Time, not speed.** Beginners differ too much in pace. You should be able to talk while running ([Hal Higdon's novice plans](https://us.humankinetics.com/blogs/excerpt/novice-training-programs) say the same).
- **Start:** three runs a week with a rest day between, and a walk before and after, as in the [NHS Couch to 5K](https://www.nhs.uk/better-health/get-active/get-running-with-couch-to-5k/couch-to-5k-running-plan). NHS takes 9 weeks. We have time, so this one takes 16 and leaves out its jump from two 8-minute runs to 20 minutes nonstop.
- **Long runs grow slowly.** In a study of 5,205 runners, a run more than 10% longer than the longest of the past 30 days came with more overuse injuries ([British Journal of Sports Medicine, 2025](https://pmc.ncbi.nlm.nih.gov/articles/PMC12421110)). It followed experienced app users and shows a link, not proof. We use it as the main limit, on time instead of distance.
- **Weekly limit:** at most 12% more than the biggest of the last three weeks. The same study found no link for weekly growth, so this is only a sensible brake.
- **Lighter week** at least every fourth week, and three lighter weeks before the race.
- **Peak:** 165 minutes, three weeks before the race. At 13 minutes a mile that is about 12 miles.
- **Walk breaks stay in** for every run after week 14: 9 minutes running, 1 walking. A runner can choose more walking. Race day uses the same rhythm.

Races have time limits. Look yours up: at the 165-minute peak and a steady run-walk, a limit of about 3 hours 30 minutes, or 16 minutes a mile, leaves room.

**Your part:** this plan was made by software from public sources. Show it to a running coach or a physio if you can, and change the tables in `scripts/training_plan.py` if they disagree.

## Week by week
Times are minutes. Every session also has 5 minutes of walking before and after, counted in the total. A, B and C are usually Tuesday, Thursday and Sunday.

| Week | Stage | A | B | C | Total min |
| --: | :-- | :-- | :-- | :-- | --: |
| 1 | Walk first | walk 15 | walk 15 | walk 17 | 77 |
| 2 | Walk first | walk 18 | 5 x (run 0:30, walk 3) | walk 20 | 85 |
| 3 | Couch to 5K | 7 x (run 1, walk 1:30) | 8 x (run 1, walk 1:30) | 8 x (run 1, walk 1:30) | 87 |
| 4 | Couch to 5K | 6 x (run 1:30, walk 1:30) | 7 x (run 1:30, walk 1:30) | 7 x (run 1:30, walk 1:30) | 90 |
| 5 | Couch to 5K | 5 x (run 2, walk 2) | 6 x (run 2, walk 2) | 6 x (run 2, walk 2) | 98 |
| 6 (lighter) | Couch to 5K | 5 x (run 1:30, walk 1:30) | 6 x (run 1:30, walk 1:30) | 6 x (run 1:30, walk 1:30) | 81 |
| 7 | Couch to 5K | 4 x (run 3, walk 2) | 5 x (run 3, walk 2) | 5 x (run 3, walk 2) | 100 |
| 8 | Couch to 5K | 3 x (run 4, walk 2) | 4 x (run 4, walk 2) | 4 x (run 4, walk 2) | 96 |
| 9 | Couch to 5K | 2 x (run 6, walk 2) | 3 x (run 6, walk 2) | 3 x (run 6, walk 2) | 94 |
| 10 (lighter) | Couch to 5K | 3 x (run 3, walk 2) | 4 x (run 3, walk 2) | 4 x (run 3, walk 2) | 85 |
| 11 | Couch to 5K | 2 x (run 7, walk 2) | 3 x (run 7, walk 2) | 3 x (run 7, walk 2) | 102 |
| 12 | Couch to 5K | 1 x (run 11, walk 3) | 2 x (run 11, walk 3) | 2 x (run 11, walk 3) | 100 |
| 13 (lighter) | Couch to 5K | run 16 | run 20 | run 24 | 90 |
| 14 | Couch to 5K | run 20 | run 24 | run 30 | 104 |
| 15 | Couch to 5K | 2 x (run 9, walk 1), run 2 | 2 x (run 9, walk 1), run 6 | 3 x (run 9, walk 1), run 3 | 111 |
| 16 (lighter) | Couch to 5K | 2 x (run 9, walk 1) | 2 x (run 9, walk 1), run 2 | 2 x (run 9, walk 1), run 6 | 98 |
| 17 | Couch to 5K | 2 x (run 9, walk 1), run 4 | 2 x (run 9, walk 1), run 8 | 3 x (run 9, walk 1), run 7 | 119 |
| 18 | Couch to 5K | 2 x (run 9, walk 1), run 6 | 3 x (run 9, walk 1) | **First 5K** (stop at the distance): 4 x (run 9, walk 1), run 1 | 127 |
| 19 | 5K to 10K | 2 x (run 9, walk 1), run 6 | 3 x (run 9, walk 1), run 2 | 4 x (run 9, walk 1), run 6 | 134 |
| 20 (lighter) | 5K to 10K | 2 x (run 9, walk 1), run 4 | 2 x (run 9, walk 1), run 6 | 3 x (run 9, walk 1), run 6 | 116 |
| 21 | 5K to 10K | 2 x (run 9, walk 1), run 8 | 3 x (run 9, walk 1), run 4 | 5 x (run 9, walk 1), run 1 | 143 |
| 22 | 5K to 10K | 3 x (run 9, walk 1) | 3 x (run 9, walk 1), run 6 | 5 x (run 9, walk 1), run 7 | 153 |
| 23 | 5K to 10K | 3 x (run 9, walk 1) | 3 x (run 9, walk 1), run 8 | 6 x (run 9, walk 1), run 3 | 161 |
| 24 (lighter) | 5K to 10K | 2 x (run 9, walk 1), run 6 | 3 x (run 9, walk 1) | 4 x (run 9, walk 1), run 6 | 132 |
| 25 | 5K to 10K | 3 x (run 9, walk 1), run 2 | 3 x (run 9, walk 1), run 8 | 7 x (run 9, walk 1) | 170 |
| 26 | 5K to 10K | 3 x (run 9, walk 1) | 3 x (run 9, walk 1), run 6 | **First 10K** (stop at the distance): 7 x (run 9, walk 1), run 8 | 174 |
| 27 | Hold and catch up | 3 x (run 9, walk 1) | 3 x (run 9, walk 1), run 6 | 7 x (run 9, walk 1) | 166 |
| 28 (lighter) | Hold and catch up | 2 x (run 9, walk 1), run 8 | 3 x (run 9, walk 1), run 2 | 5 x (run 9, walk 1), run 5 | 145 |
| 29 | 10K to half | 3 x (run 9, walk 1), run 2 | 3 x (run 9, walk 1), run 8 | 7 x (run 9, walk 1), run 8 | 178 |
| 30 | 10K to half | 3 x (run 9, walk 1), run 4 | 4 x (run 9, walk 1) | 8 x (run 9, walk 1), run 6 | 190 |
| 31 | 10K to half | 3 x (run 9, walk 1), run 6 | 4 x (run 9, walk 1), run 2 | 9 x (run 9, walk 1), run 5 | 203 |
| 32 (lighter) | 10K to half | 2 x (run 9, walk 1), run 8 | 3 x (run 9, walk 1), run 4 | 6 x (run 9, walk 1), run 8 | 160 |
| 33 | 10K to half | 3 x (run 9, walk 1), run 6 | 4 x (run 9, walk 1), run 4 | 10 x (run 9, walk 1), run 5 | 215 |
| 34 | 10K to half | 3 x (run 9, walk 1), run 8 | 4 x (run 9, walk 1), run 6 | 11 x (run 9, walk 1), run 5 | 229 |
| 35 | 10K to half | 3 x (run 9, walk 1), run 8 | 4 x (run 9, walk 1), run 8 | 12 x (run 9, walk 1), run 5 | 241 |
| 36 (lighter) | 10K to half | 3 x (run 9, walk 1), run 2 | 3 x (run 9, walk 1), run 6 | 8 x (run 9, walk 1), run 8 | 186 |
| 37 | 10K to half | 4 x (run 9, walk 1) | 5 x (run 9, walk 1) | 13 x (run 9, walk 1), run 5 | 255 |
| 38 | 10K to half | 4 x (run 9, walk 1) | 5 x (run 9, walk 1) | 14 x (run 9, walk 1), run 5 | 265 |
| 39 (lighter) | 10K to half | 3 x (run 9, walk 1), run 4 | 4 x (run 9, walk 1) | 10 x (run 9, walk 1), run 2 | 206 |
| 40 | 10K to half | 4 x (run 9, walk 1) | 5 x (run 9, walk 1) | 14 x (run 9, walk 1), run 5 | 265 |
| 41 | 10K to half | 4 x (run 9, walk 1) | 5 x (run 9, walk 1) | 15 x (run 9, walk 1), run 5 | 275 |
| 42 (lighter) | 10K to half | 3 x (run 9, walk 1), run 4 | 4 x (run 9, walk 1) | 11 x (run 9, walk 1) | 214 |
| 43 (lighter) | 10K to half | 2 x (run 9, walk 1), run 8 | 3 x (run 9, walk 1), run 2 | 6 x (run 9, walk 1), run 5 | 155 |
| 44 (lighter) | 10K to half | 2 x (run 9, walk 1) | 1 x (run 9, walk 1) | **Race day**: 21 x (run 9, walk 1) | 50 |
