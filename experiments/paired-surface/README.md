# Can we see both whales before a surface departure?

[T-4413](https://github.com/DenisSergeevitch/whales2human/pull/4413) · [#5567](https://github.com/DenisSergeevitch/whales2human/pull/5567) · @Billibonk with OpenAI Codex · 1 January 2027 · exploratory audit

[Question and limits](../../theories/failed/who-goes-down.md#can-we-add-the-callers-movement) · [Plan and order of work](plan.md) · [Expected output](result.txt)

Of 21 entries assigned to another whale in the published comparison, **one**
links to a row credited to a second tag wearer. That entry has the receiver
already below the surface band. **None of the nine surface entries** has
such a link. The comparison uses the parent's counts. We never score a
subsequent dive.

## Why two dates suffice to check seven

We first admit more candidates than the parent could use. Keep all explicit
links with one wearer and one other label on the same coda. On the full
archive this leaves 213 of 461 links on only four dates. Another 51 credit
both wearers, 187 credit neither, and 10 have a missing label. These are
links, not independent calls. Restrict to the seven published receiver dates
and apply the necessary preceding-list rule only to the receiver. An earlier
entry ending by the candidate end must be inside any end cut that retains
that candidate. Ignoring earlier entries ending later can only enlarge the
set. The two included entries with no role on 133b have no link at all.

| Date | Receiver entries in parent | Possible directed entries before depth | What narrows the count |
| --- | ---: | ---: | --- |
| 2 March 2015 | 3 | 0 | No directed link passes |
| 26 March 2015 | 1 | 0 | No directed link passes |
| 31 March 2015 | 8 | 1 | Explicitly included in the [parent plan](../who-turns/plan.md#data). Both tags were deeper than 22.5 m. |
| 1 April 2015 | 3 | 1 | B had yet to reach 200 m in the record. [Rule 2](../who-turns/plan.md#rules) excludes it. Both tags were deeper than 22.5 m. |
| 10 April 2015 | 2 | 0 | No directed link passes |
| 12 April 2016 | 2 | 0 | No directed link passes |
| 12 May 2016 | 2 | 0 | No directed link passes |

Even admitting the April candidate cannot supply a surface case. On both
dates both pressure traces stay below the surface band from the first marked
click through the local decision second. Wear bounds contain each call.
On 1 April the longer history and follow-up interval runs outside one wear
interval and across a clock skip on the other tag. Each comparison here is
local to a tag. We never need the erroneous wall times. Grouping consecutive
dates also puts both candidates in the same block.

## Reproduce

Use Python 3.12 and SciPy (checked with 1.16.0). Run at the repository root.
Set `T` to the unmodified S19A CSV and `D` to a folder containing the four
original MAT files under their published names. No network use during replay.

```sh
E=experiments/paired-surface
python3 -IB "$E/audit.py" "$T" "$D" > audit.out && cmp audit.out "$E/result.txt"
python3 -IB "$E/recount.py" "$T" "$D" > recount.out && cmp recount.out "$E/result.txt"
```

[audit.py](audit.py) checks the source hashes, reads the parent's day counts,
scans the prior lists and uses SciPy for pressure. [recount.py](recount.py)
uses the printed quotas, unordered line pairs and decimal time, and reads
the MATLAB v5 elements with the Python standard library. The second program
checks the four pressure files independently. Both programs were written by
Codex. This checks arithmetic on the same data. The nine-entry denominator
comes from the [published surface check](../who-turns/when.txt). Neither
reader rebuilds all control sets or requires all 23 pressure files.

## Credits and versions

- [S19A](../../SOURCES.md#s19a-retagged-deployment), Maor Assayag, Shane Gero, Orr Paradise and Roee Diamant, Dominica Sperm Whale Project. [Retagged CSV at aab40e2](https://github.com/MaorAssayag/coda-sequences-relations-and-prediction/blob/aab40e2bac7bf2dae2c3b9b2b752ba262b66fc93/dataset/dswp-2014-2016-retagged-maor-2025.csv). Separate dataset terms unclear. Link only.
- [S06](../../SOURCES.md#s06-depth-and-posture), Ellen Jacobs, Shane Gero, Chloe Malinka, Pernille Tønnesen, Kristian Beedholm, Stacy DeRuiter and Peter Teglberg Madsen, [Mendeley Data v2](https://doi.org/10.17632/msvscjgtfp.2), CC BY 4.0. Use `sw15_090aprh10.mat`, `sw15_090bprh10.mat`, `sw15_091aprh10.mat`, `sw15_091bprh10.mat`. The two readers pin the file hashes. Initial pressure repairs follow [s06.py](../../tools/s06.py). No orientation fields used.
- [Merged S3092L](../../SOURCES.md#s3092l-cross-tag-links), @lemonleks's [T-3074 list](../../tools/coda-pairs.md). Wear intervals from @yesetsissenov's [T-1632](../behaviour-labels/README.md). Selection and existing observations by @sergey-nechaev, [T-4413](../who-turns/plan.md). All records reused. No new encounter, contact or release.
