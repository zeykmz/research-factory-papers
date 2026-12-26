"""Exact finite certificate for the two-window Goldbach note. Python 3.9+.
No third-party packages. All decisions use integers or rational numbers.
Run normally or with --controls for deliberate perturbations.
"""
from fractions import Fraction as Q
from math import lcm
from sys import argv

K = 100
M = 3*K + 1
DEG = 4*K
A, T, LAM = Q(72,100), Q(854,1000), Q(182,1000)
KAPPA = A**2/(1-A**2)
D = 2*(1+A*T)**2/(1+A**2)-1-T**2
C = Q(738,1000)
LENGTH = 1-2*Q(1,100000)
B = Q(7,2)
MASS = 20000*K
# A grid of N points on R/Z. S is the fixed point unit.
N = 2**17
S = 10**22

def weights():
    p = [0]*(DEG+1)
    h = [0]*(DEG+1)
    for i,w in enumerate((875,852,-171,2020)):
        p[i*K] += 2*K*w
    for i,w in enumerate((1278,2610,2536)):
        for j in range(i*K,(i+1)*K):
            p[j] += 2*w
    for i,w in enumerate((3250,-705)):
        h[i*K] += K*w
        h[DEG-i*K] += K*w
    for i,w in enumerate((4201,3254)):
        for j in range(i*K,(i+1)*K):
            h[j] += w
            h[DEG-j] += w
    assert sum(p)==sum(h)==MASS and h==h[::-1]
    assert not any(p[M:])
    return p,h

def autocorr(v):
    return [sum(a*b for a,b in zip(v,v[k:])) for k in range(DEG+1)]

def coeffs(p,h):
    # R(theta)=sum_{k>=0} r[k] cos(2*pi*k*theta), with cos(0)=1.
    diff = [u-v for u,v in zip(p,p[::-1])]
    r = [(a+KAPPA*b/2+T**2*d)*(2 if k else 1)/MASS**2
         for k,(a,b,d) in enumerate(zip(autocorr(p),autocorr(diff),autocorr(h)))]
    assert sum(r)==1+T**2
    return r

def circle():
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

def integral_upper(r, table):
    # Chord interpolation error from the uniform second derivative bound.
    curvature=(2*Q(22,7))**2*sum(abs(v)*k*k for k,v in enumerate(r))
    interpolation=curvature/(8*N**2)
    rounding=Q(8*N,S)*sum(map(abs,r))
    shift=interpolation+rounding-LAM
    den=lcm(shift.denominator,*(t.denominator for t in r))
    terms=[(k,int(t*den)) for k,t in enumerate(r) if k and t]
    base=int((r[0]+shift)*den)*S
    total=0
    for j in range(N//2+1):
        value=base+sum(b*table[(j*k)%N] for k,b in terms)
        if value>0:
            total+=value*(1 if j in (0,N//2) else 2)
    return Q(total*M,N*den*S),interpolation,rounding

def dec(v):
    # Display only, truncated downwards. No floating point in the checks.
    return '%d.%012d' % (v//1,(v*10**12//1)%10**12)

def run():
    p,h=weights()
    r=coeffs(p,h)
    table=circle()
    bound,interp,rnd=integral_upper(r,table)
    print('m =',M,'  N =',N,'  degree =',DEG)
    print('D =',D,'  lambda =',LAM)
    print('Truncated displays (12 places). Exact comparisons follow.')
    print('chord error',dec(interp),'   rotation error < 10^-12:',rnd<Q(1,10**12))
    print('upper certificate J =',dec(bound))
    print('J exact upper bound:',bound)
    print('threshold upper bound (a = 0.00001) =',dec(bound/(LENGTH*(D-(B-1)*LAM))))
    assert bound < Q(922959,10**6)
    assert Q(922959,10**6) < C*LENGTH*(D-(B-1)*LAM)
    assert Q(922959,10**6) < Q(796,1000)*LENGTH*(D-3*LAM)
    assert Q(922959,10**6) < Q(74,100)*Q(998,1000)*(D-(B-1)*LAM)
    print('PASS: J < 0.922959 < 0.738 * 0.99998 * (D - 2.5 lambda)')
    print('PASS: B = 4 with c = 0.796 and a = 0.00001')
    print('PASS: B = 7/2 with c = 0.74 and a = 0.001')
    if '--controls' in argv:
        assert bound > Q(73,100)*(D-(B-1)*LAM)
        assert bound > C*LENGTH*(D-3*LAM)
        print('PASS: same upper certificate rejects c = 0.73 and B = 4 at c = 0.738')
        # Intentionally reverse the negative atom. Normalization must fail.
        p[2*K]+=2*171*2*K
        assert sum(p)!=MASS
        print('PASS: wrong atom sign fails normalization')
        p,h=weights()
        assert coeffs(p,h)==r
        print('PASS: restored weights give the original rational polynomial')

if __name__=='__main__':
    if not __debug__: raise RuntimeError('Run without -O so all checks are enabled.')
    run()
