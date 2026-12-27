"""Exact integer checks for the separation in adaptive.md, no floating point."""
from fractions import Fraction
from itertools import combinations, product
from pathlib import Path
import argparse

if not __debug__:
    raise SystemExit("Assertions must be enabled")


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--weights", type=Path, default=Path("v14/compact/base/weights.txt"))
    args = parser.parse_args()
    raw = args.weights.read_text().splitlines()
    unit = 100000
    assert int(raw[0]) == unit
    table = [tuple(map(int, row.split())) for row in raw[1:]]
    assert all(x[0] < y[0] for x, y in zip(table, table[1:]))
    # All exponents are in units of 10^-5.
    labels = (14800, 25020, 27720, 32460)
    err, t = 10, 14900
    assert sum(labels) == unit
    wts = []
    for value in labels:
        def get(x):
            return max(row for row in table if 100 * row[0] <= x)[1]
        assert get(value-err) == get(value) == get(value+err)
        wts.append(get(value))
    deficit = sum(wts)-unit-sum(max(0, x+y-unit) for x, y in combinations(wts, 2))
    assert wts == [81350, 34083, 9164, 0] and deficit == 9164
    print("weight heights", *wts, "deficit", deficit)
    J, lower, upper, loss = 61300, 22625, 25775, 5
    width = upper - lower
    assert J > 3*(t+err) and max(labels)+err < J-lower
    assert 2*J-lower+2*loss <= unit-loss
    assert 2*J+3*upper+2*loss <= 2*unit-loss
    assert t+err < lower
    # Each row is (index of designated singleton, group of first tail
    # entry, same group also contains the prescribed entry?).
    rules = [(3,2,False),(0,2,True),(1,0,True),(0,1,True),
             (2,0,True),(0,0,False),(3,0,True)]
    covered = width
    print("short-tail cover", 0, width)
    for i,g,join in rules:
        lo,hi = -unit,unit
        # Endpoints suffice because the conditions on n and t are affine.
        for n,p in product((labels[i]-err,labels[i]+err),(t-err,t+err)):
            a = n-loss
            caps = (a, upper, J-lower-a)
            if not join:
                assert g != 1 and p <= caps[1]
            end = caps[g] - (p if join else 0)
            lo,hi = max(lo,end-width), min(hi,end)
        assert lo < covered < hi
        print("designated label", i+1, "group", g+1, "joint", int(join), "cover",lo,hi)
        covered = hi
    assert covered > t+err
    print("final excess",covered-t-err)
    # A necessary test on each fixed assignment after appending a suffix
    # with final unused residual <4 units. Relax y and z by 4 units each.
    J0 = 61200
    assert 3*(t+err) < J0 < J
    assert 4*J < 17*(t-err) and J0 > 4*(t+err)
    subsets = [c for r in range(1,4) for c in combinations(range(4), r)]
    total = 0
    for c in subsets:
        nlo,nhi = sum(labels[i]-err for i in c),sum(labels[i]+err for i in c)
        tail = () if len(c)>1 else (14880,14860) if c != (3,) else tuple(range(6620,6560,-10))
        assert all(x > y for x,y in zip((t-err,)+tail, tail))
        assert all(sum(tail[:j])+3*tail[j] < J0-t-err for j in range(0,len(tail),2))
        assert J0-t-err-sum(tail)>4
        caps = (nhi,(2*(unit-J0)+2)//3+4,unit-J0-nlo+4)
        # Using the smallest prescribed value and the largest possible
        # capacity separately in every coordinate can only help a packing.
        items = (t-err,)+tail
        best = 10*unit
        for dest in product(range(3),repeat=len(items)):
            load = [0,0,0]
            for i,x in zip(dest,items):
                load[i] += x
            best = min(best, max(x-a for x,a in zip(load,caps)))
            total += 1
        assert best > 0
        print("subset", "".join(str(i+1) for i in c), "obstruction length", len(tail), "min overflow",best)
    print("infeasible subsets", len(subsets), "assignments checked",total)
    assert Fraction(128,1521) > Fraction(2,25) and t+err < 15000
    gain = (Fraction(deficit,unit)*256*Fraction(2*err,3*unit)**3
            *Fraction(2*err,unit)*Fraction(20,3)**2*Fraction(2,25)*Fraction(J-J0,15000))
    assert gain == Fraction(2291,69522857666015625000)
    print("local one-step gain over fixed-subset rule exceeds",gain)


if __name__ == "__main__":
    main()
