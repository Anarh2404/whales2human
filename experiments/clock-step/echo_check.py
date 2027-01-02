"""Synthetic end-to-end checks, baseline agreement and direct dot products."""
from collections import Counter
import csv
from pathlib import Path
import sys
import numpy as np
from detector import detect_audio
from echo import correlations, dominance, review
from echo_demo import example

BASE = Path(__file__).parent


def smoke():
    for name,status,expected in [('switch','echo_switch',None),('steady','constant',None),
                                 ('jump','step',67),('both','step_with_echo',67)]:
        a,b = example(name)
        r = detect_audio(a,b)
        assert r['status']==status and r['step_ms']==expected, (name,r)
        if name=='switch':
            assert r['echo_b']['shift_samples']==4020
            assert r['time_a_ms'] is None
            reverse = detect_audio(b,a)
            assert reverse['status']=='echo_switch' and reverse['echo_effect_ms']==-67
    blank = np.zeros(2100000, dtype=np.float32)
    assert detect_audio(blank,blank)['status']=='insufficient'
    fit = dict(status='step',reason='both_sides',trial_cut_ms=13000,
               trial_left_ms=0,trial_right_ms=-67,lag_change_b_ms=67,
               step_ms=67,time_a_ms=13000)
    assert review(blank[:300000],blank,fit)['status']=='ambiguous'
    rng = np.random.default_rng(550)
    x = rng.normal(size=59999)
    ac = correlations(x)
    for lag in (1080,3300,4020,9300,12000):
        direct = np.sum(x[:-lag]*x[lag:])/np.sum(x**2)
        assert abs(ac[lag-1080]-direct)<1e-12
        assert abs(dominance(x,lag,1)+dominance(x[::-1],lag,1))<1e-12
    print("Synthetic checks passed")


def read(path):
    with (BASE/path).open() as f:
        return list(csv.DictReader(f))


def archived():
    pilot = read('../echo-pilot/pilot.csv')
    old = read('results/transition.csv')
    first = read('echo-results/grid.csv')
    edges = read('echo-results/edges.csv')
    assert len(first)==len(edges)==206
    sub = [r for r in edges if r['kind'].startswith('pilot') or r['kind']=='original']
    assert len(pilot)==len(sub)==34
    for p,r in zip(pilot,sub):
        assert (r['pair'],r['baseline'])==(p['pair'],p['status'])
        if p['status']=='step':
            assert p['step_ms']==r['apparent_ms']
    sub = [r for r in edges if r['kind'] in ('plain_step','mute')]
    ref = [r for r in old if r['kind'] in ('insert','delete','mute')]
    assert len(sub)==len(ref)==36
    for p,r in zip(ref,sub):
        assert (r['pair'],r['edit_ms'],r['baseline'])==(p['pair'],p['edit_ms'],p['status'])
        if p['status']=='step':
            assert (p['step_ms'],p['time_a_ms'])==(r['step_ms'],r['time_a_ms'])
    for p,r in zip(first,edges):
        assert p['baseline']==r['baseline']
        if r['baseline'] in ('step','ambiguous'):
            assert p==r
    print("Prior detector agreement on 34 pilot cases and 36 sample cases")
    return edges


def totals(rows):
    for kind in sorted(set(r['kind'] for r in rows)):
        sub = [r for r in rows if r['kind']==kind]
        print(kind,len(sub),dict(Counter(r['status'] for r in sub)))
        for r in sub:
            if r['status'] in {'step','step_with_echo'}:
                assert r['baseline']=='step'
                if r['edit_ms']!='0':
                    assert int(r['new_size'])==int(abs(float(r['edit_ms'])-float(r['step_ms']))<=12)
            if r['status']=='echo_switch':
                assert not r['step_ms'] and not r['time_a_ms']
                assert abs(float(r['residual_ms']))<=12
            if r['status']=='echo_unresolved':
                assert not r['step_ms'] and not r['time_a_ms']


if __name__=='__main__':
    if not __debug__:
        raise RuntimeError("Run without -O")
    smoke()
    if '--smoke' not in sys.argv:
        totals(archived())
        totals(read('echo-results/challenge.csv'))
