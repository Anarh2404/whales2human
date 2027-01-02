"""The real-pair shares, counted once more straight from the extract.

By the supervisor of the run. It imports neither pairs.py nor the bench. It reads the audit
table, rebuilds each tag's record, hunts and buzz starts from the plan's words, and counts for
every ordered pair of overlapping tags the buzz starts kept in the shared time and how many of
them fall inside a hunt of the other tag. It then reads pairs.txt and says, pair by pair,
whether the program printed the same two counts. It does not place strangers, so the two
made-up worlds and the positions are not recounted here.

One difference is known in advance. The program tests a buzz on a grid of whole seconds, and
this file tests the raw time against the raw ends of a hunt. A buzz within a second of an edge
can fall on different sides, so a difference of one or two buzzes is printed as "near".

    python3 -I -B experiments/tag-pair-worlds/recount.py | diff experiments/tag-pair-worlds/recount.txt -
"""
import csv
import gzip
import re
from collections import defaultdict
from pathlib import Path

HERE = Path(__file__).resolve().parent
AUDIT = HERE.parent / "dc-blackfish-audit" / "extract" / "s2648r_audit_rc_buzz.csv.gz"
GAP, LONG, WINDOW = 480.0, 600.0, 120.0

rows = defaultdict(list)
with gzip.open(AUDIT, "rt", newline="") as handle:
    for row in csv.DictReader(handle):
        start = float(row["GMTtime"])
        rows[row["ind"]].append((start, start + float(row["duration"]), row["label"]))

tags = {}
for name, items in rows.items():
    items.sort()
    hunts, cur = [], None
    for start, end, _ in items:
        if cur is not None and start - cur[1] <= GAP:
            cur[1] = max(cur[1], end)
        else:
            if cur is not None:
                hunts.append(cur)
            cur = [start, end]
    hunts.append(cur)
    tags[name] = {
        "t0": min(s for s, _, _ in items),
        "t1": max(e for _, e, _ in items),
        "hunts": [(a, b) for a, b in hunts if b - a >= LONG],
        "buzz": [s for s, _, label in items if label == "BUZZ"],
    }

printed = {}
for line in (HERE / "pairs.txt").read_text().split("\n"):
    if line.startswith("clock=") or line.startswith("sonar"):
        break
    m = re.match(r"ordered (\S+) -> (\S+) kept=(\d+) in_hunt=(\S+)", line)
    if m:
        printed[(m.group(1), m.group(2))] = (int(m.group(3)), float(m.group(4)))

names = sorted(tags)
same = near = far = 0
for a in names:
    for b in names:
        if a == b or not (tags[a]["t0"] < tags[b]["t1"] and tags[b]["t0"] < tags[a]["t1"]):
            continue
        left = max(tags[a]["t0"], tags[b]["t0"])
        right = min(tags[a]["t1"], tags[b]["t1"])
        kept = [t for t in tags[a]["buzz"] if t - WINDOW >= left and t + WINDOW <= right]
        inside = sum(1 for t in kept if any(lo <= t <= hi for lo, hi in tags[b]["hunts"]))
        got = printed.get((a, b))
        if got is None:
            word = "not printed by the program"
            far += 1
        else:
            theirs = round(got[1] * got[0])
            gap = max(abs(got[0] - len(kept)), abs(theirs - inside))
            word = "same" if gap == 0 else ("near" if gap <= 2 else "DIFFERS")
            same, near, far = same + (gap == 0), near + (0 < gap <= 2), far + (gap > 2)
            word += f" (program {theirs}/{got[0]})"
        print(f"{a} -> {b} shared {right - left:.0f} s, kept {len(kept)}, in a hunt {inside}, {word}")
print(f"ordered pairs {same + near + far}: same {same}, near {near}, differs {far}")
