from fractions import Fraction
import math,sys
from pathlib import Path
A=[(int(float(x)),Fraction(float(y)/7).limit_denominator(100000)) for x,y in [line.split() for line in open('ww'+sys.argv[1]+'.txt')]]
d=math.lcm(*(f.denominator for i,f in A))
if d>100000:d=100000
assert all(a>=b for (_,a),(_,b) in zip(A,A[1:]))
print(d)
for i,w in A:
    if i==1000 or not w and i<1000 and any(not v for j,v in A if j<i):continue
    print(i,round(w*d))
print(1000,0)
