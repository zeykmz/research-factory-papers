from hashlib import sha256
from pathlib import Path
from fractions import Fraction as F
from itertools import product
from math import comb,lcm
from eight import inputs, selected
inputs()
picked=set(tuple(map(int,row.split())) for row in selected.read_text().splitlines())
assert len(picked)==3490
for n in (200,400,600,800,1000):
    common=lcm(n,800)
    mapped=set()
    projected=set()
    for A in picked:
        slices=[range(a*(common//800),(a+1)*(common//800)) for a in A]
        for p in product(*slices):
            mapped.add(tuple(j*n//common for j in p))
        ranges=[range(a*n//800,((a+1)*n+799)//800) for a in A]
        projected.update(product(*ranges))
    assert mapped==projected
    low=lambda i:(i*800)//n
    high=lambda i:(i*800+799)//n
    for i,j,k in mapped:
        assert 5*(i+1)>4*n//5 and 10*(j+1)>n
        assert any(a in picked for a in product(*(range(low(x),high(x)+1) for x in (i,j,k))))
    for i in range(n//5):
        by_intersection=set(a for a in range(160) if 800*i<(a+1)*n and a*n<800*(i+1))
        assert set(range(low(i),high(i)+1))==by_intersection
    print('projection',n,len(mapped),sum(i>=j>=k>=n//50 for i,j,k in mapped))
for n in range(200,1601,200):
    A=(1<<68)*100000/F(n//50*2+1,2)**7
    assert A*(2*10**12)*10*n < (1<<122)
    assert comb(9*n//50+6,7)*(3*n//25)<1<<63
    assert 5*n*200000<1<<31
    assert (2*10**12*2)*(10*200000+1)<1<<63
for n in (600,800):
    ranges=[(111,120,45,75),(148,160,60,100)][n==800]
    assert tuple(F(k,n) for k in ranges)==(F(185,1000),F(1,5),F(75,1000),F(1,8))

# Exact demonstration of a gain available only to an earlier selection.
n=400
q=(76,41,39,37,8,8,8,3)
def T(v):
    return min(4*(n+v),8*n-12*v)
def values(mask,u):
    a=c=d=0
    for j in range(mask.bit_length()):
        x=q[j]+u
        if mask>>j&1:a+=x
        else:d=max(d,c+2*x);c+=x
    return a,d
p=max(5*n-3*q[2],T(q[0]+1))
active=max(5*n-3*(q[2]+1),T(q[0]+1))
prior=last=0
for m in range(1,256):
    a,c=values(m,0)
    b,d=values(m,1)
    v=min(T(a),T(b),8*(n-d))
    if m<128:prior=max(prior,v)
    else:last=max(last,v)
    if m==54:
        assert (a,b,c,d,v)==(96,100,152,154,1968)
        assert T(a)==8*(a+c)
    if m>=128 or m in (12,15) or (m.bit_count()<2 and m!=1):continue
    if m in (1,3,7) or 8*(a+c)<T(a):
        h=max(T(i) for i in range(a,b+1))
        p=max(p,h if m in (1,3,7) else min(h,8*(n-c)))
    if m in (1,3,7) or 8*(b+d)<T(b):
        active=max(active,T(b))
    if m in (7,31,127):
        j=m.bit_length()
        threshold=8*(sum(q[:j])+j+2*q[j-1]+2)
        print('activity',j,active,threshold)
        assert active>threshold
assert (p,last,prior)==(1964,1964,1968)
print('P, best with final, best without final',p,last,prior)
