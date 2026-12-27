"""Direct 3D quadrature on two ordered regions, independent of polynomial moments."""
from pathlib import Path
from fractions import Fraction as F
from itertools import pairwise
from flint import arb,ctx
ctx.prec=164
here=Path(__file__).resolve().parent
den,*flat=map(int,(here.parent/'weights.txt').read_text().split())
def height(x):
    return next(v for k,v in reversed(list(zip(flat[::2],flat[1::2]))) if 4*k<=480+5*x)
def edges(y):
    return [y,20-y,20-4*y,(20-y)/4,4,8,12,16]
def cuts(b):
    m=F(2*b+1,2)
    order=sorted((v,i) for i,v in enumerate(edges(m)) if m<=v<=20-m)
    for (l,i),(h,j) in pairwise(order):
        assert l<h and all(edges(F(k))[i]<=edges(F(k))[j] for k in (b,b+1))
        yield i,j,F(l+h)/2,m
if not __debug__:raise RuntimeError('Enable assertions.')
roots=[arb.legendre_p_root(28,k,weight=True) for k in range(28)]
rule=[((1+x)/2,w/2) for x,w in roots]
sums=[arb(0),arb(0)]
count=[0,0]
for b in range(10):
    for i,j,x0,y0 in cuts(b):
        w=height(x0)+height(y0)-den
        top=(20-x0-y0)/3
        assert w>0 and top>0
        # First v<u<t, then u<v<t, in units of 1/800 above .120.
        for side in range(1+int(top>y0)):
            c=arb(w if side==0 else den-height(y0))*800/den
            assert c>0
            count[side]+=1
            total=arb(0)
            for s,r in rule:
                y=b+s
                a=edges(y)
                width=a[j]-a[i]
                outer=arb(0)
                for t,u in rule:
                    x=a[i]+width*t
                    m=20-x-y
                    lo=y if side else arb(0)
                    hi=m/3 if top<(x0 if side else y0) else (x if side else y)
                    dz=hi-lo
                    assert dz>0
                    inner=arb(0)
                    for h,k in rule:
                        z=lo+dz*h
                        v=96+z
                        d=(m-3*z)/v
                        inner+=k*(1+d).log()/((1+d/2)*v*v)
                    outer+=u*inner*dz/(96+x)
                total+=outer*r*width/(96+y)
            sums[side]+=total*c
err=arb(2*2*20**3*4)/(3*4**53)
result=(sums[0]-sums[1])*10**24
lo,hi=map(int,(here/'delay.txt').read_text().splitlines()[-2].split()[-2:])
print('positive and negative subdomains',*count)
print('integer enclosure at 10^24',lo,hi)
assert result-err*10**24>lo and result+err*10**24<hi
print('The direct integral lies strictly inside the moment enclosure.')
