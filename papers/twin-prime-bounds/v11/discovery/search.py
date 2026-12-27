"""Optional discovery, independent of validation. Run from a scratch directory."""
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parents[1]))
import dual
from mass.verify import weights
L,W=weights(dual.v9/'weights.txt')
cells={(a,b,c):value for a,b,c,count,value in dual.rows(dual.here/'secant/s60000.txt')}

from math import factorial as fac,prod
from collections import Counter
from itertools import combinations_with_replacement as bags,combinations
from scipy.optimize import linprog
from scipy import sparse
import numpy as np
from sys import argv
def R(h):
    m=len(h)
    return 100000*(m-1)*(m-2)//2-(m-2)*sum(100000-W[i//5] for i in h)
def price(h):
    return 1.e12*10/(3*100000)*1000/(282*prod(120+x for x in h)*prod(fac(v) for v in Counter(h).values()))
t=sorted(cells);n=len(t);loc={v:i for i,v in enumerate(t)}
r=np.array([R(h) for h in t])
ls=[];z=[];cost=[]
X=[];Y=[]
for m in (4,5):
    for hh in bags(range(20),m):
        h=hh[::-1]
        support=[loc[k] for k in combinations(h,3) if k in loc]
        if len(support)<(3 if m==4 else 6) or sum(r[j] for j in support)<=R(h):continue
        X.extend([len(ls)]*len(support));Y.extend(support)
        ls.append(h);z.append(R(h)/100000);cost.append(price(h))

for j,h in enumerate(t):
    for q,l in enumerate(L):
        if l<255 or l>=282:continue
        r3=R(h)-W[q]+sum(max(0,W[q]+W[b//5]-100000) for b in h)
        if r3>=R(h):continue
        assert (3*120+sum(h)+3)+(l+1)+282<1000
        X.append(len(ls));Y.append(j);ls.append(h+(l,));z.append(r3/100000);cost.append(price(h)/l)
print('variables',len(t),len(ls),flush=True)
A=sparse.csr_matrix((np.ones(len(X)),(X,Y)),shape=(len(ls),n))
G=sparse.hstack([A,-sparse.eye(len(ls))],format='csr')
c=np.r_[[-cells[h]/1e11 for h in t],cost]
bounds=[(0.,R(h)/100000) for h in t]+[(0,None)]*len(ls)
u=linprog(c,G,z,bounds=bounds,options={'dual_feasibility_tolerance':1e-9,'primal_feasibility_tolerance':1.e-9})
assert u.success,u.message
print('relaxed objective',-u.fun*1e11,'total dual',sum(u.ineqlin.marginals<0),sum(u.upper.marginals<0))
with open('multipliers.txt','w') as o:
    for h,a in zip(t+ls,-np.r_[u.upper.marginals[:n],u.ineqlin.marginals]):
        if a>0:print(*h,round(a*10**12),file=o)
set0={h:int(y*1e5+1.e-5) for h,y in zip(t,u.x)}
with open('coefficients.txt','w') as dest:
    for h,x in sorted(set0.items()):
        if x:print(*h,x,file=dest)
d=dual.derive(Path('multipliers.txt'))
with open('multipliers.txt','w') as dest:
    for k,x in sorted(d.items()):print(*k,x,file=dest)

