"""Exact finite diagnostics for the signed transfer and modulus placements.
No imports from the research programs. Run in stock Python 3.10+.
"""
from fractions import Fraction as F
from functools import lru_cache
from hashlib import sha256
from pathlib import Path
from math import isqrt
from collections import Counter
from bisect import bisect_right

if not __debug__:
    raise RuntimeError('Assertions required')
ROOT = Path(__file__).resolve().parents[2]
def old(name):
    part,rel=name.split('/',1)
    node=Path(__file__).resolve().parent.parent
    if (node/'prior').is_dir():
        if part in ('v1','release'):
            return node.joinpath(*(['prior']*14),'background','v1' if part=='v1' else 'v2',rel)
        return node.joinpath(*(['prior']*(17-int(part[1:]))),rel)
    return ROOT/name
FILES = ['v14/compact/signed.md', 'v14/compact/base/placement.md', 'v14/compact/sieve/note.md',
         'v14/compact/base/principal.md','v14/compact/base/weights.txt','v1/count/supplement.md',
         'release/main.md','release/switch/SWITCH.md','v16/brief_cross/note.md','v16/main.md']
for name in FILES:
    print(sha256(old(name).read_bytes()).hexdigest(),name)
count = Counter()

def ordered(J, mx=None, upper=False, odd=True):
    # All nonincreasing positive integral lists under square tests.
    yield ()
    limit = J//(3 if upper and odd else 2)
    for u in range(1,min(limit, mx if mx is not None else J)+1):
        for suffix in ordered(J-u, u, upper, not odd):
            yield (u,)+suffix

@lru_cache(maxsize=250000)
def fits(t, caps):
    # No proposed placement. Direct recursion, merging equal capacities.
    if not t: return True
    if sum(t)>sum(caps) or t[0]>caps[-1]: return False
    for k,h in enumerate(caps):
        if h<t[0] or k and h==caps[k-1]: continue
        after = tuple(sorted(caps[:k]+(h-t[0],)+caps[k+1:]))
        if fits(t[1:],after): return True
    return False

def legal(t,J,L,U,a):
    return any(fits(t,tuple(sorted((a,b,J-a-b)))) for b in range(L,min(U,J-a)+1))

# Fixed independent assignments can fail even on the strict sublist.
J,L,U,a=12,4,6,5
x,y,z=0,5,3
assert z>U-L and 2*y<=J and y+2*z<=J
assert x<=a and y<=U and z<=J-a-L and a+y+z>J
assert legal((y,z),J,L,U,a)
assert fits((5,3),(2,5,5))
for J in range(1,15):
    for t in ordered(J):
        for L in range(J+1):
            for U in range(L,J+1):
                sub = tuple(u for u in t if u>U-L)
                original = [legal(t,J,L,U,a) for a in range(J-L+1)]
                independent = [fits(sub,tuple(sorted((a,U,J-L-a)))) for a in range(J-L+1)]
                assert original == independent == original[::-1], (J,t,L,U)
                count['square capacity tests'] += len(original)
                count['infeasible'] += original.count(False)
for J in [9,18,27]:
    for t in ordered(J,upper=True):
        for a in range(2*J//3+1):
            assert legal(t,J,J//3,4*J//9,a), (J,t,a)
            count['empty-prefix upper tests']+=1

# List units 1/48. Narrowing parameter 1/(12H) in real units.
H=48
for J in range(H//2+1,5*H//8):
    L,U=12*(2*J-H)+1,4*(2*H-2*J)-1
    for t in ordered(J):
        if len(t)<3: continue
        x,y,z=t[:3]
        special = 2*J>H+x and 8*J<5*H-3*z and J+2*y<H and 4*x<=H
        witness=any(2*J<H+A and 2*J<2*H-3*A and J+M<H for A,M in [
            (x,0),(x+y,0),(x+y+z,0),(x+z,2*y),(y+z,2*x)])
        if not witness and not special: continue
        if special:
            assert 12*z < U-L and 12*x < L and 24*y<12*J-L
            count['special third lists']+=1
            if not witness: count['special only']+=1
        for a in range(0,H//3+1):
            # Integer loads. Round B down to L or a twelvefold load.
            for b in [L]+list(range((L+11)//12*12,U+1,12)):
                if fits(t, tuple(sorted((a,b//12,(12*(J-a)-b)//12)))): break
            else: raise AssertionError((J,t,a))
            count['prescribed placement tests']+=1

w14 = [(0,100000)]+[tuple(map(int,s.split())) for s in old('v14/compact/base/weights.txt').read_text().splitlines()[1:]]
w2 = list(zip((0,125,155,180,200,250,261,277),range(7,-1,-1)))
for tag,tab in [('v2',w2),('v14',w14)]:
    def weight(i): return tab[bisect_right([a for a,b in tab],i)-1][1]
    for i in range(1,300):
        if weight(i)==0:continue
        for j in range(1,i+1):
            if weight(i)+weight(j)<=weight(0):continue
            x,y=i+1,j+1
            assert max(7*x,5*x+4*y)<=2000 and x+4*y<=1000, (tag,i,j)
            assert x+y <= (430 if tag=='v2' else 436), (tag,i,j)
            count[tag+' positive unit pairs']+=1

# A rough, one-bounded alpha twisted by a mod-3 sign fails (SW).
for N in [32,64,128,256]:
    M=N**3
    P=[n for n in range(N+1,2*N+1) if all(n%k for k in range(2,isqrt(n)+1))]
    def chi(n):return (0,1,-1)[n%3]
    def mult(a,b,j):return (b-j)//3-(a-j)//3
    twice=sum(chi(p)*sum(mult(M,2*M,j)*chi(j)*(2*(p*j%3==1)-(j>0)) for j in range(3)) for p in P)
    assert twice == len(P)*(M-mult(M,2*M,0))
    print('No SW: N, twice discrepancy, primes',N,twice,len(P))
for k in (15,40):
    assert F(k,200)+F(2,100)<1
assert F(15,16)+11*F(1,10**5)<1
assert F(3,8)*2+F(1,8)*2==1 and F(3,8)+F(1,8)*5==1
assert F(3,8)+F(1,8)*2==F(5,8)
print('P(5.7) outside stated range:',F(1)-F(3,2)*F(41,100))
for k in sorted(count):print(k,count[k])
