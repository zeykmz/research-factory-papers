"""Exact checks for direct/chord continuation and the relaxed terminal placements."""
from fractions import Fraction as F
from itertools import combinations
from math import floor
from pathlib import Path

if not __debug__:
    raise SystemExit('Enable assertions')

U=10**12
L=60000
cap=3231367129212
def level(x):
    return min(L-60*x,24000+36*x)

def cost(x):
    return cap-F(2*L*U,level(x))

def chord(r,j,m,total):
    low=total+max(0,j-r+m)
    high=total+min(m,j)
    if not (125<=low<high<=400 and low<=390 and high>=360):
        return None
    left,right=floor(cost(low)),floor(cost(high))
    if min(left,right)<0:
        return None
    assert high-low<=2
    u=F(total)+F(j*m,r)
    theta=(u-low)/(high-low)
    assert 0<=theta<=1
    average=(1-theta)*left+theta*right
    transfer=F(121-r+j,121)
    constant=min(left,right)
    saved=floor(constant+transfer*(average-constant))
    right_num=j*m-r*max(0,j-r+m)
    length=r*(high-low)
    raw=(length-right_num)*(left-constant)+right_num*(right-constant)
    assert saved==constant+(121-r+j)*raw//(121*length)
    assert 0<=constant<=saved<=average
    top=min(37500,60000-60*low,24000+36*high)
    assert top==max(level(t) for t in range(low,high+1))
    assert min(level(low),level(high))>=37136
    for i in range(33):
        x=low+F(i*(high-low),32)
        assert level(x)<=top
        line=F((32-i)*left+i*right,32)
        assert line<=cost(x)
    return low,high,left,right,saved,top

count=0
for r in (4,5):
    for j in range(1,r):
        for m in range(1,r):
            for total in range(120*m,1000-j-120*(r-m)+1):
                count += chord(r,j,m,total) is not None
print('All admissible chord shapes',count)

# Genuine positive weight profile. A label-pair chord competes with the
# guaranteed level and strictly improves its integrated lower credit.
indices=(120,245,280,354)
weights=(90836,36977,1607,0)
deficit=sum(weights)-100000-sum(max(0,a+b-100000) for a,b in combinations(weights,2))
assert deficit==1607 and sum(indices)==999
parts=[chord(4,1,m,sum(s)) for m in range(1,4) for s in combinations(indices,m)]
valid=[p for p in parts if p]
assert len(valid)==1
lo,hi,left,right,saved,top=valid[0]
assert (lo,hi,top)==(365,366,37176)
assert saved>cost(365)>left
# At the other endpoint the available child equals this subproduct's level.
q=121
K=min(24000+36*(245+q),60000-60*(245+q+2))
D=min(level(lo),level(hi))
assert K==top and D==37140
def naive(h):
    m=120000*10**10
    v=(K-12000-60*q)*(q+1)
    return max(0,m//((h-12000-60*q)*(q+1))-(m+v-1)//v)
assert naive(D)==1105389 and naive(top)==0
print('Chord witness, endpoint credits, mean, maximum',indices,left,right,saved,top)
print('Invalid and valid uniform gain in bin 121',naive(D),naive(top))

# Test every entry made available by relaxing the child cutoff.
added=0
for q in range(35,200):
    k0=min(36000+30*q,41160-90*q)
    if k0>36000:
        assert k0-12500-60*(q+1)>15000
        assert 2*k0-(12000+60*q)<=60000
        assert 2*k0+3*(12500+60*(q+1))<=120000
    for l in range(120,363):
        for width in (1,2):
            h=l+width
            K=min(24000+36*(l+q),60000-60*(h+q+1))
            ok=l>=209 or K-60*(h+q+1)>=12500
            assert K<36300 or ok
            if not ok or K<=36000:
                continue
            assert K+60*(h+q+1)<=60000
            assert 5*K-180*(l+q)<=120000
            assert max(60*l,K-60*(h+q+1))>=12500
            added+=K<36300
print('Extra low-level candidate entries',added)
# Uniform ledger inequality including clipping at zero.
cases=0
for old in range(9):
 for direct in range(9):
  for line in range(9):
   for terminal in range(9):
    for gain in range(7):
     for safe in range(gain+1):
        paid=max(old,direct,line)
        new=max(max(old,direct,terminal)+gain,line+safe)
        saved=max(safe,gain-max(0,line-max(terminal,direct)))
        assert paid+saved<=new
        cases+=1
print('Ledger comparisons',cases)

def read(name):
    return [tuple(map(int,line.split())) for line in (Path(__file__).resolve().parent/(name+'.txt')).read_bytes().splitlines()]
def totals(name):
    rows=read(name)
    sums=tuple(sum(r[i] for r in rows) for i in (3,4,5,6))
    print(name,*sums)
    return sums
previous=None
for p,amount in [('full',25442486429212),('boost',26779241588336),('recovered',27344697698987),
                 ('robust',27651010861417),('relaxed',27779847309803)]:
    if previous:
        for a,b in zip(read(previous),read(p),strict=True):
            assert a[:4]==b[:4] and all(i<=j for i,j in zip(a[4:],b[4:]))
    assert totals(p)[-1]==amount
    previous=p
assert totals('gated')[-1]==26907885433377
for a,b,c in zip(read('boost'),read('gated'),read('relaxed'),strict=True):
    assert a[:4]==b[:4]==c[:4] and all(x<=y<=z for x,y,z in zip(a[4:],b[4:],c[4:]))
print('PASS')
