# Does a feeding buzz add to the warning from a break in regular clicking?

T01 · [#5756](https://github.com/DenisSergeevitch/whales2human/pull/5756) · 2 January 2027 · @maximlafe with Codex · exploratory · [Replay](#replay)

**The other whale's own history was a better forecast of its next 20 seconds of regular clicking.** With both histories and A's break in regular clicks, adding A's feeding buzz increased mean squared error from 21.46694 to 21.46797 s². The change was tiny and went the hoped-for way on only one of seven reused pairs. B alone scored 21.38261. Retire this update.

**The distinction matters because 802 of 805 cue decisions had the buzz start and the end of A's regular clicking marked at the very same millisecond.** In an additional comparison restricted to seconds with a new A ending, the buzz flag raised overall error on every pair. A shared annotation boundary need not be the audible end of the last click.

## Keeping prompt interruptions

[Plan before scoring](https://github.com/maximlafe/whales2human/blob/155e9b71552530006b4f5ac124415f38453102c4/experiments/prompt-search/PLAN.md) · [Decision and score details](../../experiments/prompt-search/results.txt) · [Listener guide](../current/listener-summary.md)

[T-360](joint-search.md) and [T-385](buzz-arrival.md) could lose early endings by requiring B to keep clicking after a cue. [T-4303](search-layer.md) and [#5745](https://github.com/DenisSergeevitch/whales2human/pull/5745) allowed time between cue and forecast. Here ask about a prompt interruption on the recorded clocks, allowing B to change even within the cue second. This timing question complements the [movement comparisons](../current/listener-map.md) and [rise order check](../current/rise-alignment.md).

At each second require B in regular clicks throughout the previous five seconds, A for at least five of the previous ten. Of 915,906 whole seconds in the B brackets, 383,462 had joint coverage, 177,273 met the B condition and 95,518 met both. At the end of that second use both tags' history, depth and motion, B's activity through issue and A's loss of regular clicking. Does adding a buzz start during that second improve the forecast of **seconds of regular clicking marked on B in the next 20 seconds**? We expected fewer. Fit on all other pairs. Each deployment gets equal weight, directions equal within it. These overlapping windows are highly dependent.

| Block | Decisions | A buzz | B broke in cue second | Gain on all | Gain on cue rows | Gain on new A endings only, later check |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| 199 | 30,915 | 145 | 1 | −0.000102 | +0.025406 | −0.030821 |
| 182 | 11,938 | 46 | 0 | −0.000087 | −0.044396 | −0.014140 |
| 186 | 5,414 | 64 | 3 | +0.000079 | +0.026995 | −0.107568 |
| 241 | 25,273 | 268 | 12 | −0.002267 | +0.330235 | −0.284981 |
| 244 / 245 | 9,118 | 92 | 4 | −0.001104 | −0.160653 | −0.030264 |
| 254 / 255 | 5,221 | 67 | 3 | −0.000379 | −0.026077 | −0.009103 |
| 259 | 7,639 | 123 | 1 | −0.003311 | −0.114386 | −0.115676 |

B breaks here count only the rows with a cue. Gain is error without the flag less error with it, in s². Five of seven fitted slopes were negative. Refitting without each block gave overall gains from −0.001582 to +0.000009. Only removing 259 gave a positive gain. Across the 805 cue rows the context model went from 20.91925 to 20.91395, still above B alone at 20.88923. Omitting 241 reversed that small cue-only advantage to −0.06144. Old and impossible future flags both scored slightly better overall than the real flag (21.46735 and 21.46757). Neither is evidence of a response.

At issue A was outside regular clicking on 10,240 decisions including 804 cues. Restricted to those decisions, adding the flag raised error from 20.17939 to 20.19095. Without A's issue terms, adding the flag to the two past histories also raised error (21.46045 to 21.46127). Loss increased when ending B information before the cue second, when keeping only B continuations, with all four clock shifts and the attachment correction, and after removing disputed pairs, cutting at recorded disturbance or counting marked buzz time in the outcome too. Removing [short or fast fragments](../../experiments/norway-trains/README.md) left 94,488 decisions, 798 cues and zero blocks with lower error.

## What happened within one second?

[Order check after observing 24 breaks](https://github.com/maximlafe/whales2human/blob/3af1349e6875035631f6bdbeb0d04ddb4462ba22/experiments/prompt-search/ORDER.md) · [Tighter comparison after seeing the ties](https://github.com/maximlafe/whales2human/blob/c6c2aaddadd93f2db368ecfc4493fa97f1ed5cd0/experiments/prompt-search/ORDER.md) · [Counts and scores](../../experiments/prompt-search/order.txt)

Requiring B to keep clicking through issue would have dropped 2,005 decisions including 24 cues. Of those 24 first B endings, **12 preceded A's buzz, one tied and 11 followed** on the nominal clocks. Five were within two seconds of B's own buzz. A further 318 first endings fell inside the forecast horizon, 128 near a B buzz. A change to pursuit can end a train, as in [T-3652](../current/trio-click-clock.md#which-endings-lead-into-a-buzz). The data do not establish silence.

On A itself the regular end preceded the buzz on two cue decisions and tied on 802. A was still regular at issue in the remaining case. The gap term in the main model allows older endings. To compare the same transition more closely, refit all models on 1,834 decisions with a new A ending in the cue second and A outside regular clicks at issue. Of these, 802 had buzzes and 1,032 did not. Adding the flag raised error from 21.00910 to 21.09375. Removing the linked fragments left 1,803 decisions, with error up from 20.95908 to 21.03104 and one pair improving. Both checks are exploratory.

## Could this pick up a prompt pause?

The [prespecified erasures](../../experiments/prompt-search/PLAN.md#what-could-this-study-detect) start at issue on every eligible cue. Rebuilding the entire B timeline after five-second erasures left 802 cue decisions and lowered error by 0.11539 s² when the flag was added. Two-second erasures left 804 and lowered error by 0.02513 s². Both passed the full rule. A regular, immediate and nearly universal pause is a strong test input. This exercise cannot calibrate sensitivity to rare reactions, uncertain arrival or noisy clocks. It does not rule out a biological effect.

We assume retrospective expert labels could be recognized at issue. Source assignment, clock precision and travel time remain unresolved. [#5753](https://github.com/DenisSergeevitch/whales2human/pull/5753) could not independently time rapid arrivals and [#5025](../../experiments/joint-search-arrival/README.md) found severe travel constraints. Shared hunting conditions could affect both tags. For a new test seek independently timed receptions and a separate measure of B's behavior, with observation before arrival and controls for breaks without a buzz.

## Replay

Credit the 2005 and 3S crews, Saana Isojunno and colleagues for [S148M](../../SOURCES.md#s148m-norwegian-minute-records), Paul Wensveen and colleagues and the 3S-2019-OPS team for [S160W](../../SOURCES.md#s160w-norway-2019-paired-tags), and Alec Burslem, Patrick Miller, Saana Isojunno and the acoustic audit teams for [S2648R](../../SOURCES.md#s2648r-norwegian-sound-intervals). Reuse [the audit extract](../../experiments/dc-blackfish-audit/extract/README.md) and [the minute extract](../../experiments/tagged-course/norway/README.md) under CC BY 4.0. No new raw audio or position data. No external records redistributed.

Use Python 3.12 with numpy 2.3.5, pandas 3.1.2, rdata 1.1.0 and pyreadr 0.5.9. Put [Manuscript_mtab_etab.Rd](https://pure.st-andrews.ac.uk/ws/portalfiles/portal/266434262/Manuscript_mtab_etab.Rd) and [Supplementary_data.Rdata](https://raw.githubusercontent.com/PaulWens/sperm-whale-RL-v-Distance/0a36e4c7cccc514bf19796b3ae5f087bda9d4904/Supplementary_data.Rdata) in a folder outside the repository. For the required fragment check put [Supplement_data.csv](https://github.com/Saana-I/MaskingIndicators/blob/e45445912aa1e1ed5793fa9ff62fbbcaf1c6232a/Supplement_data.csv) in a subfolder S299R of that data folder. Credit Isojunno et al. and the 3S crews for [S299R](../../SOURCES.md#s299r-regular-search-trains), used locally. From the root run

```sh
sh experiments/prompt-search/replay.sh /absolute/path/to/data
```

[Hashes](../../experiments/prompt-search/input.sha256) · [Source checks](../../experiments/prompt-search/sources.py) · [Forecast](../../experiments/prompt-search/forecast.py) · [Order](../../experiments/prompt-search/order.py) · [Independent implementation](../../experiments/prompt-search/verify.py) · [Verification](../../experiments/prompt-search/check.txt)

Expect three OK lines. Codex adapted its #5745 input reader, wrote and ran the comparison and checked the results. A second R decoder, interval count by boundary changes and local duration sums reproduced all 95,518 primary decisions and their features. Augmented QR reproduced the H, C and F scores overall and on cue decisions in the main and same-second samples. The erasure check compares every one-second bin. Both implementations share source annotations and the study definition.
