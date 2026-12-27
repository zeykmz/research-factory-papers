from fractions import Fraction as F
from math import prod,factorial
from itertools import combinations_with_replacement as C,combinations
from collections import Counter
import numpy as np
from scipy.optimize import linprog
from pathlib import Path
root=Path(__file__).resolve().parents[1]
d,*w=map(int,(root/'weights.txt').read_text().split())
left=w[::2]; W=w[1:-2:2]
def intersecting(size, prefix=(), lo=0, hi=0):
    # For the search only, keep profiles with >=3 small factors that
    # meet the expanded slab 0.999 <= sum <= 1.
    if len(prefix)==size:
        if lo<=1000 and 999<=hi:
            yield prefix
        return
    for i in range(prefix[-1] if prefix else 0, 4 if len(prefix)<3 else len(W)):
        if lo + (size-len(prefix))*left[i]>1000:
            return
        yield from intersecting(size,prefix+(i,),lo+left[i],hi+left[i+1])


limits={}
for r in range(3,8):
    for v in intersecting(r):
        s=tuple(i for i in v if i<4)
        q=d-sum(W[i] for i in v)+sum(max(0,W[i]+W[j]-d) for i,j in combinations(v,2))
        limits[s]=min(limits.get(s,10**9),max(0,q))

rows=[tuple(map(int,l.split())) for l in open(root/'triple/t60000.txt')]
ix=[tuple(reversed(r[:3])) for r in rows]
c=[-r[-1]/1e12 for r in rows]
A=[];b=[];T=[];mass=[]
for m in range(3,7):
    for seq in C(range(4),m):
        if sum(120+5*i for i in seq)>=1000:continue
        h=Counter(combinations(seq,3))
        a=[h[i] for i in ix]
        if not sum(a):continue
        z=limits[seq]
        if m==6:
            mult=prod(factorial(q) for q in Counter(seq).values())
            mass.append(F(200,prod(24+i for i in seq)*(50-sum(seq))*mult))
        A.append(a);b.append(z);T.append(seq)
n=len(ix);A=np.array(A);b=np.array(b)
sc=np.zeros((len(b),len(mass)))
sc[-len(mass):]=-np.identity(len(mass))
A0=np.hstack([A,sc])
C=np.array(c+list(map(float,[q*F(10,3)*10**6 for q in mass])))
r=linprog(C,A0,b)
assert r.success
print(r.fun/1e11);print(list(zip(ix,r.x[:n])))
print('binding rows',len([x for x in r.slack if x<.001]),'total constraints',len(A))
p=np.floor(r.x[:n]+1e-6).astype(np.int64)
v=A@p-b
assert max(v[:-len(mass)])<=0
with open('pay3.txt','w') as f:
    for row,q in zip(rows,p):print(*row[:3],q,file=f)
lower=sum(int(v)*row[-1] for row,v in zip(rows,p))//d
excess=sum(mm*max(0,int(z)) for mm,z in zip(mass,v[-len(mass):]))/d
e8=F(1,25)**7/F(3,25)**8/factorial(7)/factorial(8)*56*int(max(p))/d
print(lower,float(excess),float(e8),lower+(excess+e8)*F(-10,3)*10**18//1)
