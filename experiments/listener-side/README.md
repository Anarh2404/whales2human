# The listener's side of W02

Does a tagged caller's fast opening tell a tagged companion more about the caller's next 20 minutes than the companion's own movement does? [Result: not shown](../../theories/failed/listener-side.md) · [plan, committed before the score](plan.md) · @omgovich · [#5610](https://github.com/DenisSergeevitch/whales2human/pull/5610)

| File | What it does |
| --- | --- |
| [score.py](score.py) | The planned score and the planned attempts to break it. `--coverage` counts predictors, `--power` invents outcomes, neither reads a real one |
| [after.py](after.py) | Looks made after the score. They change no verdict |
| [recount.py](recount.py) | A second program, written from the plan alone before its writer saw `score.py` or a result. Two things were added after that blind run: the weights in the standardisation, and the comparison case by case |
| [results/](results/) | Printed output, and [one row for each case](results/cases.csv): row of S19A, caller, companion, fast, gone, bits of the state alone. No data of the sources is copied |

## Replay

You need `S19A/dswp-2014-2016-retagged-maor-2025.csv` and 17 files of S06 in a folder `D`, as named with their checksums in [inputs.sha256](../inputs.sha256): `S06/sw14_{106a,106b,114a,114b,119a,119b}prh10.mat` and `S06/sw15_{061b,061c,078a,078b,078c,090a,090b,091a,091b,100a,100b}prh10.mat`. [SOURCES.md](../../SOURCES.md) tells where they come from (S19A, S06). Python 3.11 or later, NumPy and SciPy (run with 2.6.0 and 1.18.1). From the root of the repository:

```sh
python -I experiments/listener-side/score.py D --coverage
python -I experiments/listener-side/score.py D --power
python -I experiments/listener-side/score.py D --out experiments/listener-side/results
python -I experiments/listener-side/after.py D
python -I experiments/listener-side/recount.py . D experiments/listener-side/results/cases.csv
```

Expect 818 cases on 7 dates, a mean gain of +0.3370 bits, p .0703 over whole dates and `VERDICT: not shown`. The recount should agree on 818 of 818 cases. Each command takes seconds, the score under a minute. No manual step.
