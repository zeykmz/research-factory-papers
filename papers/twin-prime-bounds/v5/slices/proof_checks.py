"""Rational checks of slice volumes, first moments and arithmetic ceilings."""
from fractions import Fraction
from math import comb, factorial
from pathlib import Path
import re
s=Path(__file__).with_name('slices.cpp').read_text()
for m in (6,7):
    A=[]; R=[]
    # Compute both volume and first moment of the cumulative sum up to x.
    def section(x):
        volume=moment=0
        for j in range(x):
            b=(-1)**j*comb(m,j)*(x-j)**m
            volume+=b
            moment+=b*(m*x+j)
        return volume, moment
    for k in range(m):
        left,right=section(k),section(k+1)
        volume,first=(b-a for a,b in zip(left,right))
        assert first==m*(k+1)*volume
        A.append(volume)
        R.append((1000*(m*(m+1)*volume-first))//((m+1)*volume))
    assert sum(A)==factorial(m)
    for name,vals in [('A',A),('R',R)]:
        g=re.search(name+str(m)+r'\[\]=\{([0-9,]+)\}',s)
        assert list(map(int,g.group(1).split(',')))==vals
    rho=Fraction(m,5*(m+1))
    assert (1-rho)**(-m)<4
    print(m,'volume and centroid coefficients',A,R)
Q=10**13; P=10**5; Z=2**60
assert 3*Z*max(432**6,324**7)<2**127
assert 80*Z*10**18<2**127
assert 2*P*Q*4*5 < 10**18*7*6
assert 4*10**9*1000*1020<2**63
assert 4*P*(2*P*Q//6)*2*12000<2**127
print('all arithmetic checks passed')
