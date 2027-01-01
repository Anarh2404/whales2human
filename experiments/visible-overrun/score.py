"""Visible counts at a recorded return. Run from repository root with DATA."""
import csv
import runpy
import sys
from bisect import bisect_left
from collections import defaultdict
from itertools import product
from pathlib import Path


def flags(previous, cue, answer):
    return cue > previous, answer > previous


def compare(rows):
    n = len(rows)
    marked = sum(x for x, y in rows)
    longer = sum(y for x, y in rows)
    hits = sum(x and y for x, y in rows)
    wins = hits * (n - marked - longer + hits)
    losses = (marked - hits) * (longer - hits)
    low = n * max(0, marked + longer - n) - marked * longer
    high = n * min(marked, longer) - marked * longer
    return wins, losses, marked * (n - marked), low, high


def disputed():
    lines = set()
    for name in ("tools/shared-clicks.csv", "tools/coda-pairs.csv"):
        with open(name) as stream:
            for row in csv.DictReader(stream):
                if row["table"] == "S19A":
                    lines.update((int(row["line"]), int(row["other_line"])))
    with open("experiments/s19a-rows/rows.csv") as stream:
        lines.update(int(row["line"]) for row in csv.DictReader(stream))
    return lines


def returns(source):
    ticks = source["ticks"]
    clip = source["category"]
    flagged = disputed()
    count = cues = 0
    for (tag, rec), (own, _, clicks) in sorted(source["groups"].items()):
        for prior, target in zip(own, own[1:]):
            t, q, _ = target
            p = prior[1]
            previous = bisect_left(ticks[p], t)
            left = ticks[p][previous - 1]
            if t - left > 30:
                continue
            count += 1
            index = bisect_left(clicks, (t,))
            if not index or clicks[index - 1][0] <= left:
                continue
            cues += 1
            u, a, visible = clicks[index - 1]
            if clip(previous) == 8:
                continue
            x, y = flags(clip(previous), visible, source["classes"][q])
            yield (tag, rec, clip(previous)), (t, x, y, t-u <= u-left,
                                             flagged.isdisjoint([p, a, q]))
    if (count, cues) != (991, 547):
        raise ValueError((count, cues))


def groups_for(sample, mode):
    groups = defaultdict(list)
    for key, (t, x, y, recent, clean) in sample:
        if mode == "clean" and not clean:
            continue
        if mode == "timing":
            key = (*key, recent)
        groups[key].append((t, x, y))
    return groups


def summarize(sample, mode):
    used = variable = wins = losses = pairs = low = high = 0
    for group in groups_for(sample, mode).values():
        rows = [(x, y) for t, x, y in group]
        if mode == "rotate":
            rows = [(prev[1], cur[2]) for prev, cur in zip(group[-1:] + group[:-1], group)]
        if mode == "near":
            cross = [(a, b) for a, b in product(group, repeat=2)
                     if a[1] and not b[1] and abs(a[0] - b[0]) <= 60]
            used += len({r[0] for pair in cross for r in pair})
            w = sum(a[2] and not b[2] for a, b in cross)
            l = sum(b[2] and not a[2] for a, b in cross)
            total = len(cross)
        else:
            w, l, total, lo, hi = compare(rows)
            low += lo
            high += hi
            if total:
                used += len(rows)
        variable += bool(w + l)
        wins += w
        losses += l
        pairs += total
    result = [len(sample), used, variable, wins, losses, pairs]
    if pairs:
        result.append(round((wins - losses) / pairs, 6))
        if mode in ("primary", "timing"):
            result.extend([round(low / pairs, 6), round(high / pairs, 6)])
    return result


if __name__ == "__main__":
    sample = list(returns(runpy.run_path("experiments/count-at-entry/check.py")))
    print("eligible", len(sample))
    for x in (True, False):
        outcomes = [r[2] for _, r in sample if r[1] == x]
        print("flag", x, sum(outcomes), len(outcomes))
    print("sample, used, discordant groups, wins, losses, pairs, D, [min, max]")
    for mode in ("primary", "rotate", "near", "timing", "clean"):
        print(mode, *summarize(sample, mode))
    for day in sorted({key[0][:3] for key, row in sample}):
        day_rows = [item for item in sample if item[0][0][:3] == day]
        rest = [item for item in sample if item[0][0][:3] != day]
        print(day, *summarize(day_rows, "primary"), "timing", *summarize(day_rows, "timing"),
              "omit", summarize(rest, "primary")[6:7])
