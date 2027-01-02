#!/usr/bin/env python3
"""Which unsure codas of the Gulf have a rhythm that clear codas have on other dates?
   python3 surer.py          writes surer-gulf.csv again and says whether it changed
   python3 surer.py chance   the same question with the gaps of each coda in another order, 20 times
Two codas have the same rhythm if they have as many clicks and the logarithms of their gaps differ by less than .06 (root mean square). "Known" means: clear codas of three other dates or more have it."""
import csv, sys, io, pathlib, collections
import numpy as np
HERE = pathlib.Path(__file__).resolve().parent; C = HERE.parent / "coda-catalogue"; NEAR, DATES = .06, 3
def load(sea):
    R = []
    for f in (f"codas-{sea}.csv", f"left-out-{sea}.csv"):
        for r in csv.DictReader(open(C / f)):
            n = int(r["nClicks"])
            if n >= 5 and r["grade"] in ("clear", "likely", "doubtful", "piece of a row"): R.append((r, np.log([float(r[f"ICI{i}"]) for i in range(1, n)]), r["utc"][:10] or r["recording"][:8]))
    return R
def book(R):
    B = {}
    for n in range(5, 11):
        L = [(g, d) for r, g, d in R if r["grade"] == "clear" and len(g) == n - 1]; B[n - 1] = np.array([g for g, _ in L]), np.array([d for _, d in L])
    return B
def dates(B, g, own):
    G, D = B[len(g)]; return len(set(D[np.sqrt(((G - g) ** 2).mean(1)) < NEAR]) - {own})
if __name__ == "__main__":
    if sys.argv[1:] == ["chance"]:
        rng = np.random.default_rng(4)
        for sea in ("gulf", "pacific"):
            R = load(sea); B = book(R)
            for name, grades in (("clear", ["clear"]), ("likely and doubtful", ["likely", "doubtful"]), ("pieces of rows", ["piece of a row"])):
                X = [q for q in R if q[0]["grade"] in grades]; a = sum(dates(B, g, d) >= DATES for _, g, d in X); b = np.mean([dates(B, g[rng.permutation(len(g))], d) >= DATES for _, g, d in X for _ in range(20)])
                print(f"{sea}, {name}: {a} of {len(X)} = {100 * a / len(X):.1f} of 100, gaps in another order {100 * b:.1f}")
    else:
        R = load("gulf"); B = book(R); o = io.StringIO(); w = csv.writer(o, lineterminator="\n"); w.writerow("coda recorder recording start_s nClicks grade_before other_dates".split())
        for r, g, d in R:
            if r["grade"] in ("likely", "doubtful") and (k := dates(B, g, d)) >= DATES: w.writerow([r["coda"], r["recorder"], r["recording"], r["start_s"], r["nClicks"], r["grade"], k])
        f = HERE / "surer-gulf.csv"; same = f.exists() and f.read_text() == o.getvalue(); f.write_text(o.getvalue()); print("surer-gulf.csv", o.getvalue().count("\n") - 1, "rows", "is the same" if same else "WRITTEN ANEW")
