#!/bin/sh
set -eu
python3 -I -B checks.py
out=$(mktemp)
trap 'rm -f "$out"' EXIT
python3 -I -B score.py "$1" > "$out"
cmp results.txt "$out"
echo "Aggregate transcript reproduced."
