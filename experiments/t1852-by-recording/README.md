# T-NEWPR · Inside one recording the Eastern Caribbean A-B-A return of T-1852 is about as large as over a whole day, but with half the material it no longer clears the bar

@spacecatburrito with Claude Code (Claude Fable 5.2) · [#NEWPR](https://github.com/DenisSergeevitch/whales2human/pull/NEWPR) · 2 January 2027 · Follow-up test of [T-1852](../../theories/current/coda-order-reversibility.md), exploratory · [plan](plan.md) · [program](by_recording.py) · [output](results.txt)

**Verdict by the plan: cannot tell.** [T-1852](../../theories/current/coda-order-reversibility.md) by @Against61 scored the Eastern Caribbean rows of 2018 to 2020 with one sequence per place and date. [T-5625](https://github.com/DenisSergeevitch/whales2human/pull/5625) then counted that a third of the triples in those sequences join calls from two recordings. Here each recording is its own sequence. The A-B-A return stays above the shuffles by about as much as before (+0.028, against +0.034 over whole days), but 319 triples are left of 644, and the test misses the bar that T-1852 set for one collection (p = 0.057, bar 0.025).

**The loss is what cutting alone does.** When the same lists are cut the same number of times at random places, 86 of 200 cuttings give an excess at or below ours, and only 75 of 200 clear the bar themselves. So nothing here shows that the return lives in the joins between recordings, and nothing here confirms it inside recordings at the strength T-1852 asked for.

The verdict of T-1852 for the three catalogues together was `Inconclusive` and stays so. No discovery changes. This is a test of an order statistic in a table. It says nothing about what a coda means.

## Why

T-1852 found that in the Eastern Caribbean rows of 2018 to 2020 ([S28V](../../SOURCES.md#s28v-caribbean-repertoires)), after exact repeats and steps of one click are removed, a call is followed two places later by the same click count more often than in shuffles: 0.4938 against 0.4602, p = 0.0010. It is the only one of its three catalogues that cleared both of its measures. Its sequence is the list of one place and date. T-5625 found that such a list is many recordings in a row, with starts 43 minutes apart at the median where two neighbours lie in two recordings. A return across such a join is not a return inside one exchange.

T-1852 made the same cut for the Mediterranean catalogue, where it brought the result to zero (its sensitivity `S2`: 25 files, A-B-A −0.0108, p = 0.769). It did not make it for the Eastern Caribbean.

## What was done

The [plan](plan.md) was saved in `49f2190bb7`, with an addition in `26dba96881`, both before any score by recording was computed. Before the plan we had seen the result of T-1852 and the counts of T-5625, which scored nothing. We had not looked at where the returns fall. The data and the day-level result were known, so the test is exploratory.

The program imports the program of T-1852 and uses its reader, its collapse (`strict_no_pm1`: a call is kept if its click count differs by more than one from the last kept call), its shuffle inside blocks of ten, its measures and its seed for this collection. Only the definition of a sequence changes.

- **A. Replication.** One sequence per place and date. It gives the numbers of T-1852 to the last printed digit.
- **B. The test.** Inside each of the 59 groups every unbroken run of rows with one recording name is a sequence: 327 runs, 268 cuts. As in T-1852, a sequence needs 8 calls or more after the collapse.
- **C. Random cuts.** Each group is cut as many times as it has changes of recording, at random places, 200 times over, and scored in the same way with 200 shuffles.
- **D. Where the returns fall.** In the sequences of A, triples inside one recording and triples that touch two, each against the same places in the 1,000 shuffles.

## Results

| | Sequences | Days | Calls kept | Triples | A-B-A, observed | In shuffles | Excess | p | Order gain (`LZ`), bits | p |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| A. By place and date (T-1852) | 30 | 30 | 704 | 644 | 0.4938 | 0.4602 | +0.0336 | 0.0010 | +0.0379 | 0.0250 |
| **B. By recording** | 29 | 17 | 377 | 319 | 0.5016 | 0.4731 | **+0.0284** | **0.0569** | +0.0474 | 0.0470 |
| B, runs of 20 raw calls or more | 26 | 17 | 353 | 301 | 0.5150 | 0.4849 | +0.0301 | 0.0440 | +0.0508 | 0.0400 |
| A, repeats removed only (`no_repeat`) | 51 | 51 | 1,877 | 1,775 | 0.4507 | 0.4137 | +0.0370 | 0.0010 | +0.0877 | 0.0010 |
| B, repeats removed only | 80 | 41 | 1,425 | 1,265 | 0.4577 | 0.4254 | +0.0323 | 0.0010 | +0.0807 | 0.0010 |

B has enough material by the floor of T-1852 (5 days, 100 calls, 80 triples). With one day left out, its smallest excess is +0.0210 (without St Lucia, 19 February 2019) and its smallest order gain +0.0345. Thirteen of the 30 days of A have no recording with 8 kept calls and drop out.

The fourth row repeats a sensitivity of T-1852 (`S1b`: +0.0371 and +0.0880 with another seed) and was not in our plan. It is there for comparison with the fifth.

**C. Random cuts, 200 cuttings.**

| | Median | 2.5% | 97.5% | B | Cuttings at or below B |
| --- | ---: | ---: | ---: | ---: | ---: |
| Triples | 320 | 275 | 356 | 319 | |
| A-B-A excess | +0.0308 | +0.0081 | +0.0524 | +0.0284 | 86 of 200 |
| Order gain, bits | +0.0371 | −0.0062 | +0.0773 | +0.0474 | 147 of 200 |

75 of the 200 cuttings have an A-B-A p of 0.025 or less by their own 200 shuffles. Cut at random, then, the day lists of T-1852 clear its bar in 3 of 8 tries. Cut at the recordings, they miss it with an excess near the middle of that range.

**D. Where the returns fall in the sequences of A (descriptive).**

| Triples | A-B-A | In shuffles, same places | Excess | Shuffles at or above |
| --- | ---: | ---: | ---: | ---: |
| Inside one recording | 215 of 434, 0.4954 | 0.4644 | +0.0310 | 20 of 1,000 |
| Touching two recordings | 103 of 210, 0.4905 | 0.4517 | +0.0388 | 52 of 1,000 |

The two kinds of triple return at nearly the same rate, and each stands above its shuffles by a similar amount. D counts 434 triples inside recordings and B scores 319, because B drops recordings with fewer than 8 kept calls and starts the collapse anew in each recording.

## Reading

The plan named three readings. "Holds inside recordings" needed p ≤ 0.025 in B: missed, 0.057. "Depends on the joins" needed an excess at or below zero, or in the lowest 2.5% of the random cuttings: neither, since B is at +0.028 and 86 of 200 cuttings are at or below it. What is left is **cannot tell**: B misses the bar, and cutting alone explains the miss.

What can be said without a verdict:

- The excess does not shrink when the joins are taken out (+0.034 over days, +0.028 by recording, +0.031 for the triples inside recordings in D).
- With steps of one click kept in (`no_repeat`), the result by recording is clear (+0.032, p = 0.001 for both measures, 1,265 triples). T-1852 removed those steps for a reason: a missed or added click turns `5-5-5` into `5-4-5` and makes a false return. So this row shows that there is material enough by recording when less is removed, and it does not show a return free of that error.
- The Eastern Caribbean result does not go to zero by recording as the Mediterranean one did in T-1852.

## Limits

- **The same rows as T-1852.** This is not a second sample. It asks one thing about a known result.
- **Exploratory.** The day-level outcome was known when the plan was written.
- **A recording is a file, not an exchange.** The starts of recordings are about half an hour apart at the median (T-5625), which would fit recorders that write one file after another. We do not know how long a recording is. A join between two recordings may be a pause of seconds or of hours, so cutting at every join is the cautious choice and may cut through exchanges.
- **The order inside a recording is unverified** (T-5625). The table has no clock per call for these years. Four groups list their recordings out of clock order. That does not touch B, where no sequence crosses a recording, and A is the list as T-1852 scored it.
- **No callers.** T-1852 showed for Dominica that two of three such returns come from two whales taking turns, and that a single whale shows almost none. A return inside one recording is open to the same reading.
- **The order gain depends on how the sequences are joined.** T-1852 reports this for the collection: p = 0.0250 in its run and 0.0490 in its verifier, which joins the days in another order. So the order gain of B (p = 0.047) is weaker evidence than the A-B-A return, which does not depend on the joining and is the first measure of our plan.
- **One seed for the shuffles of A and B**, that of T-1852. We did not run others.
- **C uses 200 shuffles per cutting**, fewer than the 1,000 of A and B, and its own short scoring function, which calls the shuffle and measures of T-1852 and skips its leave-one-day-out step.

## What would settle it

The times of the calls inside each recording, from the authors' annotation files or the sound: they would show which calls follow one another within seconds, and the test could then run on bouts. Callers for these years would separate one whale from two.

## Sources and credit

[S28V](../../SOURCES.md#s28v-caribbean-repertoires): F. Vachon, T. A. Hersh, L. Rendell, S. Gero and H. Whitehead (2022), sheet `FULL` of `rsos211737_si_002.xlsx`, CC BY 4.0, SHA-256 as registered. The recordings of 2018 to 2020 are those of the Dominica Sperm Whale Project and of the island surveys of 2019 and 2020. Nothing of the table is in this folder.

The method, the program and the result that is tested are those of [T-1852](../../theories/current/coda-order-reversibility.md) by @Against61 ([#1852](https://github.com/DenisSergeevitch/whales2human/pull/1852)). The count of joins is [T-5625](https://github.com/DenisSergeevitch/whales2human/pull/5625).

## Run it

```
python3 -I experiments/t1852-by-recording/by_recording.py rsos211737_si_002.xlsx > results.txt
```

Needs `numpy` and the program of T-1852 in `experiments/`. About three minutes on eight cores.
