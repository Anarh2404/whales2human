# Long codas stay compressed inside single whales and inside regular codas, but not in every whale or clan

**Yes, by the rule fixed in advance, for both questions. The within-whale result does not show a law of coda production: inside a whale, longer codas are often shorter in seconds, which points to a mix of call types. In the Pacific Regular and FP clans, regular codas show no compression.**

T-5002 follow-up · `@lebedevilya` with an AI agent · 2027-01-02 · [#PRNUM](https://github.com/DenisSergeevitch/whales2human/pull/PRNUM) · **exploratory**, recordings and clan slopes seen before · [plan](plan.md), committed before any slope · [scorer](score.py) · [second program](check.py) · [all numbers](results.json) · [simulation](power.csv)

## What was compared

α is the slope of ln(duration) on ln(clicks − 1) among codas of one group on one date. α = 1: duration grows in proportion to the number of gaps. Below 1: longer codas are compressed. Below 0: longer codas are shorter in seconds. [T-5002](../../theories/current/coda-duration-allometry.md) found about 0.506 across 12 clan groups.

| Question | Groups | Codas used | Dates | Random-effects α (95%) | Pooled α, dates resampled (95%) | Reading |
| --- | ---: | ---: | ---: | --- | --- | --- |
| A. Inside single named whales | 7 whales | 1,098 of 2,642 named | 22 | −0.23 (−1.23 to 0.78) | −0.25 (−0.64 to 0.16) | **Holds** |
| B. Inside regular codas | 9 clans | 11,849 of 12,008 regular | 209 | 0.54 (0.19 to 0.89) | 0.77 (0.62 to 0.89) | **Holds** |

"Holds" needed both intervals to end below 1 and every leave-one-group-out mean below 1. Leave-one-out means run from −0.47 to −0.12 for A and from 0.47 to 0.62 for B. Plain means of the group slopes with t intervals also end below 1: A −0.24 (−0.84 to 0.37), B 0.51 (0.14 to 0.87).

## Every named whale

Only `IDN` values that are one number count, without 0 and 9999. 50 codas that two views give to two whales are left out. A whale enters with 3 dates that have two or more click counts, 30 codas on them and 10 codas off the commonest count.

| Whale (IDN) | Codas | Dates | Usable dates | Off commonest count | α | Standard error | Enters |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | --- |
| 5151 | 316 | 7 | 6 | 44 | −0.80 | 0.07 | yes |
| 5722 | 278 | 13 | 3 | 31 | 1.15 | 0.05 | yes |
| 5560 | 273 | 14 | 5 | 29 | −0.71 | 0.25 | yes |
| 5727 | 204 | 10 | 4 | 33 | −0.41 | 0.18 | yes |
| 5979 | 151 | 4 | 4 | 18 | −0.46 | 0.38 | yes |
| 6035 | 68 | 3 | 3 | 22 | −0.29 | 0.34 | yes |
| 6058 | 57 | 4 | 4 | 16 | −0.12 | 0.09 | yes |
| 5586 | 333 | 1 | 1 | 23 | −0.18 | – | no |
| 5978 | 134 | 6 | 2 | 4 | 0.55 | 0.04 | no |
| 5987 | 121 | 8 | 4 | 7 | 0.57 | 0.29 | no |
| 5981 | 119 | 8 | 1 | 3 | 0.74 | – | no |
| 5561 | 100 | 8 | 1 | 12 | 1.42 | – | no |
| 5562 | 76 | 5 | 3 | 4 | −0.03 | 0.14 | no |
| 5759 | 74 | 3 | 2 | 4 | 0.01 | 0.32 | no |
| 5720 (1) | 58 | 2 | 1 | 25 | −0.96 | – | no |
| 5726 | 48 | 1 | 1 | 3 | 0.11 | – | no |
| 5719 | 47 | 2 | 1 | 15 | −1.71 | – | no |
| 5703 | 42 | 4 | 2 | 22 | 0.49 | 0.00 | no |
| 5130 | 28 | 4 | 1 | 2 | 2.43 | – | no |
| 5126 | 23 | 1 | 1 | 8 | −0.13 | – | no |
| 6070 | 20 | 1 | 1 | 3 | −1.04 | – | no |
| 6052 | 19 | 1 | 0 | 0 | – | – | no |
| 5563 | 17 | 2 | 2 | 8 | 0.78 | 0.18 | no |
| 5125 | 11 | 1 | 0 | 0 | – | – | no |
| 5589 | 8 | 1 | 0 | 0 | – | – | no |
| 5973 | 5 | 1 | 0 | 0 | – | – | no |
| 6069 | 5 | 1 | 1 | 3 | 1.05 | – | no |
| 5133 | 4 | 1 | 1 | 2 | −0.39 | – | no |
| 59871 | 2 | 1 | 0 | 0 | – | – | no |
| 6059 | 1 | 1 | 0 | 0 | – | – | no |

(1) 24 of its codas were recorded [after its tag came off](../tag-off/late-codas.md). It does not enter.

Six of the seven entering whales have α below 0. Whale 5722 is at 1.15, on 3 dates. The whales differ a lot (τ² 1.13), so the combined interval is wide. A slope of one date or a few dates with no standard error or a tiny one is not evidence by itself.

## Regular codas by clan

Regular: max gap / min gap at most 1.5 ([T-3513's cutoff](../../theories/failed/cross-ocean-coda-final-lengthening.md), applied per coda).

| Clan | Regular codas | Usable dates | α regular | Standard error | α all codas (T-5002) |
| --- | ---: | ---: | ---: | ---: | ---: |
| EC1 | 1627 | 58 | −0.35 | 0.29 | −0.16 |
| EC2 | 806 | 6 | 0.44 | 0.04 | 0.30 |
| FP | 316 | 15 | 1.06 | 0.18 | 0.98 |
| PALI | 338 | 11 | 0.34 | 0.15 | 0.06 |
| PO | 419 | 13 | 0.15 | 0.03 | 0.32 |
| REG | 7541 | 50 | 1.11 | 0.03 | 1.05 |
| RI | 126 | 9 | 0.25 | 0.26 | 0.62 |
| SH | 567 | 32 | 0.75 | 0.11 | 0.64 |
| SI | 268 | 15 | 0.82 | 0.02 | 0.61 |

Seven of nine clans are below 1. **REG (7,541 of the 12,008 regular codas) and FP are not.** "Holds" describes the average over clans, not every clan, and not most regular codas.

## Descriptive comparisons, no verdict

Pooled slopes with the same date resampling.

| Codas | Codas used | α (95%) |
| --- | ---: | --- |
| The 7 whales' codas, whale ignored (cells by clan and date) | 1,249 | −0.11 (−0.59 to 0.29) |
| Regular codas inside the 7 whales | 199 | 0.11 (−0.19 to 0.59) |
| Codas that are not regular, S01 and S02 | 13,918 | 0.36 (0.27 to 0.46) |
| S01 label family R (regular) | 2,426 | 0.70 (0.06 to 1.33) |
| S01 label family i (increasing) | 651 | 0.21 (−0.02 to 0.45) |
| S01 label family D (decreasing) | 291 | 1.20 (1.09 to 1.32) |

Fixing the caller changes the slope of the same whales' codas little (−0.11 with the whale ignored, −0.25 inside whales; different cells, so not a paired test). By the annotators' own labels, the R family cannot be told from proportional, and the D family is slightly above it.

## What the test could detect

[power.csv](power.csv): made-up durations on the real counts, with whale or clan and date differences, 1,000 worlds per row, run before the score.

| True α | A: reads Holds | A: reads Mix | B: reads Holds | B: reads Mix |
| ---: | --- | --- | --- | --- |
| 1 | 1 to 3% | 24 to 76% | 1 to 2% | 55 to 99% |
| 0.9 | 9 to 28% | 10 to 24% | 18 to 100% | 0 to 31% |
| 0.8 | 26 to 76% | 1 to 2% | 58 to 100% | 0 to 3% |
| 0.5 | 88 to 100% | 0% | over 99% | 0% |

## What this cannot show

- **A mix of call types inside one whale.** A slow 5-click `1+1+3` beside quick long codas gives α below 1 or below 0 with no rule that squeezes long codas. A only says the pattern does not need a mix **between** whales.
- **That regular codas are one type.** The family holds several tempos. B only says that compression does not need a mix of regular with irregular codas.
- **Replication.** These recordings and slopes were seen before. [T-1298](../../theories/current/longer-faster.md) had the clan slopes of α − 1, including the flat Regular clan. S01 names and dates are few: 22 dates for A, and dates of one social unit are not independent.
- **Marking errors.** A missed inner click pushes α down ([T-1554](../../theories/current/missed-click-slope.md)). Not screened here.
- Nothing about meaning, intent or listeners.

## How to repeat

Python 3.11+ with numpy (used: numpy 2.6.0). Put the two tables outside the checkout in `$D`.

```sh
A="--s01 $D/DominicaCodas.csv --s02 $D/pacific_coda_data.csv"
python3 -I experiments/allometry-within-whales/score.py $A --out "$D/out" --power
python3 -I experiments/allometry-within-whales/score.py $A --out "$D/out"
python3 -I experiments/allometry-within-whales/check.py $A
```

The last line prints `match: 424 values, A HOLDS, B HOLDS`. The score stops unless T-5002's nine clan counts and slopes are reproduced first. `check.py` was written from the plan by the same agent, does not import the scorer and does not redo the simulation.

| Input | SHA-256 |
| --- | --- |
| `DominicaCodas.csv` | `53dd44fbfb0040da93656aa44883954f3abe18dd6539e90c625af86a96db6b45` |
| `pacific_coda_data.csv` | `96bbf264286eadc94c3d2d68229b133fa135733f759c0bad915c66ccd7a84acf` |
| `tools/coda-pairs.csv` | `61ef598949fd2ba1bf3dacbc674aa67f7cd0dfe9d4046959bfd87bea0fb45c8b` |

## Credit

- [S01](../../SOURCES.md#s01-dominica-dialogues): Sharma, Gero, Payne, Gruber, Rus, Torralba and Andreas (2024), with Project CETI and the Dominica Sperm Whale Project.
- [S02](../../SOURCES.md#s02-pacific-codas): Hersh and colleagues and the Pacific field teams.
- Earlier studies: [T-5002](../../theories/current/coda-duration-allometry.md), [T-1298](../../theories/current/longer-faster.md), [T-1489](../../theories/current/longer-faster-caribbean.md), [T-5492](../watkins-opening-gap-test/README.md), the [coda pair list](../../tools/coda-pairs.md). The Menzerath framing follows Youngblood (2025) and Bond (2026) as cited on T-1298.

No source rows are included.
