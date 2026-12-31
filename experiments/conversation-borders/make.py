"""Copies of S19A and of S01's dialogues in which a caller number, or a recording, ends with the conversation. Plan: plan.md

  python3 -I experiments/conversation-borders/make.py S19A.csv dialogues.csv OUT recordings    each conversation is a recording of its own
  python3 -I experiments/conversation-borders/make.py S19A.csv dialogues.csv OUT numbers       on the tag of 2 March 2015 (sw061b) each other whale of
                                                                                               each conversation gets a number of its own
  python3 -I experiments/conversation-borders/make.py S19A.csv dialogues.csv OUT both          the two together
  python3 -I experiments/conversation-borders/make.py S19A.csv dialogues.csv OUT names         the control for programs that ask for "whale 2": on sw061b
                                                                                               she is 102 everywhere, 3 is 103, and nothing else changes
  python3 -I experiments/conversation-borders/make.py S19A.csv dialogues.csv OUT title         the control for programs that know a recording by its name:
                                                                                               sw061b00 is sw061b00-00000 in all its rows
  … --all-tags      new numbers on every tag and not on sw061b only, where the numbers are known to start again
  … --elsewhere 7   the control: as many borders at other codas of the same recordings, drawn with seed 7. None stands where a conversation begins.
                    S01 has sw061b in three recordings with 34 of its 36 borders inside them, so 34 of the 36 moved ones are there too
  … --rows 838      stop unless so many codas of S19A stand in a recording with several conversations

S19A.csv can be the published table or one that mend.py (T-4592) wrote. OUT is a folder, the copies in it are called S19A.csv and dialogues.csv.
The conversations come from the column Bout of S19A. S01 has no such column: a coda there takes the conversation of the coda of S19A that starts
nearest in time on the same tag, as in experiments/number-scope/make.py (#2623) by @makifag. Whale 1 wears the tag and keeps her number.
Whale 2 of conversation 7 becomes 702, as in #2618 by @NikitaZhidkov. A recording is named by the second of its first coda: sw061b00-04021.
If two begin in the same second, which only moved borders bring about, the later one is sw061b00-04021b.
None of the four recordings with several conversations has an underscore in its name, and many programs leave out a recording without one.
So the new names have none either, and in alphabetical order they stay where the old one stood. The program stops if a recording does not get
as many borders and names as it should. Prints counts only. Python 3.11 or later, standard library only."""
import argparse, bisect, csv, io, random
from collections import Counter, defaultdict
from pathlib import Path

LATE = {"sw133a": 7446.3}                                          # S01 counts the seconds of this tag from another moment (#2605)


def read(path):
    text = Path(path).read_bytes().decode("utf-8")
    rows = list(csv.DictReader(io.StringIO(text.removeprefix("\ufeff"), newline="")))
    return rows, text


def write(path, rows, text):
    """As the published file was written: its line ends, its first mark and no line end after the last row if it had none."""
    out = io.StringIO(newline="")
    w = csv.DictWriter(out, list(rows[0]), lineterminator="\r\n" if "\r\n" in text else "\n")
    w.writeheader()
    w.writerows(rows)
    new = out.getvalue() if text.endswith("\n") else out.getvalue().rstrip("\r\n")
    Path(path).write_bytes((("\ufeff" if text.startswith("\ufeff") else "") + new).encode())


def whole(x):
    return int(float(x))


def places(own, talk):
    """Where in a row of codas another conversation begins"""
    return {k for k in range(1, len(own)) if talk[own[k - 1]] != talk[own[k]]}


def draw(seed, name, free, cuts):
    return {*random.Random(f"{seed} {name}").sample(sorted(free), cuts)}


def elsewhere(seed, long, talk, near):
    """As many borders in each recording as before, at codas where no conversation begins"""
    for name, own in long[0].items():
        real, place, new = places(own, talk[0]), {i: k for k, i in enumerate(own)}, {}
        parts = {part: [place[near[i]] for i in codas] for part, codas in long[1].items() if part.startswith(name[:6])}
        for part, at in parts.items():                             # these are borders in both tables
            new[part] = draw(seed, part, {*at} - {at[0]} - real, len(places(long[1][part], talk[1])))
        shared = set().union(*new.values())
        both = shared | draw(seed, name, {*range(1, len(own))} - real - shared, len(real) - len(shared))
        for k, i in enumerate(own):
            talk[0][i] = 1000 + sum(b <= k for b in both)
        for part, at in parts.items():                             # a conversation has the number that it has in S19A
            for i, k in zip(long[1][part], at):
                talk[1][i] = talk[0][own[max((b for b in new[part] if b <= k), default=at[0])]]
    for name, codas in long[1].items():
        if not any(name.startswith(other[:6]) for other in long[0]):
            real = places(codas, talk[1])
            new = draw(seed, name, {*range(1, len(codas))} - real, len(real))
            for k, i in enumerate(codas):
                talk[1][i] = 1000 + sum(b <= k for b in new)


def names(name, own, rows, talk):
    """A name for each conversation of a recording"""
    new, begun = {}, Counter()
    for i in own:
        if talk[i] not in new:
            second = f"{whole(rows[i]['TsTo']):05d}"
            new[talk[i]] = f"{name}-{second}{'abcdefghijklmnopqrstuvwxyz'[begun[second]] if begun[second] else ''}"
            begun[second] += 1
    return new


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("s19a"); p.add_argument("dialogues"); p.add_argument("out", type=Path); p.add_argument("what", choices=["recordings", "numbers", "both", "names", "title"])
    p.add_argument("--all-tags", action="store_true"); p.add_argument("--elsewhere", type=int); p.add_argument("--rows", type=int)
    a = p.parse_args()
    a.out.mkdir(parents=True, exist_ok=True)
    tables = [read(a.s19a), read(a.dialogues)]
    talk, starts, near, far = [{i: whole(r["Bout"]) for i, r in enumerate(tables[0][0])}, {}], defaultdict(list), {}, 0
    for i, r in enumerate(tables[0][0]):
        starts[r["Tag"].lower()].append((float(r["TsTo"]), talk[0][i], i))
    for v in starts.values():
        v.sort()
    for i, r in enumerate(tables[1][0]):
        tag = r["REC"][:6]
        t, v = float(r["TsTo"]) - LATE.get(tag, 0), starts[tag]
        k = bisect.bisect(v, (t,))
        gap, talk[1][i], near[i] = min((abs(t - u), b, n) for u, b, n in v[max(k - 1, 0):k + 1])
        far += gap > .1

    long, borders = [], []                                         # the recordings with several conversations, their codas in time order
    for n, (rows, _) in enumerate(tables):
        files = defaultdict(list)
        for i in sorted(range(len(rows)), key=lambda i: float(rows[i]["TsTo"])):
            files[rows[i]["REC"]].append(i)
        long.append({name: own for name, own in files.items() if len({talk[n][i] for i in own}) > 1})
        borders.append({name: len(places(own, talk[n])) for name, own in long[n].items()})
    if a.elsewhere is not None:
        elsewhere(a.elsewhere, long, talk, near)

    for n, ((rows, text), file) in enumerate(zip(tables, ("S19A.csv", "dialogues.csv"))):
        several, changed = sum(map(len, long[n].values())), set()
        for name, own in long[n].items():
            new, cuts = names(name, own, rows, talk[n]), len(places(own, talk[n]))
            if not cuts == borders[n][name] == len({*new.values()}) - 1:
                raise SystemExit(f"{file}, {name}: {borders[n][name]} borders are published, the copy has {cuts} and {len({*new.values()})} names")
            if a.what in ("recordings", "both", "title"):
                for i in own:
                    rows[i]["REC"] = f"{name}-00000" if a.what == "title" else new[talk[n][i]]
                changed |= {*own}
        if a.what in ("numbers", "both", "names"):
            for i, r in enumerate(rows):
                if whole(r["Whale"]) != 1 and (a.all_tags or r["REC"].startswith("sw061b")):
                    r["Whale"] = str(100 + whole(r["Whale"])) if a.what == "names" else f"{talk[n][i]}{whole(r['Whale']):02d}"
                    changed.add(i)
        if n == 0 and a.rows not in (None, several):
            raise SystemExit(f"{several} codas stand in a recording with several conversations, not {a.rows}")
        write(a.out / file, rows, text)
        print(f"{file}: {len(rows)} codas, {several} of them in recordings with several conversations. Borders there: "
              + ", ".join(f"{name} {k}" for name, k in sorted(borders[n].items())) + f". {len(changed)} codas changed")
    print(f"codas of S01 more than 0.1 s from any of S19A: {far}")


if __name__ == "__main__":
    main()
