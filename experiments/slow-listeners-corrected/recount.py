"""A second count of the check and of the two readings, by the supervisor of the run.

Written from plan.md before the numbers of corrected.py were read. Its own loading of the
release, its own map between the two arrays, its own gates and its own match to the published
cases. The bout and listener screens are slow.bouts and slow.listeners, and the score is
slow.exposures, as the plan requires of any program.

Two side counts follow. The H2 formula of corrected.h2_of on the published tables of T-2038:
that part is no second program, it asks whether the formula gives the page's numbers. And what
became of the bouts that one array finds and the other does not.

    python3 -I -B experiments/slow-listeners-corrected/recount.py DATA > experiments/slow-listeners-corrected/recount.txt

DATA is the folder of 2022.parquet, 2023.parquet and 2024.parquet. Needs numpy and pyarrow.
"""
import csv, gzip, json, sys
from pathlib import Path
import numpy as np
import pyarrow.parquet as pq

ROOT = Path(__file__).resolve().parents[2]
sys.path[:0] = [str(ROOT / "experiments" / p) for p in ("slow-listeners", "whale-minutes", "adeon", "slow-listeners-corrected")]
import slow, listen, lander

PREFIX = {"2022": "AMAR511", "2023": "AMAR700", "2024": "AMAR370"}
turn = lambda x: (np.asarray(x) + 180) % 360 - 180


def season(data, y, corrected=False):
    old = {k: np.array(v) for k, v in json.load(open(ROOT / "experiments/slow-listeners/array.json"))[y].items()}
    new = listen.arrays()[y]
    t = pq.read_table(Path(data) / f"{y}.parquet", columns=["recording", "second", "loud", "low", "alike", "x", "y", "up"])
    rec = np.array(t.column("recording").to_pylist())
    col = {c: t.column(c).to_numpy(zero_copy_only=False).astype(float) for c in ("second", "loud", "low", "alike", "x", "y", "up")}
    v = np.column_stack([col["x"], col["y"], col["up"]])
    if not corrected:
        v = v @ np.linalg.inv(new["T"]).T @ old["T"].T
    up = new["up"] if corrected else old["up"]
    n = np.linalg.norm(v, axis=1)
    ok = (abs(n - 1) < 0.12) & (col["loud"] > 11.8) & (col["alike"] > 0.4)
    az = lander.azel(v[ok] / n[ok][:, None], np.array(up, float))[0]
    rec, sec, loud, low = rec[ok], col["second"][ok], col["loud"][ok], col["low"][ok]
    order = np.lexsort((sec, rec))
    rec, sec, loud, low, az = rec[order], sec[order], loud[order], low[order], az[order]
    cut = np.flatnonzero(rec[1:] != rec[:-1]) + 1
    seconds = {r["recording"]: int(r["seconds"]) for r in csv.DictReader(gzip.open(ROOT / f"experiments/whale-minutes/recordings/{y}.csv.gz", "rt"))}
    R, B, L = {}, {}, {}
    for name in seconds:
        R[f"{PREFIX[y]}.{name}"] = seconds[name]
    for i in np.split(np.arange(len(rec)), cut):
        if len(i) < 5:
            continue
        name = f"{PREFIX[y]}.{rec[i[0]]}"
        b = slow.bouts(sec[i], az[i], loud[i], low[i])
        if not b:
            continue
        B[name] = [dict(begin=float(q[0]), end=float(q[1]), bearing=float(q[5]), snr=float(q[6])) for q in b]
        edges = np.arange(0, R[name] + slow.BIN, slow.BIN)
        L[name] = [("listener", float(c), np.histogram(x, edges)[0], np.zeros(0, int)) for c, x in slow.listeners(sec[i], az[i], [q[5] for q in b])]
    return R, B, L


def published(years):
    R, B, L = {}, {}, {}
    for y in years:
        for r in csv.DictReader(open(ROOT / f"experiments/slow-listeners/{y}-recordings.csv")):
            R[r["recording"]] = int(r["seconds"])
        for r in csv.DictReader(open(ROOT / f"experiments/slow-listeners/{y}-bouts.csv")):
            B.setdefault(r["recording"], []).append(dict(begin=float(r["begin"]), bearing=float(r["bearing"])))
        for r in csv.DictReader(open(ROOT / f"experiments/slow-listeners/{y}-listeners.csv")):
            if r["who"] == "listener":
                L.setdefault(r["recording"], []).append(float(r["bearing"]))
    return R, B, L


def found(pub, mine):
    """Published cases found: the beginning within 0.5 s and 4 degrees (greedy, one to one), a listener within 4 degrees."""
    R, B, L = pub
    _, B2, L2 = mine
    pairs = []
    for name, rows in B.items():
        for i, p in enumerate(rows):
            for j, q in enumerate(B2.get(name, [])):
                dt, da = abs(q["begin"] - p["begin"]), abs(float(turn(q["bearing"] - p["bearing"])))
                if dt <= 0.5 and da <= 4:
                    pairs.append((dt, da, name, p["begin"], q["begin"], i, j))
    used_p, used_q = set(), set()
    for dt, da, name, pb, qb, i, j in sorted(pairs):
        if (name, i) not in used_p and (name, j) not in used_q:
            used_p.add((name, i)); used_q.add((name, j))
    bouts_all = sum(map(len, B.values()))
    cases = hit = begins = 0
    for name, v in slow.beginnings(R, B, slow.WINDOW):
        begins += 1
        i = B[name].index(v)
        for bearing in L.get(name, []):
            cases += 1
            if (name, i) in used_p and any(abs(float(turn(c - bearing))) <= 4 for _, c, _, _ in L2.get(name, [])):
                hit += 1
    return len(used_p), bouts_all, begins, cases, hit


def mean_change(mine):
    R, B, L = mine
    e = slow.exposures(R, B, L)
    return len(e), float((e[:, 2] - e[:, 1]).mean()), sum(map(len, B.values())), sum(1 for _ in slow.beginnings(R, B, slow.WINDOW))


def published_h2(years):
    """corrected.h2_of, fed the published bouts and listener strings."""
    import corrected
    results = []
    for y in years:
        seconds = {r["recording"]: int(r["seconds"]) for r in csv.DictReader(open(ROOT / f"experiments/slow-listeners/{y}-recordings.csv"))}
        bouts, heard = {}, {}
        for r in csv.DictReader(open(ROOT / f"experiments/slow-listeners/{y}-bouts.csv")):
            bouts.setdefault(r["recording"], []).append((float(r["begin"]), float(r["end"])))
        for r in csv.DictReader(open(ROOT / f"experiments/slow-listeners/{y}-listeners.csv")):
            if r["who"] == "listener":
                heard.setdefault(r["recording"], []).append({"bins": [int(ch, 36) for ch in r["clicks_in_5s"]]})
        for name in seconds:
            results.append({"year": y, "name": name, "seconds": seconds[name],
                            "frames": {"published": {"bouts": sorted(bouts.get(name, [])), "listeners": heard.get(name, [])}}})
    return corrected.h2_line("H2", corrected.h2_of(results, "published", years))


def alone(X, Y):
    """Bouts of X with no bout of Y that begins within 0.5 s in the same recording, by what Y has there."""
    total = overlap = apart = empty = 0
    for name, rows in X.items():
        for p in rows:
            total += 1
            peers = Y.get(name, [])
            if any(abs(q["begin"] - p["begin"]) <= 0.5 for q in peers):
                continue
            if any(q["begin"] < p["end"] and p["begin"] < q["end"] for q in peers):
                overlap += 1
            elif peers:
                apart += 1
            else:
                empty += 1
    return total, overlap, apart, empty


if __name__ == "__main__":
    data = sys.argv[1]
    per = {frame: {y: season(data, y, frame == "corrected") for y in ("2022", "2023", "2024")} for frame in ("earlier", "corrected")}
    print("A second count, by a program that shares only slow.bouts, slow.listeners and slow.exposures with corrected.py")
    for frame in ("earlier", "corrected"):
        for years in (("2022", "2024"), ("2023",)):
            mine = tuple({k: v for y in years for k, v in per[frame][y][s].items()} for s in range(3))
            line = f"{frame} {'+'.join(years)}:"
            if frame == "earlier":
                fb, nb, begins, cases, hit = found(published(years), mine)
                line += f" published bouts found {fb} of {nb}, published cases found {hit} of {cases} at {begins} beginnings;"
            n, m, nb2, nbeg = mean_change(mine)
            print(line, f"rebuilt bouts {nb2}, beginnings {nbeg}, cases {n}, mean change {m:+.6f}")
    print()
    print("The H2 formula of corrected.h2_of on the published tables of T-2038. The page has -0.66, p = 0.2029, and -0.85, p = 0.1827")
    for years in (("2022", "2024"), ("2023",)):
        print(f"{'+'.join(years)} published tables: {published_h2(years)}")
    print()
    print("Bouts with no bout under the other array that begins within 0.5 s in the same recording")
    sums = {}
    for y in ("2022", "2023", "2024"):
        for tag, a, b in (("earlier only", "earlier", "corrected"), ("corrected only", "corrected", "earlier")):
            total, overlap, apart, empty = alone(per[a][y][1], per[b][y][1])
            sums[tag] = [u + v for u, v in zip(sums.get(tag, [0, 0, 0, 0]), (total, overlap, apart, empty))]
            print(f"{y} {tag}: {overlap + apart + empty} of {total}; {overlap} overlap a bout there in time, {apart} are beside a bout that does not overlap, {empty} are in a recording with no bout there")
    for tag, (total, overlap, apart, empty) in sums.items():
        print(f"all three seasons {tag}: {overlap + apart + empty} of {total}; {overlap} overlap, {apart} beside, {empty} alone")
