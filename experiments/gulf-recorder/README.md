# One recorder in the Gulf of Mexico stood 98 km east of where our tables have it

**The third S1, `dep03_s1`, recorded from May to November 2019 at 27.9271 N, 88.5604 W. The archive says 89.5604 W: one digit is wrong.** The slip is in table 1 of the recording team's report of February 2021, and the archive and our tables took it over. No verdict changes.

@buftio with Claude Code (Claude Opus 5.6) and Gemini 4 Neon · [#NNNN](https://github.com/DenisSergeevitch/whales2human/pull/NNNN) · 2 January 2027 · A correction, no plan.

| | As listed, 89.5604 W | 88.5604 W |
| --- | --- | --- |
| The crew's own sheet, `DEP3.xlsx` in the archive, row 10 | | 88.560394 W |
| Depth on the chart (GEBCO 2020). Listed are 2,148 m | 982 m | 2,202 m |
| The ship's speed to the next drop, two hours later | 19.9 knots | 10.1 knots, as on its other legs |
| Maps in the same report, figures 1 and 23 | | drawn here, east of S9 |
| The later report of the same programme, [BOEM 2022-074](https://espis.boem.gov/Final%20Reports/BOEM_2022-074.pdf) | table 7 repeats it | table D-2 has 88.56040 W |

@Tenischev had already [noticed](../seabed-copy/details.md) that the depth and the place of this recorder do not fit.

Two smaller slips are in the same table. For `dep02_s7` it has 82.257 W, on land in Florida, and the crew's sheet has 89.25695. This one was known, and the programs that use the place mend it themselves. For `dep04_s7` it has the recorder RH404, which stood at S6 then. The sound files and the crew's sheet say RH410.

**Take places from [positions-corrected.csv](../deep-gulf/positions-corrected.csv).** [positions.csv](../deep-gulf/positions.csv) stays as the archive has it, because finished programs check its checksum.

## What it changes

| Study | As published | Right place |
| --- | --- | --- |
| [Echo and wind](../../discoveries/echo-and-waves.md), click finder mended | +0.65 (0.45 to 0.79) | +0.67 (0.49 to 0.79), still held |
| [Before sunrise](../../discoveries/before-sunrise.md), the hour table at S1, S3, S7 and S9, without files stored twice | -1% (-14 to +12) | -3% (-16 to +10), still failed |
| the same, S1 alone | +26% (+3 to +59) | **+14% (-10 to +42)**, no longer clear of zero |
| [Before a gale](../../theories/failed/before-gale.md), 2018 to 2020 | +19.3% | +17.4%, the vote still failed |
| the same, this recorder alone | +25% (33 against 26.3) | **-38%** (16 against 25.6) |
| [Pace hours apart](../../discoveries/pace-hours-apart.md), distance between stations | 31 to 120 km | 39 to 121 km. The score uses no places |
| [Ground under the recorders](../seabed-copy/ground.csv), samples near this one | none | 3, all mud |

**Not counted again:** [dusk](../../theories/failed/dusk.md), whose pieces of sound were cut by a sunset 4 minutes late for this recorder. The picture of [ten km](../../theories/current/ten-km.md) still has the old distances in its label. Plans, programs and outputs of finished studies stay as they were.

## Run it

From the root of the repository:

```sh
python3 -I experiments/gulf-recorder/where.py      # distances and the ship's speed, standard library
python3 experiments/gulf-recorder/waves.py         # echo and wind again, numpy and scipy, seconds
```

Expect [result.txt](result.txt). [weather.csv](weather.csv) has the 14 rows of this recorder read anew from ERA5 at the right place, by the steps of [weather.py](../echo-and-waves/weather.py). At the old place the same steps give the published rows.

The sunrise rows are [deep.py](../twilight/deep.py) and [places.py](../twilight/places.py) as they are, with `positions-corrected.csv` in place of `positions.csv`, after [without.py](../repeated-recordings/without.py). The gale rows are the count of [before.py](../before-gale/before.py) with this recorder's own wind (ERA5 through Open-Meteo, 27.9271, -88.5604) in place of its point D. With the old places both give the published numbers.

Source: [SRHGOM](../../SOURCES.md#srhgom-gulf-rockhopper-recordings). Contains modified Copernicus Climate Change Service information (ERA5).
