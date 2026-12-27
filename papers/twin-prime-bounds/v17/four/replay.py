"""Unbounded integer reconstruction of selected leading rows at denominator 400."""
from argparse import ArgumentParser
from array import array
from collections import Counter
from fractions import Fraction as R
from functools import cache
from itertools import combinations,product
from math import prod,factorial
from pathlib import Path

N=400
M=200000
Q=10**12
B=1<<30
here=Path(__file__).resolve().parent

def tabulate():
    g=array('q',[0])*(12*M+1);f=array('q',[0])*(12*M+1)
    upper,lower=4*Q*M,0
    for j in range(M,12*M+1):
        x=j-M
        if x>2*M:upper+=f[x]+f[x-1]
        if x>M:lower+=g[x]+g[x-1]
        g[j]=upper//(2*j)
        f[j]=lower//(2*j)
    return g,f

def T(x):
    return min(4*(N+x),8*N-12*x)

def high(k):
    return tuple(a+1 for a in k)

def H(k):
    t,u,v=k
    options=[T(t),T(t+u),T(sum(k)),min(5*N-3*v,8*N-16*u)]
    for x,b in [(t+v,u),(u+v,t)]:
        if 8*(x+2*b)<T(x):options.append(T(x))
    return max(options)

def upper(k):
    t,u,v=k
    def peak(a,n):return max(T(z) for z in range(a,a+n+1))
    candidates=[peak(t,1),peak(t+u,2),peak(t+u+v,3),min(5*N-3*v,8*N-16*u)]
    for x,b in [(t+v,u),(u+v,t)]:
        if T(x)>8*(x+2*b):
            candidates.append(min(peak(x,2),8*N-16*b))
    return max(candidates)

@cache
def masks(d):
    return [(ids,tuple(i for i in range(ids[-1]) if i not in ids))
            for n in range(1,d+1) for ids in combinations(range(d),n)]

def score(k,corners):
    lo=[]
    for selected,skip in masks(len(k)):
        a=sum(k[i] for i in selected)
        m=max([0]+[sum(k[p]+corners for p in skip[:j])+2*(k[idx]+corners)
                       for j,idx in enumerate(skip)])
        lo.append(min(T(a),T(a+len(selected)*corners),8*(N-m)))
    return max(lo)

def lower(k,active,P,F,f):
    z=k[-1];initial=sum(k[:-1])
    V=score(k,1)
    if active:
        first=-(-M*(P-8*sum(k))//(8*z))
        rise=V-P
        assert first>=M
    else:
        first=2*M
        rise=V-8*(sum(k)+2*z+5)
    if rise<=0 or first>=12*M:return 0
    last=min(12*M,first+rise*M//(8*(z+1)))
    if active:q=F[first]-F[last]
    else:q=f[last]-f[first]
    return max(0,q-50)

def verify_row(i,j,w,F,f,stats):
    g=max(0,w[i]+w[j]-100000)
    money=[0,0]
    for t in range(i*2,i*2+2):
        for u in range(j*2,min(t+1,j*2+2)):
            for v in range(2,min(48,u+1)):
                prefix=t,u,v
                P=upper(prefix)
                active=H(high(prefix))>8*(t+u+3*v+5)
                inactive=P<=8*(t+u+3*v)
                assert not (active and inactive)
                for corner in product((0,1),repeat=3):
                    current=tuple(a+b for a,b in zip(prefix,corner))
                    h=H(current)
                    assert h<=P
                    condition=h>8*(sum(current)+2*current[-1])
                    assert (not active or condition) and (not inactive or not condition)
                    stats['corner levels']+=1
                if active:
                    stats['active third cells']+=1
                    terms=(prefix+(z,) for z in range(2,v))
                elif inactive and u>v:
                    stats['inactive third cells']+=1
                    terms=(prefix,)
                else:continue
                for k in terms:
                    q=lower(k,active,P,F,f)
                    if not q:continue
                    stats['positive fourth' if active else 'new third']+=1
                    if len(set(k))<len(k):stats['tied prefix']+=1
                    for corner in ((0,)*len(k),(1,)*len(k),tuple(l%2 for l in range(len(k)))):
                        actual=tuple(a+b for a,b in zip(k,corner))
                        assert score(actual,0)>=score(k,1)
                    volume=R(N,k[-1]*(k[-1]+1))
                    for a,m in Counter(k[:-1]).items():
                        volume*=R(2,2*a+1)**m/factorial(m)
                    amount=volume*R(q,Q)*R(g,100000)*10**18*B
                    money[0 if active else 1]+=amount.numerator//amount.denominator
    return tuple(x//B for x in money)

def controls():
    # The low activity witness alone is insufficient.
    for t in range(40,100):
        for u in range(20,t+1):
            for v in range(2,min(u+1,48)):
                k=t,u,v
                if H(k)>8*(sum(k)+2*v) and H(high(k))<=8*(sum(k)+2*v+5):
                    print('Low-corner activation rejected',*k,H(k)-8*(sum(k)+2*v),H(high(k))-8*(sum(k)+2*v+5))
                    break
            else:continue
            break
        else:continue
        break
    else:raise AssertionError
    # A tied final index invalidates treating the integral as a full product.
    r=4
    wrong=R(2,2*r+1)*R(1,r*(r+1))
    actual_ceiling=(R(1,r)-R(1,2*r*r)+R(1,3*r**3))/r-R(1,r*(r+1))
    assert 0<actual_ceiling<wrong
    print('Tied terminal full-box value and true upper',wrong,actual_ceiling)
    # In the elementary range F=2/x, flooring the starting index
    # or ceiling the rise can each give an invalid gain.
    z=R(3,2)+R(1,2*M); rise=R(1,10)+R(1,2*M)
    dec=lambda t,a:2/t-2/(t+a)
    assert dec(R(3,2),rise)>dec(z,rise)
    assert dec(z,R(1,10)+R(1,M))>dec(z,rise)
    print('Both reversed mesh directions rejected')

def main():
    if not __debug__:raise SystemExit('Enable assertions')
    p=ArgumentParser(description=__doc__)
    p.add_argument('--weights',type=Path,default=here.parents[1]/'v14'/'compact'/'base'/'weights.txt')
    weights=p.parse_args().weights.read_text().splitlines()
    W=dict(tuple(map(int,s.split())) for s in weights[1:])
    w={i:W.get(5*i,100000) for i in range(1,50)}
    controls()
    F,f=tabulate()
    rows={(i,j):(a,b) for i,j,a,b in [tuple(map(int,s.split())) for s in (here/'rows400.txt').read_text().splitlines()]}
    stats=Counter()
    for i,j in ((1,1),(11,10),(11,11),(15,15),(24,21),(30,27),(37,34),(38,31),(38,33),(38,35),(46,37),(49,10)):
        a,b=verify_row(i,j,w,F,f,stats)
        assert (a,b)==rows.get((i,j),(0,0)),(i,j,a,b)
        print(i,j,a,b)
    for x,y in sorted(stats.items()):print(x,y)
    assert stats['positive fourth']*stats['new third']*stats['tied prefix']>0
    print('PASS')
if __name__=='__main__':main()
