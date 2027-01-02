#!/usr/bin/env python3
"""python3 recount.py   counts both rounds of the finder's test again from the single records, in the words of first.txt and second.txt, and says whether they are the same
pieces.csv: the stretches of sound. trials.csv: each hidden coda and each real call with its score by every method (empty: not found). finds.csv: the finds with the highest scores in hunting sound far from every known call.
For each method the limit is the score of the find number (finds an hour times hours) + 1 there. A trial counts as a hit if its score is above the limit. Hidden codas count from 22 dB.
The interval draws whole recordings again, 6,000 times."""
import csv, pathlib
import numpy as np
HERE = pathlib.Path(__file__).resolve().parent; rows = lambda f: list(csv.DictReader(open(HERE / f)))
P = {p["piece"]: p for p in rows("pieces.csv")}; T = rows("trials.csv"); F = rows("finds.csv")
def boot(a, rec):
    u, i = np.unique(rec, return_inverse=True); s, c = np.bincount(i, a), np.bincount(i); g = np.random.default_rng(5).integers(0, len(u), (6000, len(u)))
    return "(%.1f to %.1f)" % tuple(np.percentile(100 * s[g].sum(1) / c[g].sum(1), [2.5, 97.5]))
for rnd, names, file in (("1", ("first", "ground", "both"), "first.txt"), ("2", ("first", "ground", "both", "rows"), "second.txt")):
    O = []
    for sea in ("gulf", "pacific", "together"):
        ok = lambda p: P[p]["round"] == rnd and sea in (P[p]["sea"], "together"); hours = sum(float(p["seconds"]) for k, p in P.items() if ok(k) and p["hunting"] == "1") / 3600
        N = {n: sorted((float(f["score"]) for f in F if f["method"] == n and ok(f["piece"])), reverse=True) for n in names}
        for rate in (5, 10, 20, 40):
            for what in ("hidden", "real"):
                X = [t for t in T if t["what"] == what and ok(t["piece"]) and (what == "real" or float(t["level_db"]) >= 22)]; rec = np.array([P[t["piece"]]["recorder"] + "_" + P[t["piece"]]["recording"] for t in X])
                A = {n: np.array([float(t[n] or -99) > N[n][int(rate * hours)] for t in X], float) for n in names}; d = lambda a, b: "%+.1f %s" % (100 * (A[a] - A[b]).mean(), boot(A[a] - A[b], rec))
                O.append(f" {rate:2d}/h {what:6s} n {len(X)} in {len(set(rec))} recordings: " + " ".join(f"{n} {100 * a.mean():.1f}" for n, a in A.items()) + f" | both less first {d('both', 'first')}, less ground {d('both', 'ground')}" + (f", rows less both {d('rows', 'both')}" if "rows" in names else ""))
    was = [l for l in (HERE / file).read_text().splitlines() if "/h hidden n" in l or "/h real" in l]; print("\n".join(O)); print(file, "the same in", sum(a == b for a, b in zip(O, was)), "of", len(was), "lines\n")
