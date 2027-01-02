"""Which programs would a change to a shared file stop? Read-only. Standard library only, Python 3.11+ and Git.

    python3 -I tools/pinned_by.py tools/coda-pairs.csv           who pins this file, before you change it
    python3 -I tools/pinned_by.py --base origin/main             the same for all files that your branch changed
    python3 -I tools/pinned_by.py --base origin/main --head REF  for another branch or commit, without checking it out

It lists and does not block. See tools/pinned-by.md."""
import argparse
import hashlib
import re
import subprocess
from pathlib import PurePosixPath

PROGRAMS = (".py", ".sh", ".mjs", ".js", ".r", ".R", ".jl", ".ipynb")
SHARED = ("tools", "experiments")      # their own files are pinned by many studies that live beside them
HELPER = "tools/as_published.py"
MANY = 40                              # digests searched as fixed strings


def git(root, *args, stdin=None):
    done = subprocess.run(["git", "-C", root, "-c", "core.quotepath=off", *args], input=stdin, capture_output=True)
    if done.returncode and not (args[0] == "grep" and done.returncode == 1):
        raise SystemExit(done.stderr.decode(errors="replace").strip())
    return done.stdout


def names(out):
    return [n for n in out.decode(errors="surrogateescape").split("\0") if n]


def read(root, ref, path):
    """Bytes of a file at a commit, or in the working tree if ref is None. None if it is not there."""
    if ref is None:
        try:
            with open(f"{root}/{path}", "rb") as f:
                return f.read()
        except (FileNotFoundError, IsADirectoryError, NotADirectoryError):
            return None
    done = subprocess.run(["git", "-C", root, "cat-file", "blob", f"{ref}:{path}"], capture_output=True)
    return None if done.returncode else done.stdout


def holders(root, head, wanted):
    """{digest: files at the head that hold it as a whole string}, pages left out"""
    if len(wanted) > MANY:       # git slows down with every fixed string: one pass for all digests is then faster
        patterns = ["-E", "-e", "[0-9a-f]{40}([0-9a-f]{24})?"]
    else:
        patterns = ["-F", *(a for digest in wanted for a in ("-e", digest))]
    where = [head] if head else []
    out = git(root, "grep", "-Iowz", "--full-name", *patterns, *where, "--", ":(top)", ":(top,exclude)*.md")
    found = {}
    for line in out.decode(errors="surrogateescape").split("\n"):
        if "\0" in line:
            path, digest = line.split("\0")[:2]
            if digest in wanted:
                found.setdefault(digest, set()).add(path[len(head) + 1:] if head else path)
    # a plan can be the list itself: rows "digest  name" that the program reads
    rows = "[0-9a-f]{64}" if len(wanted) > MANY else "(" + "|".join(sorted(wanted)) + ")"
    out = git(root, "grep", "-Ioz", "--full-name", "-E", "-e", f"^{rows}  ", *where, "--", ":(top,glob)**/*.md")
    for line in out.decode(errors="surrogateescape").split("\n"):
        if "\0" in line:
            path, digest = line.split("\0")[:2]
            if digest[:64] in wanted:
                found.setdefault(digest[:64], set()).add(path[len(head) + 1:] if head else path)
    return found


def readers(root, head, listed):
    """Programs of the same folder in which the name of this file stands"""
    p = PurePosixPath(listed)
    folder = "" if str(p.parent) == "." else f"{p.parent}/"
    globs = [f":(top,glob){folder}*{suffix}" for suffix in PROGRAMS]
    where = [head] if head else []
    out = git(root, "grep", "-IlFz", "--full-name", "-e", p.name, *where, "--", *globs)
    return sorted(n[len(head) + 1:] if head else n for n in names(out))


def pinners(root, base, head=None, paths=()):
    """[(changed file, whether it differs now, {group: [lines]})]"""
    if base:
        base = git(root, "merge-base", base, head or "HEAD").decode().strip()
        diff = ["diff", "--name-only", "--no-renames", "--diff-filter=a", "-z", base, *([head] if head else []), "--", *paths]
        changed = names(git(root, *diff))
    else:
        base, changed = "HEAD", list(paths)
    files = {}
    for path in changed:
        old = read(root, base, path)
        if old is None:
            if not paths:
                continue
            raise SystemExit(f"{path}: not a file at the base")
        sha = hashlib.sha256(old).hexdigest()
        blob = hashlib.sha1(b"blob %d\0" % len(old) + old).hexdigest()
        files[path] = (sha, blob, read(root, head, path) != old)
    if not files:
        return []
    found = holders(root, head, {d for sha, blob, _ in files.values() for d in (sha, blob)})
    published = dict(re.findall(r'"([0-9a-f]{64})": \("([^"]+)"', (read(root, head, HELPER) or b"").decode(errors="replace")))
    named, texts = {}, {}

    def mentions(program):
        if program not in texts:
            texts[program] = read(root, head, program) or b""
        return b"as_published" in texts[program]

    result = []
    for path, (sha, blob, differs) in files.items():
        folder = str(PurePosixPath(path).parent)
        groups = {"stops": [], "as_published, needs a row in PUBLISHED": [], "safe (as_published)": [],
                  "git blob id (safe if it reads the file from history)": []}
        own = other = 0
        for holder in sorted(found.get(sha, set()) | found.get(blob, set())):
            if holder in (path, HELPER):
                continue
            if str(PurePosixPath(holder).parent) == folder and folder not in SHARED:
                own += 1
                continue
            if holder.endswith(PROGRAMS):
                line, programs = holder, [holder]
            else:
                if holder not in named:
                    named[holder] = readers(root, head, holder)
                programs = named[holder]
                if not programs and not holder.endswith((".sha256", "SHA256SUMS")):
                    other += 1
                    continue
                line = holder + (", named in " + ", ".join(PurePosixPath(p).name for p in programs) if programs else "")
            if holder not in found.get(sha, set()):
                group = "git blob id (safe if it reads the file from history)"
            elif not any(mentions(p) for p in programs):
                group = "stops"
            elif published.get(sha) == path:
                group = "safe (as_published)"
            else:
                group = "as_published, needs a row in PUBLISHED"
            groups[group].append(line)
        result.append((path, differs, sha, groups, own, other))
    return result


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    parser.add_argument("paths", nargs="*", help="files, from the current folder")
    parser.add_argument("--base", help="take the files changed since this branch left REF")
    parser.add_argument("--head", help="a commit to look at instead of the working tree; needs --base")
    args = parser.parse_args(argv)
    if not args.paths and not args.base:
        parser.error("name files or give --base")
    if args.head and not args.base:
        parser.error("--head needs --base")
    root = git(".", "rev-parse", "--show-toplevel").decode().strip()
    prefix = git(".", "rev-parse", "--show-prefix").decode().strip()
    paths = [str(PurePosixPath(prefix, p)) for p in args.paths]
    listed = 0
    for path, differs, sha, groups, own, other in pinners(root, args.base, args.head, paths):
        if not any(groups.values()):
            continue
        listed += 1
        print(f"{path}  (base {sha[:12]}, {'changed' if differs else 'unchanged: these pin it'})")
        for group, lines in groups.items():
            if lines:
                print(f"  {group if differs or group != 'stops' else 'would stop if it changes'}: {len(lines)}")
                for line in lines:
                    print(f"    {line}")
        if own or other:
            print(f"  not listed: {own} in its own folder, {other} other records")
    if not listed:
        print("No program or list elsewhere holds the base digest of these files.")
    print("Not seen: shortened digests, digests built while a program runs, programs that only import one that pins.")


if __name__ == "__main__":
    main()
