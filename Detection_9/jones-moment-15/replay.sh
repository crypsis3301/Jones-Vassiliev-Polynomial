#!/usr/bin/env bash
# Run with bash replay.sh /path/to/PD_3-16.txt.zip [workers]
# Use the KnotInfo archive whose digest is given in the paper.
set -euo pipefail
archive=$(realpath -- "$1")
workers="${2:-4}"
[[ "$workers" =~ ^[1-9][0-9]*$ ]]
cd "$(dirname "$0")"
printf '%s  %s\n' '984fea5f1276b4c51e39bc4e70e7d1638a8666503b0e57b5afc26e6f9840e8fb' "$archive" | sha256sum -c -
temp=$(mktemp -d)
trap 'rm -f -- "$temp/energy" "$temp/hits" "$temp/table"; rmdir -- "$temp"' EXIT
g++ -O3 -std=c++17 -fopenmp energy.cpp -o "$temp/energy"
unzip -p "$archive" PD_3-16.txt | OMP_NUM_THREADS="$workers" "$temp/energy" 175 > "$temp/hits"
python3 -I table.py "$workers" < "$temp/hits" > "$temp/table"
cmp extended.jsonl "$temp/table"
printf '%s\n' "Byte comparison of extended.jsonl passed"
python3 -I mixedverify.py "$temp/table" "$workers"
