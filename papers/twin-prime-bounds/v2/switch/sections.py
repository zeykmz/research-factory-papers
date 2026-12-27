"""Independent section sum at N=400. Use an integer cap from verify_switch.py."""
import sys
from pathlib import Path
from math import factorial,prod,comb
from collections import Counter
from itertools import combinations
from functools import cache
from fractions import Fraction as F
from bisect import bisect_right
N=400
Q=10**12
cap=int(sys.argv[1])
cuts=[k*N//200 for k in (31,36,40,50,53,55)]
weights=[6-bisect_right(cuts,i) for i in range(N)]
def cells(a,s,n):
    if n==1:
        for i in range(max(a,s-r+1),s):
            yield (i,)
    else:
        for i in range(a,(s-1)//n+1):
            for tail in cells(i,s-i,n-1):yield (i,)+tail
@cache
def prices(lo,hi):
    l,h=F(lo,N),F(hi,N)
    direct=min(1-h,(2+3*l)/5)
    placed=min((1-h)*3/4,(2+3*(l+F(1,5)))/5)
    z=max(F(3,5),direct,placed)
    return -((-2*Q)//max(direct,F(3,5))),int(2*Q*((5*z-3)/(5*z-1))**2/z)
for r in (4,5):
    vol=[sum((-1)**k*comb(r,k)*(j-k)**(r-1) for k in range(j+1)) for j in range(r)]
    hits=plain=combo=0
    for u in cells(N//8,N,r):
        w=[weights[i] for i in u]
        d=sum(w)-7-sum(max(0,t+s-7) for t,s in combinations(w,2))
        if d<=0:continue
        hits+=1
        j=N-sum(u)
        q=cap
        b=0
        for n in range(1,r):
            l=max(0,j+n-r)
            h=min(n,j)
            for sub in combinations(u,n):
                a=sum(sub)
                x,y=prices(a+l,a+h)
                if x<q:q=x
                if y>b:b=y
        den=7*prod(factorial(m) for m in Counter(u).values())*factorial(r-1)*prod(i*r+j for i in u)
        num=d*N*10**6*vol[j]*r**r
        plain+=num*(cap-q)//den
        combo+=num*max(cap-q,b)//den
    line=' '.join(map(str,[r,N,cap,hits,plain,combo]))
    print(line,flush=True)
    if line!=Path('cells400.log').read_text().splitlines()[r-4]:raise ArithmeticError(line)
