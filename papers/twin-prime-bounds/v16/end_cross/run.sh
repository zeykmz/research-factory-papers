#!/bin/bash
# Fresh one-thread checks against the saved prices.
set -eu
cd "$(dirname "$0")"
export TMPDIR="$PWD" OMP_NUM_THREADS=1 OMP_THREAD_LIMIT=1
weights=${WEIGHTS:-../../v9/weights.txt}
if [ ! -f "$weights" ] && [ -d ../prior ];then
    prev=../prior
    for n in 14 13 12 11 10 9;do prev=$prev/prior;done
    weights=$prev/weights.txt
fi
test -r "$weights"
tmp=$(mktemp -d "$PWD/build-XXXXXX")
trap 'rm -rf "$tmp"' EXIT
cxx=${CXX:-g++}
flags=(-Wall -Wextra -Werror -Warray-bounds=2 -O3 -march=native -std=c++17)
if [ "$#" -gt 0 ] && [ "$1" = --ubsan ];then
    flags+=(-O2 -fsanitize=undefined -fno-sanitize-recover=all)
fi
"$cxx" "${flags[@]}" independent.cpp -o "$tmp/test"
for mode in pilot full; do
    echo "$mode"
    time "$tmp/test" "$weights" "$mode" > "$tmp/$mode.txt"
    cmp "$tmp/$mode.txt" "$mode.txt"
    if [ -s ../end/"$mode.txt" ];then cmp "$tmp/$mode.txt" ../end/"$mode.txt";fi
done
if [ -s ../end/terminal.txt ];then cmp "$tmp/full.txt" ../end/terminal.txt;fi
echo 'PASS'
