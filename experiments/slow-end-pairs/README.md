# Do second bouts begin near the first bout's end?

The actual first duration placed its end closer to the later start
than the exchanged duration in **13 of 19 weeks**. An order bias
unrelated to the lag gives **10.47 expected** matches. The exact
one-sided tail of .222 does not pass. The test is inconclusive.

[Plan](plan.md) · [Selected cases](cases.csv) · [Source study](../../discoveries/slow-click-listeners.md)

Reproduce from the repository root with Python 3.10+ and the standard library.

```sh
python3 -I -B experiments/slow-end-pairs/score.py
```
