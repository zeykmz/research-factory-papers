"""Finite stress tests for the hypotheses shared by the two calculations."""
from fractions import Fraction as F
from itertools import combinations, product
from math import gcd, comb
from functools import lru_cache
from pathlib import Path
from hashlib import sha256
if not __debug__:
    raise RuntimeError('Enable Python assertions')
root = Path(__file__).resolve().parents[1]
files = {
    'v14/compact/signed.md': '6d0a3cd61a9903f1b6114498ca6b475f2148f26e73e154db0e25d4a6bd1f4ba6',
    'v14/compact/sieve/note.md': 'd58c207b58308ea59f652db3afaf0f0386b350126f56166b9ce0ca558d877813',
    'v14/compact/base/weights.txt': '5a92b376170dfbb5f405a255277dbf608a3eef4f40b3a01b6a0c9d1f1e96602c',
    'v14/compact/base/principal.md': '994fae97c84ba56b97f2cc79e253b6b571d8c63f3bc74838cbea4b7d761958b2',
    'v14/compact/base/placement.md': '4359337ce1012158d3a780a12b3f83134a22301428e5c82d2b4bd996b018f7a5',
    'v15/regions.md': '6617665187e936d41816fda080f0b77ebcee80806c8d9e6638f79019f6bf8551'
}
for path,digest in files.items():
    assert sha256((root/path).read_bytes()).hexdigest()==digest, path
print('Local inputs checked',len(files))
lines=(root/'v14/compact/base/weights.txt').read_text().splitlines()
h=int(lines[0])
w=[]
for row in lines[1:]:
    i,nxt=map(int,row.split())
    w.extend([h]*(i-len(w)))
    h=nxt
labels=(186,196,201,206,211)
assert sum(labels)==1000 and len(set(x//5 for x in labels))==5
shortfall=sum(w[x] for x in labels)-100000-sum(max(0,w[x]+w[y]-100000) for x,y in combinations(labels,2))
assert shortfall==110931
print('Product deficit before normalization',F(shortfall,100000))
count=0
for t in range(1,250):
    for u in range(1,t+1):
        if w[t]+w[u]>100000:
            assert t+1+4*(u+1)<=1000
            count+=1
print('Positive pair intervals below 0.250',count)

# Dirichlet operations, with formal log(n) represented by prime exponents.
K=16
U=K**3
divs=[[] for _ in range(U+1)]
for d in range(1,U+1):
    for n in range(d,U+1,d):
        divs[n].append(d)
mu=[0,1]
for n in range(2,U+1):
    mu.append(-sum(mu[k] for k in divs[n][:-1]))
def conv(a,b):
    return [sum(a[d]*b[n//d] for d in divs[n]) for n in range(U+1)]
one=[0]+[1]*U
unit=[0,1]+[0]*(U-1)
assert conv(mu,one)==unit
for z in (2,3,5,13,51):
    smooth=[int(n>0 and all(p<z for p in divs[n] if len(divs[p])==2)) for n in range(U+1)]
    rough=[int(n>0 and all(p>=z for p in divs[n] if len(divs[p])==2)) for n in range(U+1)]
    assert conv(one,[a*b for a,b in zip(mu,smooth)])==rough
    assert conv(mu,smooth)==[a*b for a,b in zip(mu,rough)]
# Test every log component at once, using sparse maps.
mu0=mu[:K+1]+[0]*(U-K)
first=mu0
second=conv(first,conv(mu0,one))
third=conv(second,conv(mu0,one))
kernel=[3*a-3*b+c for a,b,c in zip(first,second,third)]
assert kernel==mu
# Since 1*Lambda=log, this coefficient identity implies the full log formula.
print('Convolution indices checked through',U)

# For modulus q the matrix is phi(q)*E_q(uv,a) for units a.
# A zero sum along every row and column kills all Fourier axis terms.
cases=0
for q in range(1,120,2):
    phi=sum(gcd(t,q)==1 for t in range(q))
    for a in (-2,2):
        rows=[0]*q
        cols=[0]*q
        for u in range(q):
            for v in range(q):
                e=phi*(int((u*v-a)%q==0))-int(gcd(u*v,q)==1)
                rows[u]+=e
                cols[v]+=e
        assert not any(rows) and not any(cols)
        cases+=1
print('Fourier axes checked',cases)

# Enumerate parity supports on all descending tails for which each sign is defined.
def test_support(seq,d,sign):
    s=0
    for j,v in enumerate(seq,1):
        if ((j%2==1)==(sign==1)) and s+3*v>d:
            return False
        s+=v
    return True
@lru_cache(None)
def signed_tail(hits,d,sign):
    value=0
    for k in range(len(hits)+1):
        for seq in combinations(hits,k):
            if test_support(seq,d,sign):
                value+=(-1)**k
                s=0
                for x in seq:
                    assert s+2*x<=d
                    s+=x
    return value
cons=0
for y in range(2,9):
    for d in range(2*y,4*y+1):
        for mask in range(1<<(y-1)):
            hits=tuple(a for a in reversed(range(1,y)) if mask>>(a-1)&1)
            upper=signed_tail(hits,d,1)
            lower=signed_tail(hits,d,-1)
            assert lower<=int(not hits)<=upper
            for m,n in product(range(7),range(8)):
                h=(m,n)
                u=[sum((-1)**k*comb(x,k) for k in range(min(x,c)+1)) for x,c in zip(h,(2,4))]
                gap=[comb(x,c+1) for x,c in zip(h,(2,4))]
                Us=u[0]*u[1]
                Gs=gap[0]*u[1]+u[0]*gap[1]
                survive=int(not hits and not any(h))
                assert Us*lower-Gs*upper<=survive<=Us*upper
                cons+=1
print('Split sign inequalities tested',cons)
print('No finite counterexample found in these checks')
