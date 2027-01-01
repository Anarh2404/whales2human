"""Only the earlier cue is available for prediction. The lead is a placebo."""
from pathlib import Path
import sys
sys.path.insert(0, str(Path(__file__).resolve().parent))
import numpy as np
from cohort import YEAR, M, select


def counts(cell, outcome, training, size):
    total = np.bincount(cell[training], minlength=size)
    yes = np.bincount(cell[training & outcome], minlength=size)
    return total, (yes + 1) / (total + 2)


def predict(now, past, lead, outcome, train, test):
    assert not (train & test).any() and train.any() and test.any()
    _, means = counts(now, outcome, train, 18)
    base = means[now[test]]
    pred, back = [base], []
    for split in (past, lead):
        ids = now * 2 + split
        n, prob = counts(ids, outcome, train, 36)
        fallback = n[ids[test]] < 5
        pred.append(np.where(fallback, base, prob[ids[test]]))
        back.append(fallback)
    return np.column_stack(pred), np.column_stack(back)
