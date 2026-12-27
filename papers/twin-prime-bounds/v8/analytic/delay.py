"""Exact enclosure of the signed correction B-B* at the .120 sieve cutoff."""
from fractions import Fraction as F
from math import comb, factorial, lcm
from pathlib import Path
from sys import argv

A = F(3, 25)
R = 96
D = 20
H = F(D, R)
assert F(5, 8)/A - 5 == H and F(5, 1000)*R == 4*A


def clip(poly, p, q, v):
    """Intersect a counterclockwise polygon with p X + q Y <= v."""
    out = []
    for (x,y), (X,Y) in zip(poly, poly[1:]+poly[:1]):
        a, b = p*x+q*y-v, p*X+q*Y-v
        if a <= 0:
            out.append((x,y))
        if a*b < 0:
            u, w = x*b-X*a, y*b-Y*a
            assert u % (b-a) == w % (b-a) == 0
            out.append((u//(b-a),w//(b-a)))
    return out


def add_moments(P, poly, weight, n):
    """Add weighted polynomial moments, stripped of i!j!/(i+j+2)!."""
    for (x,y), (u,v) in zip(poly,poly[1:]+poly[:1]):
        c = weight*(x*v-y*u)
        if c == 0:
            continue
        row = [1]
        P[0][0] += c
        for k in range(1, n+1):
            prev = [0]+row+[0]
            row = [x*prev[i]+y*prev[i+1]+comb(k,i)*u**i*v**(k-i)
                   for i in range(k+1)]
            for i,h in enumerate(row):
                P[i][k-i] += c*h


def coefficients(n):
    """c_j for f(2+z), followed by d_k for its integral divided by 3+z."""
    c = d = F(0)
    ds = [d,d]
    for k in range(2, n+1):
        c = F(1,k-1)+c/2
        d = (c/k+d)/3
        ds.append(d)
    assert ds[2] == F(1,6) and all(0 <= d <= 1 for d in ds)
    common = lcm(*(d.denominator for d in ds))
    return common, [int(d*common)*(-1)**k for k,d in enumerate(ds)]


def polynomial(n, p, q, ds):
    """Coefficients of total expansion orders 2,...,n, scaled by common * R**n."""
    result = [[0]*(n+1) for _ in range(n+1)]
    for k in range(2,n+1):
        e, f = (k+2 if p==4 else 1), (k+2 if q==4 else 1)
        powers = [(i,j,comb(k,i)*comb(k-i,j)*D**(k-i-j)*(-p)**i*(-q)**j)
                  for i in range(k+1) for j in range(k+1-i)]
        for r in range(n-k+1):
            u = ds[k]*(-1)**r*comb(e+r-1,r)
            for s in range(n-k-r+1):
                v = u*(-1)**s*comb(f+s-1,s)*R**(n-k-r-s)
                for i,j,c in powers:
                    result[i+r][j+s] += c*v
    return result


def bound(file, n=40):
    den,*raw = map(int,Path(file).read_text().split())
    assert raw[:10:2] == [120,125,130,135,140] and raw[10]==145
    assert den > 0
    w = raw[1:10:2]
    assert all(den < 2*b <= 2*den for b in w)
    mult, ds = coefficients(n)
    total = F(0)
    for p,q in ((1,1),(1,4),(4,1)):
        values = polynomial(n,p,q,ds)
        sums = [[0]*(n+1) for _ in range(n+1)]
        for i in range(5):
            for j in range(i+1):
                x,y = 4*i,4*j
                poly = [(x,y),(x+4,y),(x+4,y+4),(x,y+4)]
                poly = clip(clip(poly,-1,1,0),p,q,D)
                weight = (w[i]+w[j]-den if (p,q)==(1,1) else
                          -w[i] if (p,q)==(1,4) else den-w[j])
                add_moments(sums,poly,weight,n)
        part = sum(F(values[i][j]*sums[i][j]*factorial(i)*factorial(j),
                     factorial(i+j+2)) for i in range(n+1) for j in range(n+1-i))
        part /= A*R**(n+2)*mult*den
        total += part
        print('polynomial',p,q,'floor x 10^24',int(part*10**24//1))
    err = (3*H**2/(4*A))*H**(n+1)*(n+2-(n+1)*H)/(1-H)**2
    return total-err,total+err


def report(file,n):
    lo,hi = bound(file,n)
    print('order',n)
    for power in (24,18):
        scale=10**power
        print('signed interval x 10^'+str(power),lo*scale//1,-(-hi*scale//1))
    if n>=40:
        assert (hi-lo)*10**22<1
    return lo,hi


if __name__=='__main__':
    if not __debug__:
        raise RuntimeError('Enable assertions.')
    folder = Path(__file__).resolve().parent
    file = argv[1] if len(argv)>1 else (folder if (folder/'weights.txt').exists() else folder.parent)/'weights.txt'
    n = int(argv[2]) if len(argv)>2 else 40
    assert n>=2
    report(file,n)
