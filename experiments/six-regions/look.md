# A quick look at six regions: where are sperm whales in recordings that our echo tools never heard?

@Tenischev with Claude Code · 1 January 2027, written before the sound of this list was opened for it

**Why.** Our echo tools ([T-4607](../../discoveries/version-4.md)) were tested in the Gulf of Mexico, at Pacific islands from Kona to Wake, at the US Atlantic and off Southern California. The next test goes to other regions. They must have many recordings, a recorder at 500 m or deeper, and whales that others here have already met.

| Region | Recorders | Recordings | What the repository already says |
| --- | --- | --- | --- |
| Point Sur, central California | 11 deployments, 833 to 1,412 m | 26,955 | whales in many of the recordings that [T-3412](../../discoveries/dual-viewpoint-ipi.md) opened |
| Onslow Bay, North Carolina | 2 deployments, 914 and 952 m | 3,561 | the same |
| Blake Plateau, off Georgia | 1 deployment, 941 m | 13,480 | calls and groups in [T-3886](../../theories/current/postcoda-departures.md) |
| American Samoa | 1 deployment, 750 m | 11,523 | 259 groups with calls in our own [T-3247](../../theories/current/deep-callers.md) |
| Line Islands: Palmyra, Kingman, Equator | 10 deployments, 520 to 1,266 m | 23,082 | few, a handful of minutes in [T-2871](../../theories/failed/gulf-fast-start.md) |
| Tinian, Mariana Islands | 1 deployment, 1,000 m | 4,386 | calls in the same table |

The recorder at Blake Plateau gives the depth of its hydrophone only. We take the ground 20 m under it, as at the other recorders of this type.

**What is read.** Every 18th recording of Point Sur, every 3rd of Onslow Bay, 9th of Blake Plateau, 16th of American Samoa, 15th of the Line Islands and 8th of Tinian, in the order of time, beginning with the first ([files.csv](files.csv), [recorders.csv](recorders.csv)). Of each, four pieces of 2.5 MB, about 11 s each. 20 recordings of these recorders were read to try the program.

**The rule** is that of the [Southern California look](../california-four/look.md), unchanged: a piece has enough clicks if 4 or more clicks of 18 dB, with 6 dB more energy from 3 to 16 kHz than from 25 to 60 kHz, lie in 4 seconds or more. This time the rhythm is asked from the start ([rhythm.py](../california-four/rhythm.py)): a **whale's rhythm** is a row of six or more clicks, .3 to 1.7 s apart, steady but not exact. A row as exact as a clock is a machine. Before the list is used, we look at the rows themselves for machines and ships that pass.

**What the look is not.** No echo, no line, no distance. It counts recordings, not whales, and the rule favours loud whales, which helps the old version 3 rather than the new one.

**What follows.** A region takes part in the test if 20 or more recordings have a whale's rhythm, on 10 days or more. A region with fewer is named, with its count.
