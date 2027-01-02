"""T-5497. Exact sensitivity of two descriptive contrasts to constant tag offsets."""
from fractions import Fraction as F
from functools import cache
from hashlib import sha256
from itertools import product
from pathlib import Path
import sys

parent = Path(__file__).resolve().parents[1] / 'recheck-ascent-before-companion-pursuit'
if sha256((parent / 'score.py').read_bytes()).hexdigest() != (
        '90d267a68a820e0feca801dd87e44384a3f3cc54bc0821059359c8efb5f11b58'):
    raise ValueError('Expected the T-5371 scorer at 162d399d')
sys.path.insert(0, str(parent))
import score

LIMIT = 15000
EXPECTED = [(2, 4, 32, 93), (1, 3, 9, 36), (1, 3, 21, 79),
            (1, 4, 40, 64), (2, 3, 40, 70), (3, 6, 78, 119)]


def intervals(a, b):
    # All screen endpoints on A have phase t or t - 20 seconds modulo one minute.
    cuts = {-LIMIT, LIMIT + 1}
    for lag in (0, 20000):
        edge = (b - a - lag + LIMIT) % 60000 - LIMIT
        if edge <= LIMIT:
            cuts.update((edge, edge + 1))
    cuts = sorted(cuts)
    return list(zip(cuts, (x - 1 for x in cuts[1:])))


def closest(box):
    """Minimum feasible max absolute shift for a directed cycle, with witness."""
    def clipped(r):
        bounds = [(max(a, -r), min(b, r)) for a, b in box]
        if (all(a <= b for a, b in bounds)
                and sum(a for a, _ in bounds) <= 0 <= sum(b for _, b in bounds)):
            return bounds

    if not clipped(LIMIT):
        return None
    lo, hi = -1, LIMIT
    while hi - lo > 1:
        mid = (lo + hi) // 2
        if clipped(mid):
            hi = mid
        else:
            lo = mid
    bounds = clipped(hi)
    delta = [a for a, _ in bounds]
    for i, (_, b) in enumerate(bounds):
        delta[i] += min(b - delta[i], -sum(delta))
    assert sum(delta) == 0 and max(map(abs, delta)) == hi
    return tuple(delta)


def table(rows):
    return tuple(v for group in (1, 0)
                 for y in [[hit for _, cue, hit in rows if cue == group]]
                 for v in (sum(y), len(y)))


def contrast(counts):
    a, n, b, m = counts
    return 100 * (F(a, n) - F(b, m)) if n and m else None


def both(tables):
    pooled = contrast(tuple(map(sum, zip(*tables))))
    local = list(map(contrast, tables))
    return pooled, None if None in local else sum(local) / len(local)


def fmt(x):
    return 'undefined' if x is None else f'{float(x):+.4f}'


def show(label, tables):
    print(label, tuple(map(sum, zip(*tables))), *(fmt(x) for x in both(tables)))


def main():
    tracks, _ = score.load()
    phase = {}
    for tag, track in tracks.items():
        phase[tag], = {t % 60000 for t in track.times}

    @cache
    def indexed(d):
        out = {}
        for r in score.cases(tracks, d)[0]:
            _, a, b, t = r['key']
            out.setdefault((a, b), set()).add(((b, t), r['cue'], r['y']))
        return out

    def rows(pairs, shifts):
        return set().union(*(indexed(d).get(pair, set())
                             for pair, d in zip(pairs, shifts, strict=True)))

    def fixed(corrections):
        return [table(rows(pairs, [corrections.get(a, 0) - corrections.get(b, 0)
                                   for a, b in pairs])) for pairs in score.GROUPS.values()]

    assert fixed({}) == EXPECTED
    print('Counts: pursuit at onset, onsets, pursuit otherwise, others. D and M in pp.')
    show('nominal', EXPECTED)
    for b in (-12500, -12300):
        show(f'ping +2400 {b}', fixed({'sw19_244a': 2400, 'sw19_255b': b}))

    options, stable = [], []
    print('date, feasible boxes, tables, always eligible, stable table, date range (pp)')
    for date, pairs in score.GROUPS.items():
        assert [b for _, b in pairs] == [a for a, _ in pairs[1:] + pairs[:1]]
        choices = {}
        sets = []
        for box in product(*(intervals(phase[a], phase[b]) for a, b in pairs)):
            d = closest(box)
            if d is None:
                continue
            sample = rows(pairs, d)
            sets.append(sample)
            counts = table(sample)
            if counts not in choices or max(map(abs, d)) < max(map(abs, choices[counts])):
                choices[counts] = d
        common = set.intersection(*({key for key, _, _ in s} for s in sets))
        stable.append(table(set.intersection(*sets)))
        options.append(choices)
        rates = [contrast(c) for c in choices if contrast(c) is not None]
        print(date, len(sets), len(choices), len(common), stable[-1],
              fmt(min(rates)), fmt(max(rates)), 'undefined', len(choices) - len(rates))
    show('stable', stable)

    runs = []
    for tables in product(*options):
        shifts = tuple(o[t] for o, t in zip(options, tables))
        size = max(abs(d) for s in shifts for d in s)
        changed = sum(any(s) for s in shifts)
        runs.append((both(tables), size, changed, shifts, tables))
    print('distinct six-date table combinations', len(runs))
    for j, name in enumerate(('D', 'M')):
        defined = [(v[j], *rest) for v, *rest in runs if v[j] is not None]
        print(name, 'undefined', len(runs) - len(defined))
        for label, pick in [('min', min), ('max', max)]:
            v, _, _, shifts, _ = pick(defined, key=lambda x: x[0])
            print(name, label, fmt(v), shifts)
        for label, cap in [('any', 6), ('single date', 1)]:
            hits = [x for x in defined if x[0] >= 0 and x[2] <= cap]
            if not hits:
                print(name, label, 'no nonnegative value')
                continue
            _, radius, _, shifts, tables = min(hits, key=lambda x: x[1:4])
            print(name, label, 'minimum ms', radius, shifts)
            show('witness', tables)


if __name__ == '__main__':
    if not __debug__:
        raise RuntimeError('Enable assertions')
    main()
