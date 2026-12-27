"""Inspect the three ledgers, probe elementary cases and rebuild the requested meshes."""
import argparse
from fractions import Fraction as Fr
import hashlib
from pathlib import Path
import subprocess
import tempfile

HERE = Path(__file__).resolve().parent
DIGEST = "5a92b376170dfbb5f405a255277dbf608a3eef4f40b3a01b6a0c9d1f1e96602c"
EXPECTED = {1000: (29385, 29385, 87933, 50514628463633826),
            20000: (11717140, 11717140, 35463825, 49915822729226402),
            60000: (105442620, 105442620, 319278305, 49914180035651916)}
Q = 10**12

PROBE = r"""
#define main mesh_main
#include "face.cpp"
#undef main
int main(){
    init();
    n=2000;
    for (I s:{1,1024})for(I b:{-12,-3,0,4})for(I k:{5,6,7,8}){
        Line line{(4*k-b)*(n/10)*s,b,s};
        I l=n/10*W*s,r=3*n/25*W*s;
        cout<<s<<" "<<b<<" "<<k<<" "<<line.integrate(l,r,false)
            <<" "<<line.integrate(l,r,true)<<"\n";
    }
    for(auto [i,j]:{pair{187,179},pair{176,173},pair{185,183},pair{175,173}})
        cout<<i<<" "<<j<<" "<<face(i,j)<<"\n";
}
"""


def ledgers(data):
    assert hashlib.sha256(data).hexdigest() == DIGEST
    lines = data.splitlines()
    maximum = int(lines[0])
    heights, h = [], maximum
    for line in lines[1:]:
        stop, next_h = map(int, line.split())
        assert len(heights) < stop <= 1000 and 0 <= next_h <= h
        heights.extend([h] * (stop - len(heights)))
        h = next_h
    assert len(heights) == 1000 and maximum == 100000 and h == 0
    assert all(heights[k] == heights[k // 5 * 5] for k in range(250))
    support = {(i, j) for i in range(50) for j in range(i + 1)
               if heights[5 * i] + heights[5 * j] > maximum}
    assert len(support) == 1201
    assert all(i + 1 + 4 * (j + 1) <= 200 for i, j in support)
    for r, expected in EXPECTED.items():
        rows = [tuple(map(int, line.split())) for line in
                (HERE / f"f{r}.txt").read_text().splitlines()]
        assert rows.pop() == (r, *expected)
        assert [(i, j) for i, j, v in rows] == sorted(support)
        assert all(v > 0 for i, j, v in rows)
        assert sum(v for i, j, v in rows) == expected[-1]
        lengths = [r // 200 - (r // 1000 if i == 0 else 0) for i in range(50)]
        count = sum(lengths[i] * lengths[j] if i != j else
                    lengths[i] * (lengths[i] + 1) // 2 for i, j in support)
        assert count == expected[0]
        print(f"R={r}: {count} pairs, {len(rows)} rows, {expected[-1]} units")
    assert 49928730965881709 - 10389754885433 - EXPECTED[20000][-1] == 2518481769874


def primitive(x):
    # Return lower and upper bounds for xF(x) continued by 2 on x <= 3.
    assert x <= 4
    if x <= 3:
        return Fr(2), Fr(2)
    y = (x - 3) / (x - 1)
    # With t=(1+z)/(1-z), integrate 2 log(t)/(1+t) from 1 to x-2.
    base, odd = Fr(2), Fr(0)
    for n in range(1, 51):
        if n % 2:
            odd += Fr(1, n)
        base += 4 * odd * y ** (n + 1) / (n + 1)
    return base, base + 4 * y**52 / (1 - y)


def f_upper(s):
    # Bound 2 log(s-1)/s on the elementary branch, using atanh.
    if s <= 2:
        return Fr(0)
    assert s <= 4
    y = (s - 2) / s
    return 4 * (sum(y**n / n for n in range(1, 80, 2))
                + y**81 / (1 - y * y)) / s


def check_face(i, j, charge):
    # Reconstruct the two thresholds directly in physical coordinates.
    step, h = Fr(1, 1000), Fr(1, 1000)
    t, u = i * step, j * step

    def cap(c):
        return min((1 + c) / 2, 1 - 3 * c / 2)

    def eligible(p, r):
        return min(1 - p - 4 * r, (2 - 5 * p - 4 * r) / 5)

    credits = [Fr(0)]
    for p, r in [(t, u), (u, t)]:
        lo = max(h, eligible(p + step, r + step))
        hi = min(Fr(3, 25), u, eligible(p, r))
        if lo >= hi:
            continue
        levels = [cap(t), cap(t + u), cap(t + u + lo), (5 - 3 * lo) / 8]
        levels[-1] = min(levels[-1], 1 - 2 * u)
        if cap(r + step + lo) > r + step + lo + 2 * (p + step):
            levels.append(cap(r + lo))
        current = (max(levels) - t - u) / lo - 1
        new = (cap(p + step + hi) - t - u - 2 * step) / hi - 1
        mean = sum(min(hi, eligible(x, y)) for x in (p, p + step)
                   for y in (r, r + step)) / 4
        delta = max(0, f_upper(new) - f_upper(current) + Fr(1, 10**22))
        credits.append(delta * max(0, mean - lo) / (lo * hi))
    assert 0 <= max(credits) - Fr(charge, Q) < Fr(1, 10000)
    assert (charge == 0) == ((i, j) == (175, 173))


def probes(out):
    rows = [tuple(map(int, line.split())) for line in out.splitlines()]
    assert len(rows) == 36
    for scale, b, k, low, high in rows[:32]:
        assert scale in (1, 1024)
        beta, x0 = Fr(b, 8), Fr(k, 2)
        alpha = (x0 - beta) / 10
        x1 = alpha / Fr(3, 25) + beta
        left, right = primitive(x0), primitive(x1)
        assert 0 <= low <= high and high - low < 2000
        assert low * alpha <= Q * (left[0] - right[1])
        assert high * alpha >= Q * (left[1] - right[0])
    for row in rows[32:]:
        check_face(*row)
    print("Passed 32 analytic primitive checks and four moving-face checks")


def main():
    if not __debug__:
        raise RuntimeError("Python assertions must be enabled")
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--weights", type=Path, default=HERE.parent / "base/weights.txt")
    parser.add_argument("--full", action="store_true")
    parser.add_argument("--ledger", action="store_true")
    args = parser.parse_args()
    data = args.weights.read_bytes()
    ledgers(data)
    if args.ledger:
        return
    with tempfile.TemporaryDirectory() as work:
        binary = Path(work) / "test"
        source = Path(work) / "probe.cpp"
        source.write_text(PROBE)

        def run(src, argv=(), sanitized=True):
            options = (["-O2", "-fsanitize=undefined", "-fno-sanitize-recover=all"]
                       if sanitized else ["-O3"])
            subprocess.run(["g++", "-std=c++17", *options, "-I", HERE, src,
                            "-o", binary], check=True)
            return subprocess.run([binary, *argv], input=data, stdout=subprocess.PIPE,
                                  check=True).stdout

        probes(run(source))
        for r in ([1000, 20000, 60000] if args.full else [1000]):
            output = run(HERE / "face.cpp", [str(r)], r == 1000)
            assert output == (HERE / f"f{r}.txt").read_bytes()
            print(f"Reproduced f{r}.txt")


if __name__ == "__main__":
    main()
