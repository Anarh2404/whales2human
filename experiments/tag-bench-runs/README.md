# T-XXXX · Why a matched control and a bootstrap of encounter means run high

@OWNER · [#XXXX](https://github.com/DenisSergeevitch/whales2human/pull/XXXX) · T-XXXX · Grok wrote the plan, the program and this page from a brief. Nobody has recounted them. This is a check of methods. It rescored no published result, and it can pass no check of the progress bar. [Plan](plan.md), committed before any program of this task. [Checks](checks.txt).

## Answer

The run stopped before any tag cell. The check on made-up normal numbers failed at 7 units, so no cue list from these records was scored.

The bench's bootstrap was applied to 10,000 samples of 7 standard normal numbers, and to 10,000 samples of 29. A sample was counted when its bootstrap p was at most .05. At 7 numbers that was 1,348 of 10,000, 13.48%, Wilson interval 12.8246% to 14.1634%. The plan's arithmetic rate for that bootstrap is 11.9510%. The interval does not contain it. At 29 numbers it was 668 of 10,000, 6.68%, Wilson interval 6.2071% to 7.1862%. That interval contains the plan's rate, 6.4325%.

The plan says a failed check stops the run. The plan was not changed after this rate was seen. No thinned list, no control that keeps a run, no t-test on encounter means, and no planted silence was scored. The question T-5605 left open is still open.

The word `too-generous` on both lines of [checks.txt](checks.txt) is the bench's word for an interval that lies above 5%. It is not the check. The check is the word after the target: `FAIL` at 7 numbers and `PASS` at 29.

## What the lines say

```
tag-bench-runs checks
CHECK normal n=7 1348/10000  13.48% Wilson 12.8246-14.1634 too-generous target=11.9510% FAIL
CHECK normal n=29 668/10000   6.68% Wilson  6.2071- 7.1862 too-generous target=6.4325% PASS
STOP the normal-means check failed
```

## What was predicted, and what was not reached

The predictions are in the plan: which comparisons would hold, stay, or fall into the middle once cues in a run were thinned, and the same for a control that moves a whole run and for a t-test of the encounter means. None of them was compared with a rate from these records. They did not fail, and they did not hold. They were not run.

## What was not done

The published cells of T-5605 were not scored again, so that match was not checked. The gate on a fresh stranger after thinning was not run. No cell with nothing there, and no planted cell, was run. No honest cut was taken. No second program recounted the check. The made-up tests of a run, a rigid move and the t-test are `test_runs.py`. They do not read the extract, and their print is not a file in this folder.

## What this can and cannot show

These would have been the same encounters and tags as T-5605. Nothing here is new whales. No rate on those records was computed, so this page does not say how a comparison behaves when nothing is there. A failed check on normal numbers does not make a published finding wrong. The strongest rival to "the runs are the reason", and the way the run would have separated it, is in the plan. That separation was not done.

## Source

The sound is Alec Burslem, Patrick Miller and Saana Isojunno and the Norwegian field and acoustic teams, source [S2648R](../../SOURCES.md#s2648r-norwegian-sound-intervals) in `SOURCES.md`, CC BY 4.0, read through the committed extract in `experiments/dc-blackfish-audit/extract/`. This run did not score it. The bench the program imports is the one that reads that extract.
