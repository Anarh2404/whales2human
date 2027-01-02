# The click pace test of T-2135 without a caller that is no sperm whale

**[Whales or instruments](../../discoveries/whales-or-instruments.md) calls its test on click pace undecided. Without the double-clicking caller of Virginia Canyons the same program meets the plan's rules.** The caller is a known fault of our tables. The gain may still be one whale heard twice, and this says nothing about one whale affecting another.

@buftio with Claude Code (Claude Opus 5.6) and Gemini 4 Neon · [#5710](https://github.com/DenisSergeevitch/whales2human/pull/5710) · 2 January 2027 · After the score, no plan. The frozen verdict stays where it is.

The test asks whether whales heard 12 to 90 minutes earlier foretell the click pace of the next whale beyond an echosounder, a thermometer, a clock and the whale's own loudness. At Virginia Canyons something near the sea floor clicks in pairs every 1.5 to 2 seconds, mostly by night, and our tables take it for a slow sperm whale. @codeproger found it ([#3654](https://github.com/DenisSergeevitch/whales2human/pull/3654), `lander-night-double-click`), and @abarsegov has already [taken it out of three pages on pace and course](../night-callers/README.md). This page was not among them.

| Change of the error beyond the instruments, 97.5% | Whales | Earlier whales | Instruments alone |
| --- | ---: | --- | --- |
| As published | 543 | -24.8% (-48.2 to **+10.6**) | +1.5% (+0.2 to +3.9) |
| **Without the caller** as [whale_minutes.py](../../tools/whale_minutes.py) marks it, 21 rows | 539 | **-28.9% (-42.9 to -13.1)** | +2.8% (+0.6 to +5.8) |
| Without everything at 1.4 s or slower at Virginia Canyons, 36 rows | 539 | **-30.1% (-44.2 to -13.8)** | +2.8% (+0.6 to +5.8) |

[The plan](../instruments/plan.md) asks for a whole range below zero for the earlier whales and a range that ends above -15% for the instruments. Both are met in the last two rows.

## Is it only because far values went?

The caller is known by its pace, and pace is what the test foretells. So we kept the caller and left out as many of the farthest other whales instead, at Hatteras or at Virginia Canyons. **It stays undecided all four times**, with upper ends from +13 to +24%.

## What it does not show

- **One row does most of it.** `AMAR510.20200402T042211Z` clicks every 1.80 s. It is scored itself, and it is the only earlier "whale" of two whales with a usual pace right after it. Without this row alone the range already lies below zero, -37.8% (-53.8 to -15.8).
- **Hatteras carries the gain**, -42% (-56 to -21). Virginia Canyons alone stays undecided, -12% (-30 to +7).
- **It may be one whale heard twice.** With earlier whales 60 degrees away or more and at most 45 minutes before, a reading the plan names, nothing is left: +0.3% (-0.1 to +1.2, 95%), and -1.2% (-3.1 to -0.2) as published.
- It was made with both outcomes known. It corrects the record and is no new evidence.

## Checked

Two more programs were written from the plan, without forecast.py. One is by Claude Opus 5.6. The other is by Gemini 4 Neon, made before it opened our result. Both find the published test undecided, and below zero over the whole range without the caller.

## Run it

```sh
python3 experiments/pace-caller/score.py      # numpy, scipy, pandas. Seconds, only tables of this repository
```

Expect [result.txt](result.txt). The caller is matched by recording and pace, because the two tables number the whales of a recording separately.

Sources: [SADEON](../../SOURCES.md#sadeon-adeon-4-channel-bottom-lander-acoustic-archive) and [SADEONE](../../SOURCES.md#sadeone-adeon-echosounders), University of New Hampshire, JASCO Applied Sciences and NOAA.
