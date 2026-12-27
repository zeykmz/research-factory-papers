"""Direct mask checks on tied runs at every new depth."""
from itertools import combinations, product
from pathlib import Path

if not __debug__:
    raise RuntimeError('Enable assertions')
n=600
w=[]
cur=100000
for line in (Path(__file__).resolve().parent.parent/'side'/'weights.txt').read_text().splitlines()[1:]:
    k,h=map(int,line.split())
    w.extend([cur]*(k-len(w)))
    cur=h

def T(s):
    return min(4*(n+s),8*n-12*s)

def base(i,j,k):
    candidates=[T(i),T(i+j),T(i+j+k),min(5*n-3*k,8*n-16*j)]
    for p,q in ((i,j),(j,i)):
        if T(p+k)>8*(p+k+2*q): candidates.append(T(p+k))
    return max(candidates)

def fits(A,other):
    return all(T(A)>8*(A+sum(other[:m])+2*x) for m,x in enumerate(other))

def level(h,y):
    for size in range(1,len(y)):
        for prior in combinations(range(len(y)-1),size):
            if len(y)==4 and prior in ((2,),(0,1,2)):continue
            a=y[-1]+sum(y[i] for i in prior)
            if T(a)>h and fits(a,[x for i,x in enumerate(y[:-1]) if i not in prior]):
                h=T(a)
    return h

def example(d):
    m=d-3
    for i in range(n//5,n//4):
        for j in range(9*n//50,39*n//200):
            if w[1000*i//n]+w[1000*j//n]<=100000:continue
            for k in range(3,3*n//25):
                x=[i,j]+[k]*m
                sn=sum(x)
                high=[a+1 for a in x]
                L=max(T(i+1),min(8*n-16*(j+1),5*n-3*(k+1)))
                if any(8*(sum(high[:q])+3*high[q])>=L for q in range(2,d-1,2)): continue
                B=0 if i+k+4*j>=n or 5*(i+k)+4*j>=2*n else 8*n-12*(i+k)
                U=[max(T(i+a),min(8*n-16*j,5*n-3*k),B-12*a) for a in (0,1)]
                for r in range(2,min(k,n//50 if d<8 else k)):
                    if U[0]>=8*(sn+13*r):continue
                    if not fits(i+r+2,high[1:]):continue
                    gap=min(4*(n+i+r)-U[0],8*n-12*(i+r+2)-U[1])
                    if d%2:gap=min(gap,T(i+r+2)-8*(sum(high)+3*(r+1)))
                    if gap>0:return x,r,L,U,gap
    raise AssertionError(d)

for d in range(4,12):
    x,r,L,U,gap=example(d)
    corners=0
    low=10**9
    # Every ordered vertex uses a single cut in the tied run.
    for i,j,u,end in product((0,1),(0,1),range(d-2),(0,1)):
        y=[x[0]+i,x[1]+j]+[x[2]+1]*u+[x[2]]*(d-3-u)
        z=r+end
        h=base(*y[:3])
        assert h-8*y[0]>=L-8*(x[0]+1)
        for q in range(3,d):
            if q>3:h=level(h,y[:q])
            assert h<=U[i]
            if q%2:assert h>8*(sum(y[:q])+2*y[q-1])
            else:assert h>8*(sum(y[:q])+y[q-1])
        assert h-8*sum(y)<=U[0]-8*sum(x)
        assert fits(y[0]+z,y[1:])
        active=T(y[0]+z)
        start=max(h,8*(sum(y)+3*z)) if d%2 else h
        assert active-start>=gap>0
        assert active<=level(h,y+[z])
        low=min(low,active-start)
        corners+=1
    print(d, n, x[0],x[1],x[2],r, corners, gap, low)
