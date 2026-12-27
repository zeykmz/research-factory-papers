"""Rational dual certificate for twenty-bin coefficients and the specified exterior rule."""
from collections import Counter
from itertools import combinations
from math import factorial,prod
from pathlib import Path

here=Path(__file__).resolve().parent
v9=here/'prior/prior' if (here/'prior').is_dir() else here.parent/'v9'
D=100000
scale=10**24
def rows(src):
    return [tuple(map(int,line.split())) for line in src.read_text().splitlines()]
data=rows(v9/'weights.txt')
assert data[0]==(D,)
W=dict(data[1:])
assert list(W)[:5]==[120,125,130,135,140] and W[282]==W[1000]==0
assert all(i in W for i in range(255,283))
integrals={(i,j,k):b for i,j,k,n,a,b in rows(here/'integral/fine.txt')}
assert len(integrals)==468

def profile(row):
    h=tuple(t for t in row if t<20)
    ext=row[len(h):]
    assert 3<=len(h)<=5 and all(0<=t<20 for t in h) and tuple(sorted(h,reverse=True))==h
    assert not ext or (len(ext)==1 and 255<=ext[0]<282 and len(h)==3)
    indices=[120+t for t in h]+list(ext)+[282]
    # The last factor stays in [282,1000] over the whole unit box.
    assert sum(indices)+len(indices)-1<1000
    w=[W[120+(t//5)*5] for t in h]+[W[t] for t in ext]+[0]
    R=D-sum(w)+sum(max(0,x+y-D) for x,y in combinations(w,2))
    assert R>0
    mult=prod(factorial(r) for r in Counter(h).values())
    cap=scale*10*1000//(3*D*prod(indices)*mult)
    return Counter(combinations(h,3)),R,cap

def derive(raw):
    # Round multipliers down to their caps. Fill any shortfall with
    # a three-small-factor profile whose fourth factor has height zero.
    d={r[:-1]:r[-1] for r in rows(raw)}
    paid=Counter()
    for a in d:
        H,R,lim=profile(a)
        d[a]=min(lim,d[a])
        for k,v in H.items():paid[k]+=v*d[a]
    for k,y in integrals.items():
        gap=(y+D-1)//D-paid[k]
        if gap>0:d[k]=d.get(k,0)+gap
    return {k:x for k,x in d.items() if x}

def verify():
    if not __debug__:raise RuntimeError('Assertions required')
    paid=Counter();cost=0
    records=rows(here/'multipliers.txt')
    keys=[r[:-1] for r in records]
    assert keys==sorted(set(keys))
    for row in records:
        a,x=row[:-1],row[-1]
        H,R,lim=profile(a)
        assert 0<x<=lim
        for k,v in H.items():paid[k]+=v*x
        cost+=x*R
    assert all(D*paid[k]>=u for k,u in integrals.items())
    print('dual rows',len(keys),'supported integrals',len(integrals),'numerator at 10^24',cost)
    return (cost+999999)//10**6
if __name__=='__main__':print('gain ceiling at 10^18',verify())
