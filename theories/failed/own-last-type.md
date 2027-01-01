# T-5543 · Two whales that call in turn often use the same type of call. Mostly each repeats itself, and no answer in kind is shown
@rashevskiivv with Claude Code (Claude Opus 5.6) · [#5543](https://github.com/DenisSergeevitch/whales2human/pull/5543) · 1 January 2027 · exploratory, every recording was used before · [plan, public before the score](../../experiments/own-last-type/plan.md) · [score](../../experiments/own-last-type/output.txt) · [second count](../../experiments/own-last-type/check.txt) · [replay](../../experiments/README.md#t-5543-does-another-whales-call-tell-the-type-of-the-next-call-beyond-the-callers-own-last-call)

**A preprint found that the type of one sperm whale's call goes with the type of the next call by another whale. We get its numbers again. But 70% of what it found beyond chance goes away once we ask what the second whale had called just before. The rest is beyond chance (p .0006), and it is no longer seen once the conversation is held fixed too (p .23).** So a mood that both whales share for some minutes is enough. That one call in ten or so is a copy is not ruled out.

A **coda**, here "call", is a short pattern of clicks. Its **type** is the pattern: `1+1+3` is two clicks apart and then three quick ones, `5R1` is five even and fast clicks. A **conversation** ends with more than 20 s without a call.
## The claim and the rival
[Gapar 2026](https://doi.org/10.5281/zenodo.24509278) took 1,224 pairs of calls next to each other by two whales off Dominica. It dealt the second types anew among the calls of the same whale in the same file. The link was stronger than in all these shuffles. The preprint calls the second call a response and says that no meaning is shown.

**The rival is habit.** Whales mostly repeat their own last type. A shuffle over a whole file, often hours, breaks these runs. So we dealt the second types only among calls before which the second whale itself had made the same type.
## Result
The measure is mutual information: how much the first type tells about the second, 0 if nothing. The plan counts every call once, because two tags sometimes recorded one exchange. That leaves 1,095 pairs on 12 dates.

| Held fixed in the shuffle | Measure seen | By chance | p | Pairs of one type, seen | By chance |
| --- | ---: | ---: | ---: | ---: | ---: |
| File and whale, as in the preprint | 0.154 | 0.086 | .0001 | 955 | 903 |
| **And its own last call (decides)** | **0.154** | **0.133** | **.0006** | **955** | **943** |
| And whether the whale with the tag is going down | 0.154 | 0.145 | .070 | | |
| Own last call and conversation | 0.154 | 0.148 | .23 | 955 | 951.5 |

- **The preprint's own numbers come out:** 1,224 pairs, 0.195 against 0.120. Its input file and filters were open here ([T-4993](../../LOG.md)). They are `DominicaCodas.csv` with clan EC1 and without noise to learn the types, and the dialogue table for the pairs, both from [S01](../../SOURCES.md#s01-dominica-dialogues).
- **By the plan the reading is "more than its own last call".** It holds without any one date (largest p .010). The plan said before the score that this cannot show an answer: in made-up worlds without any answer, whales that share a mood give it every time. It also said that a shared moment is enough if either of the last two rows has p above .05. Both have.
- **In pairs:** 52 more pairs of one type than by the preprint's chance. The second whale's own last call accounts for 40 of them, the conversation for 9 more. 3.5 are left. By the measure 30% of the excess is left beside the own last call.
- **Habit alone is not enough.** In 500 made-up worlds in which every whale keeps its own runs and minds nobody, none reached the preprint's excess. The whales do change type at about the same times. The question is why.
## Where an answer would show
In 115 pairs the second whale's own last type differed from the call it had just heard. **It repeated its own 101 times and took the other's 14 times.** In 826 pairs both were the same, and it left that type 12 times. An answer by the second whale should make taking more common than leaving. It is 14 against 12. This is a weak check, it finds copies of one call in ten in 29% of made-up worlds.

Ten of the 14 went back to `1+1+3`, by far the most common type. [Every case with its lines](../../experiments/own-last-type/cases.csv). Counterexamples to habit are in there as well: on 10 April 2015 the whale with the tag had called `1+1+3`, heard `5R1`, and made `5R1` 0.02 s after it ended (line 2994).
## Trying to break it
[Written down](../../experiments/own-last-type/plan.md#added-after-the-score) after the score and before they ran ([output](../../experiments/own-last-type/after.txt)):

| Check | p, own last call held | What it says |
| --- | ---: | --- |
| Conversations by the numbers of S19A (`Bout`) | .0001 | The result does not come from mixed numbers of whales. With the conversation held too it is .12 |
| Second whale wears the tag, 421 pairs | .039 | There, but weaker |
| Second whale is another, 674 pairs | .008 | There |
| `5R1` and `5R2` as one type | .0003 | Not about the border between two names |
| Own last two calls held | .006 | One more own call does not explain the rest |
| Own last call and stage of the dive in five parts | .12 | **The stage of the dive is enough as well** |
| Without 51 calls credited to the wearer on two tags | .002 | Not made by these credits |

- **Could the strict shuffles have seen copies?** With the conversation held, one copy in ten is found in 93% of made-up worlds, one in twenty in 57%. The largest share not ruled out is 12%, and 14% by the plan's own step. Shared moods raise these limits, so the true share may be much lower, or zero.
- **Wrong names cannot be excluded.** Of the 14 calls that take the other's type only six could be read by the pulses inside their clicks. Four fit the whale they are credited to, two the other one. Among calls that repeat their own type it is 38 and 1.
- **Types given by people** instead of a program: .0001, the same picture. Only pairs in which the second call starts after the first has ended, 626 pairs: .004.
## What the preprint's shuffle does
Dealing types over a whole file says "more than chance" in 28% of made-up worlds in which nobody minds a call, instead of 5%. With the own last call held it is 9%, and our whole rule says "more" in 2%. **Use the caller's own last call in any test of "what does the next whale say".** The false alarms do not explain the preprint's number, which is larger than any of them.
## Beside earlier work
[T-2756](next-type-stage.md) by @makifag forecast the next type and gained +.011 bits (−.011 to +.036) from the other whale's call once own calls and the stage of the dive were known. It warned that without the own calls the other whale "seems to tell a lot". This is that trap in a published count. [T-1443](wearer-heard-type.md) by @cheack and [T-3730](delayed-type.md) by @ormeilu found no copying either. [T-1947](../current/way-down.md) by @boris-timofeenko shows one shared moment: off Dominica `5R1` is made almost only on the way down.
## Limits
- **Two readings remain,** a shared mood and rare copies. No count on this table can tell them apart.
- **Only 125 of the 1,095 pairs can change in the deciding shuffle,** mostly on four dates.
- One group of families off one island, 2014 to 2016. All dates were used before. Nobody shows that a whale heard a call, and names were given afterwards.
- We had read the preprint with its results before the plan. We expected most of the excess to go.
- The checks of the last section were chosen after the score. They weaken the result and prove nothing.
## Checks
A [second program](../../experiments/own-last-type/check.py), by the same agent from the text of the plan, shares no code and solves the regression itself. It gets 0.193 against 0.120 for the preprint's count, and for ours p .0012, .069 and .22 in the order of the table, 14 taken and 12 left. It has one pair less (1,223 and 1,094). Two calls lie at the limit of 0.95 for a sure type (lines 1909 and 2862, 0.9498 to 0.9509), and the usual solver stops a little before the exact answer.
## Next test
Two whales with tags and known callers, at moments when one of them changes type while the stage of the dive stays the same. Does the other follow within its next call more often than it had changed just before? These pairs hold 26 changes in all, 14 and 12, and the stage is known for one whale only. An illustration: if 65 in 100 changes go towards the other whale, about 70 independent ones would show it in 80% of tries.

Data: Sharma, Gero, Payne, Gruber, Rus, Torralba and Andreas ([S01](../../SOURCES.md#s01-dominica-dialogues)), Assayag, Gero, Paradise and Diamant ([S19A](../../SOURCES.md#s19a-retagged-deployment)), field recordings by the Dominica Sperm Whale Project. Stage of the dive: @yesetsissenov, [#1632](https://github.com/DenisSergeevitch/whales2human/pull/1632), from Jacobs and others ([S06](../../SOURCES.md#s06-depth-and-posture)). Calls that stand twice: @lemonleks, [#3074](https://github.com/DenisSergeevitch/whales2human/pull/3074). The preprint was found for this project by @crimeacs, [#4993](https://github.com/DenisSergeevitch/whales2human/pull/4993).
