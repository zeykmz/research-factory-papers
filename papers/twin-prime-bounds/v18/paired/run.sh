#!/bin/bash
set -eu
cd "$(dirname "$0")"
export TMPDIR="$PWD" OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=${OMP_NUM_THREADS:-3} OMP_THREAD_LIMIT=3
if [ -d ../prior/prior/prior ]; then
    v15=${V15:-../prior/prior/prior}
    v6=${V6:-$v15/prior/prior/prior/prior/prior/prior/prior/prior/prior}
else
    v6=${V6:-../../v6}
    v15=${V15:-../../v15}
fi
selected="$v6/third/selected.txt"
test -r "$selected"
g++ --version | head -1
date -u
sha256sum lift.cpp "$selected"
run_grid(){
    set -- "$1" "$2" "$3" "$4"
    dst="$1$2"
    if [ -s "$dst.txt" ];then
        echo "Existing $dst.txt"
    else
        echo "Starting $dst, N=$3"
        date -u
        { time "./$4" "$2" "$3" <"$selected" >"$dst.partial" 2>"$dst.log"; } 2>"$dst.time"
        mv "$dst.partial" "$dst.txt"
        tail -1 "$dst.txt"
        cat "$dst.time"
        date -u
    fi
    python3 -B validate.py "$v15/grids/$dst.txt" "$dst.txt" "$selected"
}
g++ -O3 -march=native -fopenmp -std=c++17 lift.cpp -o lift
for d in 4 5 6 7;do run_grid test "$d" 200 lift;done
for pair in '4 4800' '5 2000' '6 1000' '7 800';do set -- $pair;run_grid grid "$1" "$2" lift;done
g++ -O3 -march=native -fopenmp -std=c++17 -DSHORT_FINAL lift.cpp -o short
for d in 4 5 6 7;do run_grid small "$d" 200 short;done
for pair in '5 1600' '6 800' '7 600';do set -- $pair;run_grid short "$1" "$2" short;done
