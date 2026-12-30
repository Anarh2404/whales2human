"""The lengths and the stay again from one table, without sound

python3 replay.py write TABLES OUT    after both counts: trains.csv.gz, every train of the 1,506 days that was fetched, with all digits
python3 replay.py lengths             what ../monterey-lengths/lengths.py told of 2023 to 2026, from trains.csv.gz
python3 replay.py stay                what ../monterey-stay/stay.py told of 2016 and 2023 to 2026, from trains.csv.gz

date, begin_s and end_s of the train, pace_s from click to click, loud_clicks, and spacing_ms from pulse to pulse. Empty: fewer than 16 loud clicks, or no spacing that the odd and the even clicks share. Days without a row had no even train, see every-day.csv.
"""

import pathlib
import sys

import numpy as np
import pandas as pd

HERE = pathlib.Path(__file__).resolve().parent
for folder in ("monterey-sizes", "monterey-lengths", "monterey-stay"):
    sys.path.insert(0, str(HERE.parent / folder))
import lengths as l
import stay

NAMES = {"date": "date", "begin": "begin_s", "end": "end_s", "pace": "pace_s", "loud": "loud_clicks", "spacing": "spacing_ms"}


def write(tables, out):
    q = l.read(stay.tables(pathlib.Path(tables), stay.new()), pathlib.Path(out))
    q = q[list(NAMES)].rename(columns=NAMES).astype({"loud_clicks": int}).sort_values(["date", "begin_s"], kind="stable")
    q.to_csv(HERE / "trains.csv.gz", index=False, compression=dict(method="gzip", mtime=0))
    again = read()
    assert all(np.array_equal(again[k], q[v].to_numpy(), equal_nan=k == "spacing") for k, v in NAMES.items()), "a digit is lost"
    print(f"{len(q):,} trains of {q.date.nunique():,} days, {q.spacing_ms.notna().sum():,} with a spacing")


def read():
    return pd.read_csv(HERE / "trains.csv.gz", float_precision="round_trip").rename(columns={v: k for k, v in NAMES.items()})


def lengths():
    q = read()
    q = q[q.date >= "2023"].reset_index(drop=True)
    day = (pd.to_datetime(q.date) - pd.Timestamp("2015-01-01")).dt.days
    l.tell(q.assign(visit=np.cumsum(np.r_[True, np.diff(day) > 2]), winter=q.date.str[5:7].astype(int).isin(l.z.WINTER)))


def again():
    q = read()
    t = stay.large(q.date, q.begin, q.spacing)
    stay.tell(t)
    stay.choices(t)


if __name__ == "__main__":
    {"write": write, "lengths": lengths, "stay": again}[sys.argv[1]](*sys.argv[2:])
