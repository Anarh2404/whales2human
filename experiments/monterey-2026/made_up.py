"""Does beside.py see what is laid in, and what can it not tell? Each part on made-up data, no sound and no finds of real days

python3 made_up.py        run it in an empty folder outside the repository
"""

import pathlib

import beside as b
import numpy as np
import pandas as pd

r = np.random.default_rng(7)


def settings():
    """Tables of three days with the detector's two settings, a day in the place of another, and a table that lacks its last find"""
    import detector as d
    import tables

    scan, folder = pathlib.Path("scan"), pathlib.Path("tables")
    scan.mkdir()
    for day in ("2024-01-01", "2024-01-02"):
        start = np.cumsum(r.integers(50, 900, 300))
        z = {"NEW_start": start.astype(np.int32), "NEW_length": r.integers(5, 21, 300).astype(np.int8)}
        np.savez(scan / f"{day}.npz", **z)
        path = folder / "2024" / f"MARS-{day.replace('-', '')}T000000Z-16kHz.wav.Table01.txt"
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(tables.table(z), newline="")
    one, two = sorted(folder.rglob("*.txt"))
    right, other = one.read_bytes(), two.read_bytes()
    old = tables.table({"NEW_start": start, "NEW_length": r.integers(1, 5, 300) * d.OLD["hop"] // d.NEW["hop"]}).encode()
    pathlib.Path("days.txt").write_text("2024-01-01\n2024-01-02\n")

    def refused():
        try:
            b.silent(b.settings, scan, folder, pathlib.Path("days.txt"))
            return False
        except SystemExit:
            return True

    for title, raw in (
        ("another day", other),
        ("no last find", b"".join(right.splitlines(keepends=True)[:-2])),
        ("only one of the two rows of a find", b"".join(right.splitlines(keepends=True)[::2])),
        ("nothing", right.splitlines(keepends=True)[0]),
        ("the settings of 2016", old),
    ):
        one.write_bytes(raw)
        assert refused(), title
    one.write_bytes(right)
    assert not refused() and refused(), "the right tables, and then the digests are there already"
    print("settings: refuses another day, a find that is missing, half of the rows, an empty table and the settings of 2016. Takes the right ones, once")


def visits(first, second):
    """160 visits on two hydrophones. The first hears 0.7 s, the second 0.9 s, and winter is that many times as fast on each. More winters on the first"""
    rows = []
    for year, n, base, winter in ((2023, (50, 30), 0.7, first), (2025, (30, 50), 0.9, second)):
        for season, k in zip((True, False), n):
            for i in range(k):
                rows.append((f"{year}-{'12' if season else '07'}-{i % 28 + 1:02d}", np.log(base * (winter if season else 1)) + r.normal(0, 0.05), season))
    return pd.DataFrame(rows, columns=["first", "log", "winter"])


def pace():
    v = visits(1, 1)
    whole = np.exp(v.log[v.winter].mean() - v.log[~v.winter].mean())
    x, low, high, _ = b.within(v, r)
    assert whole < 0.96 and low < 1 < high
    y, _, top, _ = b.within(visits(0.8, 0.8), r)
    assert 0.77 < y < 0.83 and top < 0.9
    assert b.within(v[(v["first"] < "2025") | v.winter], r) is None, "a hydrophone without a summer"
    print(f"pace: two hydrophones of 0.7 and 0.9 s and no season look like {whole:.2f} together and like {x:.2f} within each. A season of 0.80 is found as {y:.2f}. Without a summer on one hydrophone there is no answer")


def trains(false):
    """Large spacings on 60 days. false: each hydrophone gives its own to all trains. Else each day has its own"""
    rows = []
    for k in range(60):
        date = f"{2023 if k % 2 else 2025}-{('01', '07')[k // 2 % 2]}-{k // 4 + 1:02d}"
        own = (7.5 if k % 2 else 8.5) if false else r.uniform(7.2, 9.5)
        rows += [(date, own + r.normal(0, 0.02)) for _ in range(3)]
    q = pd.DataFrame(rows, columns=["date", "spacing"]).sort_values("date", ignore_index=True)
    return q.assign(winter=q.date.str[5:7] == "01")


def lengths():
    print("lengths, each hydrophone gives one false spacing to all trains. This must not be above chance:")
    b.apart(trains(True), r)
    print("lengths, each day has its own spacing. This is above chance, WHETHER it is a whale or an echo that changes from day to day:")
    b.apart(trains(False), r)
    few = pd.DataFrame({"date": [f"d{i // 5}" for i in range(50)], "loud_sounds": 20, "spacing_ms": np.nan})
    many = pd.DataFrame({"date": [f"d{i // 5}" for i in range(150)], "loud_sounds": 20, "spacing_ms": [8.0 if i < 9 else np.nan for i in range(150)]})
    assert "too few" in b.control(few, 16, 7) and "WARNING" in b.control(many, 16, 7) and "not more" in b.control(many.assign(spacing_ms=np.nan), 16, 7)
    print("control: too few stretches are told as too few, 9 of 150 with a large spacing as a warning")


def stay():
    """Twelve males, one every two weeks. Each is heard on two days, three days apart, and the time between his pulses has moved by 0.6 ms until he is heard again"""
    import stay as s

    rows = []
    for k in range(12):
        for day, ms in ((0, 8.0 + 0.6 * (k % 2)), (3, 8.6 - 0.6 * (k % 2))):
            rows += [(str(pd.Timestamp("2023-11-01") + pd.Timedelta(days=14 * k + day))[:10], 3600 * h, ms + 0.02 * (h > 12)) for h in (1, 13)]
    print("stay, one male each time, whose spacing changes in three days. Both rules hold, and in truth all pairs are from one male. So the count cannot tell another male from one that has changed:")
    b.others(s.large(*zip(*rows)), 300)


def days():
    dates = list(pd.date_range("2023-02-01", "2023-07-31").strftime("%m-%d"))
    month = np.array([x[:2] for x in dates])
    low, high = b.fewer(np.where(month == "05", 1.0, 0), dates)
    assert low[0] < 2.5 and low[1] in ("01 May", "02 May", "03 May", "04 May") and 17 < high[0] < 21, (low, high)
    print(f"days: a rise that stands in May alone is {100 * (month == '05').mean():.0f} points, and {low[0]:.0f} without the four weeks from {low[1]}")


if __name__ == "__main__":
    for f in (settings, pace, lengths, stay, days):
        f()
