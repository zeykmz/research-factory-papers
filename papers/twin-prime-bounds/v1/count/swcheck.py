"""Alternate switched upper sum, exact integer polynomial arithmetic via python-flint."""
from flint import fmpz_poly as Poly
from fractions import Fraction
from math import factorial,prod
from itertools import combinations_with_replacement
from functools import cache
import sys

N = int(sys.argv[1]) if len(sys.argv)>1 else 6000
assert 200<=N<=200000 and N%200==0
Q = 4194304
R = [N*t//200 for t in (25,31,36,40,50,53,55,200)]
W = [6,5,4,3,2,1,0]
G = [Poly([0]*lo+[-(-Q//j) for j in range(lo,hi)]) for lo,hi in zip(R,R[1:])]

@cache
def eulerian(n,k):
    if n==0:return int(k==0)
    if k<0 or k>=n:return 0
    return (k+1)*eulerian(n-1,k)+(n-k)*eulerian(n-1,k-1)

@cache
def powers(v):
    if len(v)==1:return G[v[0]]
    m=len(v)//2
    return powers(v[:m]).mul_low(powers(v[m:]),N)
def sumone(r):
    subtotal=Fraction(0)
    for v in combinations_with_replacement(range(7),r):
        if sum(R[i] for i in v)>=N or sum(R[i+1] for i in v)<=N:continue
        w=[W[i] for i in v]
        correction=max(0,sum(w)-7-sum(max(0,x+y-7) for i,x in enumerate(w) for y in w[i+1:]))
        if correction==0:continue
        A=powers(v)
        counts=prod(factorial(w.count(x)) for x in set(w))
        vol=sum(eulerian(r-1,j)*int(A[N-j-1]) for j in range(r-1))
        subtotal+=Fraction(10*N*correction*vol,21*counts*factorial(r-1)*Q**r)
    return subtotal
if __name__=='__main__':
    total=Fraction(0)
    for r in range(4,8):
        value=sumone(r)
        total+=value
        print(r,float(value),flush=True)
    print(total,float(total))
