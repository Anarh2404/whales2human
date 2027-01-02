# Plan: which programs would a change to a shared file stop?

@lebedevilya with an AI agent · 2027-01-02 · written before the tool and before its test on history

## Question

Many programs here run only if a file from another folder has one SHA-256. When that file changes, they stop. This was repaired after the fact in [#4047](https://github.com/DenisSergeevitch/whales2human/pull/4047), [#4507](https://github.com/DenisSergeevitch/whales2human/pull/4507), [#5469](https://github.com/DenisSergeevitch/whales2human/pull/5469) and [#5581](https://github.com/DenisSergeevitch/whales2human/pull/5581). Can the person who changes the file see the list of these programs before the merge?

## Rule

- **Changed files.** With `--base REF`: the files that differ between the merge base of REF and HEAD, and the head. The head is the working tree, or the commit given with `--head`. A new file has no earlier version and is passed over. Paths given as arguments narrow this. Paths without `--base` are compared with HEAD, and an unchanged one is listed as "if it changes".
- **Digest.** The SHA-256 of the bytes of the file at the base, and its git blob id (some programs pin that).
- **Holder.** A text file at the head that contains one of the two as a whole string. Found with `git grep -F`. Pages (`.md`) are not holders.
- **Program.** A holder that ends in `.py`, `.sh`, `.mjs`, `.js`, `.r`, `.R`, `.jl` or `.ipynb`.
- **List.** Another holder that ends in `.sha256`, is named `SHA256SUMS`, or whose file name stands in a program of its own folder. The output names those programs. Any further holder is only counted.
- **Which folders.** Holders in the folder of the changed file are only counted. `tools/` and `experiments/` itself are shared folders, so their holders are listed.
- **Safe.** A SHA-256 holder is marked safe if it (for a list: a program that names it) mentions `as_published` and the digest is in `PUBLISHED` of [as_published.py](as_published.py) at the head. With the mention and without the row it is marked as needing the row.
- The tool only lists. It ends with status 0, reads the repository alone and writes nothing in it.

## How it will be tested

1. Made-up files in a temporary git repository: a program and a list that pin a shared file, a safe one, an unchanged file, a deleted file.
2. History. For each of the four repairs: take every shared file whose digest a repaired program pinned and no longer found. Find the first merge on main that moved the file away from that digest. Run the command with `--base` its first parent and `--head` the merge. The repaired programs are the `.py` files that the repair changed, without tests and `as_published.py`. Report how many of them are named, at the program or through a list, which are missed and why, and how many named programs the repair did not change. Those are not run, so they are not called false alarms without reading them.

The test is not blind. The rule was written after reading the descriptions of the four repairs, and after a quick scan that found about 1,950 programs pinning a file from another folder.

## What would make it fail

Naming less than most of the repaired programs, or naming so many others that the list cannot be used. Known in advance: it will miss shortened digests, digests built or computed while a program runs, and programs that only import a program which pins.
