"""Check every sieve ordinate by an integer differential-equation residual.
Python 3.10+, standard library only. Optional --source arguments compare
the generated integers with actual C++ arrays, using a local C++17 compiler.
"""
import argparse
import array
from fractions import Fraction
import hashlib
from math import factorial
from pathlib import Path
import subprocess
import sys
from tempfile import TemporaryDirectory

M, Q = 200_000, 10**13
D, DEG, S = 8, 24, 10**30
WIDTH = M // D
assert M % D == 0 and S % Q == 0 and array.array('q').itemsize == 8


def candidate_table():
    # Build the data being tested. The proof below needs no error estimate
    # for these sums. Use initial values and doubled interior prefix sums.
    X = array.array('q', (2 * M * Q // j for j in range(M, 2 * M + 1)))
    Y = array.array('q', [0]) * (M + 1)
    total_x, total_y = -X[0], 0
    for i in range(M + 1, 11 * M + 1):
        k = i - M
        total_x += 2 * X[k - 1]
        total_y += 2 * Y[k - 1]
        X.append((4 * M * Q + total_y + Y[k]) // (2 * (i + M)))
        Y.append((total_x + X[k]) // (2 * (i + M)))
    return X, Y


def models():
    # x in [0,1], s=(m+x)/D. P and residual are in units of 1/S.
    zero = ([0] * (DEG + 1), 0)
    panels = {}
    for m in range(D, 12 * D):
        for fn in (0, 1):
            old, left_error = panels.get((m - 1, fn), ([2 * S if fn == 0 else 0], 0))
            rhs, delayed_error = panels.get((m - D, 1 - fn), zero)
            p = [sum(old)]
            for j in range(DEG):
                p.append((rhs[j] - (j + 1) * p[j]) // (m * (j + 1)))
            # Recompute the entire residual, including the top degree.
            r = [(j + 1) * (p[j] + m * c) - rhs[j]
                 for j, c in enumerate(p[1:] + [0])]
            defect = sum(map(abs, r))
            error = left_error + (defect + delayed_error + m - 1) // m
            panels[m, fn] = p, error
    return panels


def check_all(data):
    panels = models()
    ratio = S // Q
    print('polynomial scale', S, 'degree', DEG, 'panels per function', 11 * D)
    print('uniform analytic error numerator', max(e for _, e in panels.values()))
    for fn, name in enumerate(('F', 'f')):
        worst, low, high, count = (0, 0), (0, 0), (0, 0), 0
        for m in range(D, 12 * D):
            coeff, error = panels[m, fn]
            backwards = coeff[:-1][::-1]
            head = coeff[-1]
            for j in range(WIDTH + int(m + 1 == 12 * D)):
                idx = m * WIDTH + j
                p = head
                for c in backwards:
                    p = c + p * j // WIDTH
                delta = p - data[fn][idx - M] * ratio
                # Floor-Horner is low by at most DEG scale units.
                lo, hi = delta - error, delta + error + DEG
                if lo < low[0]:
                    low = (lo, idx)
                if hi > high[0]:
                    high = (hi, idx)
                if max(-lo, hi) > worst[0]:
                    worst = max(-lo, hi), idx
                count += 1
        assert count == 11 * M + 1 and worst[0] < (4 if fn == 0 else 11) * ratio
        print(name, 'nodes', count, 'bounds on exact minus table, units of 1/S', low, high)
        print(name, 'absolute error <=', Fraction(worst[0], ratio), 'units of 1/Q')
        print(name, 'table(12)', data[fn][-1], 'endpoint interval in 1/S', (lo + data[fn][-1]*ratio, hi + data[fn][-1]*ratio))
    assert data[0][-1] == data[1][-1]
    for a in data:
        if sys.byteorder != 'little':
            a = array.array('q', a)
            a.byteswap()
        print('SHA256 signed int64 LE, indices M through 12M', hashlib.sha256(a).hexdigest())


def support():
    # Enumerate the end corners of each occupied pair of weight bins,
    # with the smaller-factor bin including the extension below a.
    for bins in ((1, 125, 155, 180, 200, 250, 265, 275),
                 (1, 125, 155, 180, 200, 250, 261, 277)):
        pairs = [(t, u) for p, t in enumerate(bins[1:])
                 for q, u in enumerate(bins[1:p+2]) if p + q < 7]
        T = lambda t: min(1000+t, 2000-3*t)  # units of 1/2000
        L = lambda t: min(1250, 2000-3*t)
        assert all(4*t < T(t) and 2*t + 4*u <= T(t) for t, u in pairs)
        assert max(t + u for t, u in pairs) <= 430
        single = Fraction(L(bins[-1]) - 2*bins[-1], 250)
        pair = min(Fraction(L(t) - 2*(t+u), 250) for t, u in pairs if u > 125)
        assert single > 2 and pair > 1
        print('b in thousandths', bins[-1], 'argument floors', single, pair, 'max pair sum in thousandths', max(t+u for t,u in pairs))
    assert sum(Fraction(6**j, factorial(j)) for j in range(10)) > 277
    assert 2 * 25000 * 10**50 < factorial(70)
    print('cutoff upper bound 50000 / 70! < 10^-50')


def compare_cpp(data, sources):
    # No numerical inference from source-code digests. Compare both full
    # arrays with the checked integers after executing each table builder.
    harness = r"""
#define main archived_main
#include SOURCEFILE
#undef main
#include <cstdio>
int main() {
    static_assert(sizeof(F[0]) == 8);
    std::cout.setstate(std::ios_base::failbit);
    BUILDER();
    for (const auto *a : {&F, &f}) {
        if (a->size() != 2400001) return 2;
        if (std::fwrite(a->data()+200000,8,2200001,stdout)!=2200001) return 3;
    }
    return 0;
}
"""
    with TemporaryDirectory() as td:
        exe = str(Path(td) / 'extract')
        for path in map(Path, sources):
            builder = 'tables' if 'void tables(' in path.read_text() else 'table'
            subprocess.run(['g++', '-O2', '-fopenmp', '-std=c++17', '-fsanitize=undefined',
                            '-fno-sanitize-recover=all', '-Wno-return-type',
                            '-DSOURCEFILE="' + str(path.resolve()) + '"',
                            '-DBUILDER=' + builder, '-x', 'c++', '-', '-o', exe],
                           input=harness, text=True, check=True)
            out = subprocess.check_output([exe])
            assert len(out) == 16 * len(data[0])
            for start, expected in zip((0, len(out)//2), data):
                assert out[start:start+8*len(expected)] == expected.tobytes(), path
            print('both complete arrays agree', path, flush=True)


if __name__ == '__main__':
    if not __debug__:
        sys.exit('Run without -O.')
    cli = argparse.ArgumentParser(description=__doc__)
    cli.add_argument('--source', nargs='+', default=[])
    args = cli.parse_args()
    support()
    data = candidate_table()
    check_all(data)
    if args.source:
        compare_cpp(data, args.source)
    print('PASS')
