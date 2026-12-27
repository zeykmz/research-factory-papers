"""Independent test of the negative triple payment on all outer weight profiles.
Run with Python 3.10+ profile_check.py /path/to/v9. Uses only the standard library.
"""
import sys
from collections import Counter, defaultdict
from itertools import combinations
from fractions import Fraction
from math import prod, factorial
from pathlib import Path

if not __debug__:
    raise RuntimeError("enable Python assertions")
base = Path(sys.argv[1])
d,*raw=map(int,(base/'weights.txt').read_text().split())
left=raw[::2]
W=raw[1:-2:2]
assert d==100000 and left[:5]==[120,125,130,135,140] and left[-1]==1000
assert len(W)+1==len(left) and all(i<j for i,j in zip(left,left[1:]))
alpha={}
for line in (base/'triple'/'coefficients.txt').read_text().splitlines():
    x,y,z,b=map(int,line.split())
    assert 0<=z<=y<=x<4 and b>=0 and (z,y,x) not in alpha
    alpha[z,y,x]=b

def intersecting(size, prefix=(), lo=0, hi=0):
    # Keep precisely those profiles containing >=3 small factors whose closures
    # intersect the section sum=1. Faces of zero volume are harmless inclusions.
    if len(prefix)==size:
        if lo<=1000<=hi:
            yield prefix
        return
    for i in range(prefix[-1] if prefix else 0, 4 if len(prefix)<3 else len(W)):
        if lo + (size-len(prefix))*left[i]>1000:
            return
        yield from intersecting(size,prefix+(i,),lo+left[i],hi+left[i+1])

summary=Counter()
min_slack={}
excess=defaultdict(int)
slice_mass=defaultdict(Fraction)
slice_count=Counter()
for r in range(3,9):
    for v in intersecting(r):
        small=tuple(i for i in v if i<4)
        m=len(small)
        summary[r,m]+=1
        payment=sum(alpha.get(t,0) for t in combinations(small,3))
        R=d-sum(W[i] for i in v)+sum(max(0,W[i]+W[j]-d) for i,j in combinations(v,2))
        # Retain the old deficit wherever present.
        margin=max(0,R)-payment
        min_slack[r,m]=min(min_slack.get((r,m),margin),margin)
        if margin<0:
            assert (r,m)==(7,6) or r==8
            if r==7:
                excess[small]=max(excess[small],-margin)
            # Inclusion-exclusion on shifted nonnegative simplices. Integer
            # volume multiplied by (r-1)! in units of 1/1000.
            h=1000-sum(left[i] for i in v)
            widths=[left[i+1]-left[i] for i in v]
            vol=sum((-1)**k*max(0,h-sum(z))**(r-1)
                    for k in range(r+1) for z in combinations(widths,k))
            assert vol>=0
            if vol:
                mult=prod(factorial(t) for t in Counter(v).values())
                denominator=d*factorial(r-1)*mult*prod(left[i] for i in v)
                slice_mass[r]+=Fraction((-margin)*vol*1000,denominator)
                slice_count[r]+=1
print('length, small, profiles, minimum margin (x 10^-5)')
for key in sorted(summary):
    print(*key,summary[key],min_slack[key])

# Use the section density upper bound on each small box, dropping exterior
# restrictions after charging only the worst exterior bin for that box.
m7=Fraction(0)
for v,cost in excess.items():
    last=1000-sum(left[i+1] for i in v)
    mult=prod(factorial(t) for t in Counter(v).values())
    m7+=Fraction(cost*1000*5**6,d*mult*last*prod(left[i] for i in v))
m8=Fraction(56*max(alpha.values())*1000*40**7,d*120**8*factorial(7)*factorial(8))
print(len(excess),'small profiles with excess')
print('7-label upper mass',m7)
print('8-label upper mass',m8)
print('combined charge rounded up at 10^18',-(-(m7+m8)*Fraction(10,3)*10**18//1))

assert slice_mass[7]<=m7 and slice_mass[8]<=m8
for r in (7,8):
    print(r, 'labels, positive excess slices',slice_count[r],'upper mass',slice_mass[r])
print('slice charge rounded up at 10^18',-(-sum(slice_mass.values())*Fraction(10,3)*10**18//1))
