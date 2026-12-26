"""Independent adaptive-integral certificate for the fixed Maynard vector.

Usage: python3 direct_integral.py [path/to/weights.json]
Dependencies: Python 3.10+ and python-flint 0.9.0.
All tests compare balls before rounding. Quadrature uses rigorous complex balls.
"""
from collections import Counter, defaultdict
from functools import cache
from hashlib import sha256
from itertools import permutations, product
from math import comb, factorial, prod
from pathlib import Path
import json
import sys
from flint import arb, acb, acb_poly, ctx

ctx.prec = 296
B = -arb(259) / 1000
GAMMA = arb.const_euler()
DIGEST = '3a8103bace1a646836de85551af21f4e48ebd5f9d8954b5a55c7ebaf5e8eb4e4'

def require(truth, message):
    if not truth:
        raise ArithmeticError(message)

def load(path):
    raw = path.read_bytes()
    require(sha256(raw).hexdigest() == DIGEST, 'Unexpected witness digest')
    rows = json.loads(raw)
    basis = {}
    for i, powers, v in rows:
        require(all(type(a) is int for a in [i, *powers, v]), 'Expected integers')
        require(i >= 0 and all(d > 8 for d in powers), 'Exponent outside range')
        key = i, tuple(sorted(powers))
        require(key not in basis, 'Repeated basis vector')
        basis[key] = v
    require(len(basis) == 571, 'Wrong dimension')
    return basis

@cache
def ga(t):
    return (arb(t)/8).gamma()

@cache
def psi(t):
    return (arb(t)/8 + 1).digamma()

@cache
def trigamma(t):
    return arb(2).zeta(arb(t)/8 + 1)

@cache
def cycles(n):
    out = []
    for perm in permutations(range(n)):
        rest = set(range(n))
        c = []
        while rest:
            j = min(rest)
            block = []
            while j in rest:
                rest.remove(j)
                block.append(j)
                j = perm[j]
            c.append(tuple(block))
        out.append((tuple(c), prod(factorial(len(a)-1) for a in c)))
    require(len(out) == factorial(n), 'Missing permutations')
    return out

@cache
def marked(r):
    """Cycle-index calculation. All entries of r are eighths."""
    c = defaultdict(arb)
    for blocks, multiplicity in cycles(len(r)):
        z = arb(1)/multiplicity
        for block in blocks:
            z *= ga(sum(r[j] for j in block)-8)
        c[sum(r) - 8*len(blocks)] += z
    return dict(c)

def regular_part(Q):
    """Coefficient array of TQ-Q log X, using binomial multiplicities."""
    R = defaultdict(arb)
    for (i, r), v in Q.items():
        R[i, r] -= v*(psi(i) + GAMMA)
        counts = sorted(Counter(r).items())
        for picked in product(*(range(m+1) for d, m in counts)):
            if not any(picked):
                continue
            t = tuple(d for (d, m), j in zip(counts, picked)
                      for _ in range(m-j))
            a = sum(r)-sum(t)
            mult = prod(comb(m, j) for (d, m), j in zip(counts, picked))
            # B(a/8,i/8+1) written using Gamma(1+a/8)
            R[i+a, t] += v*mult*ga(a+8)*ga(i+8)*8/(a*ga(i+a+8))
    return R

def combine(Q):
    """Construct D, N and the second-order coefficients in z=s^(-1/8)."""
    R = regular_part(Q)
    # Full ordered products. Exact integer multiplication for Q^2.
    sq = defaultdict(int)
    qr = defaultdict(arb)
    for (i, r), v in Q.items():
        for (j, t), u in Q.items():
            sq[i+j, tuple(sorted(r+t))] += v*u
        for (j, t), u in R.items():
            qr[i+j, tuple(sorted(r+t))] += v*u
    rr = defaultdict(arb)
    for (i, r), v in R.items():
        for (j, t), u in R.items():
            rr[i+j, tuple(sorted(r+t))] += v*u
    d, n, c0, c1 = (defaultdict(arb) for _ in range(4))
    for m, r in sorted(qr.keys() | sq.keys() | rr.keys()):
        a = arb(sq[m,r])
        b = 2*qr[m,r] + (2*psi(m)-B)*a
        p = psi(m)-B
        reg = rr[m,r] + 2*p*qr[m,r] + (p*p+trigamma(m))*a
        log = -2*(qr[m,r]+p*a)
        for ell, coeff in marked(r).items():
            w = ga(m+8)*coeff/10**64
            d[m+ell] += a*w
            n[m+ell] += b*w
            c0[m+ell] += reg*w
            c1[m+ell] += log*w
    order = max(d.keys() | n.keys()) + 1
    D = [d[j] for j in range(order)]
    N = [n[j] for j in range(order)]
    return D, N, [c0[j] for j in range(order)], [c1[j] for j in range(order)]

def contour(constant, logarithm, square=None):
    """Use conjugation and validated adaptive complex integration on [0,192]."""
    square = square or [arb(0)]
    A, R, T = map(acb_poly, (constant, logarithm, square))
    def integrand(t, analytic):
        s = 3 + acb(0,1)*t
        z = s.log(analytic=analytic)
        if not z.is_finite():
            return acb('nan')
        x = (-z/8).exp()
        return ((s*(z+B+GAMMA))-z).exp()*(A(x)+z*(R(x)+z*T(x)))
    # Scale the requested ABS error independently of the imaginary part.
    val = acb.integral(integrand, 0, 192, abs_tol=arb('1e-58'),
                       rel_tol=arb(2)**(-245), eval_limit=50000)
    require(val.is_finite(), 'Integrator did not enclose a finite result')
    norm = sum(abs(u) for u in constant+logarithm+square)
    tail = norm*arb(6-288).exp()*195**5/arb.pi()
    require(tail < arb('1e-72'), 'Tail estimate larger than expected')
    return val.real/arb.pi()+arb(0,tail.upper())

def run(path):
    basis = load(path)
    # A collision check. Three labelled marks at power 2.
    c = marked((16,16,16))
    require(set(c) == {24,32,40}, 'Cycle-index degree failed')
    for j,v in [(24,1), (32,6), (40,24)]:
        require(c[j].contains(v), 'Cycle-index multiplicity failed')
    d,n,c0,c1 = combine(basis)
    D = contour(d, [arb(0)])
    N = contour(n, [-2*x for x in d])
    require(D > 0, 'Nonpositive denominator')
    E = contour(c0, c1, d)
    ratio = N/D
    m = N + D*260853545/1000000000
    for key,v in [('D',D), ('N',N), ('N/D',ratio), ('N+0.260853545D',m), ('E',E), ('E/D',E/D)]:
        print(key, v.str(38), flush=True)
    require(arb(8219552656)/10**10 < E/D < arb(8219552657)/10**10,
            'Second-order coefficient outside bracket')
    require(m > 0, 'Target not certified')
    require(-arb(2608535450)/10**10 < ratio < -arb(2608535449)/10**10,
            'Ratio outside reported bracket')
    print('PASS: direct adaptive enclosure with certified analytic tails')

if __name__ == '__main__':
    p = Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).with_name("weights.json")
    run(p)
