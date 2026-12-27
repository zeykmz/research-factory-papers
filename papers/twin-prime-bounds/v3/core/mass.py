"""Integer upper enclosure of the switched sum using reciprocal chords.
Requires python-flint. All bounds until the final display are exact.
"""
from flint import fmpz_poly as Poly
from fractions import Fraction
from math import factorial, prod
from itertools import combinations_with_replacement
from functools import cache
import sys

N = int(sys.argv[1]) if len(sys.argv)>1 else 6000
assert N in (1000,2000,4000,6000)
Q=2**40
R=[N*t//1000 for t in [125, 155, 180, 200, 250, 261, 277, 1000]]
W=[6, 5, 4, 3, 2, 1, 0]
DEN=7
K=R[0]

def make_bin(lo,hi):
    constant = [0]*lo
    slope = [0]*lo
    for k in range(lo,hi):
        c = (Q+k-1)//k
        y = Q//(k+1)
        constant.append(c)
        slope.append(c*y)
    return Poly(constant), Poly(slope)
bins=[make_bin(lo,hi) for lo,hi in zip(R,R[1:])]

@cache
def eulerian(n,k):
    if n==0:return int(k==0)
    if k<0 or k>=n:return 0
    return (k+1)*eulerian(n-1,k)+(n-k)*eulerian(n-1,k-1)

@cache
def powers(v):
    if len(v)==1:return bins[v[0]]
    m=len(v)//2
    A,B=powers(v[:m])
    C,D=powers(v[m:])
    return A.mul_low(C,N), A.mul_low(D,N)+B.mul_low(C,N)

def sumone(r):
    subtotal=Fraction(0)
    profiles=0
    for v in combinations_with_replacement(range(len(W)),r):
        if sum(R[i] for i in v)>=N or sum(R[i+1] for i in v)<=N:continue
        w=[W[i] for i in v]
        correction=max(0,sum(w)-DEN-sum(max(0,x+y-DEN) for i,x in enumerate(w) for y in w[i+1:]))
        if correction==0:continue
        assert r in (4,5)
        profiles+=1
        A,B=powers(v)
        counts=prod(factorial(v.count(x)) for x in set(v))
        vol=Fraction(0)
        for d in range(1,r):
            c,z=int(A[N-d]),int(B[N-d])
            term=c*(1+Fraction(d*d,2*K*K))-Fraction(d*z,r*Q)
            assert term>=0
            vol+=eulerian(r-1,d-1)*term
        subtotal+=Fraction(N*correction,DEN*counts*factorial(r-1)*Q**r)*vol
    return profiles,subtotal

if __name__=='__main__':
    for i,x in enumerate(W[:-1]):
        for j,y in enumerate(W[:i+1]):
            if x+y<=DEN:continue
            t,u=R[i+1],R[j+1]
            assert 2*(t+2*u)<=min(N+t,2*N-3*t)
            assert 8*(t+u+K)<min(5*N,8*N-12*t)
            assert 100*(t+u)<=43*N
    total=Fraction(0)
    for r in range(3,8):
        profiles,value=sumone(r)
        total+=value
        print(r,profiles,float(value),flush=True)
    print('Mass <=',total)
    print('Upward rounded numerator at denominator 10^12:',-(-total.numerator*10**12//total.denominator))
