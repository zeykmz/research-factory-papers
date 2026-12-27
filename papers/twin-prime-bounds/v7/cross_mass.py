"""Cross-check the mass using interpolation of ordinary polynomial products.
No imports from mass.py. Run with Python 3.11 and python-flint.
"""
from flint import fmpz_poly
from fractions import Fraction as F
from math import factorial as fac, comb, prod
from itertools import combinations
from collections import Counter
from pathlib import Path
from functools import lru_cache
n=6000
q=1<<40
file=Path(__file__).with_name('weights.txt')
den,*flat=map(int,file.read_text().split())
first=[6*t for t in flat[::2]]
weights=flat[1:-1:2]
assert first[-1]==n and len(first)==len(weights)+1
answer=F(0)
for r in range(3,8):
    active=[]
    # Upper-endpoint tests must include widths already consumed.
    def recurse(length,end,lo,hi):
        if not length:
            if lo<n<hi:yield ()
            return
        for last in range(end,-1,-1):
            if hi+length*first[last+1]<=n: break
            if lo+first[last]+(length-1)*first[0]>=n:continue
            for part in recurse(length-1,last,lo+first[last],hi+first[last+1]):
                yield part+(last,)
    for labels in recurse(r,len(weights)-1,0,0):
        if not sum(first[i] for i in labels)<n<sum(first[i+1] for i in labels):continue
        v=[weights[i] for i in labels]
        deficit=sum(v)-den-sum(max(0,a+b-den) for a,b in combinations(v,2))
        if deficit>0:active.append((labels,deficit))
    print(r,len(active),flush=True)
    if not active:continue
    assert r in (4,5)
    largest=max(n-1-sum(first[i] for i in row) for row,d in active)
    totals=[[] for j in range(r)]
    for z in range(r+1):
        # Evaluate prod(c_i*(1+z*y_i)) as an ordinary polynomial in the index variable.
        # Indices start at the left end of the bin, unlike the original tally.
        bins=[fmpz_poly([(-(-q//k))*(1+z*(q//(k+1))) for k in range(lo,min(hi,lo+largest+1))])
              for lo,hi in zip(first,first[1:])]
        @lru_cache(None)
        def multiply(labels):
            if len(labels)==1:return bins[labels[0]]
            return (multiply(labels[:-1])*bins[labels[-1]]).truncate(largest+1)
        parts=[0]*r
        for labels,d in active:
            a=multiply.__wrapped__(labels)
            offs=n-sum(first[i] for i in labels)
            mult=fac(r)//prod(fac(c) for c in Counter(labels).values())
            for j in range(1,r):
                if offs>=j:parts[j]+=int(a[offs-j])*d*mult
        for j in range(1,r):totals[j].append(parts[j])
        multiply.cache_clear()
    for j in range(1,r):
        # Newton forward interpolation at zero, derivative of binomial(z,m).
        vals=totals[j]
        const=vals[0]
        derivative=F(0)
        for m in range(1,r+1):
            vals=[b-a for a,b in zip(vals,vals[1:])]
            derivative+=F((-1)**(m-1)*vals[0],m)
        assert derivative.denominator==1
        volume=sum((-1)**k*comb(r,k)*(j-k)**(r-1) for k in range(j))
        adjustment=const*(1+F(j*j,2*750**2))-F(j,r*q)*derivative
        answer+=adjustment*F(n*volume,den*fac(r)*fac(r-1)*q**r)
print('Mass <=',answer)
if answer!=F(Path(__file__).with_name('mass.txt').read_text().splitlines()[5].split()[-1]):
    raise ArithmeticError('independent polynomial check')
