"""Six pairs of opposite predictions taken from other sciences, each scored once. The rules are in plan.md.

    score.py test
    score.py count S19A.csv S06_DIR S06_MORE_DIR CLALL.txt GULF_PACE_DIR     who qualifies, no result
    score.py score S19A.csv S06_DIR S06_MORE_DIR CLALL.txt GULF_PACE_DIR

NumPy and SciPy. S19A, S06 and S429C are described in SOURCES.md. GULF_PACE_DIR is experiments/gulf-pace of this repository.
"""
import collections
import csv
import glob
import gzip
import re
import sys
from datetime import datetime, timezone

import numpy as np
import scipy.io
from scipy.stats import rankdata

DRAWS, PAIRS = 4000, 6
OFF = 30625  # s, the tag of sw14_106a came off here and floated up, T-298
SCALES = 4, 6, 8, 11, 16, 23, 32
NEAR = 0.002, 0.005, 0.01, 0.02, 0.05
TABLES = "canyon2018", "rest2018", "canyon2019", "slope2019"


def calls(path):
    """tag -> calls in time order. A wearer's call that two tags of one day both give to their own wearer gets an unknown owner (rule of experiments/way-down/score.py)"""
    T = collections.defaultdict(list)
    with open(path) as f:
        r = csv.reader(f)
        head = next(r)
        c = {k: head.index(k) for k in ("Tag", "TsTo", "Duration", "guy_coda_type", "Focal", "nClicks", "ICI1", "Whale")}
        for x in r:
            tag, t = x[c["Tag"]][2:], float(x[c["TsTo"]])
            if not (tag == "106a" and t > OFF):
                gaps = np.array([float(e or 0) for e in x[c["ICI1"]:c["ICI1"] + 40]])
                T[tag].append(dict(t=t, end=t + float(x[c["Duration"]]), length=float(x[c["Duration"]]), own=x[c["Focal"]], whale=x[c["Whale"]], n=int(float(x[c["nClicks"]])), type=x[c["guy_coda_type"]],
                                   gaps=gaps, clicks=t + np.r_[0, np.cumsum(gaps[gaps > 0])]))
    for a in T:
        for b in T:
            if a < b and a[:-1] == b[:-1]:
                A, B = ([x for x in T[k] if x["own"] == "1.0"] for k in (a, b))
                m = [(x, y, y["t"] - x["t"]) for x in A for y in B if x["n"] == y["n"] and np.abs(x["gaps"][:12] - y["gaps"][:12]).max() < .003]
                if m:
                    o = np.array([d for *_, d in m])
                    best = max(o, key=lambda d: (np.abs(o - d) < 3).sum())
                    if (np.abs(o - best) < 3).sum() >= 3:
                        for x, y, d in m:
                            if abs(d - best) < 3:
                                x["own"] = y["own"] = ""
    return {k: sorted(v, key=lambda x: x["t"]) for k, v in T.items()}


def depths(dirs):
    Z = {}
    for f in sorted(g for d in dirs for g in glob.glob(d + "/sw*prh*.mat")):
        tag = re.search(r"sw\d\d_(\d+[a-z])", f)[1]
        if tag not in Z:
            m = scipy.io.loadmat(f, variable_names=["p", "fs"])
            Z[tag] = float(m["fs"].squeeze()), np.nan_to_num(m["p"].ravel())
    return Z


def under(Z, tag, a, b):
    """is the tag deeper than 1 m from a to b (s)? Shallower than that the table often lists nothing, T-1487"""
    if tag not in Z:
        return False
    fs, z = Z[tag]
    i, j = int(a * fs), int(b * fs) + 1
    return 0 <= i and j <= len(z) and z[i:j].min() > 1


def kinetics_cases(T, Z):
    out = collections.defaultdict(list)
    for tag, C in T.items():
        own = [x["t"] for x in C if x["own"] == "1.0"]
        for a, b in zip(own, own[1:] + [np.inf]):
            if under(Z, tag, a, a + 10):
                out[tag[:3]].append([b - a])
    return out


def kinetics(A):
    g = A[:, 0]
    h = lambda a, b: -np.log(1 - ((g >= a) & (g < b)).sum() / (g >= a).sum()) / (b - a)
    return np.log(h(6, 10) / h(2, 4))


def repair_cases(T, Z):
    out = collections.defaultdict(list)
    for tag, C in T.items():
        own, other, unknown = ([x for x in C if x["own"] == k] for k in ("1.0", "0.0", ""))
        for w in own:
            s, e = w["t"], w["end"]
            if any(u["t"] < e + 10 and u["end"] > s - 3 for u in unknown) or not under(Z, tag, s, e + 10):
                continue
            if any(o["t"] <= s < o["end"] for o in other):
                continue                                                       # the wearer came in on top of another whale
            over = [o for o in other if s < o["t"] < e]
            if any((np.abs(o["clicks"][:, None] - w["clicks"]).min(1) < .001).sum() >= 2 for o in over):
                continue                                                       # perhaps one call entered twice, T-2524
            clean = not over and any(e <= o["t"] <= e + 2 for o in other)
            if over or clean:
                nxt = [x for x in own if e < x["t"] <= e + 10]
                before = sum(s - 20 <= x["t"] < s for x in own)
                out[tag[:3]].append([bool(over), bool(nxt), min(before, 3), any(x["type"] == w["type"] for x in nxt)])
    return out


def repair(A, col=1):
    num = den = 0
    for k in range(4):
        o, c = (A[(A[:, 0] == g) & (A[:, 2] == k)] for g in (1, 0))
        if len(o) and len(c):
            num += len(o) * (o[:, col].mean() - c[:, col].mean())
            den += len(o)
    return num / den if den else np.nan


def gas_cases(T, Z):
    out = collections.defaultdict(list)
    for tag, C in T.items():
        if tag in Z:
            fs, z = Z[tag]
            R = np.array([[np.log2(1 + max(z[int(x["t"] * fs)], 0) / 10), x["n"], x["length"]] for x in C if x["own"] == "1.0" and int(x["t"] * fs) < len(z)])
            if len(R):
                out[tag[:3]] += list(R - R.mean(0))
    return out


def gas(A, col=1):
    return (A[:, 0] * A[:, col]).sum() / (A[:, 0] ** 2).sum()


def icon_cases(T, Z):
    out = collections.defaultdict(list)
    for tag, C in T.items():
        if tag in Z:
            fs, z = Z[tag]
            deep = np.diff((z > 30).astype(int))
            for i in np.flatnonzero(deep == 1):
                j = np.flatnonzero(deep[i + 1:] == -1)
                last = [x for x in C if x["own"] == "1.0" and (i + 1) / fs - 300 <= x["t"] < (i + 1) / fs]
                if len(j) and z[i + 1:i + 2 + j[0]].max() >= 300 and last:
                    out[tag[:3]].append([last[-1]["length"], (j[0] + 1) / fs, last[-1]["n"], z[i + 1:i + 2 + j[0]].max()])
    return out


def icon(A, x=0, y=1):
    a, b = rankdata(A[:, x]), rankdata(A[:, y])
    return np.corrcoef(a, b)[0, 1] if len(A) > 2 and a.std() and b.std() else np.nan


def pace_cases(folder):
    """per pair of whales heard at once: does it pass the echo screen, moments nearer than each of NEAR at once and with one whale shifted"""
    out = collections.defaultdict(list)
    for k in TABLES:
        W = collections.defaultdict(list)
        with gzip.open(f"{folder}/minutes-{k}.csv.gz", "rt") as f:
            for r in csv.DictReader(f):
                if float(r["interval"]) > 0:
                    W[r["whale"]].append((float(r["time"]), np.log(float(r["interval"]))))
        W = {w: np.array(sorted(v)) for w, v in W.items()}
        for q in csv.DictReader(open(f"{folder}/pairs-{k}.csv")):
            if float(q["seconds"]) >= 300 and float(q["apart"]) >= 0.04 and q["whale"] in W and q["other"] in W:
                a, b = W[q["whale"]], W[q["other"]]
                row, at = [float(q["repeats"]) <= 0.2 and not float(q["twin"]) > 0.25], common(a, b)   # the echo screen of pace.py
                for group in ((0,), (-600, -300, 300, 600)):
                    d = np.concatenate([near(a, b, s) for s in group])
                    row += [(abs(d) < x).sum() for x in NEAR]
                if at is not None:
                    out[datetime.fromtimestamp(at, timezone.utc).strftime("%Y-%m-%d")].append(row)
    return out


def match(a, b, s):
    i = np.clip(np.searchsorted(b[:, 0], a[:, 0] + s), 1, len(b) - 1)
    i -= (a[:, 0] + s - b[i - 1, 0]) < (b[i, 0] - a[:, 0] - s)
    return i, abs(b[i, 0] - a[:, 0] - s) <= 15


def near(a, b, s):
    """logarithm of the interval of a less that of b taken s seconds later, where b has a reading within 15 s"""
    if len(b) < 2:
        return np.zeros(0)
    i, ok = match(a, b, s)
    return a[ok, 1] - b[i[ok], 1]


def common(a, b):
    if len(b) < 2:
        return None
    _, ok = match(a, b, 0)
    return a[ok, 0][0] if ok.any() else None


def pace(A, screen, k=1):
    A = A[A[:, 0] == 1] if screen else A
    return A[:, 1 + k].sum() / A[:, 5].sum() - A[:, 6 + k].sum() / A[:, 10].sum()


def fluctuation(x):
    """squared distance from a straight line and number of points, in windows of each of SCALES, of the running sum of x less its mean (Peng et al. 1994)"""
    y, out = np.cumsum(x - x.mean()), []
    for n in SCALES:
        w, t = y[:len(y) // n * n].reshape(-1, n), np.arange(n) - (n - 1) / 2
        r = w - w.mean(1, keepdims=True) - np.outer(w @ t / (t @ t), t)
        out.append(((r ** 2).sum(), r.size))
    return np.array(out)


def alpha(runs):
    F = sum(fluctuation(x) for x in runs)
    return np.polyfit(np.log(SCALES), 0.5 * np.log(F[:, 0] / F[:, 1]), 1)[0]


def memory_cases(path):
    T = collections.defaultdict(list)
    with open(path) as f:
        next(f)
        for line in f:
            _, t, tag, _ = line.split()
            T[tag.strip('"')].append(float(t))
    out = collections.defaultdict(list)
    for tag, t in T.items():
        d = np.diff(np.sort(t))
        ok = (d >= 0.2) & (d <= 2.5)
        edge = np.flatnonzero(np.diff(np.r_[0, ok, 0]))
        runs = [d[a:b] for a, b in zip(edge[::2], edge[1::2]) if b - a >= 128]
        if sum(map(len, runs)) >= 1000:
            out[tag[:-1]].append([alpha(runs), sum(map(len, runs))])
    return out


def memory(A):
    return A[:, 0].mean() - 1


def verdict(name, cases, stat, plus, minus, enough, rng, note=""):
    days = sorted(d for d in cases if len(cases[d]))
    A = {d: np.array(cases[d], float) for d in days}
    n = sum(len(A[d]) for d in days)
    if not enough(n, len(days)):
        return print(f"{name}: no verdict, too few: {n} cases on {len(days)} days {note}")
    value = stat(np.concatenate([A[d] for d in days]))
    boot = np.array([stat(np.concatenate([A[days[i]] for i in rng.integers(0, len(days), len(days))])) for _ in range(DRAWS)])
    boot = boot[np.isfinite(boot)]
    lo, hi, slo, shi = np.percentile(boot, [2.5, 97.5, 2.5 / PAIRS, 100 - 2.5 / PAIRS])
    heavy = max(days, key=lambda d: len(A[d]))
    without = stat(np.concatenate([A[d] for d in days if d != heavy]))
    side = plus if value > 0 else minus
    word = f"DECIDED, {side}" if (slo > 0 or shi < 0) and without * value > 0 else f"lead, {side}" if lo > 0 or hi < 0 else "undecided"
    print(f"{name}: {value:+.3f} ({lo:+.3f} to {hi:+.3f}; strict {slo:+.3f} to {shi:+.3f}), {n} cases, {len(days)} days, without the heaviest day ({heavy}, {len(A[heavy])}) {without:+.3f}: {word} {note}")
    return value, lo, hi, slo, shi, without


def test():
    rng = np.random.default_rng(0)
    white, walk = rng.normal(size=(200, 400)), np.cumsum(rng.normal(size=(200, 400)), 1)
    a, b = alpha(list(white)), alpha(list(walk))
    assert abs(a - 0.5) < 0.12 and abs(b - 1.5) < 0.12, (a, b)
    g = np.r_[rng.exponential(5, 20000)][:, None]
    assert abs(kinetics(g)) < 0.1, kinetics(g)                                 # no memory: the chance per second does not change
    assert kinetics(np.abs(rng.normal(4, 1, 20000))[:, None]) > 1               # a clock: the chance rises
    A = np.array([[1, 1, 0, 0]] * 30 + [[1, 0, 0, 0]] * 10 + [[0, 1, 0, 0]] * 20 + [[0, 0, 0, 0]] * 20)
    assert abs(repair(A) - 0.25) < 1e-9
    t = np.arange(0, 3000, 30.0)
    one, two = np.column_stack([t, np.full(len(t), 0.0)]), np.column_stack([t + 7, np.full(len(t), 0.003)])
    assert (abs(near(one, two, 0)) < 0.005).all() and len(near(one, two, 300)) == len(t) - 10 and common(one, two) == 0
    x = rng.normal(size=300)
    assert icon(np.column_stack([x, 2 * x])) > 0.99 and icon(np.column_stack([x, -x])) < -0.99
    print(f"test passed. The memory measure gives {a:.2f} for a series without memory and {b:.2f} for a random walk")


if __name__ == "__main__":
    if sys.argv[1] == "test":
        sys.exit(test())
    rng = np.random.default_rng(1)
    T, Z = calls(sys.argv[2]), depths(sys.argv[3:5])
    K = kinetics_cases(T, Z), repair_cases(T, Z), gas_cases(T, Z), icon_cases(T, Z), pace_cases(sys.argv[6]), memory_cases(sys.argv[5])
    if sys.argv[1] == "count":
        for name, c in zip("kinetics repair gas icon pace memory".split(), K):
            print(name, sum(map(len, c.values())), "cases on", len(c), "days")
        R = np.array([r for d in K[1].values() for r in d])
        print("repair: overlapped", int(R[:, 0].sum()), "cleanly answered", int((1 - R[:, 0]).sum()), "by calls in the 20 s before", [int(((R[:, 2] == k) & (R[:, 0] == 1)).sum()) for k in range(4)], [int(((R[:, 2] == k) & (R[:, 0] == 0)).sum()) for k in range(4)])
        P = np.array([r for d in K[4].values() for r in d])
        print("pace: pairs", len(P), "pass the echo screen", int(P[:, 0].sum()), "moments within 5%", int(P[:, 5].sum()), "shifted", int(P[:, 10].sum()))
        sys.exit()
    print("1 kinetics of calling. + the chance of the next call rises with the silence (clock), - it falls (one call brings the next)")
    verdict("  chance per second at 6 to 10 s over that at 2 to 4 s, logarithm", K[0], kinetics, "clock", "one call brings the next", lambda n, d: n >= 200 and d >= 8, rng)
    print("2 after another whale calls over the wearer's call. + it calls again (repair), - it falls silent (yields)")
    verdict("  share that call again within 10 s, overlapped less cleanly answered", K[1], repair, "repair", "yields", lambda n, d: n >= 80 and d >= 8, rng)
    verdict("  without a vote, the same type again", K[1], lambda A: repair(A, 3), "repair", "yields", lambda n, d: n >= 80 and d >= 8, rng)
    print("3 clicks in a call and pressure. + more clicks deeper, - fewer (air is short)")
    verdict("  clicks per doubling of the pressure, within a tag", K[2], gas, "more clicks deeper", "fewer clicks deeper", lambda n, d: n >= 300 and d >= 8, rng)
    verdict("  without a vote, seconds of the call per doubling", K[2], lambda A: gas(A, 2), "longer deeper", "shorter deeper", lambda n, d: n >= 300 and d >= 8, rng)
    print("4 the last call before a deep dive. + a longer call before a longer dive (the sign is like the thing), - a shorter one")
    verdict("  rank correlation of the length of the call with the time below 30 m", K[3], icon, "longer call, longer dive", "shorter call, longer dive", lambda n, d: n >= 15 and d >= 6, rng)
    verdict("  without a vote, clicks of the call with the depth of the dive", K[3], lambda A: icon(A, 2, 3), "more clicks, deeper", "fewer clicks, deeper", lambda n, d: n >= 15 and d >= 6, rng)
    print("5 two hunting whales at nearly the same pace. + they stay on it (lock), - they keep off it (avoid)")
    for screen, word in ((True, "with the echo screen, the reading for lock"), (False, "without the echo screen, the reading for avoid")):
        P = {d: [r for r in v if r[0] or not screen] for d, v in K[4].items()}
        moments = int(sum(r[5] for v in P.values() for r in v))
        enough = lambda n, d: d >= 15 and moments >= 300
        print(f"  {word}: {sum(len(v) for v in P.values())} pairs, moments within 5% {moments}, shifted {int(sum(r[10] for v in P.values() for r in v))}")
        for k, x in enumerate(NEAR[:-1]):
            verdict(f"    share within {x:.1%} of the moments within 5%, at once less shifted{'' if k == 1 else ', without a vote'}", P, lambda A: pace(A, False, k), "lock", "avoid", enough, rng)
    print("6 memory of the pace of hunting clicks. + it wanders like a random walk (above 1), - it is held to a set point (below 1)")
    verdict("  exponent less 1, mean of the tags", K[5], memory, "wanders", "held", lambda n, d: n >= 30 and d >= 15, rng)
    a = np.array([r[0] for v in K[5].values() for r in v])
    print(f"  tags {len(a)}, exponent quartiles {np.percentile(a, 25):.2f} {np.median(a):.2f} {np.percentile(a, 75):.2f}, share of tags above 1: {(a > 1).mean():.0%}")
