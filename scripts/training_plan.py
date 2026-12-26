#!/usr/bin/env python3
"""Build, check and print the training plan. Standard library only (Python 3.9+).

  python3 scripts/training_plan.py build   write training/plan.json from the tables below
  python3 scripts/training_plan.py check   check training/plan.json against the safety rules
  python3 scripts/training_plan.py table   print a readable week-by-week table (Markdown)
  python3 scripts/training_plan.py dates 2028-04-02   print the Monday each week starts

The plan has no dates and nothing about any runner: the app works dates out from the race day.
"""
import json
import os
import sys
from datetime import date, timedelta

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
PLAN = os.path.join(ROOT, "training", "plan.json")
SLOT_DAY = {"A": 1, "B": 3, "C": 6}  # Tuesday, Thursday, Sunday; the app lets a runner move them
RACE_METERS = 21097.5

# Safety limits. Reasons and sources are in docs/training-plan.md.
MAX_SESSION_GROWTH = 1.10    # against the longest session of the previous 30 days
MAX_WEEK_GROWTH = 1.12       # against the biggest of the previous 3 weeks
MAX_NONSTOP_GROWTH = 1.70    # longest run without a walk break, against the longest so far
CUTBACK_EVERY = 4            # at least one lighter week in every 4


def walk(minutes):
    return {"kind": "walk", "seconds": int(round(minutes * 60))}


def run(minutes):
    return {"kind": "run", "seconds": int(round(minutes * 60))}


def rep(n, *steps):
    return {"repeat": n, "steps": list(steps)}


def with_walks(core, run_min=9, walk_min=1):
    """Fill `core` minutes with run/walk repeats; what is left over becomes a last run."""
    size = run_min + walk_min
    n, rest = divmod(core, size)
    blocks = [rep(n, run(run_min), walk(walk_min))] if n else []
    if rest:
        blocks.append(run(rest))
    return blocks


def session(week, slot, kind, title, core, warm=5, cool=5, **extra):
    s = {"id": "w%02d-%s" % (week, slot.lower()), "slot": slot, "kind": kind, "title": title}
    blocks = ([dict(walk(warm), role="warmup")] if warm else []) + core
    if cool:
        blocks.append(dict(walk(cool), role="cooldown"))
    s["blocks"] = blocks
    s.update(extra)
    return s


STAGES = [
    ("walk", "Walk first", 1, 2),
    ("to-5k", "Couch to 5K", 3, 18),
    ("to-10k", "5K to 10K", 19, 26),
    ("hold", "Hold and catch up", 27, 28),
    ("to-half", "10K to half", 29, 44),
]

# Weeks 3 to 14: (repeats, run minutes, walk minutes). Session A does one repeat fewer than B and C.
INTERVALS = {
    3: (8, 1, 1.5), 4: (7, 1.5, 1.5), 5: (6, 2, 2), 6: (6, 1.5, 1.5),
    7: (5, 3, 2), 8: (4, 4, 2), 9: (3, 6, 2), 10: (4, 3, 2),
    11: (3, 7, 2), 12: (2, 11, 3),
}
STEADY = {13: (16, 20, 24), 14: (20, 24, 30)}  # minutes run without a break in A, B, C

# Weeks 15 to 43: total minutes of the easy sessions A and B and the long session C.
LONG = {
    15: (32, 36, 43), 16: (30, 32, 36), 17: (34, 38, 47),
    18: (36, 40, 51), 19: (36, 42, 56), 20: (34, 36, 46), 21: (38, 44, 61),
    22: (40, 46, 67), 23: (40, 48, 73), 24: (36, 40, 56), 25: (42, 48, 80), 26: (40, 46, 88),
    27: (40, 46, 80), 28: (38, 42, 65),
    29: (42, 48, 88), 30: (44, 50, 96), 31: (46, 52, 105), 32: (38, 44, 78),
    33: (46, 54, 115), 34: (48, 56, 125), 35: (48, 58, 135), 36: (42, 46, 98),
    37: (50, 60, 145), 38: (50, 60, 155), 39: (44, 50, 112), 40: (50, 60, 155),
    41: (50, 60, 165), 42: (44, 50, 120), 43: (38, 42, 75),
}
CUTBACKS = {6, 10, 13, 16, 20, 24, 28, 32, 36, 39, 42, 43, 44}
CHECKPOINTS = {18: (5000, "First 5K"), 26: (10000, "First 10K")}


def build():
    weeks = []
    for w in range(1, 45):
        stage = next(s[0] for s in STAGES if s[2] <= w <= s[3])
        if w == 1:
            ss = [session(w, x, "walk", "Brisk walk", [walk(m)]) for x, m in zip("ABC", (15, 15, 17))]
        elif w == 2:
            ss = [session(w, "A", "walk", "Brisk walk", [walk(18)]),
                  session(w, "B", "walk", "Walk with short jogs", [rep(5, run(0.5), walk(3))]),
                  session(w, "C", "walk", "Brisk walk", [walk(20)])]
        elif w in INTERVALS:
            n, r, k = INTERVALS[w]
            ss = [session(w, x, "intervals", "Run %g, walk %g" % (r, k), [rep(n - (x == "A"), run(r), walk(k))])
                  for x in "ABC"]
        elif w in STEADY:
            ss = [session(w, x, "steady", "Run %d minutes" % m, [run(m)]) for x, m in zip("ABC", STEADY[w])]
        elif w == 44:
            ss = [session(w, "A", "easy", "Easy run", with_walks(20)),
                  session(w, "B", "easy", "Short and loose", with_walks(10)),
                  session(w, "C", "race", "Half marathon", [rep(21, run(9), walk(1))], warm=0, cool=0,
                          stopAtMeters=RACE_METERS)]
        else:
            a, b, c = LONG[w]
            ss = [session(w, "A", "easy", "Easy run", with_walks(a - 10)),
                  session(w, "B", "easy", "Easy run", with_walks(b - 10)),
                  session(w, "C", "long", "Long run", with_walks(c - 10))]
            if w in CHECKPOINTS:
                meters, title = CHECKPOINTS[w]
                ss[2].update(kind="checkpoint", title=title, stopAtMeters=meters)
        weeks.append({"week": w, "stage": stage, "cutback": w in CUTBACKS, "sessions": ss})
    return {
        "schemaVersion": 1,
        "id": "couch-to-half-44",
        "title": "Couch to 5K to 10K to half marathon",
        "weeksCount": 44,
        "notice": "General training information, not medical advice.",
        "rules": {
            "maxSessionGrowth": MAX_SESSION_GROWTH, "maxWeekGrowth": MAX_WEEK_GROWTH,
            "repeatWeekAfterMissedSessions": 2,
            "stepBackWeeksAfterDaysOff": [[7, 1], [14, 2], [21, 4]],
        },
        "stages": [{"id": i, "title": t, "firstWeek": a, "lastWeek": b} for i, t, a, b in STAGES],
        "weeks": weeks,
    }


def flat(blocks):
    for b in blocks:
        if "repeat" in b:
            for _ in range(b["repeat"]):
                for s in b["steps"]:
                    yield s
        else:
            yield b


def seconds(s, kind=None):
    return sum(x["seconds"] for x in flat(s["blocks"]) if kind in (None, x["kind"]))


def nonstop(s):
    best = now = 0
    for x in flat(s["blocks"]):
        now = now + x["seconds"] if x["kind"] == "run" else 0
        best = max(best, now)
    return best


def check(plan):
    bad = []

    def need(ok, msg):
        if not ok:
            bad.append(msg)

    weeks = plan["weeks"]
    need([w["week"] for w in weeks] == list(range(1, plan["weeksCount"] + 1)), "weeks are not 1..n in order")
    covered = [n for s in plan["stages"] for n in range(s["firstWeek"], s["lastWeek"] + 1)]
    need(covered == list(range(1, plan["weeksCount"] + 1)), "stages do not cover every week exactly once")
    ids, done, totals, longest_run = set(), [], [], 0
    last = weeks[-1]["week"]
    since_cutback = 0
    for w in weeks:
        n = w["week"]
        need([s["slot"] for s in w["sessions"]] == ["A", "B", "C"], "week %d: needs sessions A, B, C" % n)
        total = 0
        for s in w["sessions"]:
            tag, race = s["id"], s["kind"] == "race"
            need(tag == "w%02d-%s" % (n, s["slot"].lower()) and tag not in ids, "%s: id wrong or repeated" % tag)
            ids.add(tag)
            for x in flat(s["blocks"]):
                need(x["kind"] in ("run", "walk") and isinstance(x["seconds"], int) and x["seconds"] >= 30,
                     "%s: bad step %r" % (tag, x))
            if not race:
                need(s["blocks"][0].get("role") == "warmup", "%s: no warm-up" % tag)
                need(s["blocks"][-1].get("role") == "cooldown", "%s: no cool-down" % tag)
            day, t = (n - 1) * 7 + SLOT_DAY[s["slot"]], seconds(s)
            recent = [d[1] for d in done if day - d[0] <= 30]
            if recent and not race:
                need(t <= max(recent) * MAX_SESSION_GROWTH + 1,
                     "%s: %d min is over 10%% more than %d min, the longest in 30 days" % (tag, t / 60, max(recent) / 60))
            if not race:
                if longest_run >= 60:
                    need(nonstop(s) <= max(longest_run * MAX_NONSTOP_GROWTH, 120),
                         "%s: %d s without a break after %d s" % (tag, nonstop(s), longest_run))
                longest_run = max(longest_run, nonstop(s))
                total += t
            done.append((day, t))
        if totals and n != last:
            need(total <= max(totals[-3:]) * MAX_WEEK_GROWTH, "week %d: %d min is too big a jump from %d"
                 % (n, total / 60, max(totals[-3:]) / 60))
        since_cutback = 0 if w["cutback"] or n <= 2 else since_cutback + 1
        need(since_cutback < CUTBACK_EVERY, "week %d: no lighter week in the last %d" % (n, CUTBACK_EVERY))
        if w["cutback"] and totals and n != last:
            need(total < max(totals[-3:]), "week %d is marked lighter but is not" % n)
        totals.append(total)
    peak = max(totals)
    need(totals[-3] <= 0.85 * peak and totals[-2] <= 0.65 * peak, "taper is too heavy")
    race = weeks[-1]["sessions"][-1]
    need(race["kind"] == "race" and race["stopAtMeters"] == RACE_METERS, "the last session is not the race")
    return bad


def fmt(sec):
    m, s = divmod(sec, 60)
    return "%d:%02d" % (m, s) if s else "%d" % m


def describe(s):
    out = []
    for b in s["blocks"]:
        if b.get("role"):
            continue
        if "repeat" in b:
            out.append("%d x (%s)" % (b["repeat"], ", ".join("%s %s" % (x["kind"], fmt(x["seconds"])) for x in b["steps"])))
        else:
            out.append("%s %s" % (b["kind"], fmt(b["seconds"])))
    return ", ".join(out)


def table(plan):
    names = {s["id"]: s["title"] for s in plan["stages"]}
    print("| Week | Stage | A | B | C | Total min |\n| --: | :-- | :-- | :-- | :-- | --: |")
    for w in plan["weeks"]:
        cells = []
        for s in w["sessions"]:
            label = {"checkpoint": "**%s** (stop at the distance): " % s["title"], "race": "**Race day**: "}.get(s["kind"], "")
            cells.append(label + describe(s))
        tot = sum(seconds(s) for s in w["sessions"] if s["kind"] != "race") // 60
        print("| %d%s | %s | %s | %d |" % (w["week"], " (lighter)" if w["cutback"] else "", names[w["stage"]],
                                          " | ".join(cells), tot))


def main(argv):
    cmd = argv[1] if len(argv) > 1 else ""
    if cmd == "build":
        plan = build()
        bad = check(plan)
        if bad:
            print("\n".join(bad), file=sys.stderr)
            return 1
        with open(PLAN, "w") as f:
            json.dump(plan, f, indent=1)
            f.write("\n")
        print("wrote training/plan.json")
        return 0
    if cmd not in ("check", "table", "dates"):
        print(__doc__)
        return 2
    with open(PLAN) as f:
        plan = json.load(f)
    if cmd == "table":
        table(plan)
        return 0
    if cmd == "dates":
        race = date.fromisoformat(argv[2])
        if race.weekday() != 6:
            print("The plan ends on a Sunday; the app shifts it for other race days.")
        for w in plan["weeks"]:
            print(w["week"], race - timedelta(days=6 + 7 * (plan["weeksCount"] - w["week"])))
        return 0
    bad = check(plan)
    if plan != build():
        bad.append("plan.json does not match the tables in this script: run the build command")
    if bad:
        print("training/plan.json breaks its rules:\n- " + "\n- ".join(bad), file=sys.stderr)
        return 1
    print("training/plan.json: %d weeks, all rules hold" % plan["weeksCount"])
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
