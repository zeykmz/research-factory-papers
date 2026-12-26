"""Numerical cross-check of weights.json, independent of the main verifier.
No analytic quadrature error bound is used here. Python 3 and python-flint.
"""
import json
from functools import cache
from itertools import combinations, product
from pathlib import Path
from flint import arb as R, acb as C, ctx
ctx.prec = 320
b = R('-0.259')
gamma0 = R.const_euler()

def midpoints():
    # A different vertical line, midpoint nodes, and step size.
    # Retain log(s) explicitly when integrating the logarithmic term.
    a, h, count = R('2.5'), R(1) / 18, 18*176
    E, F = [R(0)]*145, [R(0)]*145
    for n in range(count):
        s = C(a, (n+R('0.5')) * h)
        log_s = s.log()
        ds = (-log_s/8).exp()
        v = (s*(log_s+b+gamma0) - log_s).exp()
        for d in range(145):
            E[d] += v.real
            F[d] += (v*log_s).real
            v *= ds
    return [x*h/R.pi() for x in E], [x*h/R.pi() for x in F]

@cache
def gamma(i):
    return (R(i)/8).gamma()

@cache
def psi(i):
    return (R(i)/8+1).digamma()

@cache
def labelled(n):
    # A restricted growth string labels each set partition exactly once.
    out=[]
    for a in product(*(range(i+1) for i in range(n))):
        if all(a[j]<=max(a[:j])+1 for j in range(1,n)):
            out.append(a)
    return out

@cache
def mark_integrals(r):
    agg={}
    for assignment in labelled(len(r)):
        sums=[0]*(max(assignment,default=-1)+1)
        for j,a in enumerate(assignment):
            sums[a]+=r[j]
        c=R(1)
        for t in sums:
            c*=gamma(t-8)
        d=sum(r)-8*len(sums)
        agg[d]=agg.get(d,0)+c
    return agg

def add(poly,i,r,c):
    key=i,tuple(sorted(r))
    poly[key]=poly.get(key,0)+c

def polys(path):
    # Build Q and W before multiplication.  The off-log correction
    # W satisfies (I-L Q) -> (log x) Q + W for x>0.
    Q,W={},{}
    for i,r,z in json.loads(path.read_text()):
        c=R(z)/10**32
        add(Q,i,r,c)
        add(W,i,r,-(psi(i)+gamma0)*c)
        for n in range(1,len(r)+1):
            for chosen in combinations(range(len(r)),n):
                a=sum(r[j] for j in chosen)
                unchosen=[v for j,v in enumerate(r) if j not in chosen]
                beta=gamma(a)*gamma(i+8)/gamma(a+i+8)
                add(W,i+a,unchosen,c*beta)
    return Q,W

def multiply(Q,W):
    poly={}
    for (i,r),c in Q.items():
        for (j,t),d in W.items():
            add(poly,i+j,r+t,c*d)
    return poly

def average(poly,E,F,logarithmic=False):
    v=R(0)
    for (m,r),w in poly.items():
        for d,c in mark_integrals(r).items():
            a=E[m+d]
            if logarithmic:
                a=psi(m)*a-F[m+d]
            v+=gamma(m+8)*c*w*a
    return v

if __name__=='__main__':
    import sys
    path=Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).with_name('weights.json')
    assert [len(labelled(j)) for j in range(7)] == [1,1,2,5,15,52,203]
    E,F=midpoints()
    Q,W=polys(path)
    QQ=multiply(Q,Q)
    D=average(QQ,E,F)
    Clog=average(QQ,E,F,True)
    Cother=average(multiply(Q,W),E,F)
    N=2*(Clog+Cother)-b*D
    for label,x in [('D',D),('C_log',Clog),('C_other',Cother),('N',N),('N/D',N/D)]:
        print(label,x.str(32))
    if not (D>0 and N/D>R('-0.260853545')):
        raise ValueError('threshold not reached')
    print('Numerical cross-check passed. Quadrature errors are excluded from displayed ball radii.')
