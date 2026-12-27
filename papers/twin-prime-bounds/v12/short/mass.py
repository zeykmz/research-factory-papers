"""Bound the deficit with a left sum on the product section at denominator 1000."""
from fractions import Fraction as F
from math import factorial as fac,prod,comb
from functools import cache
from collections import Counter
from pathlib import Path
from sys import argv
def mass(src):
    D,*data=map(int,Path(src).read_text().split())
    L,W=data[::2],data[1:-2:2]
    assert D==10**5 and L[0]==120 and L[-1]==1000 and W[-1]==data[-1]==0
    assert L==sorted(set(L)) and all(0<=i<=D for i in W)
    q=10**12
    last=len(W)-1
    def rec(v,lo,hi,g,r):
        if not r:
            if hi>1000 and g>0:yield v,g
            return
        for i in range(v[-1] if v else 0,len(W)):
            if lo+r*L[i]>=1000:break
            yield from rec(v+(i,),lo+L[i],hi+L[i+1],
                           g+W[i]-sum(max(0,W[i]+W[j]-D) for j in v),r-1)
    def u(k):return -(-q//k)
    @cache
    def poly(v):
        if not v:return (1,)
        *head,i=v
        a=poly(tuple(head))
        b=[0]*(len(a)+L[i+1]-L[i]-1)
        for j in range(L[i+1]-L[i]):
            t=u(L[i]+j)
            for l,x in enumerate(a):b[l+j]+=t*x
        return b
    total=F(0)
    for r in range(3,9):
        cnt=a=0
        for v,loss in rec((),0,0,-D,r):
            cnt+=1
            assert r in (4,5) and v.count(last)<=1
            wide=v[-1]==last
            b=poly(v[:-1] if wide else v)
            m=1000-sum(L[i] for i in v)
            mult=prod(fac(k) for k in Counter(v).values())
            for j in range(1,min(m+1,r)):
                h=m-j
                if wide:
                    c=sum(x*u(L[last]+h-l) for l,x in enumerate(b) if 0<=h-l<1000-L[last])
                else:c=b[h] if h<len(b) else 0
                vol=sum((-1)**i*comb(r,i)*(j-i)**(r-1) for i in range(j))
                a+=loss*(fac(r)//mult)*c*vol*(1-F(120*j*r,(120+j)*(1000-j)))
        print('profiles',r,cnt,flush=True)
        total+=F(a*1000,D*q**r*fac(r)*fac(r-1))
        poly.cache_clear()
    print('mass',total)
    return total
if __name__=='__main__':
    if not __debug__:raise SystemExit('Assertions required')
    m=mass(argv[1])
    print('charge',-(-F(10,3)*m*10**18//1))
