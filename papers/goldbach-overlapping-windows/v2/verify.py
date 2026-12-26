"""Exact multi-window Goldbach inequality verifier. Python 3.9+, standard library.
All comparisons use integer or rational arithmetic. The proof concerns a finite
sufficient condition only. It assumes the separate analytic estimates.
"""
from fractions import Fraction as Q
from math import lcm, isqrt
from pathlib import Path
import argparse
import json

# Fixed-point scale for the cosine recurrence.
S = 10**22

def positive_definite(A):
    """Positive leading minors by fraction-free elimination (Bareiss)."""
    B = [row[:] for row in A]
    divisor = 1
    for k in range(len(B)):
        pivot = B[k][k]
        if pivot <= 0:
            return False
        for i in range(k+1,len(B)):
            for j in range(i,len(B)):
                value,rem = divmod(pivot*B[i][j]-B[k][i]*B[k][j],divisor)
                assert rem == 0
                B[i][j] = value
        divisor = pivot
    return True

def check_masks(q,K,G,d,w):
    """All masks, including ones not attained. Empty blocks are trivial."""
    n = 2*(q+K)+1
    assert len(w)==K+1 and len(d)==len(G)==n and all(len(row)==n for row in G)
    assert all(wi>=0 for wi in w)
    assert all(G[i][j]==G[j][i] for i in range(n) for j in range(n))
    tags = [sum(1<<i for i in range(K+1) if 2*i<=j<=2*(i+q)) for j in range(n)]
    assert min(tags)>0
    count = 0
    for mask in range(1<<(K+1)):
        idx = [j for j in range(n) if (tags[j] & mask)==tags[j]]
        if not idx:
            continue
        # It suffices to test the minimal mask for this coordinate set.
        # Its cost is no larger because all individual window prices are nonnegative.
        minimal = 0
        for j in idx:
            minimal |= tags[j]
        if minimal != mask:
            assert idx==[j for j in range(n) if tags[j] & minimal == tags[j]]
            continue
        cost = sum(wi for i,wi in enumerate(w) if mask&(1<<i))
        A = [[G[i][j] for j in idx]+[-d[i]] for i in idx]
        A.append([-d[j] for j in idx]+[cost])
        if not positive_definite(A):
            return False,mask
        count += 1
    return True,count

def coefficients(q,K,L,G,scale):
    """Build R(x)=sum r_j cos(2*pi*j*x) exactly by expanding the cell means."""
    n = (q+K)*L+1
    index = [2*(i//L)+int(i%L!=0) for i in range(n)]
    weight = [L-1 if i%L==0 else 1 for i in range(n)]
    r = []
    for k in range(n):
        a = sum(weight[i]*weight[i+k]*G[index[i]][index[i+k]] for i in range(n-k))
        r.append(Q(a*(2 if k else 1),scale*(L-1)**2))
    assert sum(r)==Q(sum(map(sum,G)),scale)
    return r

def circle(N):
    # Machin identity and two adjacent alternating truncations.
    def atan_inv(n):
        lo = sum(Q((-1)**j,(2*j+1)*n**(2*j+1)) for j in range(20))
        return lo,lo+Q(1,41*n**41)
    a,b=atan_inv(5)
    c,d=atan_inv(239)
    pi0,pi1=16*a-4*d,16*b-4*c
    assert 3 < pi0 < pi1 < Q(22,7)
    x,y=2*pi0/N,2*pi1/N
    # Degree 6 (cosine), degree 7 (sine). Both next terms are positive.
    def co(z): return 1-z**2/2+z**4/24-z**6/720
    def si(z): return z-z**3/6+z**5/120-z**7/5040
    c0,s0=int(S*co(y)),int(S*si(x))
    assert x>0 and y<Q(1,100)
    assert S*(co(x)+x**8/40320)-c0 < 2
    assert S*(si(y)+y**9/362880)-s0 < 2
    # The one-step vector error is <3/S. At a given step, assuming
    # the current norm is <=2, the new error increases by <8/S.
    assert 8*N < S
    table=[]
    u,v=S,0
    for _ in range(N):
        table.append(u)
        u,v=(c0*u-s0*v)//S,(s0*u+c0*v)//S
    assert abs(u-S)+abs(v)<16*N
    return table

def integral_upper(r, table, M, LAM):
    """Use a sparse exact second difference to evaluate the cosine sum."""
    N=len(table)
    curvature=(2*Q(22,7))**2*sum(abs(v)*k*k for k,v in enumerate(r))
    interpolation=curvature/(8*N**2)
    # F=R-LAM+interpolation. Write F=sum a[k] exp(2*pi*i*k*x), a[-k]=a[k].
    a=[r[0]-LAM+interpolation]+[v/2 for v in r[1:]]+[Q(0),Q(0)]
    # U=(2-2cos(2*pi*x))*F, in cosine coefficients.
    u=[(2*a[k]-a[abs(k-1)]-a[k+1])*(2 if k else 1) for k in range(len(a)-1)]
    assert sum(u)==0
    den=lcm(*(t.denominator for t in u))
    terms=[(k,int(t*den)) for k,t in enumerate(u) if k and t]
    # Absolute evaluation error is at most 8N/S times the coefficient 1-norm.
    errUnits=8*N*sum(abs(int(t*den)) for t in u)
    base=int(u[0]*den)*S+errUnits
    unit=10**24
    total=0
    for j in range(1,N//2+1):
        lower=2*(S-table[j])-16*N
        assert lower>0
        val=base+sum(b*table[(j*k)%N] for k,b in terms)
        if val>0:
            # Round quotient upwards on a common 10^-24 grid.
            total+=(-((-val*unit)//(den*lower)))*(1 if j==N//2 else 2)
    origin=max(Q(0),sum(r)-LAM+interpolation)
    print('Nonconstant terms in second difference:',len(terms))
    return (Q(total,unit)+origin)*Q(M,N),interpolation,Q(errUnits,den*S)

def dec(v,upper=False):
    """Directed rounding to twelve decimal places, for nonnegative rationals."""
    assert v>=0
    scale=10**12
    t=-((-v*scale)//1) if upper else (v*scale)//1
    return '%d.%012d' % divmod(t,scale)

def loss_bound(q,K,L,G,d,w,scale):
    """Bound the cost of reflection in Section 6, including atomic cells."""
    W=sum(w)
    assert W>0 and all(v>0 for v in w)
    def ceil_sqrt(t):
        assert t>0
        return 1+isqrt(t-1)
    ell=[Q(d[i]+ceil_sqrt(row[i]*W),scale) for i,row in enumerate(G)]
    assert min(ell)>=0
    C=Q(0)
    for i,wi in enumerate(w):
        seq=ell[2*i:2*(i+q)+1]
        norm1=sum(seq)
        norminf=max(v/(1 if r%2==0 else L-1) for r,v in enumerate(seq))
        C+=norm1*norminf/Q(wi,scale)
    return C

def verify(path,controls):
    N=262144
    a=Q(1,100000)
    B=Q('3.4541')
    data = json.loads(Path(path).read_text(encoding='utf-8'))
    q,K,L,G,d,w,scale,lam = (data[k] for k in ('q','K','L','G','d','w','scale','lambda_scaled'))
    assert all(type(x)==int for x in (q,K,L,scale,lam,*d,*w))
    assert all(type(x)==int for row in G for x in row)
    assert q>0 and K>0 and L>1 and scale>0 and lam>=0 and N>=128 and N%2==0
    ok,count = check_masks(q,K,G,d,w)
    assert ok,('mask fails',count)
    print('PASS:',1<<(K+1),'masks checked, including',count,'positive definite minimal blocks')
    m=q*L+1
    D=Q(4*sum(d)-sum(w)-2*sum(map(sum,G)),2*scale)
    lam=Q(lam,scale)
    r=coefficients(q,K,L,G,scale)
    bound,interp,rnd=integral_upper(r,circle(N),m,lam)
    print('m =',m,'  N =',N,'  degree =',len(r)-1,'  dimension =',len(G))
    print('D =',D,'  lambda =',lam)
    print('Chord error <=',dec(interp,True),'   numerator evaluation error <=',dec(rnd,True))
    print('J exact upper bound:',bound)
    print('J <=',dec(bound,True))
    C=loss_bound(q,K,L,G,d,w,scale)
    print('C <=',dec(C,True))
    base=(1-2*a)*(D-(B-1)*lam)
    assert base>0 and C>0
    entries=[(Q(5,6),'0.559','2e-9','1e-9','1e-12'),
             (Q(5,6),'0.560','5e-8','4e-8','4e-11'),
             (Q(1),'0.671','1e-8','7e-9','6e-12')]
    for sigma,c,rho,eta,nu in entries:
        c,rho,eta,nu=map(Q,(c,rho,eta,nu))
        gap=c*base-sigma*bound
        print('sigma =',sigma,' c =',c,' sufficient threshold <=',dec(sigma*bound/base,True))
        assert gap>0
        print('PASS: positive gap >=',dec(gap),' and pair ratio >=',dec(gap/(m*C)))
        assert gap>rho*m*C
        assert 2*c*eta<rho and 10**4*c*nu**7<(rho/20)**8
        print('PASS: rho =',rho,' eta =',eta,' nu =',nu)
    if controls:
        wrong = d[:]
        wrong[0]+=10*scale
        assert not check_masks(q,K,G,wrong,w)[0]
        altered = [row[:] for row in G]
        altered[0][0] = -1
        assert not check_masks(q,K,altered,d,w)[0]
        assert Q(5,6)*bound>Q('0.5589')*base
        assert check_masks(q,K,G,d,w)==(True,count)
        print('PASS: two corrupt matrices rejected, stricter comparison not certified, original restored')

if __name__=='__main__':
    if not __debug__:
        raise RuntimeError('Run without -O so all assertions are enabled.')
    p=argparse.ArgumentParser()
    p.add_argument('--controls',action='store_true')
    args=p.parse_args()
    verify(Path(__file__).with_name('weights.json'),args.controls)
