"""Integrate reciprocal densities on a sliced unit cube. Exact polynomial sums.
Run with base/weights.txt as the argument. Requires python-flint, Python 3.11.
"""
from flint import fmpz_poly as Polynomial
from pathlib import Path
from fractions import Fraction as F
from math import factorial as fac, comb, prod
from functools import cache
from itertools import product
from collections import Counter
import sys
Q=1<<48
N=1000

def profiles(cuts,w,den,r):
    def build(t,lo,hi,z):
        left=r-len(t)
        if not left:
            if z>0 and lo<N<hi:yield t,z
            return
        for i in range(t[-1] if t else 0,len(w)):
            if lo+left*cuts[i]>=N:break
            yield from build(t+(i,),lo+cuts[i],hi+cuts[i+1],z+w[i]-sum(max(0,w[i]+w[j]-den) for j in t))
    return build((),0,0,-den)

@cache
def patterns(n,d):
    if n==1:return ((d,),)
    return tuple((k,)+rest for k in range(d+1) for rest in patterns(n-1,d-k))

@cache
def moment(p,j):
    """Integral, with the last coordinate deleted. Shift each violated coordinate down by 1."""
    r=len(p)
    result=F()
    for flags in product([0,1],repeat=r):
        s=j-sum(flags)
        if s<=0:continue
        for b in product(*(range(a+1) if hit else [a] for a,hit in zip(p,flags))):
            m=sum(b)+r-1
            result+=F((-1)**sum(flags)*s**m*prod(comb(x,y)*fac(y) for x,y in zip(p,b)),fac(m))
    assert result>0
    return result

def run(src,upper):
    den,*nums=map(int,src.read_text().split())
    cuts,w=nums[::2],nums[1:-1:2]
    assert den==100000 and cuts==list(range(120,250,5))+list(range(250,283))+[1000]
    def point(k,e,high):
        a,b=-(-Q//k),Q//k
        return (a if upper else b)*(a if high else b)**e
    result=F()
    for r in (4,5):
        V=list(profiles(cuts,w,den,r))
        assert len(V)=={4:29560,5:45796}[r]
        rows=[]
        for v,z in V:
            h=N-sum(cuts[i] for i in v)
            c=prod(fac(x) for x in Counter(v).values())
            rows.append((v,h,z*(fac(r)//c)))
        @cache
        def poly(t,p,high):
            if len(t)>1:return poly(t[:-1],p[:-1],high)*poly(t[-1:],p[-1:],high)
            i=t[0]
            return Polynomial([point(k,p[0],high) for k in range(cuts[i],min(cuts[i+1],cuts[i]+214))])
        half=2 if r==4 else 3
        assert max(h for v,h,z in rows)<=213
        for d in range(5 if upper else 6):
            high=upper==(d%2==0)
            part=F()
            T=tuple((p[:half],p[half:],tuple(sorted(p))) for p in patterns(r,d))
            grouped={p:[0]*r for _,_,p in T}
            for v,h,z in rows:
                first,last=v[:half],v[half:]
                for e,f,key in T:
                    a=poly(first,e,high)
                    b=poly(last,f,high)
                    vals=grouped[key]
                    off=max(0,h-(r-1)-(len(a)-1))
                    if len(b)>32:
                        b=b.right_shift(off).truncate(h-off)
                    else:off=0
                    c=a*b
                    for j in range(1,min(r,h+1)):
                        vals[j]+=z*int(c[h-j-off])
            for key,A in grouped.items():
                for j in range(1,r):part+=A[j]*moment(key,j)
            part*=F(N,fac(r)*den*Q**(r+d))
            result+=part*(-1)**d
            print(r,d,part,flush=True)
        poly.cache_clear()
    print('mass',result)
    gross=result*3231367129212*10**6
    print('gross charge scaled',-(-gross//1) if upper else gross//1)
    return result
if __name__=='__main__':
    if not __debug__:raise SystemExit('Enable assertions')
    run(Path(sys.argv[1]),len(sys.argv)<3 or sys.argv[2]!='lower')
