"""Twenty fairer draws of 33 other rows: does a result hang on the repeats, or does it move as easily without other codas like them?

  python3 -I fair.py tables S782M.csv INPUTS FIX      the three tables in INPUTS without 33 other rows, in FIX/fair01 to FIX/fair20
  python3 -I fair.py count OUT.csv WORK ...           after `again.py run WORK INPUTS once=... fair01=... fair20=...`: each printed line that gets a mark
                                                      without the repeats (a word such as "fails", a p across a limit, a sign), and how many of the
                                                      draws give one of its marks to the same line again. A line with a tab is a single case and
                                                      left out. The two gains of T-782 cross no limit and get no mark. For them it counts the
                                                      draws that move the gain at least as far, up or down ("as far")

The draws sham1 to sham3 of repeats.csv hold no clean coda of five clicks or more, the 33 repeats hold eight. Here each second row has a stand-in of its
own: a row of the same region with the same number of clicks and the same mark of contamination, from a recording that holds no repeat. Python's
random draws it, with the number of the draw as the seed. Start it in the root of a checkout. Only the standard library is needed.
"""
import csv
import hashlib
import json
import os
import random
import re
import sys
from collections import defaultdict
from pathlib import Path

HERE = Path(__file__).resolve()
sys.path[:0] = [str(HERE.parents[2] / "tools"), str(HERE.parent)]
DRAWS = [f"fair{n:02d}" for n in range(1, 21)]
GAINS = "experiments/typeexpiry_med.py", "wide, local, gain,"           # T-782: the third number of the first two such lines


def drawn(table):
    """repeats.csv with one more column for each draw: the codanum of the row that goes in place of the second one."""
    import repeats
    with open(table, newline="", encoding="utf-8-sig") as f:
        rows = {r["codanum"]: r for r in csv.DictReader(f)}
    pairs = repeats.listed()
    like = {c: (r["loc"], r["nclicks"], r["codacontam"].strip().lower()) for c, r in rows.items()}
    marked = {rows[p[k]]["file"] for p in pairs for k in ("first", "second")}
    for n, name in enumerate(DRAWS, 1):
        chance, taken = random.Random(n), set()
        for p in pairs:
            p[name] = chance.choice([c for c in rows if like[c] == like[p["second"]] and rows[c]["file"] not in marked and c not in taken])
            taken.add(p[name])
    return pairs


def tables(table, inputs, fix):
    import again
    import repeats
    pairs = drawn(table)
    repeats.listed = lambda: pairs
    for folder, _, files in os.walk(inputs, followlinks=True):
        for path in (Path(folder, f) for f in files):
            if path.suffix in (".csv", "") and path.stat().st_size < 2e7 and hashlib.sha256(path.read_bytes()).hexdigest() in again.HASHES:
                for name in DRAWS:
                    to = Path(fix, name, path.relative_to(inputs))
                    to.parent.mkdir(parents=True, exist_ok=True)
                    repeats.write(path, to, name, quiet=True)


def marks(a, b):
    """{number of the line in a: (marks, line of a, line of b)}. With another number of lines the words before the first number tie them."""
    import rerun
    a, b = a.splitlines(), b.splitlines()
    if len(a) == len(b):
        both = list(enumerate(zip(a, b)))
    else:
        def label(line):
            return re.split(r"[-+]?\d*\.\d+", line)[0]
        found, both = defaultdict(list), []
        for line in b:
            found[label(line)].append(line)
        for n, line in enumerate(a):
            if found[label(line)]:
                both.append((n, (line, found[label(line)].pop(0))))
    given = {}
    for n, (x, y) in both:
        kinds = rerun.difference(*(dict(out=line, err="", code=0, files={}, opened=["-"]) for line in (x, y)))[1] if x != y else ""
        if kinds:
            given[n] = set(kinds.split()), x, y
    return given


def gains(text):
    return [(float(line.split("[")[1].split()[2]), line) for line in text.splitlines() if line.startswith(GAINS[1])][:2]


def count(out, *works):
    seen = {}
    for path in (p for work in works for p in sorted(Path(work, "runs").glob("*.json"))):
        block = json.loads(path.read_text())
        passes, have = block["passes"], [d for d in DRAWS if d in block["passes"]]
        for k, step in enumerate(block["steps"]):
            if step["id"] is None or not have or "once" not in passes or passes["plain"][k]["code"] != 0:
                continue
            plain = passes["plain"][k]["out"]
            if step["program"] == GAINS[0]:
                drawn_gains = [gains(passes[d][k]["out"]) for d in have]
                for n, ((was, x), (now, y)) in enumerate(zip(gains(plain), gains(passes["once"][k]["out"]))):
                    far = sum(abs(g[n][0] - was) >= abs(now - was) for g in drawn_gains)
                    seen[step["program"], n, x] = dict(program=step["program"], mark="as far", published=x.strip(), without_repeats=y.strip(), same_mark=far, draws=len(have))
            others = [marks(plain, passes[d][k]["out"]) for d in have]
            for n, (kinds, x, y) in marks(plain, passes["once"][k]["out"]).items():
                if "\t" in x:
                    continue
                same = sum(n in o and bool(o[n][0] & kinds) for o in others)
                seen[step["program"], n, x] = dict(program=step["program"], mark=" ".join(sorted(kinds)), published=x.strip(), without_repeats=y.strip(), same_mark=same, draws=len(have))
    with open(out, "w", newline="") as f:
        w = csv.DictWriter(f, ("program", "mark", "same_mark", "draws", "published", "without_repeats"), lineterminator="\n")
        w.writeheader()
        w.writerows(seen[k] for k in sorted(seen))
    for r in seen.values():
        print(f"{r['same_mark']:2} of {r['draws']}  {r['program'].removeprefix('experiments/')}  {r['mark']}: {r['published'][:110]}")


if __name__ == "__main__":
    words = sys.argv[1:]
    if words[:1] == ["tables"] and len(words) == 4:
        tables(*words[1:])
    elif words[:1] == ["count"] and len(words) > 2:
        count(*words[1:])
    else:
        sys.exit(__doc__ if words != ["--help"] else print(__doc__))
