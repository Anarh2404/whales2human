"""T-2150's likeness of click pace, each season by itself.    python3 split.py        (needs numpy; reads ../moves-together/range-fix/test-whales.csv)

The functions of T-2150 (../moves-together/reach.py, review.py) are used unchanged. See plan.md."""
import sys
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "moves-together"))
from reach import FAR, NEAR, distance, interval, products  # noqa: E402
from review import pairs, read  # noqa: E402

PACE = 3


def show(name, p, level=97.5):
    (x, lo, hi), *_ = interval([p], level)
    print(f"    {name:34s} {x:+.2f} ({lo:+.2f} to {hi:+.2f})  {p[2].sum()} pairs, {(p[2] > 0).sum()} station-days")


def alike(p):
    """every station-day the same weight"""
    k = p[2] > 0
    return np.where(k, p[0] / np.where(k, p[1], 1), 0), k.astype(float), p[2]


def difference(a, b):
    """each season draws its own days"""
    r = np.random.default_rng(0)
    def draw(p):
        m = np.flatnonzero(p[2] > 0)
        i = m[r.integers(len(m), size=(10000, len(m)))]
        return p[0][m].sum() / p[1][m].sum(), p[0][i].sum(1) / p[1][i].sum(1)
    (x, u), (y, v) = draw(a), draw(b)
    print(f"    {'2019-2020 less 2017-2018':34s} {y - x:+.2f} ({np.percentile(v - u, 1.25):+.2f} to {np.percentile(v - u, 98.75):+.2f})")


def main():
    D = read(Path(__file__).resolve().parents[1] / "moves-together/range-fix/test-whales.csv")
    D["index"] = np.unique(D["day"], return_inverse=True)[1]
    date = np.array([d[-8:] for d in D["day"]])
    late = date >= "20191101"
    assert not ((date > "20181031") & ~late).any()
    ok, _ = pairs(D, False)
    d, n = distance(D), np.arange(len(date))
    together = ok & (D["file"][:, None] == D["file"]) & (n[:, None] > n)
    y = D["y"][PACE]
    own = y.copy()
    for s in np.unique(D["site"]):
        for t in (late, ~late):
            k = (D["site"] == s) & t & np.isfinite(y)
            if k.sum():
                print(f"{s} {'2019-2020' if t is late else '2017-2018'}: {k.sum()} whales with a pace, mean {y[k].mean():+.3f}, spread {y[k].std():.3f}")
                own[k] = (y[k] - y[k].mean()) / y[k].std()
    for title, v in (("AS SCORED BY T-2150", y), ("EACH STATION AND SEASON FROM ITS OWN MEAN (decides)", own)):
        D["y"][PACE] = v
        for where, g in (("all three stations", np.ones(len(n), bool)), ("Blake Escarpment alone", D["site"] == "ble")):
            print(f"\n{title} · {where}")
            for name, m in (("closer than 1.5 km", d < NEAR), ("3 km apart or more", d >= FAR), ("all distances", d >= 0)):
                print("  " + name)
                use = together & m & g[:, None]
                show("both seasons", products(D, use, PACE))
                two = []
                for t, label in ((~late, "2017-2018"), (late, "2019-2020")):
                    p = products(D, use & t[:, None], PACE)
                    two.append(p)
                    show(label, p)
                    top = np.argmax(p[2])
                    q = tuple(np.where(np.arange(len(p[2])) == top, 0, z) for z in p)
                    show(f"  without its heaviest day ({p[2][top]})", q)
                    show("  every day alike", alike(p))
                difference(*two)


if __name__ == "__main__":
    main()
