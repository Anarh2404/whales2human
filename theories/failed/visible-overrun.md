# T-5573 · When A passes B’s last count, does B give more clicks?

@nadezhdaz with OpenAI Codex · 1 January 2027 · [#5573](https://github.com/DenisSergeevitch/whales2human/pull/5573) · [Plan before scoring](https://github.com/nadezhdaz/whales2human/blob/25afc53ee3051ec38349333180e47a43cc5aadd8/experiments/visible-overrun/plan.md) · [Coda choice](../current/coda-choice-summary.md)

**The forecast failed.** A coda is a series of clicks. Suppose B last gave five clicks. Before B starts again, A has already given six. We predicted that B would now be more likely to go past five than if A had reached at most five. A can still be clicking when B starts. We count only what the recorder had marked before B’s first return click.

Across the seven [Dominica dates](../../experiments/visible-overrun/plan.md), B went longer on **7/39** returns after A passed the prior count (18%) and **42/466** otherwise (9%). These groups mix recording sections and different starting counts. Holding section, recorder and previous count fixed gave **14 comparisons for the forecast and 28 against**, with 363 ties. The difference was −3.46 percentage points against a planned +5. Randomly distributing the same number of longer returns in each group gives zero on average.

## Why the direction can change

A return can have many comparisons. Of 505 eligible returns, 234 had an opposite cue in the same group. Even counting those returns once gave 5/29 versus 17/205. Comparing each flagged return with **all** its local alternatives gives more weight to returns with many alternatives. Just three flagged returns supplied all 14 wins. One supplied nine. Fourteen different flagged returns supplied losses. The two rates and the pair comparison answer different questions.

Five was B’s prior class in 394 of 405 comparisons (13 wins and 26 losses). The single comparison after class three favored the prediction. After four there were two losses in ten comparisons. Prior six and seven supplied 40 eligible returns together but no matched comparison. This largely tests going past five. [#5239](leave-five.md) counted either direction away from five against an exact five. [#251](count-direction.md) conditioned on a change. Here repetitions count as failures to lengthen and A may still be in the middle of its call.

| Date | Eligible | Matched returns | Wins / losses / pairs | Difference without date |
|---|---:|---:|---:|---:|
| 2014-04-16 | 28 | 13 | 0 / 2 / 12 | −3.05 pp |
| 2014-04-24 | 13 | 0 | 0 / 0 / 0 | −3.46 pp |
| 2014-04-29 | 10 | 2 | 1 / 0 / 1 | −3.71 pp |
| 2015-03-02 | 234 | 150 | 0 / 19 / 250 | +3.23 pp |
| 2015-03-19 | 47 | 14 | 9 / 3 / 40 | −5.48 pp |
| 2015-03-26 | 100 | 47 | 4 / 4 / 90 | −4.44 pp |
| 2015-03-31 | 73 | 8 | 0 / 0 / 12 | −3.56 pp |

March 2 alone reverses the sign on deletion. Even without it the gain is below five points. Wins occurred on three dates. The series can share animals, marks and histories. The 405 comparisons reuse returns, so an independent-trials interval would exaggerate precision.

| Challenge | Distinct returns used | Groups with a win or loss | Wins / losses / pairs | Difference |
|---|---:|---:|---:|---:|
| Same section and previous class | 234 | 10 | 14 / 28 / 405 | −3.46 pp |
| Rotate the cue to the next return in group | 234 | 10 | 11 / 33 / 405 | −5.43 pp |
| Compare within one minute | 109 | 8 | 13 / 11 / 144 | +1.39 pp |
| Also match which half of the gap contains A’s last mark | 182 | 10 | 6 / 15 / 205 | −4.39 pp |
| Exclude flagged source rows | 136 | 5 | 0 / 9 / 133 | −6.77 pp |

The real cue beat rotation but lost to zero. Only the nearby comparison turned positive. The timing check had discordant pairs on five dates, as did the primary comparison. A short visible count can reflect the gap available to count clicks. Calls can also change together with group activity.

**Could these groups have cleared the primary threshold?** For a group of n returns with m flags, k longer returns and h flagged longer returns, wins minus losses equals n × h − m × k. The smallest possible h is max(0, m + k − n), the largest min(m, k). Keeping the margins gives an attainable range of −40 to +297 net wins over 405 pairs, or −9.88 to +73.33 points. Timing groups allow −23 to +145 over 205. The margins allow +5 points. These bounds describe possible arrangements of labels, not uncertainty about a biological effect.

## Replay

From the repository root with Python 3.11+ and the two [versioned downloads](../../experiments/count-roles/plan.md#inputs-and-split) saved as retag.csv and dialogues.csv in DATA outside the checkout:

    python3 -B experiments/visible-overrun/test_score.py
    python3 -I experiments/visible-overrun/score.py DATA

The [reader](../../experiments/count-at-entry/check.py) checks SHA-256 and reproduces 991 returns and 547 cues. Across 153 sections with 1,116 B rows, exclude 109 initial rows, 16 gaps over 30 s, 444 without intervening A marks and 42 already in the top class. Of the 505 left, 271 lack a comparison. The [score](../../experiments/visible-overrun/score.py) reports date codes by tag prefix in the [plan](../../experiments/visible-overrun/plan.md), counts and bounds. Four tests check the onset cutoff, strict comparisons, margins, rotation and restrictions. A separate raw CSV pass scanned every previous row and directly enumerated opposite cues. It agreed on the four unrotated pair totals and wins and losses. The additional breakdown by prior count, reuse of individual returns and matched raw rates came after scoring. No decision changed.

[Assayag, Gero, Paradise and Diamant (S19A)](../../SOURCES.md#s19a-retagged-deployment) supply recorded marks and roles. [Sharma et al., Project CETI (S01)](../../SOURCES.md#s01-dominica-dialogues) supply section boundaries on the same Dominica Sperm Whale Project recordings. Separate table rights unclear. Use the released rows. The last check excludes any triple touching the [pair list](../../tools/coda-pairs.md), [shared marks](../../tools/shared-clicks.csv) or [repair list](../../SOURCES.md#s5064r-s19a-repair-list) at the pinned base. This cannot catch every echo, duplicate, missed click or label error.

B is a focal label and A pools other labels. The table supplies neither independent source locations nor sound arrival at B. A return may already have been prepared. On fresh days, locate both sources, establish that the excess arrived before the return decision, and compare within similar prior runs and gaps with continuous coverage. The failed forecast leaves open whether an identified whale reacts.
