# The opening gap still foretold the rest of a coda inside one rhythm

**Yes by the rule fixed in advance, clearly in one rhythm and weakly in the other.** On five-click Watkins codas of 1981 to 1995, the first gap did better inside both rhythm bands that could be judged than the band rule alone makes it do. In the right band (604 codas) the result did not depend on any one date. In the left band (229 codas) it did: **found after scoring**, without the codas of 12 November 1981 the first gap added nothing there.

T-5076 · [#PRNUM](https://github.com/DenisSergeevitch/whales2human/pull/PRNUM) · `@lebedevilya` with an AI agent · 2027-01-02 · exploratory · [plan written before scoring](plan.md) · [results](results.json) · [made-up worlds](worlds.json)

## The question

[T-5076](../../theories/current/first-gap-duration-predictability.md) says that a longer first gap goes with a longer rest of the coda. [#5492](../watkins-opening-gap-test/README.md) found it on these recordings. If a table mixes rhythms, the first gap might only tell which rhythm it is. So we looked inside the bands of [T-1762](../session-rhythm-trough/README.md) (@SeiOkami). The left band has about equal first and second halves. In the right band the first half is about 1.9 times the second.

The band rule uses all four gaps, so it ties the first gap to the rest by itself. The comparison therefore shuffles the other three gaps among codas of the same date and band, and keeps only shuffles where every coda stays in its band ([plan](plan.md#comparison-that-carries-the-same-selection)). With no planted relation at all, made-up data in the left band already gave a median r of 0.10. On the real codas the band rule alone gave much more.

## Result

Held-date R² is the share of squared error removed, against the mean of the same band on other dates. r is taken within dates. "Selection alone" is the median over 1,999 admissible shuffles.

| Band | Codas, dates | R², observed | R², selection alone (95th percentile) | p | r, observed | r, selection alone | Verdict |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | --- |
| Left | 229, 13 | 0.259 | 0.158 (0.208) | 0.0005 | 0.827 | 0.797 | holds |
| Right | 604, 13 | 0.900 | 0.462 (0.500) | 0.0005 | 0.928 | 0.553 | holds |
| Middle | 26, 6 usable | not computed | not computed | | | | too few |

The "holds" rule asked for p ≤ 0.05 and R² ≥ 0.0493. p = 0.0005 is the smallest that 1,999 shuffles can give. 200 sweeps in place of 50 gave the same verdicts.

**Uncertainty by date** (2,000 resamples of dates, 95%):

| Band | R² | R² minus selection alone | r |
| --- | --- | --- | --- |
| Left | −0.49 to 0.73 | −0.02 to 0.12 | −0.22 to 0.97 |
| Right | 0.88 to 0.92 | 0.33 to 0.54 | 0.90 to 0.95 |

So the left band passed the fixed test, but its intervals do not exclude no gain.

**By date.** Observed r was above the median of the shuffles on 12 of 12 right-band dates with three or more codas, and on 8 of 11 left-band dates. Every date is in [results.json](results.json).

**Without the largest date** (2 April 1990, fixed in the plan): left R² 0.250 against 0.174, p = 0.0035; right R² 0.901 against 0.466, p = 0.0005. Both still hold.

## After scoring: each date left out

This was not in the plan. The verdicts use the made-up worlds of all dates.

- **Right band:** it held without each of the 13 dates.
- **Left band:** without 12 November 1981, R² fell to −0.23, the same as selection alone (p = 0.29). The fixed rule would then say "only tells the rhythm". Without 27 April 1995, which has three left-band codas, R² was 0.03, above selection alone but below the bar ("cannot tell"). It held without each of the other 11 dates.
- 35 of the 229 left-band codas last more than twice the band's median of 0.49 s, and 34 of them are from 12 November 1981. So the left band holds two speeds of one rhythm, and much of its skill is the first gap telling them apart.

## How much of the pooled gain is the band

On all 1,269 five-click codas of the screen, against one training mean:

| Forecast of the rest of the coda | Held-date R² |
| --- | ---: |
| Mean of the band | 0.357 |
| Mean plus first gap | 0.663 |
| Mean of the band plus first gap | 0.636 |

Given the band, the first gap still removed 43% of the remaining squared error. The band alone reaches about half of what the first gap reaches. Adding the band to the first gap did not help here, with one slope for all bands. The band is worked out from all four gaps, so this describes the sample and forecasts nothing. The 0.633 of #5492 is for 1,542 codas of 4 to 10 clicks and is not the same set.

## What the test could see

With the real numbers of codas per date, 100 made-up worlds per line ([worlds.json](worlds.json)):

| Planted relation before selection | Left holds | Right holds |
| --- | ---: | ---: |
| None | 2% | 3% |
| r ≈ 0.33 | 98% | 100% |
| r ≈ 0.65 | 100% | 100% |

The worlds have tidy tempo and gap noise. They do not have the two speeds of the real left band.

## What this cannot show

- **Why.** One speed per coda would give this inside a rhythm too. It is not ruled out. It is what T-5076 describes.
- **That a band is one rhythm.** A band fixes one ratio. The two gaps of each half can still differ, and several coda types may sit in one band.
- **A new sample.** These recordings gave #5492 and T-1762. Some whales may also be in the Dominica catalogue.
- Gap marks were not checked against audio. Callers are not identified. Nothing here concerns listeners, meaning or cause.
- The within-type r of +0.59 in T-5076 carried no comparison for the selection that a type makes. This page does not test it.

## How to repeat

Commands, times and expected output are in the [experiments index](../README.md#the-opening-gap-inside-one-rhythm). Input: `IDcallR_SpermWhaleCodas.csv` v2 of [S19](../../SOURCES.md#s19-idcall-watkins-and-balearic-codas), SHA-256 `9386f61bfe74cee4165578c5e8eac72eacee59613f7d54581c1a7d4395e5e7c4`. [check.py](check.py) was written from the plan, uses only the standard library and imports nothing from the scorer. It recomputes the intake, R², r, each date, the band table and the verdicts, and draws the comparison with its own sampler and seed (999 shuffles). It does not recompute the intervals, the 95th percentiles, the made-up worlds or the leave-one-date-out runs. The post hoc runs were added to the scorer after the first results; the other numbers did not change.

## Credit

Data: Hersh, Gero, Rendell and Whitehead, IDcall table v2; recordings of the Watkins Marine Mammal Sound Database, Woods Hole Oceanographic Institution. No separate dataset licence is listed. No rows are included. Bands and screen: @SeiOkami, [T-1762](../session-rhythm-trough/README.md). Earlier tests of the claim: [#5076](../../theories/current/first-gap-duration-predictability.md), [#5492](../watkins-opening-gap-test/README.md) and [#5491](../opening-gap-all-starts/README.md) (ours), the [eligibility audit](../gap-score-audit.md) by @loglapa and the [catalogue holdouts](../gap-catalogue/README.md) by @ignatnikitenko. The test of a restricted shuffle follows Besag and Clifford (1989, Biometrika 76, 633).
