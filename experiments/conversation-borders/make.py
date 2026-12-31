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
  … --elsewhere 7   the control: as many borders at other codas of the same recordings, drawn with seed 7. On sw061b both tables get the same ones
  … --rows 838      stop unless so many codas of S19A stand in a recording with several conversations

S19A.csv can be the published table or one that mend.py (T-4592) wrote. OUT is a folder, the copies in it are called S19A.csv and dialogues.csv.
The conversations come from the column Bout of S19A. S01 has no such column: a coda there takes the conversation of the coda of S19A that starts
nearest in time on the same tag, as in experiments/number-scope/make.py (#2623) by @makifag. Whale 1 wears the tag and keeps her number.
Whale 2 of conversation 7 becomes 702, as in #2618 by @NikitaZhidkov. A recording is named by the second of its first coda: sw061b00-04021.
None of the four recordings with several conversations has an underscore in its name, and many programs leave out a recording without one.
So the new names have none either, and in alphabetical order they stay where the old one stood. Prints counts only. Python 3.11 or later, standard library only."""
import argparse, bisect, csv, io, random
from collections import defaultdict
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


def moved(talk, order, seed, name):
    """As many borders as before, at other codas of the same recording."""
    cuts = sum(talk[a] != talk[b] for a, b in zip(order, order[1:]))
    new, k = set(random.Random(f"{seed} {name}").sample(range(1, len(order)), cuts)), 0
    for i, row in enumerate(order):
        k += i in new
        talk[row] = 1000 + k


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("s19a"); p.add_argument("dialogues"); p.add_argument("out", type=Path); p.add_argument("what", choices=["recordings", "numbers", "both", "names", "title"])
    p.add_argument("--all-tags", action="store_true"); p.add_argument("--elsewhere", type=int); p.add_argument("--rows", type=int)
    a = p.parse_args()
    a.out.mkdir(parents=True, exist_ok=True)
    s19a, s01 = read(a.s19a), read(a.dialogues)
    starts = defaultdict(list)
    for r in s19a[0]:
        starts[r["Tag"].lower()].append((float(r["TsTo"]), whole(r["Bout"])))
    for v in starts.values():
        v.sort()

    def nearest(r):
        tag = r["REC"][:6]
        t, v = float(r["TsTo"]) - LATE.get(tag, 0), starts[tag]
        i = bisect.bisect(v, (t,))
        return min((abs(t - u), b) for u, b in v[max(i - 1, 0):i + 1])

    far = 0
    for (rows, text), file in ((s19a, "S19A.csv"), (s01, "dialogues.csv")):
        talk = {}
        for i, r in enumerate(rows):
            if file == "S19A.csv":
                talk[i] = whole(r["Bout"])
            else:
                gap, talk[i] = nearest(r)
                far += gap > .1
        files = defaultdict(list)
        for i, r in enumerate(rows):
            files[r["REC"]].append(i)
        several, borders, changed = 0, 0, set()
        for name, own in files.items():
            own.sort(key=lambda i: float(rows[i]["TsTo"]))
            if len({talk[i] for i in own}) > 1:
                several += len(own)
                if a.elsewhere is not None and not (file == "dialogues.csv" and name.startswith("sw061b")):
                    moved(talk, own, a.elsewhere, name)
                    if file == "S19A.csv":                         # S01 takes the moved borders of this tag from here
                        starts[rows[own[0]]["Tag"].lower()] = sorted((float(r["TsTo"]), talk[i]) for i, r in enumerate(rows) if r["Tag"] == rows[own[0]]["Tag"])
                borders += sum(talk[x] != talk[y] for x, y in zip(own, own[1:]))
                if a.what in ("recordings", "both", "title"):
                    first = {}
                    for i in own:
                        first.setdefault(talk[i], whole(rows[i]["TsTo"]))
                    for i in own:
                        rows[i]["REC"] = f"{name}-{0 if a.what == 'title' else first[talk[i]]:05d}"
                        changed.add(i)
        if a.what in ("numbers", "both", "names"):
            for i, r in enumerate(rows):
                if whole(r["Whale"]) != 1 and (a.all_tags or r["REC"].startswith("sw061b")):
                    r["Whale"] = str(100 + whole(r["Whale"])) if a.what == "names" else f"{talk[i]}{whole(r['Whale']):02d}"
                    changed.add(i)
        if file == "S19A.csv" and a.rows not in (None, several):
            raise SystemExit(f"{several} codas stand in a recording with several conversations, not {a.rows}")
        write(a.out / file, rows, text)
        print(f"{file}: {len(rows)} codas, {len(files)} recordings, {several} codas in those with several conversations, {borders} borders there, {len(changed)} codas changed")
    print(f"codas of S01 more than 0.1 s from any of S19A: {far}")


if __name__ == "__main__":
    main()
