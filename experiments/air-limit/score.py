"""Does the air in the nose limit a run of hunting clicks? One measure, scored once. The rules are in plan.md.

    score.py test
    score.py count CLALL.txt TAGS.txt     who qualifies, no result
    score.py score CLALL.txt TAGS.txt

NumPy. CLALL.txt and TAGS.txt are clall.txt and ListOfTagsUsed.txt of S429C, see SOURCES.md.
"""
import collections
import shlex
import sys

import numpy as np

DRAWS = 4000
DIVE_GAP, DIVE_CLICKS, DIVE_DEPTH = 480, 100, 250     # s, clicks, m: experiments/ascent-descent-click-pace/plan.md
FAST, PAUSE = 0.2, 5                                  # s: a gap below FAST is a buzz, a gap of PAUSE or more a pause
SHORTEST = 10                                         # clicks in a block
DOWN = 0.85                                           # the way down ends at this share of the dive's greatest depth
BLOCKS, SPREAD = 20, 1.5                              # a tag needs this many blocks over this ratio of pressures
HALF, TIGHT = 0.5, 0.6                                # plan.md, "The verdict"
DAYS, PLACES = 15, 4


def read(clall, tags):
    """tag -> place, day, click times in order without repeats, depths"""
    meta = {}
    with open(tags) as f:
        next(f)
        for line in f:
            p = shlex.split(line)
            if len(p) >= 5:
                meta[p[1]] = p[2], f"{p[2]}:{p[3]}:{p[1].rstrip('abcdefghijklmnopqrstuvwxyz')}"
    T = collections.defaultdict(list)
    with open(clall) as f:
        next(f)
        for line in f:
            _, t, tag, z = line.split()
            tag = tag.strip('"')
            if tag in meta and z != "NA":
                T[tag].append((float(t), float(z)))
    out = {}
    for tag, rows in T.items():
        a = np.array(sorted(rows))
        a = a[np.r_[True, np.diff(a[:, 0]) > 0]]
        out[tag] = *meta[tag], a[:, 0], a[:, 1]
    return out


def blocks(t, z, pause=PAUSE, shortest=SHORTEST, down=DOWN):
    """one row for every block that lies between two pauses: log pressure at its first click, log place in the dive (that click's depth over the dive's greatest), log air used (sum of the pressures at its clicks), log clicks, 1 if it starts on the way down"""
    out = []
    cut = np.flatnonzero(np.diff(t) >= DIVE_GAP) + 1
    for a, b in zip(np.r_[0, cut], np.r_[cut, len(t)]):
        if b - a >= DIVE_CLICKS and z[a:b].max() >= DIVE_DEPTH:
            td, zd = t[a:b], np.maximum(z[a:b], 1)
            p, gap = 1 + zd / 10, np.diff(td)
            edge = np.flatnonzero(np.diff(np.r_[0, (gap >= FAST) & (gap < pause), 0]))
            bottom = td[np.argmax(zd >= down * zd.max())]
            for i, j in zip(edge[::2], edge[1::2]):                            # clicks i to j of the dive
                after_pause = a > 0 if i == 0 else gap[i - 1] >= pause          # the dive's first block follows the time at the surface
                if j - i + 1 >= shortest and after_pause and j < b - a - 1 and gap[j] >= pause:
                    out.append((np.log(p[i]), np.log(zd[i] / zd.max()), np.log(p[i:j + 1].sum()), np.log(j - i + 1), td[i] < bottom))
    return np.array(out).reshape(-1, 5)


def sums(T, keep, held, **how):
    """day -> what a straight-line fit needs from its tags (each tag's own means taken away first), blocks, tags; place of each day"""
    S, where = {}, {}
    for _, (place, day, t, z) in sorted(T.items()):
        r = blocks(t, z, **how)
        r = r[keep(r)]
        if len(r) >= BLOCKS and np.exp(np.subtract(*np.percentile(r[:, 0], [90, 10]))) >= SPREAD:
            r = r[:, :4] - r[:, :4].mean(0)
            X, Y = r[:, :1 + held], r[:, 2:]
            new = X.T @ X, X.T @ Y, (Y ** 2).sum(0), len(r), 1
            S[day] = [old + x for old, x in zip(S[day], new)] if day in S else list(new)
            where[day] = place
    return S, where


def fit(A, B, C, n, *_):
    """slope of air used on pressure, spread of air used around the fit, slope of clicks on pressure"""
    k = np.linalg.solve(A, B)
    return k[..., 0, 0], np.sqrt((C[..., 0] - (k[..., 0] * B[..., 0]).sum(-1)) / n), k[..., 0, 1]


def pooled(S, days):
    return fit(*(np.sum([S[d][i] for d in days], 0) for i in range(4)))


def measure(T, keep, held, rng, **how):
    """the fit over all days and its 95% intervals from DRAWS redraws of whole days"""
    S, where = sums(T, keep, held, **how)
    if len(S) < 2:
        return None
    days = sorted(S)
    parts = [np.array([S[d][i] for d in days]) for i in range(4)]
    draw = rng.integers(0, len(days), (DRAWS, len(days)))
    return S, where, pooled(S, days), [np.percentile(b, [2.5, 97.5]) for b in fit(*(x[draw].sum(1) for x in parts))]


def word(lo, hi, tight):
    if lo > HALF:
        return "NO AIR LIMIT, the air used in a block grows with the pressure"
    if hi < HALF:
        return "AIR LIMIT, blocks end at one amount of air at every pressure" if tight < TIGHT else "blocks cost the same air at every pressure but do not pile up at one amount: a limit is not told from a habit of pausing sooner under pressure"
    return "undecided"


def text(S, where, est, ci):
    return (f"air used {est[0]:+.2f} ({ci[0][0]:+.2f} to {ci[0][1]:+.2f}), spread {est[1]:.2f} ({ci[1][0]:.2f} to {ci[1][1]:.2f}), clicks {est[2]:+.2f} ({ci[2][0]:+.2f} to {ci[2][1]:+.2f}); "
            f"{sum(S[d][3] for d in S)} blocks, {sum(S[d][4] for d in S)} tags, {len(S)} days, {len(set(where.values()))} places")


def report(name, T, keep, held, rng, vote=False, **how):
    m = measure(T, keep, held, rng, **how)
    if not m:
        return print(f"{name}: fewer than two days qualify")
    S, where, _, ci = m
    places = sorted(set(where.values()))
    enough = len(S) >= DAYS and len(places) >= PLACES
    print(f"{name}: {text(*m)}" + (": " + (word(*ci[0], ci[1][1]) if enough else "no verdict, too few days or places") if vote else ""))
    if vote:
        heavy = max(S, key=lambda d: S[d][3])
        for label, days in [(p, [d for d in S if where[d] == p]) for p in places] + [(f"without {p}", [d for d in S if where[d] != p]) for p in places] + [(f"without the heaviest day ({heavy}, {S[heavy][3]} blocks)", [d for d in S if d != heavy])]:
            air, spread, clicks = pooled(S, days)
            print(f"    {label}: air used {air:+.2f}, spread {spread:.2f}, clicks {clicks:+.2f}; {sum(S[d][3] for d in days)} blocks, {len(days)} days")


def down(rows):
    return rows[:, 4] == 1


def everything(rows):
    return np.ones(len(rows), bool)


def score(T):
    rng = np.random.default_rng(1)
    report("On the way down, place in the dive held fixed", T, down, True, rng, vote=True)
    report("On the way down", T, down, False, rng)
    report("All blocks, place in the dive held fixed", T, everything, True, rng)
    report("All blocks", T, everything, False, rng)
    for pause in 3, 10:
        report(f"On the way down, place held fixed, a pause is {pause} s or more", T, down, True, rng, pause=pause)
    for shortest in 5, 20:
        report(f"On the way down, place held fixed, blocks of {shortest} clicks or more", T, down, True, rng, shortest=shortest)
    for share in .75, .95:
        report(f"On the way down, place held fixed, the way down ends at {share:.0%} of the greatest depth", T, down, True, rng, down=share)


def together(S):
    """how closely start pressure and place in the dive go together inside a tag"""
    A = np.sum([s[0] for s in S.values()], 0)
    return A[0, 1] / np.sqrt(A[0, 0] * A[1, 1])


def count(T):
    print(f"{len(T)} tags listed and read, {len({v[1] for v in T.values()})} days, {len({v[0] for v in T.values()})} places, {sum(len(v[2]) for v in T.values())} clicks")
    for name, keep in ("on the way down", down), ("all blocks", everything):
        S, where = sums(T, keep, True)
        print(f"{name}: {sum(s[3] for s in S.values())} blocks on {sum(s[4] for s in S.values())} tags, {len(S)} days; days by place {dict(sorted(collections.Counter(where.values()).items()))}; pressure and place go together with r = {together(S):.3f}")


def world(kind, rng, dives=10):
    """click times and depths of one made-up whale.
    air: a block ends once its clicks have used a fixed amount of air, each click in proportion to the pressure; the amount differs by up to 30% between dives; one block in a few stops early at a whim
    free: no limit, the whale pauses at a whim that depends on nothing
    near: no limit, the whale pauses the more often the nearer it is to its hunting depth, whatever the pressure there
    prey: no limit, breaks come faster in exact proportion to the pressure, the closest imitation of a limit"""
    t, z, now = [], [], 0.0
    for _ in range(dives):
        deep, first, rate, air = rng.uniform(700, 1000), rng.uniform(150, 250), rng.uniform(1, 1.5), 2500 * rng.uniform(.7, 1.3)
        t1 = (deep - first) / rate
        t2 = t1 + 1500
        s, used = 0.0, 0.0
        while True:
            depth = first + rate * s if s < t1 else deep * (1 - .15 * abs(np.sin((s - t1) / 110))) if s < t2 else deep - rate * (s - t2)
            if s > t2 and depth < deep / 2:
                break
            t.append(now + s)
            z.append(depth)
            p = 1 + depth / 10
            used += p
            stop = {"air": 1 / 300, "free": 1 / 70, "near": (depth / deep) ** 2 / 30, "prey": p / 2500}[kind]
            if rng.random() < stop or kind == "air" and used >= air:
                s, used = s + rng.uniform(6, 30), 0.0
            s += rng.uniform(.5, 1)
        now += s + 600
    return np.array(t), np.array(z)


def test():
    rng = np.random.default_rng(0)
    t, z = np.arange(0, 500, 1.0), np.r_[np.linspace(100, 300, 200), np.full(300, 300.0)]
    t[150:] += 20
    t[300:] += 20
    t[400:] += .1 - 1                                                          # a buzz, not a pause, ends the third block
    r = blocks(t, z)
    assert len(r) == 1 and r[0, 4] == 1, r                                     # first block cut by the start of the record, third ended by a buzz, fourth follows a buzz and ends the dive
    assert np.allclose(np.exp(r[0, :4]), [1 + z[150] / 10, z[150] / 300, (1 + z[150:300] / 10).sum(), 150])
    seen = {}
    for kind in "air", "free", "near", "prey":
        T = {f"{kind}{i}": (f"place{i % 5}", f"day{i}", *world(kind, rng)) for i in range(55)}   # as many days as qualify in S429C, plan.md
        for held in True, False:
            m = measure(T, down, held, rng)
            seen[kind, held] = word(*m[3][0], m[3][1][1])
            print(f"made-up {kind}, {'place in the dive held fixed' if held else 'plain'}: {text(*m)}: {seen[kind, held]}" + (f"; pressure and place go together with r = {together(m[0]):.3f}" if held else ""))
    no, same = "NO AIR LIMIT", ("AIR LIMIT", "blocks cost")                    # at this sample size "undecided" is allowed, a wrong verdict is not
    assert seen["air", True].startswith("AIR LIMIT") and not seen["prey", True].startswith((no, "AIR LIMIT")), seen
    assert not seen["free", True].startswith(same) and seen["near", True].startswith(no), seen
    assert seen["near", False].startswith(same), "the plain line should be fooled by a whale that pauses near its hunting depth"
    print("test passed")


if __name__ == "__main__":
    mode, *files = sys.argv[1:]
    if mode == "test":
        test()
    else:
        {"count": count, "score": score}[mode](read(*files))
