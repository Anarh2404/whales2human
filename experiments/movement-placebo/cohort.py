"""Deployment masks and buzz starts for the movement comparison. See plan.md."""
from pathlib import Path
import hashlib
from itertools import combinations
import sys
import warnings

import numpy as np
import pandas as pd
import rdata

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / 'buzz-key'))
from sources import ARCHIVE, OLD, NEW, archive, check

M = 60000
BLOCK = tuple(tuple('sw' + s for s in row.split()) for row in
              ('05_199a 05_199b 05_199c', '17_182a 17_182b', '17_186a 17_186b',
               '19_241a 19_241b', '19_244a 19_245a', '19_254a 19_255b 19_255c',
               '19_259a 19_259b'))
YEAR = np.array([2005, 2017, 2017, 2019, 2019, 2019, 2019])


def inputs(folder):
    with (folder / OLD).open('rb') as f:
        if hashlib.file_digest(f, 'sha256').hexdigest() != (
                '966fe64865e55ed970cfd2e1cc54f271b9daa00dc8ae6b5764fcb9c5e06860bb'):
            raise ValueError(OLD)
    check(folder / NEW, NEW)
    check(folder / ARCHIVE, ARCHIVE)
    with warnings.catch_warnings():
        warnings.filterwarnings('ignore', 'Missing constructor for R class "POSIX')
        a = rdata.read_rda(folder / OLD)['mtab'].rename(columns={
            'Start_UTC': 'utc', 'nBUZZ': 'flag', 'Tag_ID': 'tag'})
        bundle = rdata.read_rda(folder / NEW)
    b = bundle['mtab'].rename(columns={'datetime': 'utc', 'ind': 'tag', 'BUZZ_pres': 'flag'})
    a['ok'] = a.Session == 'Baseline'
    b['ok'] = np.asarray(bundle['fitBool_baseline'], bool)
    events, _ = archive(folder / ARCHIVE, all_years=True)
    assert (len(a), len(b), len(events)) == (26165, 17710, 53567)
    return a, b, events[events.label == 'BUZZ']
