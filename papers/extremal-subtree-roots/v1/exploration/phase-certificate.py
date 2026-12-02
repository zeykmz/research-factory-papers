"""Rational scalar inequalities for the odd-order proof. No graph inputs."""

from fractions import Fraction as Q
from math import isqrt


def cutoff(m):
    """Round the two radicals downward, using cos(pi/m) > 1-(22/7m)^2/2."""
    scale = 100_000
    lo, hi = scale, 2 * scale
    while hi - lo > 1:
        mid = (hi + lo) // 2
        if mid**m <= m * scale**m:
            lo = mid
        else:
            hi = mid
    a = Q(lo, scale)
    c = 1 - Q(22, 7 * m)**2 / 2
    square = (1 + a*a + 2*a*c) * scale**2
    return Q(isqrt(square.numerator // square.denominator), scale)


def certify(m):
    r = cutoff(m)
    s = r - 1
    assert s > 1
    branches = []
    if m >= 26:
        assert r*s**(m-1) > m-1 + s + s**(m-2)
        return r, ["scalar edge bound at side order 2"]

    c = s**(m-2) + m-2
    assert (r*s**(m-2))**2 > 2*(1 + c*c/(r*r-2))
    branches.append("2-vertex cut")
    if m >= 12:
        assert r*s**(m-1) > m-1 + s*s + s**(m-3)
        return r, branches + ["scalar edge bound at side order 3"]

    if m == 4:
        return r, branches
    if m == 6:
        assert r*r > 2/s + 5/s**4
        branches.append("two rooted cherries")
    else:
        q3 = (r*s*s-1)/s**3
        assert s**m*q3**2 > m-2 + s*s + s**(m-4)
        branches.append("two nonleaf branches")

    b = {6: Q(4, 3), 8: Q(9, 7), 10: Q(5, 4)}[m]
    d = m-1
    near_gap = r - d/s**d
    slope = sum(s**(-k) for k in range(3, m-2))
    assert s < b and near_gap > 0 and 2*b*b+2-r*r > 0
    assert near_gap**2 > (2*b*b+2-r*r)*slope**2
    assert r > d/b**d + b**(-2) + b**(-(d-2))
    return r, branches + ["all double stars with at least two leaves per side"]


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("run with assertions enabled")
    for order_minus_one in range(4, 64, 2):
        radius, tests = certify(order_minus_one)
        print(f"n={order_minus_one+1}  r={radius}  {', '.join(tests)}")
