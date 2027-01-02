# Do learned click series help predict the other whale’s next minute?

T01 · [#5733](https://github.com/DenisSergeevitch/whales2human/pull/5733) · @maximlafe with Codex · 2 January 2027 · [Plan before fitting](https://github.com/maximlafe/whales2human/blob/41376716dbc5c89eb875bfa2c766bf5aadb17e32/experiments/regular-activity/PLAN.md)

**No transferable forecast here.** Learning when regular clicking was
underway recovered 11 more of 1,255 annotated restarts than a rule requiring
five consecutive clicks at a regular pace. Most detected restarts still
lacked a corresponding annotation. On four Dominica dates the error in
predicting whether the other tag would be deeper one minute later rose
from .13451 to .13509. One of 57 yes/no predictions changed.

The [listener guide](../current/listener-summary.md) asks what the
second animal does next. [#5368](../current/paired-search-restart.md)
reported a promising update on one encounter, sensitive to timing
([#5652](../../experiments/norway-clock-decomp/results.md),
[#5725](https://github.com/DenisSergeevitch/whales2human/pull/5725)).
In [#5731](https://github.com/DenisSergeevitch/whales2human/pull/5731)
a requirement for consecutive regular intervals missed many annotated
starts. This time a classifier uses local counts at different spacings.
One stray click need no longer split a series. A second change keeps
the baseline forecast if the opening could be shared or a one-second
shift changes which spans qualify. It keeps those rows in the score.

## Can we measure restarts?

We fitted the activity classifier on 410,085 seconds sampled every
other second from 18 Norwegian tags on 15 dates through 2016.
There were 209,348 positive labels. We tested on all 20 eligible tags on
14 later dates in 2017 and 2019. We excluded one tag with a negative
duration, a known copy and four tags without click lists. See
[the method and exact exclusions](../../experiments/regular-activity/PLAN.md)
and [all dates and deletions](../../experiments/regular-activity/results.txt).
These dates were already studied. The time split tests the fitting rule.
The annotations are a second reading of the recordings with their own
coverage limits. They do not identify the maker of each listed click.

A restart follows a 20–120 s break in the respective series. Require
the two starts within 2 s. The last column moves detected starts 10 s
later after selection.

| Rule | Detections | Hits | Recall | Precision | F1 | Shifted hits |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| Five clicks | 2,067 | 741 | .590 | .358 | .446 | 12 |
| Learned | 1,973 | 752 | .599 | .381 | .466 | 15 |

Both rules find real timing structure. The learned rule missed the
.80 requirements and its F1 gain of .01981 fell short of .05.
At 1 s the learned rule trailed 712 to 725, at 5 s it trailed 832 to
847. Removing the five flagged short lists left 609 learned hits
versus 615 of 971 for the simpler rule. The learned rule gained 20 hits
on day 186 and lost 17 on day 248. Individual starts share dives and dates.

## Can we forecast movement?

We refitted the original depth model on 36 annotated decisions on 182,
186 and 259. At each eligible minute on tag B, C uses both depth histories,
B’s previous search and the age of A’s pause. After a restart on A, F
doubles the odds that B will go deeper if A was descending and halves
them if A was rising. G keeps C if the restart is unstable or a matching
five-click pattern near the opening appears on both lists. A flat step
leaves the forecast alone. Lower Brier scores are better. Each direction
has equal weight within a date, each date equal weight overall.

| Data and detector | Scored | Restarts used / detected | C | F | G | C minus G |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| Norway 241 annotated, original F | 11 | 7 / 7 | .15589 | .13147 | — | — |
| 241 five clicks | 12 | 4 / 8 | .12198 | .12667 | .11275 | +.00923 |
| 241 learned | 14 | 6 / 10 | .14155 | .14778 | .13759 | +.00396 |
| Dominica five clicks | 56 | 11 / 14 | .13349 | .13331 | .13059 | +.00289 |
| Dominica learned | 57 | 13 / 15 | .13451 | .13616 | .13509 | −.00058 |

These panels differ. On 241, six of seven annotated restarts and one
of four continuations had the same classification with learned activity.
Five annotated restarts still triggered G. Four of ten detected restarts
had shared openings. No binary decision changed. There was just one
encounter, already used in choosing this check.

On Dominica's four dates and twelve directions there were 58 forecasts
and one missing outcome at the primary phase. Two of 15 scored restarts
were unstable, none had a shared opening under this narrow check.
The target saving was .005 with at least five binary disagreements.
B alone scored .13515, updating every minute .14702, reversing the
step .14031 and B persistence .18175. The one date that improved (061)
did even better updating every minute. Dropping that date gave −.00762.
Dropping the two suspect tags gave −.00102. Moving the sample grid
by 15, 30 and 45 s gave −.00372, +.00028 and −.01356. The simpler rule
also lost on all three displaced grids. The grids reuse the same dives.

On 56 shared decisions the learned update saved .00126 and the simpler
one .00289. In a **post-score** accounting, the one extra learned
decision fell on 061. Its loss increased by .11367 with weight 1/64.
That contributes −.00178. Adding it also changes the weights of the
other seven decisions in that direction. Selecting only shared rows
would reverse the sign. We retain the planned full comparison.

## Where the measurements disagree

This **post-score** breakdown compares starts with the other series.
Of the 503 annotated restarts missed by the learned detector, 71 were
within 2 s of another detected opening, 61 lay inside a detected series
without a nearby opening and 371 met neither condition.

Of the 1,221 extra detections, 749 were within 2 s of an annotated
opening that failed the restart definition. Another 88 were inside a
marked series and 384 had neither match. For each of the 749 take the
nearest marked opening, earlier on a tie. Its preceding annotated
break was shorter than 20 s in 709 cases and longer than 120 s in 40.
For 611 short and 39 long breaks, even allowing **both** marked edges
to move by 2 s could not bring the duration inside the required range.
This bound applies to those chosen boundaries. Missing clicks, source
mixing and different rules for joining series could change which
boundaries count in the first place.

Retire this detector as a substitute for annotated restarts. On new
pairs verify who ended the previous series, who made the opening and
when the sound reached the other tag. Keep the pressure histories and
common dive phase in the comparison. Nothing here establishes a lack
of response. Neither a timing match nor the absence of a shared
five-click pattern verifies hearing or caller identity.

## Replay

From the repository root, keep DATA outside Git. Put the following
files there without renaming them.

* DATA/clall.txt from the [Marques supplement](https://github.com/TiagoAMarques/SpermWhaleCueRates/blob/f35af43d1978877a95bf832dc5c2b2725512b377/SpermWhaleCueRatesSuppPub1.Rmd#L65-L69)
  under Related Files, [S429C](../../SOURCES.md#s429c-click-times-of-tagged-sperm-whales).
  Separate terms unclear. Credit the multi-site field and tag teams.
* DATA/S06/ with the nine tag names in the [plan](../../experiments/regular-activity/PLAN.md)
  followed by prh10.mat from [Jacobs et al. v2](https://data.mendeley.com/datasets/msvscjgtfp/2),
  CC BY 4.0, Dominica Sperm Whale Project. [S06](../../SOURCES.md#s06-depth-and-posture).
* DATA/[Supplementary_data.Rdata](https://github.com/PaulWens/sperm-whale-RL-v-Distance/blob/0a36e4c7cccc514bf19796b3ae5f087bda9d4904/Supplementary_data.Rdata),
  Wensveen et al. [S160W](../../SOURCES.md#s160w-norway-2019-paired-tags).
  Norwegian RC marks and calibration depths come from repository extracts
  of Burslem, Miller and Isojunno [S2648R](../../SOURCES.md#s2648r-norwegian-sound-intervals)
  (OSF g698z v1, CC BY 4.0). Credit the 3S field and acoustic audit teams.

With Python 3.12.3, NumPy 2.6.0, SciPy 1.17.1, scikit-learn 1.8.0,
joblib 1.5.3 and threadpoolctl 3.6.0 in the active environment, run

```sh
cd experiments/regular-activity
sh replay.sh /absolute/path/to/DATA
```

[Input checks](../../experiments/regular-activity/inputs.py) verify the
[repository pins](../../experiments/regular-activity/input.sha256)
and the parent checksums for the external files.
[Small tests](../../experiments/regular-activity/checks.py) include
2,048 binary sequences and explicit feature and matching boundaries.
[Activity detection](../../experiments/regular-activity/detector.py)
is refitted each time. The [forecast](../../experiments/regular-activity/score.py)
rebuilds the detector on both lists ending at each issue for 470 checks
across methods, phases and regions. Eight issues lacked outcomes.
The independent scan joins and QR solver from
[#5652](../../experiments/norway-clock-decomp/recount.py) check the same
issued keys, classes, features, outcomes and base probabilities.
They share the fitted detector. The [descriptive checks](../../experiments/regular-activity/diagnostics.py)
give the last nine lines of the [expected transcript](../../experiments/regular-activity/results.txt).
Expect “Aggregate transcript reproduced.” No manual selection.
Codex implemented and replayed the analysis for @maximlafe.
