#!/bin/bash
# Standalone checks for the later variants. Use no outputs of a fresh run as inputs.
set -eu
cd "$(dirname "$0")"
export TMPDIR="$PWD" OMP_NUM_THREADS=1 OMP_THREAD_LIMIT=1
weights=${WEIGHTS:-../../v9/weights.txt}
if [ ! -f "$weights" ] && [ -d ../prior ];then
    prev=../prior
    for n in 15 14 13 12 11 10 9;do prev=$prev/prior;done
    weights=$prev/weights.txt
fi
test -r "$weights"
tmp=$(mktemp -d "$PWD/trial-XXXXXX")
trap 'rm -rf "$tmp"' EXIT
cxx=${CXX:-g++}
flags=(-Wall -Wextra -Werror -Warray-bounds=2 -O3 -march=native -std=c++17)
if [ "$#" -gt 0 ] && [ "$1" = --ubsan ];then
    flags+=(-O2 -fsanitize=undefined -fno-sanitize-recover=all)
fi
python3 -B audit_robust.py
"$cxx" "${flags[@]}" reference.cpp -o "$tmp/declining"
for name in robust relaxed; do
    key=0
    if [ "$name" = relaxed ]; then key=1; fi
    echo "Descending $name"
    time "$tmp/declining" "$key" < "$weights" > "$tmp/ref_$name.txt"
    cmp "$tmp/ref_$name.txt" "$name.txt"
done
if [ "$#" -gt 0 ] && [ "$1" = --reference ]; then exit 0;fi
for name in boost recovered robust relaxed gated; do
    extra=()
    src="$name.cpp"
    if [ "$name" = gated ];then
        extra=(-DSTRICT_GATE)
        src=relaxed.cpp
    fi
    "$cxx" "${flags[@]}" "${extra[@]}" "$src" -o "$tmp/ascending"
    echo "Ascending $name"
    time "$tmp/ascending" "$weights" full > "$tmp/$name.txt"
    cmp "$tmp/$name.txt" "$name.txt"
done
echo 'PASS'
