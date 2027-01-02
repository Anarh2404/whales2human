# T-XXXX · Could the forecast test exclude a hunting whale that follows a companion nearer than 1.2 km?

@OWNER · #XXXX · T-XXXX · 2 January 2027 · Exploratory · [plan](plan.md) · [program](near.py) · [count](count.txt) · [checks](check.txt) · [trial](trial.txt)

**No. On the 539 forecasts and 22 recorder-days whose companion is nearer than 1.2 km, a whale that closes a fifth of the true gap in sideways speed is called still excluded in 88 of 400 made-up studies when nobody follows, and in 0 of 400 when every whale does close a fifth. The gate asked for at least 320 and at most 40. It stays shut, so the real rows were not scored. Copying those days until there are 88 meets the same gate, 393 and 0 of 400. Forty-four days give 253 and 0, which does not.**

This is a trial of the test, on made-up speeds laid over the real minutes, bearings and ranges. It is not a score of the whales. The near subset was counted by [T-5544](../../theories/current/true-gap.md) and had not been scored. Its recordings were scored pooled in [T-2331](../../discoveries/neighbour-forecast.md). The subset was proposed after T-5544 saw where the bearing error is small. It can pass no check of the progress bar.

## The count

A forecast is one row of `forecast.py` for sideways speed. It is nearer than 1.2 km when the mean range of the companion, on the minutes that enter the companion's past, is strictly under 1,200 m. Under 1,000 m is the same rule. [count.txt](count.txt) matches the published 539, 22 days and 341.

| Season | Cut | Forecasts | Days | Recordings | Targets | Companions | Whales | Target-minutes |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Test, both seasons | 1.2 km | 539 | 22 | 51 | 131 | 102 | 183 | 427 |
| Test, both seasons | 1 km | 341 | 21 | 40 | 101 | 77 | 140 | 301 |
| Development, 2018-2019 | 1.2 km | 213 | 16 | 34 | 76 | 55 | 106 | 181 |
| Development, 2018-2019 | 1 km | 129 | 14 | 22 | 46 | 34 | 69 | 116 |

The full forecast sets, before the cut, are 3,353 test rows and 1,565 development rows. The plan's count, made before this program, puts 396 of the 539 in 2017-2018 and 143 in 2019-2020. [count.txt](count.txt) prints the pool.

## The checks

[check.txt](check.txt). All six lines pass. On the development season, with no range cut, the week-by-week formula prints 8.9802 and 4.8741 at zero error, which is 9.0 and 4.9 to one decimal, and 3.0022 and 2.4673 at the published error 0.679 m/s, which is 3.0 and 2.5. The copied world check gives 5.5773 and 5.5537, within 0.05 of the published 5.58 and 5.55. With no measurement error, the fixed-coefficient skill and the product formula differ by 0.0000 percentage points, inside the limit of 0.20. The development fit matches the three coefficients in the plan within `1e-12`.

## The trial

Four hundred studies in each world, at each error, at each cut, and with the days copied once, twice and four times. The error on a minute is 0.68 m/s at 2 km, and the same runs use 0.57 and 0.81. The rule does not see which of the three was drawn. It calls a share still excluded when the planted gain at 0.81 m/s lies above the upper end of the study, and could have hidden when the planted gain at 0.57 m/s does not.

On the real 22 days, cut 1.2 km, drawn error 0.68 m/s, the true added skill is 0.4875% when nobody follows, 2.1798% for a tenth, 3.9491% for a fifth and 7.3058% for two fifths. Across all 72 cells the day-bootstrap interval holds that truth in 355 to 384 of 400 studies.

Studies that call the share still excluded, out of 400. A tenth and a fifth in the world where nobody follows, and each world's own share where a follower is planted.

| Cut | Days | Error at 2 km | Nobody, a tenth | Nobody, a fifth | A tenth is there | A fifth is there | Two fifths are there |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 1.2 km | 22 | 0.68 | 2 | 88 | 0 | 0 | 0 |
| 1.2 km | 22 | 0.57 | 0 | 88 | 0 | 0 | 0 |
| 1.2 km | 22 | 0.81 | 2 | 89 | 0 | 0 | 0 |
| 1 km | 21 | 0.68 | 1 | 61 | 0 | 0 | 0 |
| 1 km | 21 | 0.57 | 1 | 68 | 0 | 0 | 0 |
| 1 km | 21 | 0.81 | 0 | 45 | 0 | 0 | 0 |

The same gate question with the 1.2 km days repeated, drawn error 0.68 m/s. The truth does not change when the days are copied. The counts do.

| Days | Nobody follows, a fifth still excluded | A fifth is there, still excluded | Meets the gate |
| ---: | ---: | ---: | --- |
| 22 | 88 | 0 | no |
| 44 | 253 | 0 | no |
| 88 | 393 | 0 | yes |

On those 88 days a tenth is still called excluded in 12 of 400 studies when nobody follows. Every other cell is in [trial.txt](trial.txt).

## The gate

Fixed in the plan before the trial, and not moved. Stage C runs only if, at 1.2 km, one copy of the days, and 0.68 m/s, a fifth is still excluded in at least 320 of 400 studies when nobody follows, and in at most 40 of 400 when every whale closes a fifth. The trial ends with `GATE open no`. `near.py score` reads that line, prints `score refused: the gate is shut`, and writes nothing. The real near subset was not scored.

## What this cannot show

"Excluded" here is an average tendency, over these forecasts, for the next two minutes of sideways speed to move toward the companion's last two, seen from one recorder, beside the whale's own last two. It is not a turn in one minute, and it does not say that one whale heard the other. Two whales each 1.2 km from the recorder are not known to be near each other: the cut is the companion's range. The distance between the whales was counted in the plan and not used. Shared prey or water can make companions alike. The world with no follower already shares a recording-level course, of the size of the development turned product. A shut gate says these 22 days cannot separate that world from a fifth of the true gap. It does not say whether whales follow.

The made-up speeds are independent of the kept bearings. The course was fitted to the turned product the score multiplies, not to the raw same-minute correlation. The plan records both. Days between 44 and 88 were not tried, so 88 is not a smallest count. The 1 km cut decides nothing.

## How to repeat it

From the repository root:

```sh
python3 -I -B experiments/near-follower/near.py count
python3 -I -B experiments/near-follower/near.py check
python3 -I -B experiments/near-follower/near.py trial
python3 -I -B experiments/near-follower/near.py score
python3 -I -B experiments/near-follower/test_near.py
```

`count` took 0.2 seconds and writes 11 lines. `check` took 0.6 seconds and writes 7 lines, each ending in `PASS`. `trial` took 85 seconds and writes 298 lines, ending with `GATE open no` and `DAYS layout 4 days 88 ... meets yes`. `score` prints one line and exits with status 2. The tests are 12 cases on made-up numbers and do not read the gzip tables. One process. No package install.

No second program ran this trial. The checks call the same formulas as [forecast.py](../forecast/forecast.py) and [score.py](../true-gap/score.py) and compare them with the published lines. [test_near.py](test_near.py) checks the arithmetic on made-up numbers.

## Credits

T-2331, the forecast and its rule, is the work of @abarsegov. T-5544, the bearing error and the true-gap rule, is the work of @rashevskiivv. Click lists and minute tables are the work of @lemonleks. The recordings are the ADEON bottom-lander archive, University of New Hampshire, JASCO Applied Sciences and NOAA NCEI. This study reads the committed forecast tables and those two programs. It reads no sound and no click list.
