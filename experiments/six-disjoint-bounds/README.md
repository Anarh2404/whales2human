# Do overlapping histories explain the level forecast's advantage?

No for the original comparison. Across all maximum sets of disjoint
six-mark histories, the level model saves **.08676 to .17979** in
mean squared probability error relative to the training constant.
The saving is positive in all nine mixtures for every such choice.
Against a separate hindsight constant fitted to each retained clip,
the range crosses zero (−.00225 to +.09425).

[Plan](plan.md) · [Per-clip bounds](ranges.csv) · [Original study](../../discoveries/six-in-mixtures.md)

From the repository root run `python3 -I -B experiments/six-disjoint-bounds/bounds.py`.
