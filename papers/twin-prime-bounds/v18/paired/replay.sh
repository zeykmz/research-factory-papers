#!/bin/bash
# Full independent recomputation in a temporary subdirectory, byte comparisons.
set -eu
cd "$(dirname "$0")"
root=$PWD
if [ -d ../prior/prior/prior ];then
    v15=${V15:-"$PWD/../prior/prior/prior"}
    up="$v15"
    for ver in 14 13 12 11 10 9 8 7 6; do up="$up/prior";done
    v6=${V6:-"$up"}
else
    v15=${V15:-"$PWD/../../v15"}
    v6=${V6:-"$PWD/../../v6"}
fi
v15=$(realpath "$v15")
v6=$(realpath "$v6")
dir=$(mktemp -d "$PWD/replay-XXXXXX")
trap 'rm -rf "$dir"' EXIT
cp lift.cpp validate.py run.sh "$dir"
V6="$v6" V15="$v15" bash "$dir/run.sh"
for name in test4 test5 test6 test7 grid4 grid5 grid6 grid7 small4 small5 small6 small7 short5 short6 short7; do
    cmp "$root/$name.txt" "$dir/$name.txt"
    cmp "$root/$name.log" "$dir/$name.log"
done
python3 -B ledger.py --compare "$dir" --previous-v15 "$v15" --coarse
python3 -B ledger.py --compare "$dir" --previous-v15 "$v15"
echo 'PASS'
