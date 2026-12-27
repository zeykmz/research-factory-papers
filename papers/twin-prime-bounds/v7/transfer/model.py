"""Exact finite stress test for the signed split sieve. Only the standard library."""
from fractions import Fraction
from itertools import combinations_with_replacement
from math import prod


def zeta(values):
    """Divisor sum over all subsets of each mask."""
    out = list(values)
    step = 1
    while step < len(out):
        for start in range(0, len(out), 2 * step):
            for i in range(start, start + step):
                out[i + step] += out[i]
        step *= 2
    return out


def mass(c, ps):
    """Use two different formulas for the independent expectation."""
    den = prod(p - 1 for p in ps)
    counts = [prod(p - 2 for i, p in enumerate(ps) if not m >> i & 1)
              for m in range(len(c))]
    assert sum(counts) == den
    a = sum(cc * prod(p - 1 for i, p in enumerate(ps) if not m >> i & 1)
            for m, cc in enumerate(c))
    assert a == sum(n * t for n, t in zip(counts, zeta(c)))
    return Fraction(a, den)


def mu(m):
    return (-1) ** m.bit_count()


def small(ps, sizes, L):
    assert L % 2 == 0 and sum(sizes) == len(ps)
    lo, hi = [], []
    for m in range(1 << len(ps)):
        diff = [((m >> sum(sizes[:i])) & ((1 << size) - 1)).bit_count() - L - 2 * i
                for i, size in enumerate(sizes)]
        excess = sum(max(0, t) for t in diff)
        lo.append(mu(m) if excess <= 1 else 0)
        hi.append(mu(m) if excess == 0 else 0)
    return lo, hi


def large(ws, d, upper):
    """Flat cubic support with strictly descending abstract integer lengths."""
    out = []
    for m in range(1 << len(ws)):
        previous, ok, check = 0, True, upper
        for i, t in enumerate(ws):
            if (m >> i) & 1:
                if check and previous + 3 * t > d:
                    ok = False
                    break
                assert previous + 2 * t <= d
                previous += t
                check = not check
        out.append(mu(m) if ok else 0)
    return out


def recurse(ws, d, upper):
    """Rebuild the coefficient array independently by least-divisor recursion."""
    out = [1] + [0] * ((1 << len(ws)) - 1)
    for i, t in enumerate(ws):
        if not upper or 3 * t <= d:
            sub = recurse(ws[i + 1:], d - t, not upper)
            for mask, value in enumerate(sub):
                out[(1 << i) | (mask << (i + 1))] -= value
    return out


def check(lo, hi):
    assert len(lo) == len(hi)
    for m, (a, b) in enumerate(zip(zeta(lo), zeta(hi))):
        assert a <= int(m == 0) <= b
        assert lo[m] in (0, mu(m)) and hi[m] in (0, mu(m))


def main():
    if not __debug__:
        raise RuntimeError("Assertions must be enabled")
    tiny = (3, 5, 7, 11, 13, 17, 19)
    further = (37, 31, 29, 23)
    small_cases = [small(tiny, sizes, L) for sizes, L in
                   [((3, 4), 0), ((1, 3, 3), 0), ((2, 5), 0), ((3, 4), 2)]]
    moments = []
    for sl, su in small_cases:
        check(sl, su)
        moments.append((mass(sl, tiny), mass(su, tiny)))
    n = joint = events = 0
    # Includes all equalities with d/3, all mixed support signs and d >= 2*y.
    for ts in combinations_with_replacement(range(1, 8), 4):
        if len(set(ts)) != 4:
            continue
        ws = tuple(reversed(ts))
        for d in range(ws[0], 3 * sum(ws) + 1):
            u = large(ws, d, True)
            assert u == recurse(ws, d, True)
            n += 1
            assert all(x >= int(m == 0) for m, x in enumerate(zeta(u)))
            if d < 2 * ws[0]:
                continue
            l = large(ws, d, False)
            assert l == recurse(ws, d, False)
            check(l, u)
            # Test all pairs of abstract hit sets without any probabilistic assumption.
            for sl, su in small_cases:
                jl = [b * v + (a - b) * w for v, w in zip(l, u)
                      for a, b in zip(sl, su)]
                ju = [b * w for w in u for b in su]
                check(jl, ju)
                joint += 1
                events += len(jl)
            if ws == (7, 5, 3, 1):
                el, eu = mass(l, further), mass(u, further)
                for (sl, su), (esl, esu) in zip(small_cases, moments):
                    jl = [b * v + (a - b) * w for v, w in zip(l, u)
                          for a, b in zip(sl, su)]
                    ju = [b * w for w in u for b in su]
                    assert mass(jl, tiny + further) == esu * el + (esl - esu) * eu
                    assert mass(ju, tiny + further) == esu * eu
    print(f"large levels {n}, split cases {joint}, incidence checks {events}")


if __name__ == "__main__":
    main()
