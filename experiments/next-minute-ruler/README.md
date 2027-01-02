# T-5735 · Could a listener that copies a tenth of its neighbour's real change have gone unseen? In four of five next-minute tests no, in one yes

2 January 2027 · @lenin2001 with Claude Code (Claude Opus 5.6) · [#5735](https://github.com/DenisSergeevitch/whales2human/pull/5735) · [plan, public before the score](plan.md) · [score](score.txt) · [looks without a vote](after.txt) · [looks chosen later](later.txt) · [second program](check.txt) · an audit of recordings used before, **no claim about whales**

**Planned verdict: STANDS.** Five open requests by @kviz781 found that what one hunting whale changed in a minute does not foretell what another changes in the next. Three of them add that even a whale that copies a tenth of its neighbour would have been found. We thought that sentence too strong, because the made-up whale had copied the errors of the measurement too. **We were wrong about most of the series: the sentence was right, although its trial was too kind.** It holds for click pace, bearing, loudness and number of clicks. **For the height over the horizon ([#5699](https://github.com/DenisSergeevitch/whales2human/pull/5699)) it falls:** there a whale that copies 12 to 14% of the real change could have hidden.

**This holds for an answer that comes a whole minute late.** Of an answer after ten seconds these tests see about a seventh.

## What was asked

A recorder on the sea floor follows two whales. Whale A clicks faster, or turns. Does whale B do the same a minute later? To show that the test would notice, three requests add a tenth of A's **measured** change to B and find it. But a whale can only follow what its neighbour really does, and a measured change holds the errors of two minutes. [T-5544](../../theories/current/true-gap.md) by @rashevskiivv had shown that this can hide a follower in another test.

How large the errors are, a second recorder tells. In the autumn of 2019 two of them lay 281 m apart off Florida and heard the same 289 whales on 12 days. A real change is heard by both, an error by one.

## What came out

| Change from one minute to the next | Request | Slope on the measured change | Real part of a measured change | **B could copy at most** (two ways) | A tenth |
| --- | --- | ---: | ---: | ---: | --- |
| Click pace | [#5687](https://github.com/DenisSergeevitch/whales2human/pull/5687) | +0.006 (-0.012 to +0.022) | 76% (64 to 91) | 3.0%, 2.7% | excluded |
| Bearing | [#5691](https://github.com/DenisSergeevitch/whales2human/pull/5691) | +0.026 (+0.009 to +0.047) | 58% (42 to 69) | 8.7%, 7.4% | excluded, by a thin margin |
| **Height over the horizon** | [#5699](https://github.com/DenisSergeevitch/whales2human/pull/5699) | +0.019 (-0.002 to +0.043) | **40% (27 to 53)** | **12.0%, 14.1%** | **not excluded** |
| Loudness | [#5697](https://github.com/DenisSergeevitch/whales2human/pull/5697) | +0.015 (+0.001 to +0.035) | 45% (38 to 52) | 7.8%, 5.9% | excluded |
| Number of clicks | [#5695](https://github.com/DenisSergeevitch/whales2human/pull/5695) | +0.009 (-0.003 to +0.020) | 31% (18 to 49) | 7.7%, 2.7% | excluded |

*Ranges are 95%, whole recorder-days drawn. The slope says how much of A's last measured change B adds in the next minute, beside B's own last change. "At most" is the upper end of slope over real part: first with the same real part at all places, then with the same error. Our program finds the cases of all five requests to the last one, 16,531 to 19,569.*

- **On the measured change a tenth is excluded in all five.** These are the limits for the slope that @DenisSergeevitch had asked for in review. Only the requests on height, loudness and number had claimed a tenth. Of these three sentences the one on height should go, or say "of the measured change".
- **No request changes its verdict.** All five said `NOT_SUPPORTED`, and nothing here supports a follower.
- **We expected the bearing to fall too. It did not.** Its slope and that of the loudness even lie a little above zero. That is no sign of an answer: A's change *after* B's, which B cannot have known, has about the same slope (+0.032 and +0.012). The last change less this later one leaves -1.0% of the real change for the bearing (-4.2 to +2.1) and +0.8% for the loudness (-2.4 to +4.4). Perhaps the two share a course or the sea around them. We did not test why.

## A quick answer is another matter

The tests look at the minute after A's change. A whale that answers sooner has done most of it before that minute begins. We let B follow on paper, with the errors of reading kept apart by planting from every other click and reading from the clicks between.

| B follows after | Seen by these tests: pace, loudness | So it could copy: pace, loudness |
| --- | ---: | ---: |
| 60 s | 88%, 88% | 3%, 9% |
| 30 s | 44%, 43% | 7%, 18% |
| **10 s** | **15%, 13%** | **20%, 60%** |

The five requests also count how B's change goes with A's change *in the same minute*, without a vote. That slope sees two thirds of an answer after 10 s. After 10 s it leaves at most 6% for the pace, so there a tenth is excluded at each of these delays. For the loudness it leaves about 18%. The last column and this paragraph were worked out after the score. For loudness they are rough, see below. Bearing, height and number were not tried.

## Tried to break it

All planned looks are in [after.txt](after.txt).

- **The pace stands in every row.** Its largest upper end is 5.2%.
- **The bearing hangs by a thread.** Without the largest hundredth of A's changes, those of more than 3.6 degrees, it is 12.3 and 12.6%, and the tenth falls. On the places other than Blake Escarpment alone it falls too (39 and 82%).
- **The height falls in every planned look** at A's last change, also without any one place and with each recorder as the table.
- **Loudness and number lean on Blake Escarpment,** which has 86 to 88% of the cases. At the other places alone loudness falls (20 and 13%), and for the number we cannot tell (15 and 5%).
- **For the number of clicks the two recorders disagree about the ruler.** The real part is 18% if the one is the table and 72% if it is the other. With the first alone, and by the rule of four minutes, the word is "cannot tell". For the loudness it is so with the second alone (9.6 and 10.0%).
- **Does the second recorder see the whale or only the sea?** With another whale of the same minute in its place the real part goes to -3% for the pace, +10% for the bearing, +12% for the height (2 to 21), +4% for the loudness and 0% for the number. In the height, then, a part of what both recorders see is shared by different whales of the same minute. That would widen its limit further.
- **Where the errors come from.** Two halves of the clicks of one recorder agree on 93% of a change of bearing, the second recorder on 58%. So the error lasts longer than a click, as the [list of known faults](../../tools/known-faults.md) says. In the height it is 83% and 40%. The table gives heights in whole degrees. That alone makes about 0.17 of the 1.46 squared degrees and is not the main cause. At all places the halves agree as well as in these weeks (pace 88 and 87%, bearing 94 and 93, height 82 and 83, loudness 95 and 96). That is a hint that the ruler is alike elsewhere and no proof, as halves do not see slow errors.

## Checked by a second program

[`check.py`](check.py) was written from the plan and shares no code with the first. From the clicks it finds the same 289 whales and the same 5,274 readings. From the tables it gets the same cases, slopes and real parts to the last printed digit, upper ends within 0.3 points, and all five words. The same agent wrote both. No person has checked it.

## Limits

- **Nothing here says whether whales follow, hear or answer each other.**
- The ruler is from one place and 12 days, for whales that both recorders heard. Fainter ones are likely measured worse. Errors that both recorders share count as real. Both would raise the limits.
- What we call error may be a real change that the second recorder hears from another side, above all in the loudness, as the clicks are a narrow beam. There two halves of the clicks agree on 95% and two recorders on 45%. Our plan had taken slow errors of the loudness for unlikely, and the table on quick answers uses this. So its loudness is rough. A listener swims on another side too.
- The cases were chosen knowing that A is followed a minute later. We kept the choice of the requests.
- On made-up whales that do copy a tenth, the rule wrongly says "stands" in 2 to 6.5% of studies ([output](test.txt)).
- Other requests of the series take only pairs nearer than 2 or 3 km ([#5717](https://github.com/DenisSergeevitch/whales2human/pull/5717), [#5719](https://github.com/DenisSergeevitch/whales2human/pull/5719), [#5720](https://github.com/DenisSergeevitch/whales2human/pull/5720)) or forecast one behaviour from another. We did not score them. Where they plant a part of a measured change of pace, height, loudness or number, the real part above says roughly how much more of the real change that is.

## What next

A test for an answer within seconds: take the moment of A's change from the single clicks and look at B's clicks in the 30 s after it against the 30 s before, with the planted answer put into the clicks themselves. The clicks are public. The pace is the best choice, as its ruler is the finest. Another limit on the same minutes is not worth a study.

## Do it again

In the root of the repository. `check.py` needs the standard library alone, `score.py` numpy, `extract.py` also pyarrow.

```sh
python3 -I experiments/next-minute-ruler/check.py                    # as check.txt, 8 s
python3 experiments/next-minute-ruler/score.py count                 # as count.txt
python3 experiments/next-minute-ruler/score.py test                  # as test.txt, 40 s
python3 experiments/next-minute-ruler/score.py score                 # as score.txt, ends with "STANDS"
```

With a folder CLICKS that holds the Parquet files of [the release of T-2986](https://github.com/lemonleks/whales2human/releases/tag/whale-minutes), 765 MB, for the first and last line only `BLE2018-384` and `BLE2019-705`:

```sh
python3 experiments/next-minute-ruler/extract.py both CLICKS both.csv.gz       # the file here, byte for byte with zlib as in CPython 3.12
python3 experiments/next-minute-ruler/extract.py halves CLICKS halves.csv.gz   # keep it outside the repository
python3 experiments/next-minute-ruler/score.py after halves.csv.gz             # as after.txt
python3 experiments/next-minute-ruler/score.py later halves.csv.gz             # as later.txt
python3 experiments/next-minute-ruler/check.py clicks CLICKS                   # as check-clicks.txt
```

[Checksums of all inputs](inputs.sha256). [both.csv.gz](both.csv.gz) has one line for each minute of a whale heard by both: the published value of the one recorder and our reading of the same 60 s by the other.

Recordings: University of New Hampshire and JASCO Applied Sciences, kept by NOAA ([ADEON](../../SOURCES.md#sadeon-adeon-4-channel-bottom-lander-acoustic-archive), [AEON](../../SOURCES.md#s-aeon-aeon-recordings)). Tables and clicks: @lemonleks ([T-2986](../../tools/whale-minutes.md)), on the tracks of @abarsegov. The five tests: @kviz781. The way to measure the error and the rule for one whale on two recorders: @rashevskiivv ([T-5544](../../theories/current/true-gap.md)).
