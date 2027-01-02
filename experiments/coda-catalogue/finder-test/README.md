# The finder's two tests, record by record

The result is on [the page of the catalogue](../../../discoveries/coda-catalogue.md#how-a-coda-gets-in). `python3 recount.py` counts all shares and ranges of [first.txt](first.txt) and [second.txt](second.txt) again from three tables. It needs only NumPy.

| File | One row is | Columns |
| --- | --- | --- |
| [pieces.csv](pieces.csv) | a stretch of 200 seconds of sound | `round`, `sea`, `kind` (near: a call of our earlier lists is in it, far: none within five minutes), `hunting` (1: far, but not recording 20110618_114230, where we had seen calls of three clicks in practice), `recorder`, `recording`, `from_s`, `seconds` |
| [trials.csv](trials.csv) | a hidden coda or a real call | `piece`, `what`, `clicks`, `level_db` (of a hidden one), then the score by each method. Empty: this method did not find it |
| [finds.csv](finds.csv) | a find in hunting sound, so a false alarm | `piece`, `method`, `at_s` from the start of the piece by the program's clock, which is 1.3 of 100 off in the Gulf, where the sampling rate is another one, `score`. For each sea and method the highest 100 for each hour |

**Methods.** `first`: by the click alone. `ground`: with the echo from the ground. `both`: with the question about the voice, too, the one in use. `rows`: one more rule, only in the second round, left out.

**The count.** For each method the limit is set so that 5, 10, 20 or 40 finds an hour in hunting sound lie above it. A trial is a hit if its score lies above the limit. Hidden codas count from 22 dB, a hit needs every click right. A real call may be one click off. Each range draws whole recordings again, 6,000 times.

**Where the records come from.** The first time we kept only the sums. For the review of 2 January 2027 we hid the same codas in the same sound again, with the same programs, the same locked weights and the same seeds. The first round gave every number again. In the second, two Gulf stretches came in that our first count had missed, 239 instead of 237. We can no longer tell why. second.txt is now the count with them. No share of hidden codas moved by more than .2 points, none of real calls by more than .6, and no reading changes. The [older count](https://github.com/Tenischev/whales2human/blob/54fc596a92/experiments/coda-catalogue/finder-test/second.txt) stays in the history.
