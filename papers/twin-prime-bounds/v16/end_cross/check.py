"""Cross-check terminal weights, profile bounds, subtotals and the interval units."""
from fractions import Fraction as F
from math import factorial
from pathlib import Path

if not __debug__:
    raise SystemExit('Enable assertions')

root=Path(__file__).resolve().parent
expected={
    'pilot':[(1567829,1099202,12724463740689,20855363265337),
             (7083081,2488087,428131073037,481967403375)],
    'full':[(1567829,1122247,14501835946890,24923465665427),
            (7083081,2488087,453257407800,519020763785)]}
def load(mode):
    rows=[tuple(map(int,x.split())) for x in (root/(mode+'.txt')).read_text().splitlines()]
    keys=[x[:3] for x in rows]
    assert keys==sorted(set(keys)) and len(keys)==710
    for r,j,k,c,p,u,v in rows:
        assert 120<=k and k*r<=1000-j and 1<=j<r and r in (4,5)
        assert 0<=p<=c and c>0 and 0<=u<=v
    for i,r in enumerate((4,5)):
        total=tuple(sum(row[k] for row in rows if row[0]==r) for k in range(3,7))
        assert total==expected[mode][i]
    print(mode,'profiles, paid, active, full',*(sum(row[k] for row in rows) for k in range(3,7)))
    return rows

pilot=load('pilot')
full=load('full')
assert all(a[:4]==b[:4] and all(x<=y for x,y in zip(a[4:],b[4:]))
           for a,b in zip(pilot,full,strict=True))

# Maximum on the discrete direct-level test.
assert (2*10**12*60000-1)//3231367129212==37135
for q in range(35,200):
    u,v=F(q,1000),F(q+1,1000)
    assert (1/u-1/v)*(u/v)==F(1000,(q+1)**2)
    if q<=106:
        assert 1<F(36000-12000-60*q,60*q)<F(37500-12000-60*q,60*q)<12
    else:
        assert F(37500-12000-60*q,60*q)<3
    if q<195:
        assert v<=F(195,1000)<(F(3,5)-F(5,24))/2
for i in range(50):
    a=F(12000+10*i,60000)
    b=a+F(1,6000)
    assert 10**12*(b-a)/b/10**10==F(100,1201+i)

# Signed 128-bit bounds on section products and signed 64-bit bounds
# on all nonnegative running totals, before using the recorded prices.
max_band=50*(100*165*1500000000//1201)
cumulative=0
for r,V,c in [(4,4,1567829),(5,11,7083081)]:
    D=(r-2)*50000
    max_num=10**9*D*V*r**r*max_band
    min_den=10**5*factorial(r-1)*(120*r+1)**r
    max_den=10**5*factorial(r-1)*factorial(r)*(1000*r)**r
    assert max(max_num,max_den)<2**127
    cumulative+=c*(max_num//min_den)
    print('length, numerator bits, upper cumulative units',r,max_num.bit_length(),cumulative)
assert cumulative<2**63
print('PASS')
