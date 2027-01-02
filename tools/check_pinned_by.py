"""A second implementation of the history test, written from tools/pinned-by-plan.md. It imports neither program.

    python3 -I tools/check_pinned_by.py [TABLE.csv]

It reads every file at each merge with git cat-file instead of git grep, rebuilds the table and compares all rows.
Ends with status 1 on any difference. Takes some minutes and needs the full history of main."""
import collections
import csv
import hashlib
import re
import subprocess
import sys
from pathlib import Path

PROGRAMS = (".py", ".sh", ".mjs", ".js", ".r", ".R", ".jl", ".ipynb")
REPAIRS = [("4047", "3044922522"), ("4507", "1a2886cbdf"), ("5469", "0f9f768026"), ("5581", "92032b4bca")]
FILES = ["tools/known-faults.csv", "tools/s06.py", "experiments/inputs.sha256", "experiments/whale-minutes/days.csv",
         "experiments/whale-minutes/recorders.csv", "experiments/adeon/lander.py"]
TOKEN = re.compile(rb"(?<![0-9A-Za-z_])([0-9a-f]{64}|[0-9a-f]{40})(?![0-9A-Za-z_])")
ROW = re.compile(rb"(?m)^([0-9a-f]{64})  ")


def git(*args, stdin=None):
    return subprocess.run(["git", *args], input=stdin, capture_output=True, check=True).stdout


def objects(names):
    """bytes (or None) of many git object names, in order"""
    pipe = subprocess.Popen(["git", "cat-file", "--batch"], stdin=subprocess.PIPE, stdout=subprocess.PIPE)
    for name in names:
        pipe.stdin.write(name.encode() + b"\n")
        pipe.stdin.flush()
        head = pipe.stdout.readline().split()
        if head[-1] == b"missing":
            yield None
            continue
        data = pipe.stdout.read(int(head[2]) + 1)[:-1]
        yield data
    pipe.stdin.close()
    pipe.wait()


def one(name):
    return list(objects([name]))[0]


def marks(data):
    return {hashlib.sha256(data).hexdigest(), hashlib.sha1(b"blob %d\x00" % len(data) + data).hexdigest()}


def tokens(path, data):
    if b"\0" in data[:8000]:                   # binary, as git grep -I sees it
        return frozenset()
    found = ROW if path.endswith(".md") else TOKEN
    return frozenset(m.decode() for m in found.findall(data))


def tree(commit):
    rows = git("ls-tree", "-r", "-z", commit).split(b"\0")
    result = {}
    for row in rows:
        if row:
            meta, path = row.split(b"\t", 1)
            mode, kind, ident = meta.split()
            if kind == b"blob" and mode != b"120000":
                result[path.decode()] = ident.decode()
    return result


def folder(path):
    return path.rpartition("/")[0]


CACHE = {}


def holders_at(commit, wanted):
    """tree of the commit, and {digest: paths that hold it}"""
    files = tree(commit)
    new = {(ident, path.endswith(".md")): path for path, ident in files.items() if (ident, path.endswith(".md")) not in CACHE}
    for (key, path), data in zip(new.items(), objects([ident for ident, _ in new])):
        CACHE[key] = tokens(path, data)
    found = collections.defaultdict(set)
    for path, ident in files.items():
        for digest in CACHE[ident, path.endswith(".md")] & wanted:
            found[digest].add(path)
    return files, found


def named_at(merge):
    """{program: True if reached from something that is not a page} for the shared files that this merge changed"""
    changed = {}
    for name in FILES:
        old, new = one(f"{merge}^1:{name}"), one(f"{merge}:{name}")
        if old is not None and old != new:
            changed[name] = marks(old)
    files, found = holders_at(merge, set().union(*changed.values()))
    programs_in = collections.defaultdict(list)
    for path in files:
        if path.endswith(PROGRAMS):
            programs_in[folder(path)].append(path)
    text, result = {}, {}
    for name, digests in changed.items():
        for holder in set().union(*(found.get(d, set()) for d in digests)):
            if holder in (name, "tools/as_published.py"):
                continue
            if folder(holder) == folder(name) and folder(name) not in ("tools", "experiments"):
                continue
            if holder.endswith(PROGRAMS):
                reached = [holder]
            else:
                needle = holder.rpartition("/")[2].encode()
                reached = []
                for program in programs_in[folder(holder)]:
                    if program not in text:
                        text[program] = one(f"{merge}:{program}")
                    if needle in text[program]:
                        reached.append(program)
            for program in reached:
                if program.endswith(".py"):
                    result[program] = result.get(program, False) or not holder.endswith(".md")
    return result


def main():
    table = Path(sys.argv[1]) if len(sys.argv) > 1 else Path(__file__).resolve().with_name("pinned-by-history.csv")
    with table.open(newline="") as f:
        given = {(r["repair"], r["program"]): (r["repaired"], r["state"], r["named_planned_rule"], r["named_with_pages"])
                 for r in csv.DictReader(f)}
    last = REPAIRS[-1][1]
    history = []
    for name in FILES:
        for merge in git("log", "--first-parent", "--format=%H", last, "--", name).decode().split():
            old, new = one(f"{merge}^1:{name}"), one(f"{merge}:{name}")
            if old is not None and old != new:
                history.append((merge, name, marks(old)))
    mine = {}
    for number, repair in REPAIRS:
        before = f"{repair}^1"
        files = tree(before)
        changed = git("diff", "--name-status", "--no-renames", before, repair).decode().splitlines()
        repaired = []
        for line in changed:
            status, path = line.split("\t")
            base = path.rpartition("/")[2]
            if status == "M" and base.endswith(".py") and not base.startswith("test") and base not in ("as_published.py", "run_checks.py"):
                repaired.append(path)
        now = {name: marks(one(f"{before}:{name}")) for name in FILES}
        state, breaking = {}, set()
        for program in repaired:
            source = one(f"{before}:{program}")
            own = [program] + [q for q in files if folder(q) == folder(program) and q.endswith((".sha256", ".txt", ".tsv", ".md"))
                               and q.rpartition("/")[2].encode() in source]
            held = {q: tokens(q, one(f"{before}:{q}")) for q in own}
            state[program] = "no digest of the file"
            for merge, name, old in history:
                holders = [q for q in own if held[q] & old]
                if old & now[name] or not holders:
                    continue
                if state[program] != "on main":
                    state[program] = "came later"
                for q in holders:
                    data = one(f"{merge}^1:{q}")
                    if data is not None and tokens(q, data) & old:
                        breaking.add(merge)
                        if one(f"{merge}^1:{program}") is not None:
                            state[program] = "on main"
        named = {}
        for merge in breaking:
            for program, direct in named_at(merge).items():
                named[program] = named.get(program, False) or direct
        for program in set(repaired) | set(named):
            mine[number, program] = ("yes" if program in repaired else "no", state.get(program, ""),
                                     "yes" if named.get(program) else "no", "yes" if program in named else "no")
        print(number, "checked", flush=True)
    wrong = [(key, given.get(key), mine.get(key)) for key in sorted(given.keys() | mine.keys()) if given.get(key) != mine.get(key)]
    for key, theirs, ours in wrong:
        print("DIFFERENT", *key, "table:", theirs, "check:", ours)
    for number, _ in [*REPAIRS, ("all", "")]:
        rows = [v for (r, _), v in mine.items() if number in (r, "all") and v[0] == "yes"]
        main_ = [v for v in rows if v[1] == "on main"]
        print(f"{number}: repaired {len(rows)}, on main {len(main_)}, named by the planned rule {sum(v[2] == 'yes' for v in main_)}, "
              f"with pages {sum(v[3] == 'yes' for v in main_)}, came later {sum(v[1] == 'came later' for v in rows)}, "
              f"no digest {sum(v[1] == 'no digest of the file' for v in rows)}")
    print(f"{len(mine)} rows compared, {len(wrong)} different")
    raise SystemExit(1 if wrong else 0)


if __name__ == "__main__":
    main()
