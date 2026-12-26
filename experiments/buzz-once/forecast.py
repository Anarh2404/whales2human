"""Past-only challenge to the retrospective comparison. Called by score.py."""
from collections import Counter, defaultdict
from dataclasses import dataclass

import numpy as np


class Track:
    def __init__(self, t, z):
        self.t, self.z = t, z
        self.starts = t[np.r_[True, np.diff(t) >= 480]]
        fast = np.diff(t) < .1
        edges = np.flatnonzero(np.diff(np.r_[False, fast, False]))
        first, last = edges[::2], edges[1::2]
        keep = last - first >= 10
        first, last = first[keep], last[keep]
        self.tenth = t[first+10]
        # At five seconds of age even a possible continuation is resolved.
        self.ends = t[last[np.r_[t[first[1:]] - t[last[:-1]] > 1, True]]] if len(last) else t[:0]

    def depth(self, t):
        i = np.searchsorted(self.t, t) - 1
        return np.where((i >= 0) & (self.t[i] >= t-10), self.z[i], np.nan)

    def history(self, t):
        i = np.searchsorted(self.starts, t) - 1
        return np.where(i >= 0, self.starts[i], np.nan)

    def truncated(self, g):
        # Replace the future by a mark right at the decision time.
        i = np.searchsorted(self.t, g)
        return Track(np.r_[self.t[:i], g], np.r_[self.z[:i], 0.])


def features(a, b, g, delay):
    ha, hb = a.history(g-5), b.history(g)
    x, y = a.depth(g-5), b.depth(g)
    v = np.column_stack((y, y-b.depth(g-60), y-b.depth(g-20), x))
    flag = np.searchsorted(b.tenth, g) > np.searchsorted(b.tenth, g-60)
    valid = ((g-5-ha >= 60) & (g-hb >= 60) & (x >= 200) & (y >= 200)
             & (abs(x-y) >= 30) & np.isfinite(v).all(axis=1))
    ends = a.ends
    last = np.searchsorted(ends, g-5-delay, side="right")-1
    cue = ((last >= 0) & (ends[last] > g-10-delay) & (ends[last] >= ha)
           if len(ends) else np.zeros(len(g), dtype=bool))
    return v, np.column_stack((ha, hb, np.sign(x-y), flag, valid, cue))


@dataclass(frozen=True, order=True)
class Decision:
    g: float
    sender: str
    hunt: float
    sign: float
    past: float
    prediction: float
    observed: float


def candidates(a, b, sender, delay, counts):
    start = max(a.t[0], b.t[0])+70
    stop = min(a.t[-1], b.t[-1])
    g = np.arange(start, stop+5, 5)
    g = g[g <= stop]
    v, keys = features(a, b, g, delay)
    counts["grid"] += len(g)
    counts["cue"] += int(keys[:, 5].sum())
    counts["screened_out"] += int(((keys[:, 5] == 1) & (keys[:, 4] == 0)).sum())
    change = b.depth(g+60)-v[:, 0]  # revealed only after a minute
    pool = defaultdict(list)
    for i in np.flatnonzero(keys[:, 4]):
        ha, hb, side, flag, _, cue = keys[i]
        previous = pool[ha, hb, side, flag]
        if cue:
            ids = [j for j in previous if g[j]+60 <= g[i] and np.isfinite(change[j])]
            if len(ids) < 5:
                counts["under_five"] += 1
            else:
                distance = np.abs(v[ids]-v[i]).sum(axis=1)
                order = np.lexsort((-g[ids], distance))
                nearest = np.array(ids)[order[:5]]
                # Features and eligibility must survive removing all later marks.
                now = g[i]
                w, k = features(a.truncated(now), b.truncated(now), g[i:i+1], delay)
                np.testing.assert_array_equal(w[0], v[i])
                np.testing.assert_array_equal(k[0], keys[i])
                yield Decision(now, sender, hb, side, side*v[i, 1],
                               change[nearest].mean(), change[i])
        previous.append(i)


def report(tracks, delay):
    b, *senders = tracks
    counts = Counter()
    choices = sorted(d for a in senders
                     for d in candidates(tracks[a], tracks[b], a, delay, counts))
    taken = []
    for d in choices:
        if not taken or d.g >= taken[-1].g+60:
            taken.append(d)
    scored = [(i, d) for i, d in enumerate(taken, 1) if np.isfinite(d.observed)]
    print(b, f"delay={delay}", *(f"{k}={counts[k]}" for k in
          ("grid", "cue", "screened_out", "under_five")), f"supported={len(choices)}",
          f"overlap={len(choices)-len(taken)} issued={len(taken)}",
          f"missing={len(taken)-len(scored)} scored={len(scored)}")
    if not scored:
        return
    error = np.array([d.sign*(d.observed-d.prediction) for _, d in scored])
    gains = error**2 - (error-2)**2
    hunt = np.array([d.hunt for _, d in scored])
    unique = np.unique(hunt)
    print(f"  prior toward={np.mean([d.past for _, d in scored]):+.5f} m "
          f"next toward={np.mean([d.sign*d.observed for _, d in scored]):+.5f} m "
          f"baseline MSE={np.mean(error**2):.5f} adjusted MSE={np.mean((error-2)**2):.5f} "
          f"gain={gains.mean():+.5f} m^2")
    print("  omitted histories in order (n:gain)", *(
        f"{sum(hunt == h)}:{gains[hunt != h].mean():+.5f}" for h in unique if len(unique)>1))
    print("  losses or ties by issue number",
          *(i for (i, _), gain in zip(scored, gains) if gain <= 0))
    worst = scored[gains.argmin()]
    print(f"  largest loss #{worst[0]} A={worst[1].sender} "
          f"signed forecast error (actual minus baseline)={error.min():+.5f} m")


def forecast(data, groups):
    for offsets in groups.values():
        tracks = {name: Track(data[name][0]+offset, data[name][1])
                  for name, offset in offsets.items()}
        for lag in (0, 120):
            report(tracks, lag)
