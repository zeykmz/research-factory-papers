"""Independent check of a bound over all twenty-bin arrays and a strict improvement.
Python 3.10+. Does not import any other project code.
"""
from pathlib import Path
from itertools import combinations_with_replacement, combinations, groupby, product
from fractions import Fraction as F
from math import comb, factorial, prod
from collections import Counter
from functools import cache
from sys import argv

if not __debug__:raise RuntimeError('Enable assertions')
here=Path(__file__).resolve().parent
root=here.parent if (here.parent/'dual.py').exists() else here.parent.parent/'v11'
if __name__=='__main__' and len(argv)>1:root=Path(argv[1]).resolve()
old=root/'prior/prior' if (root/'prior').exists() else root.parent/'v9'
def read(name):
    return [tuple(map(int,t.split())) for t in (root/name).read_text().splitlines()]
(D,),*bins=read(old/'weights.txt')
assert D==100000 and all(x<y for (x,a),(y,b) in zip(bins,bins[1:]))
assert bins[0][0]==120 and bins[-2:]==[(282,0),(1000,0)]
height={}
width={}
for (x,w),(y,_) in zip(bins,bins[1:]):
    if x<140:
        assert y<=140
        for z in range(x,y):height[z]=w;width[z]=1
    else:height[x]=w;width[x]=y-x
small=tuple(range(120,140))
outside=tuple(z for z in height if z>=140)
assert min(height[z] for z in small)>D//2
scale=10**24

def multiplicity(v):
    return prod(factorial(len(tuple(run))) for _,run in groupby(v))

def inputs():
    data=read('integral/fine.txt')
    values={}
    for a,b,c,n,l,u in data:
        key=c+120,b+120,a+120
        assert key not in values and 0<l<=u and n>0
        values[key]=l,u
    # The maximum score is decreasing in each coordinate. Its value
    # at the lower corner exactly identifies the positive-volume bins.
    active=set()
    for x in combinations_with_replacement(small,3):
        s=sum(x)
        if any(min(1000+s-t,2000-3*(s-t))>2*(s+240) for t in x):active.add(x)
    assert set(values)==active and len(values)==468
    c={}
    for i,j,k,z in read('coefficients.txt'):
        assert 0<=k<=j<=i<20 and z>=0
        key=k+120,j+120,i+120
        assert key not in c
        c[key]=z
    return values,c

def certify(data):
    # Use physical millesimal endpoints as canonical section identifiers.
    unique=set()
    covering=Counter()
    cost=0
    shape=Counter()
    for *row,mult in read('multipliers.txt'):
        x=tuple(sorted(120+i if i<20 else i for i in row))
        assert all(0<=i<20 or 255<=i<282 for i in row)
        assert x not in unique and 3<=len(x)<=5
        unique.add(x)
        assert all(width[i]==1 for i in x)
        assert 1000-sum(i+1 for i in x)>=282
        assert 1000-sum(x)<1000
        # Each point in this entire labelled box gives a final zero-height label.
        den=3*D*282*prod(x)*multiplicity(x)
        assert mult>0 and mult*den<=10000*scale
        a=tuple(i for i in x if i<140)
        assert len(a)>=3 and len(x)-len(a)<=1
        m=len(a)
        shape[m,len(x)-m]+=1
        delta=[D-height[i] for i in a]
        price=comb(m-1,2)*D-(m-2)*sum(delta)
        if len(x)>m:
            u=height[x[-1]]
            price+=sum(max(0,u-y) for y in delta)-u
        cost+=mult*max(0,price)
        # A product of binomial coefficients counts choices of positions.
        counts=Counter(a)
        for h in combinations_with_replacement(sorted(counts),3):
            ways=prod(comb(counts[t],v) for t,v in Counter(h).items())
            covering[h]+=mult*ways
    slack=[D*covering[h]-data.get(h,(0,0))[1] for h in combinations_with_replacement(small,3)]
    assert len(slack)==1540 and min(slack)>=0
    print('dual sections',len(unique),'shapes',sorted(shape.items()))
    print('constraints',len(slack),'positive integrals',len(data),'dual at 10^24',cost,flush=True)
    return F(cost,scale)

@cache
def completions(m,s):
    # No threshold pruning. Solve only the geometric section inequalities.
    out=[]
    def rec(t,low,up):
        if t and low<1000<up:
            out.append((t,prod(t)*multiplicity(t),1000-low))
        if m+len(t)==8:return
        for z in outside:
            if low+z>=1000:break
            if t and t[-1]>z:continue
            rec(t+(z,),low+z,up+z+width[z])
    rec((),s,s+m)
    if s<1000<s+m:out.append(((),1,1000-s))
    return out

@cache
def threshold(w,t):
    a=w+tuple(height[z] for z in t)
    return max(0,D-sum(a)+sum(max(0,x+y-D) for x,y in combinations(a,2)))

@cache
def volume(widths,h):
    # Inclusion-exclusion grouped by widths, summing exact binomial terms.
    kinds=Counter(widths)
    total=0
    for choice in product(*(range(n+1) for n in kinds.values())):
        leftover=h-sum(i*w for i,w in zip(choice,kinds))
        if leftover<=0:continue
        number=prod(comb(n,i) for n,i in zip(kinds.values(),choice))
        total+=(-1)**sum(choice)*number*leftover**(len(widths)-1)
    assert total>0
    return total

def calculate(C):
    hits=Counter()
    count=0
    mass=Counter()
    for m in range(3,9):
        for a in combinations_with_replacement(small,m):
            s=sum(a)
            if s>=1000 or (s+m<=1000 and (m==8 or s+140>=1000)):continue
            tails=completions(m,s)
            count+=len(tails)
            if not tails:continue
            award=sum(C.get(h,0) for h in combinations(a,3))
            if award<=0:continue
            w=tuple(height[i] for i in a)
            denominator=prod(a)*multiplicity(a)
            for t,out,h in tails:
                excess=award-threshold(w,t)
                if excess<=0:continue
                r=m+len(t)
                L=t[-1] if t else a[-1]
                hits[r,m]+=1
                vol=volume((1,)*m+tuple(width[x] for x in t),h)
                numerator=1000*excess*vol*L
                mass[r]+=F(numerator,D*denominator*out*factorial(r-1)*(L+h))
    lines=[line.split() for line in (root/'mass/ratio.txt').read_text().splitlines()]
    charges={int(row[1]):F(row[2]) for row in lines if row[0]=='mass'}
    positive={(int(row[2]),int(row[3])):int(row[4]) for row in lines if row[:2]==['positive','slices']}
    assert mass==charges and hits==positive
    result=sum(mass.values(),F())*F(10,3)
    assert lines[-1]==['charge',str(-(-result*10**18//1))]
    print('all positive-volume sections',count,'charged',sum(hits.values()))
    print('exact mass checks at lengths',*sorted(mass))
    return result

def verify():
    values,C=inputs()
    bound=certify(values)
    lower=sum(F(x*values.get(h,(0,0))[0],scale*D) for h,x in C.items())
    payment=calculate(C)
    ceiling=-(-bound*10**18//1)
    income=lower*10**18//1
    expense=-(-payment*10**18//1)
    gain=income-expense
    print('old ceiling at 10^18',ceiling)
    print('new income, charge, net at 10^18',income,expense,gain)
    print('strict separation at 10^18',gain-ceiling)
    assert gain>ceiling
    return ceiling,gain

if __name__=='__main__':verify()
