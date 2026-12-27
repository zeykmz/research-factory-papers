"""Integrate v11 gross triple terms directly over rational tetrahedra.
No v11 integration code or v11 quadrature constants are used.
Python >=3.10, standard library, single process.
"""
from math import factorial as fac,lcm,prod
from itertools import combinations,combinations_with_replacement
from functools import cache
from collections import Counter
from profiles import Fr as F,rows,array,ceil

# A tetrahedron mean rule on barycentric samples, certified by every
# monomial in three variables up to and including degree 13.
s=6
degree=2*s+1
def rule():
    weights=[]
    denominators=[]
    for i in range(s+1):
        p=degree+3-2*i
        w=F(6*(-1)**i*p**degree,2**(2*s)*fac(i)*fac(degree+3-i))
        denominators.append(p)
        for x in range(s-i+1):
            for y in range(s-i-x+1):
                for z in range(s-i-x-y+1):
                    b=(x,y,z,s-i-x-y-z)
                    weights.append((tuple(2*k+1 for k in b),p,w))
    m=lcm(*denominators)
    d=lcm(*(w.denominator for b,p,w in weights))
    nodes=[(*(i*(m//p) for i in b),int(w*d)) for b,p,w in weights]
    assert len(nodes)==210 and all(x+y+z+t==m for x,y,z,t,w in nodes)
    for a in range(degree+1):
        for b in range(degree+1-a):
            for c in range(degree+1-a-b):
                z=sum(w*x**a*y**b*t**c for x,y,t,u,w in nodes)
                assert z*fac(a+b+c+3)==d*m**(a+b+c)*6*fac(a)*fac(b)*fac(c)
    return m,d,nodes
mgrid,mden,nodes=rule()
def det(a,b,c):
    return (a[0]*(b[1]*c[2]-b[2]*c[1])-a[1]*(b[0]*c[2]-b[2]*c[0])
            +a[2]*(b[0]*c[1]-b[1]*c[0]))

def diff(a,b):return tuple(x-y for x,y in zip(a,b))
def neg(a):return tuple(-x for x in a)
def val(a,p):return a[3]+a[0]*p[0]+a[1]*p[1]+a[2]*p[2]
cube=tuple((int(i==0),int(i==1),int(i==2),0) for i in range(3))
unit=cube+tuple((-x,-y,-z,1) for x,y,z,k in cube)
def cut(forms):
    out=set(unit)
    for h in forms:
        if h[3]+sum(min(0,q) for q in h[:3])>=0:continue
        if h[3]+sum(max(0,q) for q in h[:3])<=0:return ()
        out.add(h)
    return tetrahedra(tuple(sorted(out)))
@cache
def tetrahedra(forms):
    # Intersect planes, identify the actual facets via their vertices.
    pts=set()
    for triple in combinations(forms,3):
        a,b,c,d=zip(*triple)
        v=det(a,b,c)
        if not v:continue
        w=(-det(d,b,c),-det(a,d,c),-det(a,b,d))
        if all((h[3]*v+h[0]*w[0]+h[1]*w[1]+h[2]*w[2])*v>=0 for h in forms):
            pts.add(tuple(F(q,v) for q in w))
    if len(pts)<4:return ()
    root=min(pts)
    faces={frozenset(p for p in pts if val(h,p)==0) for h in forms}
    faces=[f for f in faces if len(f)>=3]
    out=[]
    # Cones over the boundary triangles seen from one vertex. Inside a
    # facet use a fan from one of its vertices over the opposite edges.
    for f in faces:
        if root in f:continue
        r=min(f)
        edges={f&g for g in faces if f!=g and len(f&g)==2 and r not in g}
        for edge in edges:
            x,y=sorted(edge)
            v=abs(det(diff(x,root),diff(y,root),diff(r,root)))/6
            if v:out.append(((root,x,y,r),v))
    return tuple(out)

def scores(idx):
    # Coordinates are fractional offsets in the three bins of width .001,
    # listed with the largest physical value first. The P_i are the sums
    # (in thousandths after subtracting 120) omitting position i.
    P=[(*(int(j!=i) for j in range(3)),sum(idx)-idx[i]) for i in range(3)]
    # P_i increases with i. Split according to how many are <=10.
    L=[(*( -1-int(i==j) for j in range(3)),40-sum(idx)-idx[i]) for i in range(3)]
    R=[(*( -5+3*int(i==j) for j in range(3)),80-5*sum(idx)+3*idx[i]) for i in range(3)]
    ten=(0,0,0,10)
    order=[(1,-1,0,idx[0]-idx[1]),(0,1,-1,idx[1]-idx[2])]
    for h in range(4):
        fixed=order+[diff(ten,P[i]) if i<h else diff(P[i],ten) for i in range(3)]
        # The maximum left-arm score is the last left arm. The maximum
        # right-arm score is the first right arm. At most two compete.
        if h==0:yield fixed,R[0]
        elif h==3:yield fixed,L[2]
        else:
            a,b=L[h-1],R[h]
            yield fixed+[diff(a,b)],a
            yield fixed+[diff(b,a)],b

@cache
def logapprox(u):
    t=u/(480+u)
    assert 0<=t<=F(1,13)
    return 2*sum(t**k/k for k in range(1,28,2))
q=F(1,40)
eps=16*q**(degree+1)/(1-q) + F(2,29*13**29)/(1-F(1,169))/(1-F(1,80))**4

def poly(v,constant,basis,mult):
    # Integer numerator of the Taylor series through total degree 13
    # evaluated at t=1, common denominator scale*basis^degree.
    a,b,c,d,e=v
    values=[constant];p=-1
    for k in range(1,degree+1):
        p*=-a
        values.append(p*mult[k])
    for x in (b,c,d,e):
        for k in range(1,degree+1): values[k]-=x*values[k-1]
    z=0
    for y in values:z=z*basis+y
    return z
def integrate(idx,H,vertices,volume):
    V=[val(H,p) for p in vertices]
    assert 0<=min(V)<=max(V)<=40 and max(V)-min(V)<=12
    mu=(max(V)+min(V))/2
    centers=[F(241+2*t,2) for t in idx]
    forms=[[(v-mu)/(240+mu) for v in V],[(v-mu)/(480+mu) for v in V]]
    forms.extend([(p[i]-F(1,2))/centers[i] for p in vertices] for i in range(3))
    assert max(abs(z) for z in forms[0])<=q
    assert max(abs(z) for row in forms[1:] for z in row)<=q/2
    base=lcm(*(z.denominator for row in forms for z in row))
    coeff=[[int(base*z) for z in row] for row in forms]
    basis=base*mgrid
    log=logapprox(mu)
    scale=lcm(log.denominator,*range(1,degree+1))
    c=int(log*scale)
    mult=[0]+[scale//t for t in range(1,degree+1)]
    t=0
    for x,y,z,r,w in nodes:
        args=[x*a+y*b+z*j+r*k for a,b,j,k in coeff]
        t+=w*poly(args,c,basis,mult)
    factor=4000*volume/((480+mu)*prod(centers))
    return factor*F(t,scale*basis**degree*mden),factor*eps

def compute():
    ar=array(11)
    lo=hi=F(0)
    rebuilt={}
    nt=0
    for indices in combinations_with_replacement(range(20),3):
        idx=indices[::-1]
        if max(min(40-sum(idx)-i,80-5*sum(idx)+3*i) for i in idx)<=0:continue
        got=err=volume=F(0)
        for support,H in scores(idx):
            for vertices,size in cut(support+[H]):
                volume+=size
                nt+=1
                val,radius=integrate(idx,H,vertices,size)
                got+=val
                err+=radius
            volume+=sum(size for vertices,size in cut(support+[neg(H)]))
        assert volume==F(1,prod(fac(v) for v in Counter(idx).values())),(idx,volume)
        assert got>err>0
        rebuilt[idx]=(got-err,got+err)
        lo+=(got-err)*ar.get(idx,0)
        hi+=(got+err)*ar.get(idx,0)
    print('positive ordered bins',len(rebuilt),'tetrahedra',nt,'nodes',nt*len(nodes))
    lower=lo*10**13;upper=hi*10**13
    print('weighted lower floor and upper ceiling',lower//1,ceil(upper))
    print('enclosure width ceiling times 10^9 in ledger units',ceil((upper-lower)*10**9))
    assert lower//1==38440041578574 and ceil(upper)==38440041578575
    # Original enclosures enter for the first time now.
    ref={r[:3]:r[-2:] for r in rows(11,'integral/fine.txt')}
    assert set(ref)==set(rebuilt)
    gaps=outside=0
    for k,(x,y) in rebuilt.items():
        a,b=ref[k];gaps+=(x*10**24>b or y*10**24<a)
        outside+=(x*10**24<a or y*10**24>b)
    assert not gaps and not outside
    print('archived enclosures containing new result',len(ref)-outside)
    print('all 468 archived intervals intersect, PASS')

if __name__=='__main__':
    if not __debug__:raise SystemExit('Enable assertions.')
    compute()
