"""The check that @DenisSergeevitch asked for in the review of T-5543. Rules: plan.md, "After the review".

python3 -IB review.py coverage DATA    what the planned shuffle mixed, and what this one can change. Counts only
python3 -IB review.py worlds DATA      how often it notices copies, on made-up worlds only
python3 -IB review.py score DATA       the check on the real pairs
python3 -IB review.py more DATA         two counts added after that check, without a vote"""

import sys
from collections import Counter, defaultdict
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parent))
import after as f
import score as s

SEED = 20270103
SHUFFLES = 9999


def conversations(folder, rows):
    """For each call its conversation in S19A (tag and Bout). A call that S19A lacks takes the one of its neighbours in the
    file if the next calls on both sides that have one agree, and none otherwise"""
    mine = [(r["file"], q["Bout"]) if q else None for r, q in zip(rows, f.link(folder, rows))]
    out = list(mine)
    for i, r in enumerate(rows):
        if mine[i] is None:
            near = []
            for step in (-1, 1):
                j = i + step
                while 0 <= j < len(rows) and mine[j] is None:
                    j += step
                near.append(mine[j] if 0 <= j < len(rows) and rows[j]["file"] == r["file"] else None)
            out[i] = near[0] if near[0] == near[1] else None
    return out


def pairs(rows, talks):
    """The pairs of the plan. For a whale without the tag the own last call has to stand in the same conversation of S19A"""
    plain, strict = f.pairs(rows), f.pairs(rows, talks=talks)
    out = []
    for p, q in zip(plain, strict):
        if p["whale"] == "1":
            out.append(dict(p, name=(p["file"], "1")))
        elif q["talk"]:
            out.append(dict(q, name=(*q["talk"], q["whale"])))
    return out


s.HELD["own, one whale"] = lambda p: (p["name"], p["own"])
s.HELD["own, one conversation"] = lambda p: (p["name"], p["talk"], p["own"])
PARTS = {"all": lambda p: True, "second whale wears the tag": lambda p: p["whale"] == "1", "second whale is another": lambda p: p["whale"] != "1"}


def movable(ps, held):
    """Pairs in groups with two types or more on both sides, by group"""
    box = defaultdict(list)
    for p, k in zip(ps, s.groups(ps, held)):
        box[k].append(p)
    return [v for v in box.values() if len({p["a"] for p in v}) > 1 and len({p["b"] for p in v}) > 1]


def coverage(rows, talks):
    print("calls without a conversation", sum(t is None for t in talks))
    index = {p["i"]: p for p in pairs(rows, talks)}
    old = f.pairs(rows)
    print("PLANNED SHUFFLE. pairs", len(old), "· it can change", sum(map(len, movable(old, "own"))))
    for who, take in PARTS.items():
        box = [v for v in movable(old, "own") if take(v[0])]
        several = [v for v in box if len({talks[p["i"]] for p in v if talks[p["i"]]}) > 1]
        print(f"  {who}: {sum(map(len, box))}, of these in groups over several conversations {sum(map(len, several))}")
        for v in several if who == "second whale is another" else []:
            print(f"    {v[0]['file']} whale {v[0]['whale']} own last call {v[0]['own']}: {len(v)} pairs, {len({talks[p['i']] for p in v if talks[p['i']]})} conversations")
    ps = list(index.values())
    print("THIS CHECK. pairs", len(ps))
    for held in ("own, one whale", "own, one conversation"):
        for who, take in PARTS.items():
            box = [v for v in movable(ps, held) if take(v[0])]
            by = Counter(p["date"] for v in box for p in v)
            print(f"  {held} · {who}: pairs {sum(map(take, ps))} · can change {sum(by.values())} in {len(box)} groups · by date {dict(sorted(by.items()))}")


def world(rows, talks, rng, copy):
    """As score.world, but a whale without the tag keeps its types inside one conversation, where its number holds"""
    out, line = [dict(r) for r in rows], defaultdict(list)
    for i, r in enumerate(out):
        line[(r["file"], "1") if r["whale"] == "1" else (r["file"], talks[i], r["whale"])].append(i)
    for where in line.values():
        old, k = [out[i]["type"] for i in where], rng.integers(len(where))
        for i, v in zip(where, old[k:] + old[:k]):
            out[i]["type"] = v
    for a, b in zip(out, out[1:]):
        if a["file"] == b["file"] and a["whale"] != b["whale"] and a["type"] != s.OTHER and s.GAP[0] <= b["t"] - a["end"] <= s.GAP[1] and rng.random() < copy:
            b["type"] = a["type"]
    return out


def worlds(rows, talks, n=300, shuffled=499):
    print(f"{n} made-up worlds each, {shuffled} shuffles. Share with p <= .05 (and <= .01)")
    for q in (0, 5, 10, 15, 20, 30):
        rng, low = np.random.default_rng(SEED), defaultdict(list)
        for _ in range(n):
            ps = pairs(world(rows, talks, rng, q / 100), talks)
            for held in ("own, one whale", "own, one conversation"):
                low[held].append(s.chance(ps, held, shuffled, rng)[2])
        print(f"{q:2}% copies", " · ".join(f"{h} {np.mean(np.array(v) <= 0.05):.3f} ({np.mean(np.array(v) <= 0.01):.3f})" for h, v in low.items()), flush=True)


def score(rows, talks):
    rng, ps = np.random.default_rng(SEED), pairs(rows, talks)
    for held in ("own, one whale", "own, one conversation"):
        for who, take in PARTS.items():
            some = [p for p in ps if take(p)]
            a, b = s.column(some, "a"), s.column(some, "b")
            seen, mean, p = s.chance(some, held, SHUFFLES, rng)
            same = (s.shuffles(b, s.groups(some, held), 4000, rng) == a).sum(1).mean()
            print(f"{held:22} {who:27} pairs {len(some):5} · seen {seen:.4f} · shuffled {mean:.4f} · p {p:.4f} · of one type {(a == b).sum()}, expected {same:.1f}", flush=True)
            if who == "all":
                excess = seen - mean
                out = [(s.chance([x for x in some if x["date"] != d], held, SHUFFLES, rng)[2], d) for d in sorted({x["date"] for x in some})]
                print(f"{'':22} largest p without one date {max(out)[0]:.4f} ({max(out)[1]}) · smallest {min(out)[0]:.4f} ({min(out)[1]})")
        top, rng2 = None, np.random.default_rng(SEED + 1)
        for q in range(0, 61, 2):
            got = []
            for _ in range(200):
                x, m, _ = s.chance(pairs(world(rows, talks, rng2, q / 100), talks), held, 199, rng2)
                got.append(x - m)
            share = np.mean(np.array(got) <= excess)
            top = q if share > 0.025 else top
            if share == 0:
                break
        print(f"{held}: largest share of copies not ruled out {top}%", flush=True)


def more(rows, talks):
    ps = pairs(rows, talks)
    clear = [p for p in ps if p["own"] < 4]
    apart = [p for p in clear if p["own"] != p["a"]]
    print("one whale kept: own last type and the other's differ", len(apart), "· repeats its own", sum(p["b"] == p["own"] for p in apart), "· takes the other's", sum(p["b"] == p["a"] for p in apart), "· a third", sum(p["b"] not in (p["own"], p["a"]) for p in apart))
    print("they agree", len(clear) - len(apart), "· leaves it", sum(p["own"] == p["a"] != p["b"] for p in clear), "· own last call of another type or none", len(ps) - len(clear))
    rng = np.random.default_rng(SEED + 2)
    real = s.pairs(rows, once=False)
    seen, mean, _ = s.chance(real, "mix", 1999, rng)
    low, high = 0, []
    for _ in range(300):
        x, m, p = s.chance(s.pairs(world(rows, talks, rng, 0), once=False), "mix", 199, rng)
        high.append(x - m)
        low += p <= 0.05
    print(f"made-up worlds in which nobody minds a call and types stay in their conversation: the shuffle of the preprint says p <= .05 in {low / 300:.3f}, and its excess of {seen - mean:.3f} is reached in {np.mean(np.array(high) >= seen - mean):.3f}. Middle excess {np.median(high):.3f}")


if __name__ == "__main__":
    what, folder = sys.argv[1:3]
    rows, _ = s.codas(folder)
    talks = conversations(folder, rows)
    {"coverage": coverage, "worlds": worlds, "score": score, "more": more}[what](rows, talks)
