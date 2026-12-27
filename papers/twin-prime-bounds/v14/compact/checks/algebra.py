"""Finite sign and Fourier checks for the signed transfer. No asymptotic claims."""
from collections import Counter
from math import gcd,comb
from functools import cache

@cache
def factors(n):
    out=[]
    for p in range(2,n+1):
        if p*p>n:break
        if n%p:continue
        c=0
        while n%p==0:
            c+=1
            n//=p
        out.append((p,c))
    if n>1:out.append((n,1))
    return tuple(out)

def convolution(a,b):
    n=len(a)-1
    value=[0]*(n+1)
    for i in range(1,n+1):
        if a[i]:
            for j in range(1,n//i+1):value[i*j]+=a[i]*b[j]
    return value

def signs(N=4096):
    # Extract the coefficient of log(p) by replacing log by the p-adic
    # valuation. Each p is tested independently, without real approximations.
    unit=[0]+[1]*N
    mu=[0]+[(-1)**len(factors(i))*int(all(e==1 for p,e in factors(i))) for i in range(1,N+1)]
    cut=0
    while (cut+1)**3<=N:cut+=1
    short=[v*int(i<=cut) for i,v in enumerate(mu)]
    assert convolution(mu,unit)[1:]==[1]+[0]*(N-1)
    for z in (2,3,4,5,6,12,20,32,100,127):
        smooth=[0]+[int(all(p<z for p,e in factors(i))) for i in range(1,N+1)]
        rough=[0]+[int(all(p>=z for p,e in factors(i))) for i in range(1,N+1)]
        assert convolution(unit,[a*b for a,b in zip(mu,smooth)])==rough
        assert convolution(mu,smooth)==[a*b for a,b in zip(mu,rough)]
    prime_tests=0
    for p in range(2,N+1):
        if factors(p)!=((p,1),):continue
        power=[0]*(N+1)
        log=[0]*(N+1)
        m=p
        while m<=N:
            power[m]=1
            for n in range(m,N+1,m):log[n]+=1
            m*=p
        assert convolution(mu,power)==[-a*b for a,b in zip(mu,log)]
        value=[0]*(N+1)
        term=convolution(short,log)
        for j in range(1,4):
            c=(-1)**(j-1)*comb(3,j)
            for i,x in enumerate(term):value[i]+=c*x
            if j<3:term=convolution(convolution(term,short),unit)
        assert value==power
        assert -value[p]!=power[p]
        prime_tests+=1
    print('Rough and smooth convolution entries',20*N)
    print('Valuation coordinates per identity',prime_tests*N)
    print('Reversed-sign failures detected',prime_tests)

def complete(stop=17):
    # Multiply by phi(q), then count coefficients of powers of a q-th root
    # of unity, retaining exponents modulo q. Equality in this ring implies
    # equality of the resulting complete sums, including both axes.
    tested=axes=wrong=0
    for q in range(3,stop+1,2):
        units=[x for x in range(q) if gcd(x,q)==1]
        phi=len(units)
        for a in units:
            inv={x:next(y for y in units if x*y%q==1) for x in units}
            for h in range(q):
                for k in range(q):
                    direct=[0]*q
                    for u in range(q):
                        for v in range(q):
                            direct[(h*u+k*v)%q]+=phi*int(u*v%q==a)-int(gcd(u*v,q)==1)
                    right=[0]*q
                    left=Counter(h*x%q for x in units)
                    other=Counter(k*x%q for x in units)
                    for x in units:right[(h*x+k*a*inv[x])%q]+=phi
                    for y,b in left.items():
                        for z,c in other.items():right[(y+z)%q]-=b*c
                    assert right==direct
                    tested+=1
                    if not h or not k:
                        assert not any(direct)
                        axes+=1
                    if h==k==0:
                        assert phi**2!=sum(direct)
                        wrong+=1
    print('Complete frequency identities',tested)
    print('Vanishing axis identities',axes)
    print('Missing centering failures detected',wrong)

if __name__=='__main__':
    if not __debug__:raise SystemExit('Enable assertions')
    signs()
    complete()
