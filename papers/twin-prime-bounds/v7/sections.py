"""Count fine positive sections from multiplicities, without slot prices."""
from pathlib import Path
from collections import Counter
from functools import cache
from itertools import combinations_with_replacement as lists
from math import prod
from mass import profiles

@cache
def counts(m):
    if not m:return (1,)
    c=Counter(sum(v) for v in lists(range(5),m))
    return tuple(c[i] for i in range(4*m+1))
@cache
def offsets(shape):
    if len(shape)==1:return counts(shape[0])
    a,b=counts(shape[0]),offsets(shape[1:])
    z=[0]*(len(a)+len(b)-1)
    for i,u in enumerate(a):
        for j,v in enumerate(b):z[i+j]+=u*v
    return tuple(z)
def test(src):
    d,*a=map(int,src.read_text().split())
    cuts,w=a[::2],a[1:-1:2]
    assert cuts==list(range(125,281,5))+[1000] and w[-1]==0
    for r in (4,5):
        res=[0]*r
        for v,amount in profiles(cuts,w,d,r):
            labels=Counter(v)
            wide=labels.pop(len(w)-1,0)
            assert wide<=1 and amount>0
            shape=tuple(sorted(labels.values()))
            co=offsets(shape)
            m=1000-sum(cuts[i] for i in v)
            for j in range(1,r):
                if wide:
                    res[j]+=sum(z for l,z in enumerate(co) if 0<=m-l-j<720)
                elif 0<=m-j<len(co):
                    res[j]+=co[m-j]
        print(r,*res[1:],sum(res))
if __name__=='__main__':
    test(Path(__file__).with_name('weights.txt'))
