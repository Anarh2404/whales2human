# T-2637 · Where her table lists the other whales, a whale still repeats an unanswered call about as often as an answered one

**The *no* of [T-2637](../../theories/failed/same-call-again.md) holds in the depth band where silence can be read.** While the tagged whale was at 2 to 200 m, she gave the same type of coda again in 380 of 456 cases (83%) when the table lists no other whale between her two codas, and in 423 of 531 (80%) when it lists one. With the other differences evened out the gap is **+2.2 points** (one date left out at a time: −3.5 to +7.9). By the rule fixed before the score this is a *no* for a difference of 10 points. A gap of 5 points stays open.

**Five pairs in six were in that band already.** 987 of T-2637's 1,183 pairs lie at 2 to 200 m, where a tag's table lists 777 of 840 calls that a second tag lists ([T-1653](../listing-share/README.md)). So missing rows at the surface and in deep water did not make the *no*. T-2637 said its *no* holds "only if the table lists most calls of the other whales". For these 987 pairs that is now measured and not assumed.

@spacecatburrito with Claude Code (Claude Fable 5.2) · [#PRNUM](https://github.com/DenisSergeevitch/whales2human/pull/PRNUM) · 1 January 2027 · exploratory, on recordings used here before · [plan, public before any depth file was opened](https://github.com/spacecatburrito/whales2human/blob/cf869cab9508e0be099b892546568c81d0878f38/experiments/unanswered-listed-depth/plan.md) · [census and power, public before the score](https://github.com/spacecatburrito/whales2human/blob/9b504f864e3036ecba2014c66e68192bd7ef317b/experiments/unanswered-listed-depth/plan.md#notes-of-1-january-2027-written-before-the-score)

A *coda* is a short pattern of clicks. The *wearer* is the whale that carries the tag, and we call her *she* as T-2637 does. *Unanswered* means that her table lists no coda of another whale that starts between the starts of her two codas, 0.15 s away from each.

## Why ask

A table of codas is made from the sound of one tag. At the surface that tag hears little: its table holds 23 of 263 calls that a second tag lists, and below 400 m none of 199. A call that is missing there looks like silence. T-2637 named this as its first limit and did not split its pairs by depth. If many of its unanswered pairs really had answers, a true difference could have been diluted.

## Result

Data: [S19A](../../SOURCES.md#s19a-retagged-deployment) for the codas, [S06](../../SOURCES.md#s06-depth-and-posture) for the depth of the wearer. The pairs, the model, the chance comparison and the rule are those of T-2637, its program unchanged. A pair is *listed* if every depth sample from the start of her first coda to the start of her second is between 2 and 200 m.

| Pairs | Number | Same type, unanswered | Same type, answered | Effect in points | p | Rule |
| --- | ---: | ---: | ---: | ---: | ---: | --- |
| All, as T-2637 | 1,183 | 459/568 | 492/615 | +0.9 | .38 | No |
| **Listed, 2 to 200 m (planned)** | **987** | **380/456** | **423/531** | **+2.2** | **.30** | **No** |
| Surface, above 2 m | 59 | 21/26 | 28/33 | not read | | |
| Every other pair | 137 | 58/86 | 41/51 | −4.7 | .99 | |

- **Chance** is T-2637's: the codas of the others are moved in time within each session, 2,000 draws. On the listed pairs it gives ±4.2 points around 0.0. The size of the effect plus that width is 6.4 points, below the 10 of the rule.
- **Beyond the neighbours** (the rival of busy phases): +3.6 points, p = .23.
- **Without 2 March 2015**, which holds 345 of the 987 pairs: +0.2.
- **By whale** instead of by date (15 whales on 21 tags): −3.3 to +7.8.
- The 137 other pairs lean the other way, but moving the others in time gives −4.8 there by itself.
- The surface fit was struck from the plan before the score: 59 pairs for about as many terms.

<details><summary>Listed pairs by date</summary>

| Date | Same type, unanswered | Same type, answered |
| --- | ---: | ---: |
| 2014-04-16 | 9/18 | 5/11 |
| 2014-04-24 | 5/7 | 2/2 |
| 2014-04-29 | 25/25 | 8/9 |
| 2015-03-02 | 99/125 | 167/220 |
| 2015-03-19 | 13/22 | 34/42 |
| 2015-03-26 | 72/83 | 79/97 |
| 2015-03-31 | 75/83 | 44/49 |
| 2015-04-01 | 29/31 | 30/34 |
| 2015-04-07 | 1/3 | 6/8 |
| 2015-04-10 | 25/28 | 27/31 |
| 2016-04-12 | 14/16 | 9/15 |
| 2016-04-24 | 1/1 | 5/5 |
| 2016-05-12 | 9/10 | 4/4 |
| 2016-05-13 | 3/4 | 3/4 |

</details>

**Where the other 196 pairs are:** 81 deeper than 200 m at some moment, 59 above 2 m throughout, 21 across 2 m, 23 after tag 106a had come off, 12 on 078c after its record skips seconds.

## What the test can see

Run before the score, with the others moved in time so that the real link was not seen ([output](power-output.txt)). 2,000 trials a row, all counted.

| True gap in the listed band | Found | Rule says *no* |
| ---: | ---: | ---: |
| 0 | 4% (false) | 96% |
| 5 points | half | **half** |
| 8 points | 87 to 89% | 10 to 11% |
| 10 points | 97% | 3% |

The plan asked that 10 planted points be found in 80% of trials before a *no* may be read. They are found in 97%.

## Other readings (named in the plan, descriptions only)

| Reading | Pairs | Effect | p |
| --- | ---: | ---: | ---: |
| Band 5 to 200 m | 809 | +2.2 | .32 |
| Band by the one sample at the start of her first coda | 1,010 | +2.0 | .30 |
| Without tag 078b, which lists little at this depth | 986 | +2.3 | .30 |
| A call is an answer only if it starts after her first coda has ended | 987 | +2.1 | .33 |

## Checked after the score

Both were chosen after the score and change no verdict ([program](after.py), [output](after-output.txt)).

- **Do the coda times sit on the depth records?** Yes. The 21 tags spent 18% of their time on the whale at 2 to 200 m, and 88% of her first codas began there. With the depth record moved by 10 to 60 minutes it is 22% on average and never above 24% in 200 draws.
- **Calls that are missing inside the band.** We planted 10 points on all calls of the others, took some of them away and scored the rest. With 7.5% of single codas missing (777 of 840 listed) the gap was still beyond chance in 98% of 400 trials, with 9% of whole exchanges missing in 98%, and with 20% of codas missing in 94 to 97%. This is a short cut with the chance width of the real score, not the full rule.

## Counted twice

A fresh agent wrote [a second program](second_count.py) from the two plans and the source files, without ours ([output](second_count.txt)). It counts and fits nothing. **All counts agree one by one:** 1,183 pairs with T-2637's table by date, 987 listed (456 and 531), 59 surface, 137 other, and the repeats in every band and on every date.

It named what the plan leaves open. None of these readings changes a count here:

- The plan does not say which moment decides "after the end of the record" and "after 16,346 s". Both programs took the start of her second coda. With its end the count is the same.
- A pair that crosses both limits is "deeper than 200 m" in both. The order of the reasons was not in the plan: no file, before the tag was on, past the end, 078c, then depth.
- The table writes tags as `sw061b`, the depth files as `sw15_061b`. The dates have two forms and Hebrew month names ([T-2793](../one-day-two-names/README.md)).

## Limits

- **A *no* for 10 points, in this band.** Five points would be missed half of the time, and the estimate itself is +2.2.
- **It is about repeats of the type.** A coda that comes again longer, slower or louder keeps its type and would not show. [T-2843](../../theories/failed/marmoset-call-again.md) found that the same rule also says *no* on marmosets that do answer each other. So this does not tell whether whales wait for an answer.
- **The band was measured on eleven tags of five dates** and is used here on 21 tags of 14 dates. Calls that no tag lists are unknown to both studies.
- **A coda between hers need not be an answer,** and nothing shows that she heard it. The wearer is the `Focal` flag of the table, which behaves like a label of loudness ([T-748](../../theories/current/caller-audio.md)).
- **No new recordings.** All 14 dates were used before and some whales wore several tags. This is a new cut of T-2637's pairs, not an independent repeat. No discovery changes and the progress bar does not move.

**What would settle more:** tags on both whales on dates never used here, so that an answer is known from the second tag and not from a table, with this program unchanged.

## Repeat it

`D` is a folder outside the repository with `S19A/dswp-2014-2016-retagged-maor-2025.csv` and the 22 files `S06/*.mat` named in [inputs.sha256](inputs.sha256). NumPy and SciPy are needed.

```sh
python3 -I experiments/unanswered-listed-depth/depth_gate.py D --check     # T-2637's counts over all pairs
python3 -I experiments/unanswered-listed-depth/depth_gate.py D --census    # census-output.txt
python3 -I experiments/unanswered-listed-depth/depth_gate.py D --power     # power-output.txt
python3 -I experiments/unanswered-listed-depth/depth_gate.py D --score     # score-output.txt
python3 -I experiments/unanswered-listed-depth/after.py D                  # after-output.txt
python3 -I experiments/unanswered-listed-depth/second_count.py D           # second_count.txt
```

Each run takes under a minute. Nothing here is done by hand.

*Sources: Assayag, Gero, Paradise and Diamant for the coda table ([S19A](../../SOURCES.md#s19a-retagged-deployment)); Jacobs, Gero, Malinka, Tønnesen, Beedholm, DeRuiter and Madsen for the depth records ([S06](../../SOURCES.md#s06-depth-and-posture), CC BY 4.0). No source row or depth sample is in this folder. The pairs and the rule are @NikitaZhidkov's (T-2637), the listing shares @yesetsissenov's and @boris-timofeenko's (T-1653, T-1487), the depth reader @Danikanik's (T-2428), the times on the whale from @yesetsissenov's T-1632. Claude Fable 5.2 chose the question, wrote the plan and the programs and this page. A second agent (Claude Sonnet) wrote the second count. No person has checked it yet.*
