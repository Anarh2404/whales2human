"""Fixed weight per encounter, signs shared by UTC call date."""
from bisect import bisect_left
from collections import defaultdict
from fractions import Fraction
from math import lcm, log, log1p
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parent))
import finer


def sums(values):
    out = [0]
    for v in values:
        out = [s + sign*v for sign in (-1, 1) for s in out]
    return out


def signs(values):
    scale = lcm(*(x.denominator for x in values))
    xs = [int(x * scale) for x in values if x]
    half = len(xs)//2
    goal = sum(xs)
    right = sorted(sums(xs[half:]))
    hits = sum(len(right)-bisect_left(right, goal-v) for v in sums(xs[:half]))
    return Fraction(hits, 2**len(xs))


def rate(pieces, m):
    half = [w for t, w in pieces if m-1830 < t <= m-30]
    late = [w for t, w in pieces if m-930 < t <= m-30]
    share = round(sum(w <= -0.3 for w in late) / (len(late)+3), 4)
    return -8.40 + 1.63*log1p(len(half)) + 1.02*share


def choices(panel, parts):
    for rec, row, whole, _ in panel.values():
        target = row[0]
        if target.age is None:
            continue
        pieces = [(int(r["at"]), float(r["way"])) for r in parts[rec["encounter"]]]
        ref = rate(pieces, 0)
        options = []
        for m in sorted(whole - {0}):
            if finer.score.match(target.age, row[m].age, 180):
                options.append((abs(row[m].age-target.age), abs(rate(pieces, m)-ref), -m, row[m].count))
        if not options:
            continue
        activity = [x for x in options if x[1] <= log(1.5)]
        means = Fraction(sum(x[-1] for x in options), len(options))
        controls = [means, min(options)[-1], min(activity)[-1] if activity else None]
        yield int(float(rec["clock"])//86400), target.count, controls


def summarize(eligible, variant):
    daily = defaultdict(Fraction)
    n = obs = 0
    for date, count, controls in eligible:
        if controls[variant] is not None:
            n += 1
            obs += count
            daily[date] += count - controls[variant]
    if not n:
        return None
    diff = sum(daily.values())
    left = [diff-x for x in daily.values()]
    bounds = None if len(left) == 1 else (min(left), max(left))
    return n, obs, obs-diff, len(daily), sum(x != 0 for x in daily.values()), signs(daily.values()), bounds


def panels():
    known = finer.read(finer.ROOT/"known/encounters.csv")
    old = set().union(*(finer.days(r) for r in known))
    opened = {r["call"] for r in finer.read(finer.ROOT/"opened.csv")}
    for name in ("known", "pacific", "new"):
        parts = finer.grouped(name, "pieces")
        for limited in ([False, True] if name == "new" else [False]):
            panel = finer.reconstruct(name, limited)
            filters = [("all", False, False)]
            if name == "new":
                filters += [("dates", True, False), ("both", True, True), ("unopened", False, True)]
            for label, dates, exclude in filters:
                subset = {c: x for c, x in panel.items()
                          if not (dates and old & finer.days(x[0])) and not (exclude and c in opened)}
                yield name, limited, label, subset, parts


if __name__ == "__main__":
    for line in Path("group.sha256").read_text().splitlines():
        digest, file = line.split()
        assert finer.hashlib.sha256(Path(file).read_bytes()).hexdigest() == digest, file
    print("sample   control   N obs   other days varying   signTail    omit one date")
    for _, _, label, subset, parts in panels():
        eligible = list(choices(subset, parts))
        for i, method in enumerate(("mean", "one", "activity")):
            result = summarize(eligible, i)
            if result is None:
                print(label, method, "abstain")
                continue
            n, obs, alt, dates, varying, p, bounds = result
            span = "%+.3f %+.3f" % bounds if bounds else "unavailable"
            print(f"{label:8} {method:8} {n:2} {obs:3} {float(alt):7.3f} {dates:3} {varying:6}"
                  f" {float(p):11.7f}   {span}")
