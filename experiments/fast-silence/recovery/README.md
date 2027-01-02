# T-5536 · Can we still find the same clicks?

[Result and example](../../../theories/current/fast-silence.md#when-all-three-clicks-are-found-but-the-rhythm-is-lost) · [Plan](plan.md) · [Summary](score.txt)

From this directory, Python 3.11+ with standard library only:

```sh
python3 -I score.py | diff -u score.txt -
```

Expect no differences. At recorded level only 34 of 234 ends pass calibration,
including 11 of the 96 original drops. No pair passes on both sides.

## Replay from NOAA

BOEM, Cornell University and Woods Hole Oceanographic Institution (2023),
[NOAA NCEI, doi:10.25921/5zsb-7z22](https://doi.org/10.25921/5zsb-7z22),
[S1812G](../../../SOURCES.md#s1812g-gulf-receivers), accessed 2 January 2027.
Public with requested citation and no warranty. No source audio distributed.
Canyon SHRU recorders only. [T-2560](../../gulf-pace/inputs.csv) by
@abarsegov supplies the object inventory and original detector. @rashevskiivv
supplies [ends](../ends-sound.csv) and [moments](../review-moments.csv)
from [#5536](https://github.com/DenisSergeevitch/whales2human/pull/5536).
All 24 file dates overlap the earlier analyses. No training or held-out set.

Tested on arm64 with Python 3.12.13, NumPy 2.5.5, SciPy 1.18.1,
Numba 0.68.1 and soundfile 0.14.0 (libsndfile 1.2.2).
Use a writable Numba cache. [replay.py](replay.py) checks five input
SHA-256s at e3b64d961d and the stored size and ETag of each NOAA object
on range reads. It does not hash the entire sound file.

```sh
# One file first. Look for 110,110/108 with 2 and 13 steady triples at 0 dB.
python3 -I replay.py --file 2018_0703_224907 > example.csv
grep -E '^(file,|2018_0703_224907,)' counts.csv | diff -u - example.csv

# Optional full rebuild. About 4.4 GiB network, one object in memory at a time.
python3 -I replay.py > rebuilt.csv
diff -u counts.csv rebuilt.csv
python3 -I score.py rebuilt.csv
```

For the full run we cached 2,117 distinct one-minute excerpts as four-channel
16-bit PCM outside the repository and processed files in parallel. The commands
above read the same samples directly. No manual choices. Independent code
using the same detector reproduced the joint counts for both tracks on
26 June 2018 and 9 December 2019 and track 110 on 3 July 2018 at all gains.

**One discrepancy.** Of 2,571 nonempty original minute counts, 2,570 matched.
In 2018_0710_034239 at second 11730 (track 186, offset −2), we found
13 instead of 12, also with a fresh direct read. Cause unresolved. We abstain
on that track. It belongs to neither the ten pairs nor the 30 singles.
Four more tracks had fewer than three donor triples. Three missing minutes
cost one slot each. No mixture clipped. Check any platform differences
before comparing totals.

## Reading counts.csv

Each of 234 tracks has an `own` row. Another 20 rows cover the ten
unambiguous pairs in common windows, keyed by file and the two track IDs
in review order. They reuse 15 tracks. For track 110 select `110/108`,
since the own and pair post windows differ. The two closer directions
excluded in the original review remain excluded.

- `observed` is the published drop rule. `donor` gives eligibility or a
  reason to abstain. A zero with no slots is missing evidence.
- At each gain and on each side, each slot offers nine clicks in three
  groups. `background` counts target times already occupied. `hits` counts
  individual matches excluding those times. `triples` counts groups that
  increment the original steady rule as three consecutive retained hits.
- `complete` counts groups with all three matches regardless of interruption.
  Added after seeing the initial results to explain the difference between
  hits and steady triples. It never determines eligibility or loss.
  Shared windows, repeated waveforms and overlapping tracks preclude
  treating these totals as independent trials.
