"""Upper section mass with integer products truncated after their linear term."""
from fractions import Fraction as F
from functools import cache
from math import prod, factorial
from pathlib import Path
import sys
from flint import fmpz_poly as Poly

def profiles(cuts,w,d,r):
    # Keep sorted tuples and stop at the first impossible lower sum.
    def extend(v,lo,hi,val):
        k=r-len(v)
        if k==0:
            if hi>1000 and val>0: yield v,val
            return
        for i in range(v[-1] if v else 0,len(w)):
            if lo+k*cuts[i]>=1000:break
            yield from extend(v+(i,),lo+cuts[i],hi+cuts[i+1],
                              val+w[i]-sum(max(w[i]+w[j]-d,0) for j in v))
    yield from extend((),0,0,-d)

def measure(cuts,w,d,N):
    assert N in [1000,2000,6000]
    q=2**40
    a=cuts[0]*(N//1000)
    x=[t*(N//1000) for t in cuts]
    @cache
    def euler(n,k):
        if n==0:return int(k==0)
        if k<0 or k>=n:return 0
        return (k+1)*euler(n-1,k)+(n-k)*euler(n-1,k-1)
    result=F(0)
    for r in range(3,9):
        selected=list(profiles(cuts,w,d,r))
        print(r,len(selected),flush=True)
        if not selected:continue
        assert r in (4,5)
        m=max(N-sum(x[i] for i in v) for v,_ in selected)
        @cache
        def factor(v):
            if len(v)==1:
                i=v[0]
                ks=range(x[i],min(x[i]+m,x[i+1]))
                c=[-(-q//k) for k in ks]
                return Poly(c),Poly([c[j]*(q//(k+1)) for j,k in enumerate(ks)])
            h=len(v)//2
            u,y=factor(v[:h])
            v0,z=factor(v[h:])
            return u.mul_low(v0,m),u.mul_low(z,m)+y.mul_low(v0,m)
        # Only the proper subproducts are cached.
        c=[0]*r
        b=[0]*r
        for v,z in selected:
            A,B=factor.__wrapped__(v)
            counts=prod(factorial(v.count(i)) for i in set(v))
            y=z*(factorial(r)//counts)
            h=N-sum(x[i] for i in v)
            for j in range(1,min(r,h+1)):
                c[j]+=y*int(A[h-j])
                b[j]+=y*int(B[h-j])
        for j in range(1,r):
            up=c[j]*(1+F(j*j,2*a*a))-F(j*b[j],r*q)
            assert up>=0
            result+=up*F(N*euler(r-1,j-1),d*factorial(r)*factorial(r-1)*q**r)
        factor.cache_clear()
    return result

if __name__=='__main__':
    src=Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).with_name('weights.txt')
    den,*body=map(int,src.read_text().split())
    cuts=body[::2]
    w=body[1:-1:2]
    assert cuts[0]==120 and cuts[-1]==1000 and body[-1]==0 and len(cuts)==len(w)+1
    v=measure(cuts,w,den,int(sys.argv[2]) if len(sys.argv)>2 else 6000)
    print('mass',v)
    print('upper at 10^18',-(-v.numerator*10**18//v.denominator))
