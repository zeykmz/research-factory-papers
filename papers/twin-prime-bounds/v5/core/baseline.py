"""Rational enclosures of both baseline integrals. Python 3.10+, stdlib.
No sieve tables, numerical integration libraries or floating-point operations.
"""
from fractions import Fraction as R
from functools import cache

N = 52                    # keep powers of degrees 0 to 51
K = 64                    # number of atanh terms
one = (1, 0)
variable = (0, 1)


def minus(a, b):
    return a[0] - b[0], a[1] - b[1]


def times(q, a):
    return q * a[0], q * a[1]


def center(h, x, p):
    a, b = p
    c = a + b*x
    assert c > 0
    r = h*b/c
    assert abs(r) <= R(1, 4)
    return c, r


@cache
def integral(lo, hi, d, e, logarg):
    # Integrate log(logarg(t))/(d(t)*e(t)). Affine forms are (constant, slope).
    x, h = (lo + hi)/2, (hi - lo)/2
    assert h > 0 and type(h) is R
    d0, a = center(h, x, d)
    e0, b = center(h, x, e)
    l0, c = center(h, x, logarg)
    z = (l0 - 1)/(l0 + 1)
    assert abs(z) <= R(1, 2)
    log0 = sum(2*z**(2*i+1)/(2*i+1) for i in range(K))
    radius0 = 2*abs(z)**(2*K+1)/((2*K+1)*(1-z*z))
    assert abs(log0)+radius0 < 2
    logs = [log0] + [-(-c)**k/k for k in range(1, N)]
    inv = [R(1)]
    for k in range(1, N):
        inv.append((-b)**k - a*inv[-1])
    # Average over [-1,1]. Odd monomials integrate to zero.
    p = sum(sum(logs[j]*inv[k-j] for j in range(k+1))/(k+1)
            for k in range(0, N, 2))
    tail = R((N+1)*(N+2), 4**N)/(1 - R(N+3, 4*(N+1)))
    error = radius0 * R(16, 9) + tail
    prefactor = 2*h/(d0*e0)
    return prefactor*p, prefactor*error


def baseline(cuts):
    bins = [R(t, 1000) for t in cuts]
    a = bins[0]
    # 8 F(5) = 16/5 + (16/5) integral_2^4 log(t-1)/t dt
    binsums = [[R(16, 5), R(0)], [R(0), R(0)], [R(0), R(0)]]

    def add(part, coeff, *args):
        p, r = integral(*args)
        binsums[part][0] += coeff*p
        binsums[part][1] += abs(coeff)*r

    for i in range(4):
        add(0, R(16, 5), 2 + R(i, 2), 2 + R(i+1, 2), variable, one, (-1, 1))
    for i, (lo, hi) in enumerate(zip(bins, bins[1:])):
        assert not lo < R(1, 4) < hi
        d = (R(5, 8), -1) if hi <= R(1, 4) else (1, -R(5, 2))
        assert d[0] + d[1]*hi > 2*a and d[0] + d[1]*lo <= 4*a
        # Negative single-prime term
        add(1, R(-2*(6-i), 7), lo, hi, variable, d, minus(times(8, d), one))
        # Analytic evaluation of the inner pair integral
        for j in range(i+1):
            g = 5 - i - j
            if g <= 0:
                continue
            u0 = bins[j], 0
            u1 = variable if i == j else (bins[j+1], 0)
            assert d[0]+d[1]*lo-bins[j] <= 3*a
            assert d[0]+d[1]*hi-bins[j+1] > a
            for sign, arg in ((1, times(1/bins[j], u1)),
                              (1, times(8, minus(d, u0))),
                              (-1, times(8, minus(d, u1)))):
                add(2, R(sign*2*g, 7), lo, hi, variable, d, arg)
    total, rad = map(sum, zip(*binsums))
    for name, (p, r) in zip(('8 F(5)', 'negative', 'positive', 'B'), binsums + [(total, rad)]):
        print(name, 'in', ((p-r)*10**24//1, -(-(p+r)*10**24//1)), 'x 10^-24')
    assert rad < R(1, 10**24)
    return -(-(total+rad)*10**18//1)


if __name__ == '__main__':
    if not __debug__:
        raise SystemExit('Run without -O.')
    for cuts, published in [((125,155,180,200,250,265,275),3050827128089431120),
                            ((125,155,180,200,250,261,277),3050622048093882176)]:
        print('cuts in thousandths', cuts)
        upper = baseline(cuts)
        print('upward x 10^-18', upper, 'improvement', published-upper)
        assert upper < published
    print('PASS')
