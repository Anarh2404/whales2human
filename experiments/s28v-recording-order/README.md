# T-NEWPR · The 2018 to 2020 rows of the Eastern Caribbean table follow the clock from recording to recording, with four days that do not

@spacecatburrito with Claude Code (Claude Fable 5.2) · [#NEWPR](https://github.com/DenisSergeevitch/whales2human/pull/NEWPR) · 2 January 2027 · Descriptive check of a table, exploratory · [plan](plan.md) · [program](check.py) · [output](results.txt)

**On 67 of 71 days the recordings of a day are listed in the order of the clock time in their names. On four days they are not, and 325 of the 7,398 rows stand below a recording that started later.** Only 316 of the 7,327 pairs of neighbouring rows lie in two recordings (4.3%). **The other 95.7% lie inside one recording, and for those this check shows nothing**: the table has no clock per call and no caller for these years.

This is a check of a list, not of whales. It says nothing about what a coda means.

## Why

[T-1852](../../theories/current/coda-order-reversibility.md) reads the sheet order of these rows, inside one place and date, as the order of the calls. [T-1459](../../theories/failed/session-trend.md) found that in the same sheet the rows of 2005 to 2010 are sorted by click count and those of 2014 to 2016 by whale, and says that its check "covers only 2014 to 2016". The rows of 2018 to 2020 had not been checked. They have no clock per call, but each recording name carries a start time, for example `ST_180511143552` and `20200221_1303_codas`.

## What was counted

Sheet `FULL` of the workbook of Vachon and colleagues ([S28V](../../SOURCES.md#s28v-caribbean-repertoires), SHA-256 as registered), rows with `Year` 2018 to 2020 in sheet order: 7,398 rows, 383 recording names, 71 groups of one place and date. No row was dropped. The [plan](plan.md) was saved before any count of order was made, after we had seen the column names and five recording names.

| Question | As planned: two forms of name | Added after the first run: five forms |
| --- | --- | --- |
| Names read as a time | 295 of 383, 5,906 rows | 383 of 383, 7,398 rows |
| Changes of recording between two timed names, inside a group | 246 | 316 |
| The new recording starts later | 244 | 310 |
| The same minute | 0 | 1 |
| Earlier | 2 | 5 |
| Groups with a step back | 1 | 4 |

The plan named two forms of name. They left 88 names unread, all of forms that also carry a time (`DSWP18_20180319_141202_268.wav` and the like). The right column adds them. It was not planned, so the left column is the planned result and the right one is the fuller picture.

Further counts, the same under both readings:

- **Every group is one unbroken block of the sheet, and the key `coda#` never falls** from one row to the next (0 of 7,327).
- **One recording in one block**, except on one day: on 11 May 2018 off Dominica two recordings are each listed in two pieces.
- **Neighbouring rows in two recordings:** 316 of 7,327 (4.3%). The starts of the two recordings are 30 minutes apart at the median (quartiles 28 and 91).
- **The name gives another date than the row** for 207 rows of 19 recordings. All are one day later in the name: 186 rows listed under Antigua, 6 March 2019, and 21 under St Lucia, 4 April 2019. We did not ask why. A clock set to another time zone would do it for the early hours but not for names that say 21:33 and 23:00.

## The four days

| Place and date as listed | Rows | Listed as | Rows below a later recording |
| --- | ---: | --- | ---: |
| Dominica, 19 March 2018 | 97 | 14:12, 14:50, 16:07, then 14:06 | 19 |
| No place given, 30 March 2018 | 161 | 12:33, 15:26, 18:19, 21:39, then 12:08, 12:15, 13:52, 13:57, 14:17, 14:19 | 110 |
| Dominica, 11 May 2018 | 238 | 10:36, 11:27, 13:08, then 19:14, 14:35, 19:14, 14:35 | 188 |
| Dominica, 30 April 2019 | 223 | 16:45, 17:06, 17:17, 17:45, 17:48, 18:03, 18:24, then 15:44, 18:14 | 8 |

On 30 March 2018 the names are of two kinds, `..._ds48kHz` and `..._codas`. Each kind is in clock order and the second kind is listed after the first, though it starts earlier. On 11 May 2018 the two recorders of the day are listed one after the other. So on these days the list looks ordered by batch of work, then by time.

The count of rows is post hoc. All four days have 20 rows or more.

## What this does and does not change

- **For T-1852:** its Eastern Caribbean sequences cross from one recording to another in 4.3% of neighbouring rows, and 5 of those 316 crossings go back in time. That is too few to make or unmake its result. We did not score anything of T-1852 again.
- **The main question stays open.** Inside one recording the order is unverified. In 2014 to 2016 the same sheet lists the calls of one whale and then those of the next ([#4681](https://github.com/DenisSergeevitch/whales2human/pull/4681)). Nothing here rules that out for 2018 to 2020.
- **A day in this table is not always one sequence.** A group can hold two recorders, and 409 rows of 2018 have no place, so the same date can appear as two groups.

## A hint that does not decide

Not planned, added after the first run ([program](neighbours.py), [output](neighbours.txt)). If a list is sorted, neighbours are more alike than in time order. For each day with 20 rows or more we took the Spearman correlation between the click count of a row and of the next one, minus its mean over 1,000 shuffles of the day, in the manner of [T-4159](../../theories/current/cross-ocean-seq-nclicks-lag1-perm.md) but with our own program.

| Rows of sheet `FULL` | Days | All neighbours | Neighbours in one recording, shuffled inside it |
| --- | ---: | --- | --- |
| 2005 to 2010, sorted by click count | 50 | 0.737 (0.683 to 0.786) | 0.685 (0.618 to 0.753) |
| 2014 to 2016, sorted by whale | 15 | 0.456 (0.358 to 0.547) | 0.323 (0.239 to 0.404) |
| 2018 to 2020, order unknown | 63 | 0.384 (0.322 to 0.442) | 0.249 (0.198 to 0.296) |

The ranges come from drawing days again, 2,000 times. **The rows of 2018 to 2020 are less alike than the two sorted periods, but the ranges of the last two rows overlap, so this does not tell a list in time order from one sorted by whale.** For comparison, the Dominica calls of 2014 to 2016 give 0.257 by the clock and 0.517 as listed in another table (T-4159, its own measure). Seas, years and groups differ, and whales repeat themselves in time order too.

## Limits

- A recording name gives the start of a recording. We assume it is a clock time. We did not check it against sound.
- A later start does not show that two recordings do not overlap. Two recorders ran on at least one day.
- The groups are those of T-1852. Rows without a place form groups of their own.
- One table, one sheet. The other sheets of the workbook were not read.

## What would settle it

The times of the codas inside each recording, from the authors' annotation files, or the sound itself. With either, the check that [#4681](https://github.com/DenisSergeevitch/whales2human/pull/4681) made for 2014 to 2016 can be repeated for 2018 to 2020.

## Replay

```
python3 -I experiments/s28v-recording-order/check.py rsos211737_si_002.xlsx
python3 -I experiments/s28v-recording-order/neighbours.py rsos211737_si_002.xlsx
```

Standard library only. The workbook is not in this repository. Download it from the link under [S28V](../../SOURCES.md#s28v-caribbean-repertoires); the program stops if the SHA-256 differs.

*Credit: the table is by Felicia Vachon, Taylor A. Hersh, Luke Rendell, Shane Gero and Hal Whitehead (2022), with the Dominica Sperm Whale Project and the survey teams of 2019 and 2020. The question comes from @boris-timofeenko (T-1459), @sunburst345 and @egbred (#4681) and @Against61 (T-1852). A second agent (Claude Sonnet) wrote its own program from the plan without seeing ours or its output, and got the same counts for every row of the first table and for the 325 rows. No person has checked this page yet.*
