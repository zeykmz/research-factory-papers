#!/bin/bash
# Fresh calculation, comparing the saved tables and the alternate traversal.
set -eu
cd "$(dirname "$0")"
root=$PWD
if [ -d ../prior/prior/prior ]; then
    v15=${V15:-../prior/prior/prior}
    nested="$v15"
    for n in 14 13 12 11 10 9 8 7 6; do nested=$nested/prior; done
    v6=${V6:-"$nested"}
else
    v15=${V15:-../../v15}
    v6=${V6:-../../v6}
fi
export V15=$(realpath "$v15")
export V6=$(realpath "$v6")
export OTHER=$(realpath "${OTHER:-../paired}")
tmp=$(mktemp -d "$root/rebuild-XXXXXX")
trap 'rm -rf "$tmp"' EXIT
cp direct.cpp run.sh verify.py "$tmp"
cd "$tmp"
if [ -f "$root/generate.py" ]; then
    python3 -B "$root/generate.py" "$V15/grids/direct.cpp"
    cmp direct.cpp "$root/direct.cpp"
fi
bash run.sh "$@"
if [ -f "$OTHER/small7.txt" ]; then
    python3 -B verify.py --coarse --v15 "$V15" --compare "$OTHER"
else
    # run.sh built a fresh copy of the alternate short control.
    python3 -B verify.py --coarse --v15 "$V15"
fi
for d in 4 5 6 7; do
    cmp "test$d.txt" "$root/test$d.txt"
    cmp "small$d.txt" "$root/small$d.txt"
done
if [ "$#" = 1 ] && [ "$1" = --test ]; then exit 0;fi
python3 -B verify.py --v15 "$V15" --compare "$OTHER"
for name in grid4 grid5 grid6 grid7 short5 short6 short7;do
    cmp "$name.txt" "$root/$name.txt"
done
echo 'Recomputation and comparisons passed'
