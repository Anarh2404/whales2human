"""Do sperm whales come more often off Monterey in the spring and summer after El Niño? February to July 2024 against 2023

    python3 days.py power IN       how often years without El Niño pass the line, from the authors' days of 2018 to 2022
    python3 days.py effort OUT     hours of sound on each date, no whales. Writes effort.csv
    python3 days.py tell OUT       the count, once effort.csv is public

IN holds presence.csv and recording_time.mat of github.com/woestreich/cachalot_seasonal, commit 3b83f194c4. OUT is the folder of ../monterey-2016/scan.py
"""

import itertools
import pathlib
import sys

import numpy as np
import pandas as pd
import scipy.io

HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / "monterey-2016"))
import detector as d  # noqa: E402

DATES = (HERE / "dates.txt").read_text().split()  # month and day of the pairs, 29 February left out
MONTHS = ("02", "03", "04", "05", "06", "07")
LINE, MONTHS_UP, HOURS, PAIRS, PAIRS_A_MONTH = 16, 4, 23, 150, 20


def verdict(up, n):
    """up: sum of the differences of the pairs in each month, n: number of pairs. In whole days"""
    up, n = np.asarray(up), np.asarray(n)
    if n.sum() < PAIRS or n.min() < PAIRS_A_MONTH:
        return None
    return bool(100 * up.sum() / n.sum() >= LINE and (up > 0).sum() >= MONTHS_UP)


def power(folder):
    p = pd.read_csv(folder / "presence.csv").set_index("date").yn
    m = scipy.io.loadmat(folder / "recording_time.mat")["D"][0, 0]
    hours = pd.Series(m[1][43].sum(axis=1) / 720, pd.to_datetime(m[4].ravel() - 719529, unit="D").strftime("%Y-%m-%d"))
    p = p[hours.reindex(p.index) >= HOURS]
    cells = []
    for month in MONTHS:
        days, cell = [x for x in DATES if x[:2] == month], []
        for y in (2018, 2019, 2020, 2021):
            both = [(p[f"{y}-{x}"], p[f"{y + 1}-{x}"]) for x in days if f"{y}-{x}" in p.index and f"{y + 1}-{x}" in p.index]
            up = sum(b - a for a, b in both)
            cell += [(up, len(both)), (-up, len(both))]
        cells.append(cell)
    for rise in (0, 10, 20, 30):
        passed = every = 0
        for choice in itertools.product(*cells):
            n = np.array([c[1] for c in choice])
            v = verdict(np.array([c[0] for c in choice]) + rise / 100 * n, n)
            every += v is not None
            passed += bool(v)
        print(f"a true rise of {rise} points: {passed:,} of {every:,} mixtures of months pass the line ({100 * passed / every:.1f}%)")
    for i, y in enumerate((2018, 2019, 2020, 2021)):
        up, n = sum(c[2 * i][0] for c in cells), sum(c[2 * i][1] for c in cells)
        print(f"{y + 1} less {y}: {100 * up / n:+.1f} points, {n} pairs, higher in {sum(c[2 * i][0] > 0 for c in cells)} of 6 months")


def effort(out):
    """A stretch of two seconds counts as sound if the noise level of the detector is not zero"""
    rows = {}
    for f in sorted(out.glob("202[3-9]-??-??.npz")):
        noise = np.load(f)["NEW_noise"]
        rows[f.stem] = round(float((noise > -29).sum() * d.NEW["B"] * d.NEW["hop"] / d.RATE / 3600), 2)
    pd.Series(rows, name="hours").to_csv(HERE / "effort.csv", index_label="date")
    n = [sum(min(rows.get(f"{y}-{x}", 0) for y in (2023, 2024)) >= HOURS for x in DATES if x[:2] == m) for m in MONTHS]
    print(len(rows), "days with", round(sum(rows.values())), "hours of sound. Pairs of dates with", HOURS, "hours on both, February to July:", n, "in all", sum(n))


def tell(out):
    hours = pd.read_csv(HERE / "effort.csv", index_col="date").hours
    missing = [f"{y}-{x}" for y in (2023, 2024) for x in DATES if f"{y}-{x}" not in hours.index]
    if missing:
        raise SystemExit(f"{len(missing)} days are not there yet, nothing is told")
    yes = lambda day: int(d.whales(d.begin(np.load(out / f"{day}.npz")["NEW_start"], d.NEW)) > 0)  # noqa: E731
    up, n = [], []
    for m in MONTHS:
        days = [x for x in DATES if x[:2] == m and min(hours[f"2023-{x}"], hours[f"2024-{x}"]) >= HOURS]
        a, b = sum(yes(f"2023-{x}") for x in days), sum(yes(f"2024-{x}") for x in days)
        up, n = [*up, b - a], [*n, len(days)]
        print(f"month {m}: {len(days)} pairs, whales on {a} dates in 2023 and {b} in 2024")
    v = verdict(up, n)
    print(f"2024 less 2023: {100 * sum(up) / sum(n):+.1f} points on {sum(n)} pairs, higher in {sum(x > 0 for x in up)} of 6 months")
    print("BY THE RULE:", "too few pairs" if v is None else "the rise came" if v else "the rise did not come")


if __name__ == "__main__":
    {"power": power, "effort": effort, "tell": tell}[sys.argv[1]](pathlib.Path(sys.argv[2]))
