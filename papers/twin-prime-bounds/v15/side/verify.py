"""Check the eight active-branch sums with no network access."""
from argparse import ArgumentParser
from hashlib import sha256
from math import comb
from pathlib import Path
import subprocess
import tempfile

base = Path(__file__).resolve().parent
digest = '5a92b376170dfbb5f405a255277dbf608a3eef4f40b3a01b6a0c9d1f1e96602c'
production = [(4, 4000, 19874583, 11610952477), (5, 2200, 139109773, 8555988094420),
              (6, 1600, 317518887, 8890504940674), (7, 1200, 454951704, 8420954008855),
              (8, 1000, 218657363, 341803489047), (9, 1000, 771544858, 93186404078),
              (10,800,66555386,936748437),(11,800,117003503,66261299)]
controls = [(4, 400, 901, 552182498), (5, 400, 13225, 1176671120116),
            (6, 400, 18494, 287954431239), (7, 400, 53728, 229966134062),
            (8, 400, 19631, 1750316795), (9, 400, 30168, 81460133),
            (10,600,1728952,93805184),(11,600,2243066,2848167)]
if not __debug__:
    raise RuntimeError('Enable Python assertions')
parser = ArgumentParser(description=__doc__)
parser.add_argument('--weights', type=Path, default=base / 'weights.txt')
parser.add_argument('--compare', type=Path)
parser.add_argument('--ledger', action='store_true')
parser.add_argument('--full', action='store_true')
args = parser.parse_args()
data = args.weights.read_bytes()
assert sha256(data).hexdigest() == digest
lines = data.splitlines()
height, w = int(lines[0]), []
for row in lines[1:]:
    stop, new = map(int, row.split())
    assert len(w) < stop <= 1000 and 0 <= new <= height
    w.extend([height] * (stop - len(w)))
    height = new
assert all(w[t] == w[5*(t//5)] for t in range(180, 250))
assert (1 << 68)*16720*201*10**10*10*60 < 72*(1 << 126)
assert (1 << 68)*16720*(2*10**12+50)*10*1000 < 36*200*138*10**35
assert sum(row[-1] for row in production) == 26315050899287


def rows(n):
    for i in range(n//5, n//4):
        for j in range(n*9//50, i+1):
            g = w[i*1000//n] + w[j*1000//n] - 100000
            if g > 0:
                assert j < i and j < 39*n//200 and g <= 16720
                assert i+1+4*(j+1) <= n
                yield i, j


def example():
    # Evaluate every initial candidate on the sixteen corners.
    n = 400

    def t(x):
        return min(4*(n+x), 8*n-12*x)
    for m in range(16):
        i, j, k, r = [v+((m >> q) & 1) for q, v in enumerate((80, 72, 26, 5))]
        parent = [t(i), t(i+j), t(i+j+k), min(5*n-3*k, 8*n-16*j)]
        for p, q in [(i, j), (j, i)]:
            if t(p+k) > 8*(p+k+2*q):
                parent.append(t(p+k))
        peak = max(parent)
        assert peak - 8*i >= 1924 - 8*81
        assert peak - 8*(i+j+k) <= 1922 - 8*(80+72+26)
        assert peak > 8*(i+j+3*k)
        assert t(i+r) > 8*(i+r+max(2*j, j+2*k))
        assert t(i+r)-peak >= 18
        if m == 0:
            assert (peak, t(i+r)) == (1922, 1940)
        if m == 15:
            assert (peak, t(i+r)) == (1924, 1948)


example()
with tempfile.TemporaryDirectory() as td:
    exe = Path(td) / 'tight'
    for cases in (controls, production):
        replay = not args.ledger and (cases is controls or args.full)
        if replay:
            flags = ['-O2', '-fsanitize=undefined', '-fno-sanitize-recover=all'] if cases is controls else ['-O3']
            subprocess.run(['g++', '-std=c++17', *flags, base / 'tight.cpp', '-o', exe], check=True)
        for d, n, count, target in cases:
            name = f't{d}-{n}.txt'
            reference = (base / name).read_bytes()
            if args.compare:
                assert reference == (args.compare / name).read_bytes(), name
            values = [tuple(map(int, row.split())) for row in reference.splitlines()]
            assert [(i, j) for i, j, _ in values] == list(rows(n))
            assert all(v >= 0 for i, j, v in values)
            assert sum(v for i, j, v in values) == target
            # Count candidate middle multisets and terminal indices before pruning.
            assert len(values)*comb(3*n//25+d-4, d-3)*(n//50 if d<=7 else 3*n//25) < 2**63
            if replay:
                result = subprocess.run([exe, str(d), str(n)], input=data, capture_output=True, check=True)
                assert result.stdout == reference
                assert tuple(map(int, result.stderr.split())) == (d, n, count, target)
            print(d, n, len(values), count, target, flush=True)
print('Production total', sum(row[-1] for row in production))
