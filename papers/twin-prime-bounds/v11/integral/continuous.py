"""Independent two-dimensional cross-section integral, Python 3.10+ stdlib."""
from fractions import Fraction as R
from functools import cache
from itertools import product,combinations_with_replacement
from collections import Counter
from math import factorial as fac, lcm,prod
from pathlib import Path
import argparse

if not __debug__: raise SystemExit("Assertions must be enabled")
# An affine form is c + p*P + b*B. Multiplication and division by scalars only.
class Affine(tuple):
    def __new__(cls,c=0,p=0,b=0):return super().__new__(cls,(R(c),R(p),R(b)))
    def __add__(a,b):
        b=b if isinstance(b,Affine) else Affine(b)
        return Affine(*(x+y for x,y in zip(a,b)))
    __radd__=__add__
    def __sub__(a,b):return a+(-b)
    def __rsub__(a,b):return -a+b
    def __mul__(a,f):return Affine(*(x*f for x in a))
    __rmul__=__mul__
    def __neg__(a):return a*(-1)
    def __truediv__(a,f):return a*R(1,f)
    def __call__(a,x):return a[0]+a[1]*x[0]+a[2]*x[1]
P,B=Affine(0,1,0),Affine(0,0,1)

def clip(poly,f):
    # Closed half-space f>=0. Line segments have zero area.
    if not poly:return []
    out=[]
    x=poly[-1]
    a=f(x)
    for y in poly:
        b=f(y)
        if a*b<0:
            out.append(tuple((a*v-b*u)/(a-b) for u,v in zip(x,y)))
        if b>=0:out.append(y)
        x,a=y,b
    return out if len(out)>=3 else []

def fan(poly):
    for j in range(2,len(poly)):
        a,b,c=poly[0],poly[j-1],poly[j]
        det=(b[0]-a[0])*(c[1]-a[1])-(b[1]-a[1])*(c[0]-a[0])
        assert det>=0
        if det:yield (a,b,c),det/2

def pieces(indices,m):
    # B is omitted from the winning pair. The other coordinates U and P-U
    # are kept in decreasing order without any division for bin coincidences.
    for r,left in product(range(3),(True,False)):
        b=indices[r]
        i,k=indices[:r]+indices[r+1:]
        low={Affine(i),P-k-1,P/2}
        high={Affine(i+1),P-k}
        if r==0: high.add(B)
        elif r==1: low.update((B,P-B))
        else: high.add(P-B)
        if left:
            v=8*m-P-2*B
            limit=B+4*(P-2*m)/3
            if r==0: high.add(limit)
            if r==1: low.add(P-limit)
        else:
            v=16*m-5*P-2*B
            limit=B+4*(P-2*m)
            if r==1: low.add(limit)
            if r==2: high.add(P-limit)
        z=R(i+k);u=R(b)
        domain=clip([(z,u),(z+2,u),(z+2,u+1),(z,u+1)],2*m-P if left else P-2*m)
        if not domain:continue
        for L,H in product(sorted(low),sorted(high)):
            if L==H:continue
            section=clip(domain,H-L)
            for other in sorted(low-{L}): section=clip(section,L-other)
            for other in sorted(high-{H}):section=clip(section,other-H)
            if not section:continue
            yield section,v,L,H,i,k,b

def volume(p,L,H):
    # The cross-section length is affine on this polygon.
    return sum(area*sum(H(t)-L(t) for t in tri)/3 for tri,area in fan(p))

@cache
def nodal_weights(d):
    # Uniform degree-d lattice rule. Cardinal bases are products of
    # generalised binomials. Their simplex moments are exact.
    poly=[[1]]
    for a in range(d):
        current=poly[-1]
        poly.append([d*x-a*y for x,y in zip([0]+current,current+[0])])
    bases=[[x*fac(i) for i,x in enumerate(row)] for row in poly]
    denom=fac(d)*fac(d+2)
    @cache
    def w(a,b,c):
        q=sum(x*y*z*(fac(d+2)//fac(i+j+k+2))
              for i,x in enumerate(bases[a]) for j,y in enumerate(bases[b])
              for k,z in enumerate(bases[c]))
        return 2*q*(fac(d)//(fac(a)*fac(b)*fac(c)))
    out=[]
    for i in range(d+1):
        for j in range(d+1-i):
            k=d-i-j
            weight=w(*sorted((i,j,k)))
            if weight:out.append((i,j,k,weight))
    # Verify all bivariate monomials through degree d.
    for i in range(d+1):
        for j in range(d+1-i):
            left=sum(weight*a**i*b**j for a,b,c,weight in out)
            assert left*fac(i+j+2)==denom*2*fac(i)*fac(j)*d**(i+j)
    return out,denom

terms=12
log0=sum(R(2,(2*j+1)*25**(2*j+1)) for j in range(terms))
error0=R(2,(2*terms+1)*25**(2*terms+1))/(1-R(1,625))
def bound(d,m):
    # Total-degree tail, uniform in the whole projection.
    # One log has ratio <=1/13, each of the four remaining factors <=1/24.
    return R(8,24*48*m*m)*(4*R(24,11)**4*R(1,13)**(d+1)*R(13,12)
         +4*error0*R(24,23)**4)

def polynomial(nums,d,Z,scale,muls):
    # t-series with integer coefficients. The actual coefficient at n
    # divides by scale*Z^n for each log. Other factors are linear reciprocals.
    a,b,c,e,l,h,p,q=nums
    fs=[int(log0*scale)];gs=[0]
    v1=v2=v3=v4=v5=1
    for m in range(1,d+1):
        v1*=-a;v2*=-l;v3*=-h;v4*=-p;v5*=-q
        fs.append(-v1*muls[m])
        gs.append((v2-v3-v4+v5)*muls[m])
    # Multiply total-degree polynomials, then divide successively by
    # the three geometric series denominators (all constant terms one).
    acc=[sum(fs[k-j]*gs[j] for j in range(1,k+1)) for k in range(d+1)]
    for z in (b,c,e):
        for k in range(1,d+1):acc[k]-=z*acc[k-1]
    result=0
    for x in acc: result=Z*result+x
    return result

def triangle(t,area,v,L,H,i,k,b,d,m):
    # All forms have fixed rational denominators at the vertices.
    forms=((v-4*m)/(52*m),(v-4*m)/(100*m),(B-b)/(24*m+b),(P-i-k)/(48*m+i+k),
           (L-i)/(24*m+i),(H-i)/(24*m+i),(P-L-k)/(24*m+k),(P-H-k)/(24*m+k))
    values=[[f(x) for x in t] for f in forms]
    assert all(abs(x)*13<=1 for x in values[0])
    assert all(abs(x)*24<=1 for row in values[1:] for x in row)
    base=lcm(*(x.denominator for row in values for x in row))
    coords=[[int(x*base) for x in row] for row in values]
    Z=base*d
    scale=lcm(log0.denominator,*range(1,d+1))
    muls=[0]+[scale//j for j in range(1,d+1)]
    nodes,den=nodal_weights(d)
    total=0
    for p,q,r,weight in nodes:
        u=[x*p+y*q+z*r for x,y,z in coords]
        total+=weight*polynomial(u,d,Z,scale,muls)
    return area*R(8*total,den*scale**2*Z**d*(24*m+b)*(48*m+i+k))

def integral(indices,d,m=1):
    exact=R(0);count=0;covered=R(0);proj=R(0)
    for poly,v,L,H,i,k,b in pieces(indices,m):
        covered+=volume(poly,L,H)
        for t,area in fan(clip(poly,v)):
            count+=1
            proj+=area
            exact+=triangle(t,area,v,L,H,i,k,b,d,m)
    assert covered==R(1,prod(fac(x) for x in Counter(indices).values()))
    radius=bound(d,m)*proj
    return max(R(0),exact-radius),exact+radius,count

def evaluate(d,coeff,report=True,m=1):
    scale=10**24
    low=high=R(0);n=0;results={}
    if report:print('degree',d,'scale',scale)
    for bins in combinations_with_replacement(range(4*m),3):
        item=bins[::-1]
        lo,hi,count=integral(item,d,m)
        assert 0<=lo<=hi
        results[item]=(lo,hi,count)
        if report and hi>0:print(*item,count,lo*scale//1,-(-hi*scale//1),flush=True)
        n+=count
        c=R(coeff.get(item,0),100000)
        low+=lo*c;high+=hi*c
    if report:
        print('triangles',n,'nodes',n*len(nodal_weights(d)[0]))
        print('weighted',low*scale//1,-(-high*scale//1))
        print('floor at 10^18',low*10**18//1)
    return results

def weights(path,m=1):
    out={}
    for line in Path(path).read_text().splitlines():
        i,j,k,z=map(int,line.split())
        assert 0<=k<=j<=i<4*m and z>=0 and (i,j,k) not in out
        out[i,j,k]=z
    return out

if __name__=='__main__':
    cli=argparse.ArgumentParser(description=__doc__)
    cli.add_argument('coefficients',type=Path)
    cli.add_argument('--degree',type=int,default=20)
    cli.add_argument('--fine',action='store_true')
    opts=cli.parse_args()
    m=5 if opts.fine else 1
    assert 1<=opts.degree<=22
    evaluate(opts.degree,weights(opts.coefficients,m),m=m)
