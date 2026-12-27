"""Exact size checks and nonnegative totals for all supplied moment grids."""
import sys
from fractions import Fraction as F
from pathlib import Path
from math import factorial

if not __debug__:
    raise SystemExit('Assertions required')
bits = []
for d,n in enumerate([6400,3000,1600,1000],4):
    h=n//4
    j=2*d*h
    r=3*n//25
    x=100000*n*4*10**13*r*(j+d*d)
    y=14*factorial(d)*h**(d+2)*j
    bits.append((x.bit_length(),y.bit_length()))
    assert x<2**127 and y<2**127
assert bits==[(98,86),(95,91),(93,95),(91,100)]
assert F(100,7)*F(16,9)*F(224,1000)**2*F(18,10)<F(23,10)
for path in map(Path,sys.argv[1:]):
    *cells,last=[tuple(map(int,s.split())) for s in path.read_text().splitlines()]
    assert all(0<=j<=i<50 and 0<v<23*10**17 for i,j,v in cells)
    keys=[(i,j) for i,j,v in cells]
    assert keys==sorted(set(keys))
    d,n,cut,total=last
    assert d in (4,5,6,7) and n%200==0 and cut==n//50
    assert sum(v for i,j,v in cells)==total<2**63
    print(path.name,d,n,len(keys),total)
