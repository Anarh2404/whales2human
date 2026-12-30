# Has the whale finished, or only the row? Programs and tables

[The plan](plan.md) says what we ask and how the answer is found. It was public before we looked at which rows follow the rows of the test recorders.

| File | What it does |
| --- | --- |
| [wanted.py](wanted.py), [stretches.csv](stretches.csv) | the 672 stretches of four minutes that have to be read |
| [hear.py](hear.py), [voice.py](voice.py) | reads them with the program of T-3250 and keeps when the clicks of each row come and how the row sounds |
| [near.py](near.py) | which rows come before and after each row, and how alike they sound |
| [score.py](score.py) | the four checks, the count and the answer |
| [laid.py](laid.py) | lays rows with a known answer into the sound, for check 3 |
| [chance.py](chance.py), [chance.txt](chance.txt) | what the test would say if we knew the truth |
| [practice-rows.csv](practice-rows.csv), [practice-pairs.csv](practice-pairs.csv), [practice-laid.csv](practice-laid.csv), [practice.txt](practice.txt) | the same on the two practice recorders |

**The counts need no sound,** only Python 3.10 or later and NumPy. From this folder:

```sh
D=$(mktemp -d); { cat ../own-clicks/calls-1.csv; tail -n +2 ../own-clicks/calls-2.csv; } > "$D/calls.csv"
python3 score.py practice-rows.csv practice-pairs.csv practice-laid.csv      # the first part of practice.txt, some seconds
python3 chance.py practice-rows.csv practice-pairs.csv "$D/calls.csv"        # chance.txt, about a minute
python3 wanted.py "$D/calls.csv" | cmp - stretches.csv
```

**From the sound,** with SciPy, Numba and soundfile as well. `KEEP` is an empty folder of your own. Nothing is kept there but what the programs need, no sound but the average click of each row.

```sh
python3 ../own-clicks/donors.py "$KEEP"                                      # the clicks for laid.py
python3 hear.py ../own-clicks/practice.csv "$KEEP/practice" 6
python3 near.py "$KEEP/practice" ../own-clicks/practice.csv ../own-clicks/practice/calls.csv practice-rows.csv practice-pairs.csv
grep -v phr_a_04 ../own-clicks/practice.csv > "$D/gulf.csv"
python3 laid.py "$D/gulf.csv" "$KEEP/practice" "$KEEP/donors.pkl" 0 600 6 > practice-laid.csv
```

With the word `3086` at its end near.py takes the voices of T-3086 instead of ours.

The rows and their reader are from T-3250 by @Tenischev, the idea of two voices for each row from T-3086, also by @Tenischev, the rule for the arms of the range from T-2716 by @cheack. The sound was recorded by BOEM, Cornell University and WHOI, and in the Pacific by NOAA's Pacific Islands Fisheries Science Center.
