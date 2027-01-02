"""Where did the third S1 of the Gulf stand? Distances and ship's speed from the numbers of the archive. Standard library only.

    python3 -I experiments/gulf-recorder/where.py"""
import csv
import datetime as dt
from itertools import combinations
from math import asin, cos, radians, sin, sqrt
from pathlib import Path

HERE = Path(__file__).resolve().parent
LISTED, RIGHT = (27.9271, -89.5604), (27.9271, -88.5604)
# DEP3.xlsx, sheet META-DATA, rows 10 to 14: latitude, longitude and the hour the recorder went over the side, UTC
DROPS = {"S3": (27.80895, -89.278873, "2019-05-06T17:12:00"), "S1": (27.927115, -88.560394, "2019-05-06T23:13:00"),
         "S9": (28.179767, -88.834862, "2019-05-07T01:17:30"), "S7": (28.491634, -89.258064, "2019-05-07T11:55:00"),
         "S6": (28.385181, -89.685272, "2019-05-07T14:34:00")}


def km(a, b):
    (p, q), (r, s) = (map(radians, x[:2]) for x in (a, b))
    return 2 * 6371 * asin(sqrt(sin((r - p) / 2) ** 2 + cos(p) * cos(r) * sin((s - q) / 2) ** 2))


def knots(a, b):
    hours = (dt.datetime.fromisoformat(b[2]) - dt.datetime.fromisoformat(a[2])).total_seconds() / 3600
    return km(a, b) / 1.852 / hours


def stations(name):
    """{period: {station: place}} of a table of positions"""
    out = {}
    for r in csv.DictReader(open(HERE.parent / "deep-gulf" / name)):
        period, station = r["deployment"].split("_")[:2]
        out.setdefault(period, {})[station] = float(r["latitude"]), float(r["longitude"])
    return out


print(f"The listed place is {km(LISTED, RIGHT):.0f} km from the right one, the right one {1000 * km(RIGHT, DROPS['S1']):.0f} m from the drop sheet")
print(f"Straight from S1 to the next drop, S9: {knots((*LISTED, DROPS['S1'][2]), DROPS['S9']):.1f} knots from the listed place, {knots(DROPS['S1'], DROPS['S9']):.1f} from the right one")
for name in ("positions.csv", "positions-corrected.csv"):
    P = stations(name)
    P["dep02"]["s7"] = 28.490, -89.257                           # the other slip, which the studies had mended themselves
    apart = [km(a, b) for p in P.values() for a, b in combinations(p.values(), 2)]
    moved = ", ".join(f"{s.upper()} {km(P['dep02'][s], P['dep03'][s]):.0f}" for s in ("s1", "s3", "s9"))
    print(f"{name}: stations of one period {min(apart):.0f} to {max(apart):.0f} km apart, moved in May 2019 by {moved} km")
