"""Made-up numbers for the run rule, the rigid move, and the t-test.

No extract. The cases are the ones fixed in experiments/tag-bench-runs/plan.md.
"""

import sys
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parent))

import runs  # noqa: E402


def check(name, got, want):
    if got != want:
        raise SystemExit(f"FAIL {name}: got {got!r}, want {want!r}")
    print(f"ok {name}")


def main():
    cues = [10, 250, 490, 731]
    runs240 = [row.tolist() for row in runs.group_runs(cues, 240)]
    check("run at 240", runs240, [[10, 250, 490], [731]])
    check("thin at 240", runs.thin(cues, 240).tolist(), [10, 731])
    check("thin at 120", runs.thin(cues, 120).tolist(), [10, 250, 490, 731])
    check(
        "sort then the same runs",
        [row.tolist() for row in runs.group_runs([490, 10, 731, 250], 240)],
        [[10, 250, 490], [731]],
    )
    check("empty", runs.thin([], 240).tolist(), [])
    check("one cue", [row.tolist() for row in runs.group_runs([5], 240)], [[5]])

    members = np.array([1000, 1100, 1250], dtype=np.int64)
    both = runs.legal_images(1000, members, [(1500, 1600), (4000, 4100)], 120, 9879)
    check("move keeps both intervals", both, [(1500, 1600), (4000, 4100)])
    images = runs.place_run(np.array([1500]), members)
    check("images keep the distances", images.tolist(), [[1500, 1600, 1750]])
    clipped = runs.legal_images(1000, members, [(1500, 1600), (4000, 4100)], 120, 4200)
    check("tail that would leave is refused", clipped, [(1500, 1600)])
    dropped = runs.legal_images(1000, np.array([1000, 9000]), [(1500, 1600)], 120, 2000)
    check("no legal second drops the run", dropped, [])

    p = runs.student_p([1, 2, 3, 4, 5])
    if abs(p - 0.01323559956368269) > 1e-12:
        raise SystemExit(f"FAIL textbook t: got {p!r}")
    print("ok textbook t")
    check("all zero", runs.student_p([0, 0, 0]), 1.0)
    check("all equal, not zero", runs.student_p([1, 1, 1]), 0.0)
    check("symmetric", runs.student_p([-2, -1, 0, 1, 2]), 1.0)
    check("one number", runs.student_p([5]), 1.0)
    check("none", runs.student_p([]), 1.0)
    print("ok 14")
    return 0


if __name__ == "__main__":
    sys.exit(main())
