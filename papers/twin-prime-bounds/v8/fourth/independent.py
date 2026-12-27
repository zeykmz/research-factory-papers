"""Independent N=1000 check in thousandths, with rational parent bounds."""
from collections import defaultdict
from fractions import Fraction as Q
from math import ceil, floor
from itertools import product

N=1000
T=lambda x:min(Q(N+x,2),N-Q(3*x,2))

def parent(i,j,k):
    # Lower corner. Test the two conditional sums by their complementary factors.
    d=i+j+3*k
    if d+5>=625 or 2*d<N+i:
        return
    if i+4*j+5>980:
        return
    if max(T(i),T(i+j),T(i+j+k),min(Q(5*N-3*k,8),N-2*j))>d:
        return
    for z,b in ((i+k,j),(j+k,i)):
        if T(z)>max(d,z+2*b):
            return
    # Enclose T on each pair interval. Its maximum may occur at the interior peak.
    def lo(z): return min(map(T,range(z,z+3)))
    def hi(z): return max(map(T,range(z,z+3)))
    p=max(min(lo(i+k),N-2*(j+1)),min(lo(j+k),N-2*(i+1)))
    r=max(min(hi(i+k),N-2*j),min(hi(j+k),N-2*i))
    if j>=150:
        # Use separate adverse ends even for expressions involving the same variable.
        def bounds(use_max):
            op=max if use_max else min
            t=(i,i+1)
            u=(j,j+1)
            geom=list(product(t,u))
            a=op(N-2*y for y in u)
            b=op(Q(5*N-3*(x-y),8) for x,y in geom)
            c=op(N-x-y for x,y in geom)
            e=op(Q(7*N+6*y,13) for y in u)
            return min((hi if use_max else lo)(j+k),max(min(a,b),min(c,e)))
        p=max(p,bounds(False))
        r=max(r,bounds(True))
    elif i>=180 and k<110:
        if k<75: return
        box=list(product((i,i+1),(j,j+1),(k,k+1)))
        def limit(t,u,v):
            return max(t+u+3*v,Q(17*N+6*v,29),Q(7*N+6*u,13),
                       N-2*(u+v),N-2*t,N-Q(3*(t+v),2))
        def eligible(t,u,v):
            return t+u+3*v>=max(Q(N+t,2),N-2*t,Q(5*N-3*v,8),N-Q(3*(t+v),2))
        def forms(t,u,v):
            return (N-t-2*v,Q(7*N+3*(t+u),13),Q(5*N-3*(u-v),8),
                    Q(11*N-6*t+6*u,17),Q(8*N+3*t,14),625)
        y=max(limit(*z) for z in box)
        r=max(r,y)
        if any(eligible(*z) for z in box):
            f=min(min(forms(*z)) for z in box)
            if all(eligible(*z) for z in box) and floor(72*f)>ceil(72*y):
                p=max(p,f)
            r=max(r,min(map(max,zip(*(forms(*z) for z in box)))))
    if floor(72*p)>72*(d+5) and ceil(72*r)<45000:
        return Q(ceil(72*r),72)

# Enumerate selections using four-bit masks. For the last three use the small-tail
# branch alone. The complement is packed in order at adverse upper endpoints.
def price(i,j,k,r):
    total=0
    sigma=i+j+k
    for l in range(ceil((r-sigma)/5),k):
        lower=(i,j,k,l)
        upper=tuple(z+1 for z in lower)
        W=Q(5*N+sigma+l,9)
        best=0
        for mask in (9,10,12,5,6,1):
            left=right=partial=required=0
            for a in range(4):
                if (mask>>a)&1:
                    left+=lower[a]
                    right+=upper[a]
                else:
                    required=max(required,partial+2*upper[a])
                    partial+=upper[a]
            rising=max(W,Q(N+left,2)) if mask>=9 else W
            best=max(best,min(N-required,N-Q(3*right,2),rising))
        best=min(best,sigma+5*l)
        if best<=r: continue
        # The grid is in thousandths. The integration volume cancels the four
        # reciprocal coordinate denominators except for their upper indices.
        den=(i+1)*(j+1)*(k+1)*(l+1)
        def piece(L,H):
            x=1/(Q(L)-sigma-l)
            y=1/(Q(H)-sigma-l)
            return floor(2*10**18*N*(x-y)/den)
        knot=sigma+4*l
        if r<knot:
            total+=piece(r,min(best,knot))
        if best>knot:
            lo=max(r,knot)
            mid=(Q(lo+best,2)-sigma-l)/l
            factor=(4-mid)*(mid-1)/(2*(mid-2))
            total+=floor(piece(lo,best)*factor)
    return total

def compute():
    result=defaultdict(lambda:[0,0])
    for k in range(60,120):
        for j in range(max(100,k+1),195):
            for i in range(max(170,j+1),220):
                r=parent(i,j,k)
                if not r:continue
                num=price(i,j,k,r)
                if num:
                    acc=result[i//5,j//5]
                    acc[0]+=1
                    acc[1]+=num
    return [(N,1,*key,*result[key]) for key in sorted(result)]

if __name__=='__main__':
    for row in compute():print(*row)
