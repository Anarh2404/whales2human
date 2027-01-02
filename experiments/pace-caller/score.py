"""The pace test of whales-or-instruments with and without the double-clicking caller of Virginia Canyons. Needs numpy, scipy and pandas.

    python3 experiments/pace-caller/score.py

The caller is matched by recording and click pace. Whale numbers cannot be used: the two tables number the whales of a recording separately."""
import csv, os, sys, tempfile
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path
os.environ.setdefault('OPENBLAS_NUM_THREADS', '1')
F = str(Path(__file__).resolve().parents[2]); sys.path[:0] = [F, F + '/experiments/instruments']
import numpy as np, forecast as fc
from tools import whale_minutes as wm
D = F + '/experiments/instruments/'
A = list(csv.DictReader(open(D + 'pace-other.csv')))
pace = lambda r: float(r['pace'])
vac = lambda r: r['season'].startswith('vac')
ID = lambda r: (r['recording'], r['whale'])
FIRST = 'AMAR510.20200402T042211Z'


def flagged():
    w = wm.whales(); w = w[w.recorder.str.startswith('VAC')]; out = set()
    for r in filter(vac, A):
        k = w[w.recording == r['recording'].split('.')[1]]
        if len(k):
            d = abs(np.log(k.interval.to_numpy(float) / pace(r))); i = np.nanargmin(d)
            if d[i] < .15 and k.double.to_numpy()[i]: out.add(ID(r))
    return out


def scored(rows, H):
    """Rows that get a score, in the order of fc.table, each with its earlier whales"""
    out = []
    for s in sorted({r['season'] for r in rows}):
        R = [r for r in rows if r['season'] == s]; h, b = (np.array([float(r[k]) for r in R]) for k in ('hour', 'bearing')); e = H['hour'][H['season'] == s]
        for i, r in enumerate(R):
            g = h[i] - h; m = (g >= fc.LO) & (g <= fc.HI) & (abs((b[i] - b + 180) % 360 - 180) >= fc.APART)
            if m.any() and abs(e - h[i]).min() < 1.5: out.append((r, [R[j] for j in np.flatnonzero(m)]))
    return out


def score(job):
    rows, kind, drop = job
    f = tempfile.mktemp(suffix='.csv')
    with open(f, 'w', newline='') as g: c = csv.DictWriter(g, A[0].keys()); c.writeheader(); c.writerows(rows)
    T, X = fc.table(f, H, 'pace', **kind); os.remove(f)
    if drop:
        k = np.array([ID(r) != drop for r, _ in scored(rows, H)]); assert len(k) == len(T['y']) and (~k).sum() == 1
        T = {a: v[k] for a, v in T.items()}; X = {a: v[k] for a, v in X.items()}
    e = fc.errors(T, X); level = 95 if kind else 97.5
    show = lambda a, b, **k: '{:+.1f} ({:+.1f} to {:+.1f})'.format(*(100 * x for x in fc.against(e, a, b, T['week'], level, **k)))
    t = f"{len(rows)} rows, {len(T['y'])} scored | earlier whales beyond instruments {show('both', 'all instruments')} | instruments {show('all instruments', 'usual')}"
    if not kind and not drop: t += ' | Hatteras ' + show('both', 'all instruments', keep=T['season'] != 'vac19') + ' | Virginia ' + show('both', 'all instruments', keep=T['season'] == 'vac19')
    return t


def far(n, sel):
    mean = {s: np.mean([np.log(pace(q)) for q in A if q['season'] == s]) for s in {r['season'] for r in A}}
    d = {ID(r) for r in sorted(filter(sel, A), key=lambda r: abs(np.log(pace(r)) - mean[r['season']]))[-n:]}
    return [r for r in A if ID(r) not in d]


H = fc.read(D + 'hours-other.csv')
if __name__ == '__main__':
    flag = flagged(); slow = {ID(r) for r in A if vac(r) and pace(r) >= 1.4}; without = lambda s: [r for r in A if ID(r) not in s]
    print(f'{len(flag)} rows flagged by the project, {len(slow)} at 1.4 s or slower, flagged but faster: {len(flag - slow)}')
    a, b = ({ID(r): (r, e) for r, e in scored(x, H)} for x in (A, without(flag)))
    gone = [k for k in a if k not in b]
    print('SCORED WHALES THAT GO WITH THE FLAGGED ROWS')
    for k in gone: print('  ', *k, a[k][0]['pace'], 'the caller' if k in flag else 'not flagged', '| earlier:', [(ID(r)[0], r['pace'], ID(r) in flag) for r in a[k][1]])
    near = dict(hi=.75, apart=60.)
    J = {'published': (A, {}, None), 'flagged out': (without(flag), {}, None), 'all at 1.4 s or slower out': (without(slow), {}, None)}
    for n in (len(flag), len(slow)):
        J[f'placebo: {n} farthest at Hatteras out, caller kept'] = (far(n, lambda r: not vac(r)), {}, None)
        J[f'placebo: {n} farthest others at Virginia out, caller kept'] = (far(n, lambda r: vac(r) and ID(r) not in slow), {}, None)
    J[f'one caller row out, {FIRST}'] = ([r for r in A if r['recording'] != FIRST], {}, None)
    for k in gone: J[f'one scored whale out, {k[0]} {k[1]}'] = (A, {}, k)
    J['60 degrees or more, 45 min or less (95%): published'] = (A, near, None)
    J['60 degrees or more, 45 min or less (95%): flagged out'] = (without(flag), near, None)
    J['60 degrees or more, 45 min or less (95%): all slow out'] = (without(slow), near, None)
    print('CHANGE OF THE ERROR IN %, 97.5% RANGE')
    with ProcessPoolExecutor(5) as ex:
        for k, v in zip(J, ex.map(score, J.values())): print(f'{k}: {v}', flush=True)
