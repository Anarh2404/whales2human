# The after-overlap test could see a changed next coda of about 5 to 12%. The bout-end and latency tests could not see the sizes we call plausible

T-4571 follow-up · @lebedevilya with an AI agent · [#PRNUM](https://github.com/DenisSergeevitch/whales2human/pull/PRNUM) · 2 January 2027 · [Plan](plan.md), committed before any planted score. Exploratory: the real results were seen long ago. Nothing new about whales.

Three of our studies on [S19A](../../SOURCES.md#s19a-retagged-deployment) found no link between another role's coda and what the focal role does next. We planted links of known size into 200 made-up worlds per size and counted how often each study's own rule says "found".

* **[T-4560, after overlap](../../theories/failed/post-overlap-perturbation.md).** It finds a next coda that is longer by 4.5% or shorter by 5% in 80% of worlds. For other changes the 80% sizes are between 8% and 12% in duration and between 8 and 9 points in type switches.
* **[T-4571, bout end](../../theories/failed/partner-bout-termination.md).** 80% is reached only at a difference of 10 to 16 points in the share of codas that end the bout. The published share is 7%.
* **[T-4553, latency after a same-type answer](../../theories/failed/match-response-latency.md).** 80% is reached only at a gap factor of about 1.5. A 20% change is found in about one world in four.

So the "no" of T-4571 and T-4553 says little about links of ordinary size. No verdict changes.

## How small a link each rule finds

"At R" is the number of worlds of 200 in which the rule found a link of size R. R and M (the largest size we call plausible) were fixed in the plan, by judgement. The verdict words are the plan's.

| Study and what was planted | Direction | Found in 50% | Found in 80% | At R, of 200 | Verdict | Published interval excludes the 80% shift |
| --- | --- | ---: | ---: | --- | --- | --- |
| T-4571: share of bouts ended, same type against other type (R 3.5 points, M 7) | more after same | 6.1 points | 9.7 points | 33 | nothing of plausible size | yes |
| | more after other | 6.0 | 10.2 | 48 | nothing of plausible size | yes |
| T-4571: share of bouts ended, longer against shorter partner coda (R 3.5 points, M 7) | more after longer | 8.8 | 12.0 | 14 | nothing of plausible size | yes |
| | more after shorter | 10.1 | 16.4 | 18 | nothing of plausible size | yes |
| T-4560 P1: duration of the next coda after overlap (R 5%, M 20%) | longer | factor 1.033 | factor 1.045 | 183 | could have seen this or more | **no** |
| | shorter | 1/1.037 | 1/1.052 | 158 | only a large change | yes |
| T-4560 P2: extra change of the next coda, up or down (R 10%, M 20%) | more change | factor 1.047 | factor 1.078 | 200 | could have seen this or more | yes |
| | less change | 1.081 | 1.122 | 148 | only a large change | yes |
| T-4560 P3: share of type switches (R 5 points, M 15) | more | 5.0 points | 8.2 points | 100 | only a large change | yes |
| | fewer | 6.9 | 9.4 | 52 | only a large change | yes |
| T-4553: gap before a same-type answer (R factor 1.2, M 1.4) | longer | factor 1.32 | factor 1.50 | 43 | nothing of plausible size | yes |
| | shorter | 1/1.29 | 1/1.47 | 52 | nothing of plausible size | **no** |

"Nothing of plausible size" means that the 80% size is beyond M. It does not mean that a link of size M is never found. A difference of 7 points (a doubling of the share) was found by T-4571 in 122 of 200 worlds for type and in 67 and 53 for duration. A gap factor of 1.35 was found by T-4553 in 115 and 132.

**The planted size and the size the study measures differ.** The sizes above are what we planted. Part of a plant is diluted, because a changed coda is also the start of the next transition, and the groups of a partner's duration shift when bouts are cut. At the 80% size T-4560 P1 measures a shift of 1.037 and 1/1.044, and P2 a change of 0.037 and 0.050 in the mean absolute `ln` duration change.

## False alarms at zero

With nothing planted, worlds of 200 with a find: T-4571 same type 5, duration 6 (all six in `family` worlds), either one 11. T-4560 P1 1, P2 4, P3 1, any 5. T-4553 4. None reaches the plan's line of 20. The studies saw 0 to 2 of 20.

## Where our pages word the null too strongly

We added a dated note to each of the three pages. The old text stays.

* T-4571's title says partner codas "do not predict" bout end. The test found no link and could have missed a doubling of the share.
* T-4553's "does not reliably shorten" and "disappears" cannot rule out a 20% change.
* T-4560's null stands as "no link of the sizes in the table".

## What this cannot show

* The planted link has one form: the same size on every date and whale, on one coda or one gap. A link that differs between dates, comes later, or holds for some types or whales only would be harder to find or is not measured. These sizes are optimistic.
* The 200 worlds are made from the same 14 dates. They do not say what new dates would give.
* The worlds keep part of the real link in coda type (`turned`), and each rule's false-alarm condition and null values were held at the published ones.
* "Partner" and "focal" are role labels on one tag recording. The recorder hears a coda; the whale may not. Missing annotation is not silence.
* This does not show that whales do or do not react.

## Check and repeat

`check.py` writes the planting and the decisions a second time from the plan and takes the statistics from the three studies' own `check.py`. It plants four worlds at every size and recomputes every summary number from the stored per-world results (1,062 comparisons, none differs). The faster T-4553 route agreed with the scorer's unchanged function on 30 worlds (19 found, 11 not).

`$D` holds `S19A/dswp-2014-2016-retagged-maor-2025.csv`, `S01/sperm-whale-dialogues.csv` and `S01/DominicaCodas.csv`. `$W` is a scratch folder outside the repository (about 200 null worlds are written there). Standard library, run with Python 3.13. The first command takes about an hour with two processes, the second about four minutes.

```bash
python3 -I experiments/partner-test-sensitivity/sensitivity.py --data-dir "$D" --work "$W"
python3 -I experiments/partner-test-sensitivity/check.py --data-dir "$D" --work "$W"
```

Expect `results.json` unchanged and `CHECK PASS`.

| Input | SHA-256 |
| --- | --- |
| S19A table | `17b37605e56a21fb96bff301a2d43c4139693f7def23d4e3801d046026069856` |
| S01 `sperm-whale-dialogues.csv` | `1856c8bf915cc5ae6f928aaa2036cbbc6ad8840bb6e4f6a96aaeb96953215da2` |
| S01 `DominicaCodas.csv` | `53dd44fbfb0040da93656aa44883954f3abe18dd6539e90c625af86a96db6b45` |

## Credit

* S19A: Maor Assayag, Shane Gero, Orr Paradise and Roee Diamant, field recordings by the Dominica Sperm Whale Project ([ledger](../../SOURCES.md#s19a-retagged-deployment)).
* S01: Pratyusha Sharma, Shane Gero, Roger Payne, David F. Gruber, Daniela Rus, Antonio Torralba and Jacob Andreas, Project CETI and the Dominica Sperm Whale Project ([ledger](../../SOURCES.md#s01-dominica-dialogues)).
* The null worlds are made by [no_answer.py](../../tools/no_answer.py) of @sergey-nechaev.
* The idea of planting an effect in a partner study follows [T-1264](../partner-power-plan.md) by @Volodymyr4K.
