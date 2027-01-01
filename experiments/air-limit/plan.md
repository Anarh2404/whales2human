# Plan: does the air in the nose limit a run of hunting clicks?

Written on 2 January 2027, before the measure was computed on any recording. Owner @gulldan, with a Claude Code agent (it chose the question, wrote the rules and the program). **Exploratory**: every recording here has been read by many earlier pages.

**Why.** A sperm whale makes a click by pushing air past a pair of lips in its nose ([Huggenberger, André and Oelschläger 2014](https://doi.org/10.1017/S0025315414001118)). Air shrinks as the pressure grows. [Wahlberg 2002](https://doi.org/10.1016/S0022-0981(02)00411-2) followed males off northern Norway with a hydrophone array, one complete dive and four incomplete ones. Clicks came in blocks of 29 to 249, separated by pauses of 6 to 117 s, and the blocks grew shorter with depth "in a manner predictable from a pneumatic sound generator". [Madsen and colleagues 2002](https://doi.org/10.1242/jeb.205.13.1899) tagged one whale off Papua New Guinea. On its one dive the click trains were broken by silences of 5 to 30 s, the loudness and pitch of the clicks did not change with depth, and the authors conclude that the whale moves the air back after each click or group of clicks, or uses very little air per click. Nobody counted whether the pause comes after the same amount of air at every depth, on many whales and in several seas.

**What we read.** Wahlberg 2002: the abstract only, no open copy was found. Madsen 2002: the text of the copy kept by the Ocean Alliance, through an automatic extract, figures not seen. Huggenberger 2014: the body of the open copy.

**What is on record here.** On labelled trains of Norwegian males, trains were shorter at depth ([T-3632](../../theories/current/s299r-reliable-rc-dur-vs-depth.md)) and held fewer clicks ([T-4076](../../theories/failed/s299r-rc-click-count-vs-depth.md), rank correlation −0.32, 15 whales). The pause after a train did not grow with depth ([T-4074](../../theories/failed/s299r-rc-pause-vs-depth.md)). In the click table used below, gaps of 5 to 20 s lay a little deeper than the dive's other clicks ([T-3619](../../theories/failed/s429c-buzz-gap-depth-vs-search-depth.md)). None of these pages tests the law of the air, and none separates pressure from how near the whale is to its hunting depth.

**No listener.** This is about how the sound is made. Its use for the project's question is as a control: several pages read a pause as a whale falling silent for another whale ([T-2256](../../theories/failed/coda-hush.md), [T-2415](../../theories/failed/coda-echolocation-pause.md)), and a pause the whale has to make for air would be the wrong thing to read that way. Whatever comes out is not a discovery about the calls and moves no check of the progress bar.

## Two readings and the strongest rival

- **Air limit.** Each click passes the same small volume of air at the pressure around the whale, and the nose holds the same amount of air after every refill. Then the clicks in a block are in inverse proportion to the pressure. Add up the pressure at every click of a block and call the sum the **air used**: it is the same at every depth. On a log scale the air used does not change with the pressure at the block's first click, slope 0. If some blocks stop early for other reasons the slope is a little above 0 (made-up whales below: +0.1 to +0.2).
- **No limit.** The length of a block does not depend on the pressure. The air used then grows in proportion to the pressure, slope 1.
- **The rival.** The whale pauses more often the nearer it is to its hunting depth, to listen or because prey is there. On the way down depth, pressure, time and nearness all grow together, so a plain slope cannot tell this from air: a made-up whale of this kind gives a plain slope of −0.40. We therefore hold the **place in the dive** fixed: the depth of the block's first click divided by the greatest depth of that dive. The dives of one whale reach different depths, and only that difference separates pressure from place.

The prediction under test is the air limit: the slope lies below one half. It fails if the interval lies wholly above one half.

## Inputs

[S429C](../../SOURCES.md#s429c-click-times-of-tagged-sperm-whales), the click times of tagged sperm whales gathered by Tiago A. Marques and the tag teams, supplement at commit f35af43. `clall.txt`, SHA-256 `266067769bb2265945480ff9ab85028fa4ed2055f4a096410525f5f87a808eb2`: click time in seconds, tag, depth in metres. `ListOfTagsUsed.txt`, SHA-256 `4756564011fa6dbadb4ede563cff1a285bfb3eccf4001f0fda25c4308ad58eb6`: 118 tags with place and year. No licence was identified, so only counts and fitted numbers enter this folder, no rows.

## Rules

1. **Clicks.** Rows of a tag in the tag list with a depth. Sort by time and drop a click that is not later than the one before. The copied list sw19_243a ([runs](../opposites/runs.md)) is not in the tag list.
2. **Place and day.** Place is the `location` of the tag. Day is place, year and the tag's name without its final lowercase letters. Two tags of one day are drawn together.
3. **Dive**, as in [T-2463](../ascent-descent-click-pace/plan.md): clicks with no gap of 480 s or more between them, at least 100 clicks, greatest click depth at least 250 m.
4. **Pressure** in atmospheres is 1 + depth / 10. A depth shallower than 1 m counts as 1 m.
5. **Block.** Successive clicks with every gap from 0.2 s to below 5 s. A shorter gap is a buzz, a longer one a pause. Madsen's silences began at 5 s and Wahlberg's pauses at 6 s.
6. **A block counts** if it has at least 10 clicks, the gap before its first click is 5 s or more and the gap after its last click is 5 s or more. The first block of a dive counts as following a pause, unless the dive opens the record. The last block of a dive does not count. A block with a buzz on either side does not count.
7. **On the way down**: the block's first click comes before the dive's first click at 85% or more of the dive's greatest click depth.
8. **Per block**, all as natural logs: pressure at the first click, place in the dive, air used, number of clicks.
9. **A tag qualifies for a line** with at least 20 blocks on that line whose start pressures differ by a factor of 1.5 or more between the 10th and the 90th percentile.
10. **The fit.** Within each tag take the tag's own mean away from the four quantities. Then one least-squares fit over the blocks of all tags: air used on pressure and place (lines "place held fixed") or on pressure alone (plain lines). The number is the slope on pressure. The same fit for the number of clicks. The **spread** is the root mean square of what the fit leaves of the air used.
11. **Uncertainty.** 4,000 draws of whole days with replacement, one generator with seed 1 through the lines in the order printed. The 95% interval is the 2.5th to 97.5th percentile.

## The verdict

One line votes: **on the way down, place in the dive held fixed**. It needs 15 days from 4 places.

- **No air limit**: the interval of the slope lies wholly above 0.5.
- **Air limit**: the interval lies wholly below 0.5 and the upper end of the spread's interval is below 0.6, so blocks pile up at one amount of air.
- **Not told apart**: the interval lies wholly below 0.5 but the spread is 0.6 or more. Blocks cost the same air at every pressure, yet they end at any amount. A limit and a habit of pausing sooner under pressure look the same.
- **Undecided**: the interval crosses 0.5.

Printed without a vote: the plain way down, which is the form of Wahlberg's observation; all blocks, place held fixed and plain; the voting line with a pause of 3 s or 10 s, with blocks of at least 5 or 20 clicks, and with the way down ending at 75% or 95%; for the voting line each place alone, all places but one, and all days but the one with most blocks.

Nothing is fitted in advance, so there is no split into training and test days.

## Checked on made-up whales before freezing

[`score.py test`](score.py) makes four kinds of whale, 55 of each with ten dives, one whale a day, and scores them with the rules above. That is as many days as qualify in the table, and pressure and place go together as closely (r about 0.975).

| Made-up whale | Place held fixed | Plain |
| --- | --- | --- |
| Air: a block ends at a fixed amount of air, which differs by up to 30% between dives; one block in a few stops early | +0.21 (+0.06 to +0.37), spread 0.33: air limit | +0.16 (+0.14 to +0.18) |
| Free: pauses at a whim that depends on nothing | +0.60 (+0.28 to +0.93), spread 0.89: undecided | +0.85 (+0.77 to +0.93) |
| Near: pauses more often near its hunting depth, whatever the pressure | +0.97 (+0.62 to +1.33), spread 0.82: no air limit | −0.40 (−0.47 to −0.32), fooled |
| Prey: breaks come faster in exact proportion to the pressure, no fixed amount | +0.36 (+0.06 to +0.67), spread 0.80: undecided | +0.30 (+0.24 to +0.37) |

**The measure gives no wrong verdict here, but it is weak.** The interval is about 0.3 wide on each side, so a true slope between about 0.2 and 0.8 will come out undecided. With 100 whales whose dives differ more in depth (r 0.95) the free whale gave +1.00 (+0.74 to +1.25).

Two earlier versions failed this check and were changed before any recording was scored. The first asked the interval to include 0: the made-up air whale with a few early stops gave +0.11 (+0.07 to +0.16) and fell outside. The second voted on the plain way down, which the near whale fools.

## Seen before this plan

[`score.py count`](score.py) printed who qualifies and nothing else: 118 tags read, 89 days, 7 places, 3,860,585 clicks. On the way down 3,890 blocks on 73 tags and 55 days: Azores 22, Dominica 14, Gulf of Mexico 6, Norway 5, Delaware 3, Kaikoura 3, Mediterranean 2. Pressure and place go together with r = 0.972. All blocks: 13,014 on 76 tags and 60 days, r = 0.950.

The direction of the plain slope is already known for Norwegian males from T-3632 and T-4076, and the Norwegian tags here may be the same animals. The line without Norway is therefore printed. No slope, spread or block length from this table was seen.

## What this cannot show

- It is a correlation. A habit whose rate follows the absolute pressure exactly cannot be told from a limit, except by whether blocks pile up at one amount.
- The air per click is taken as the same at every depth and loudness.
- Some lists may leave out buzz clicks, so a gap of 5 to 30 s may be an unlisted buzz and not a silence ([T-3619](../../theories/failed/s429c-buzz-gap-depth-vs-search-depth.md)). Buzzes are rare high in a dive, which is one reason to vote on the way down only; the line ending at 75% leans on this least.
- Place in the dive is a ratio of depths. A habit tied to metres above the hunting depth is covered only in part.
- The dives of one whale differ little in depth, hence the wide interval.
- The recordings are reused. A clear result is a lead to repeat on new tags.

## Commands

```sh
python3 -I score.py test
python3 -I score.py count CLALL.txt TAGS.txt
python3 -I score.py score CLALL.txt TAGS.txt
```

Python 3 with NumPy. The test takes about ten seconds, the score under a minute.
