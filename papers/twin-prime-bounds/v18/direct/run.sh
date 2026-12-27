#!/bin/bash
# Serial schedule of three-thread numerical jobs. Resume from complete tables.
set -eu
cd "$(dirname "$0")"
export TMPDIR="$PWD" OMP_NUM_THREADS=${OMP_NUM_THREADS:-3} OMP_THREAD_LIMIT=3
if [ -d ../prior/prior/prior ]; then
    v15=${V15:-../prior/prior/prior}
    nested="$v15"
    for n in 14 13 12 11 10 9 8 7 6; do nested=$nested/prior; done
    v6=${V6:-"$nested"}
else
    v15=${V15:-../../v15}
    v6=${V6:-../../v6}
fi
other=${OTHER:-../paired}
selected="$v6/third/selected.txt"
test -f "$selected"
test -f "$v15/grids/grid4.txt"
date -u
g++ --version | head -1
sha256sum direct.cpp "$selected"
if [ ! -x direct ] || [ direct.cpp -nt direct ]; then
    g++ -std=c++17 -fopenmp -O3 -march=native direct.cpp -o direct
fi
if [ ! -x short ] || [ direct.cpp -nt short ]; then
    g++ -std=c++17 -fopenmp -O3 -march=native -DSHORT_FINAL direct.cpp -o short
fi
evaluate(){
    target="$1$2"
    if [ ! -s "$target.txt" ]; then
        date -u
        echo "Starting $target with denominator $3"
        { time "./$4" "$2" "$3" < "$selected" > "$target.partial"; } 2> "$target.time"
        test -s "$target.partial"
        mv "$target.partial" "$target.txt"
        cat "$target.time"
        date -u
    fi
    tail -1 "$target.txt"
    python3 -B "$other/validate.py" "$v15/grids/$target.txt" "$target.txt" "$selected"
    if [ -s "$other/$target.txt" ]; then
        cmp "$target.txt" "$other/$target.txt"
        echo "Identical $target"
    elif [ "$1" = small ]; then
        if [ ! -x testshort ] || [ "$other/lift.cpp" -nt testshort ]; then
            g++ -std=c++17 -fopenmp -O2 -DSHORT_FINAL "$other/lift.cpp" -o testshort
        fi
        ./testshort "$2" "$3" < "$selected" > control.txt 2> control.log
        cmp "$target.txt" control.txt
        echo "Identical $target with fresh short control"
    else
        echo "Comparison pending $target"
    fi
}
for d in 4 5 6 7; do evaluate test "$d" 200 direct; done
for d in 4 5 6 7; do evaluate small "$d" 200 short; done
if [ "$#" = 1 ] && [ "$1" = --test ]; then exit 0; fi
for pair in '4 4800' '5 2000' '6 1000' '7 800'; do
    set -- $pair
    evaluate grid "$1" "$2" direct
done
for pair in '5 1600' '6 800' '7 600'; do
    set -- $pair
    evaluate short "$1" "$2" short
done
sha256sum grid?.txt short?.txt small?.txt test?.txt
echo 'Direct run ended'
