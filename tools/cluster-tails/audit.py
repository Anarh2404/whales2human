"""Audit a fixed margin for a resampled ratio of sums."""
import argparse
from pathlib import Path
import sys
sys.path.insert(0, str(Path(__file__).resolve().parent))
from inputs import load, rational
from screen import evaluate


def report(result, groups):
    print('units', groups, 'observed', result.estimate)
    print('margin', result.margin, 'one-sided budget', result.alpha)
    for name in ('lower', 'upper'):
        tail = getattr(result, name)
        print(name, f'inclusive {float(tail.probability):.10f}',
              f'exactly on boundary {float(tail.equal/tail.total):.10f}')
    print('both tails strictly under budget:', 'yes' if result.inside else 'no')


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('csv', type=Path)
    parser.add_argument('--margin', required=True, help='fraction, e.g. 1/25 or 0.04')
    parser.add_argument('--alpha', default='1/40', help='budget per tail')
    args = parser.parse_args()
    try:
        rows = load(args.csv)
        result = evaluate(rows, rational(args.margin), rational(args.alpha))
    except (ValueError, OSError) as exc:
        parser.error(str(exc))
    report(result, len(rows))


if __name__ == '__main__':
    main()
