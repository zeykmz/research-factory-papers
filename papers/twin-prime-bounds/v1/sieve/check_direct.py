"""Direct lower sum for a seven-weight switch, using no external tables.
An independent enumeration using sum constraints and integer products.
"""
import sys
from math import factorial, prod, comb
from pathlib import Path
from collections import Counter
from itertools import combinations
from bisect import bisect_right

def verify(r, N):
    cuts=[b*N//200 for b in (31,36,40,50,53,55)]
    def weight(i): return 6-bisect_right(cuts,i)
    def cells(a,rest,n):
        if n==1:
            for i in range(max(a,rest-r+1),rest):
                yield (i,)
        else:
            for i in range(a,(rest-1)//n+1):
                for tail in cells(i,rest-i,n-1):
                    yield (i,)+tail
    hit=0
    gain=0
    volumes={j:sum((-1)**k*comb(r,k)*(j-k)**(r-1) for k in range(j+1)) for j in range(1,r)}
    for v in cells(N//8,N,r):
        w=list(map(weight,v))
        loss=sum(w)-7-sum(max(i+j-7,0) for i,j in combinations(w,2))
        if loss<=0: continue
        hit+=1
        j=N-sum(v)
        level=3*N
        for n in range(1,r):
            for T in combinations(v,n):
                lo=max(sum(T),N-(sum(v)-sum(T)+r-n))
                hi=min(sum(T)+n,N-(sum(v)-sum(T)))
                level=max(level,min(2*N+3*lo,5*(N-hi)))
        denom=prod(factorial(m) for m in Counter(v).values())*factorial(r-1)*7
        x=prod(r*k+j for k in v)*denom
        gain+=10**19*(level-3*N)*r**r*N*loss*volumes[j]//(3*level*x)
    return hit,gain
if __name__=='__main__':
    N=int(sys.argv[1]) if len(sys.argv)>1 else 400
    if N not in (400,1000):raise ValueError('Choose 400 or 1000')
    rows=Path(__file__).with_name(f'box{N}.txt').read_text().splitlines()
    for r in (4,5):
        hits,gain=verify(r,N)
        if list(map(int,rows[r-4].split()[:4]))!=[r,N,hits,gain]:raise ArithmeticError(r)
        print('independent sums agree',r,N,hits,gain,flush=True)
