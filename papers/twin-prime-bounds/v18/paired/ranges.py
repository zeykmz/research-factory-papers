"""Directed arithmetic bounds for lift.cpp in addition to the v14 and v15 checks."""
from math import factorial
from fractions import Fraction as F

Q=10**13
A=10**8
D=2**32
J=2**60
WORD=2**63
WIDE=2**127

def main():
    if not __debug__:raise SystemExit('Enable assertions')
    # Fixed-point product mean and paired-mass calculations.
    assert F(9,8)**7<F(23,10)
    assert F(28,25)**6<2 and F(10,9)**6<2 and F(10,9)**6*A<WORD
    assert 23*(A//10)*(3*2400**2+2401)<WORD
    assert 6*(A**2+4*2400**2)<WORD and 3*A**3<WIDE
    assert 2*J*J<WIDE
    # arctanh majorant implies the bound on (k+1) log(1+1/k).
    for k in range(4,1200):
        a=2*k+1
        assert (k+1)*F(6*a*a-4,3*a*(a*a-1))<F(28,25)

    # Full normalized row and cell payments on the ordinary domain.
    row=F(100*41,70)*F(224,1000)**2*F(18,10)
    assert row*10**18<WORD and F(82*50,70*5*5**3)<1
    print('Ordinary row upper bound',row)
    for d,N in enumerate((4800,2000,1000,800),4):
        K=d-1
        max_s=K*N//4  # upper bound for sum of all earlier indices plus K
        H=4*Q*(3*N//25)
        # The bound applies to each h, m, y, p and to A + max(m,p).
        assert H<2**55 and H*max(10,K)<WORD
        assert max_s**K<WORD and max_s**K*D<WIDE
        L=64**K*factorial(K+1)
        t=96*(96*K)**K
        assert t<2**62 and L<2**49
        # Fixed-point convexity recurrence and quadratic guard.
        assert 2*J*H<WIDE and (K+1)*H**2<WIDE
        # Wall and logarithmic tests.
        p=96*K*K
        v=64*max_s
        z=2*(N//4)
        assert max(3*p*z**3,6*v*z*z)*D<WIDE
        assert max(3*p*z**3,6*v*z*z,p*D,2*D*(K+2)*v)<WORD
        assert p*(N//4)*2**24<WORD and (2*D)**2<WIDE
        assert (2*D)**3<2**128 and 2**48<WORD
        assert 3*H*D<WIDE and D*H<WIDE and 3*H<WORD
        # lambda <= 3K/10 <= 1.8, polynomial < 3 and geometric factor < 2.
        arg=F(3*K,10)
        assert 1+arg/2+arg**2/6+arg**3/24<3 and arg*2<K+2
        assert 2*H*t*K**2<WIDE and 3*96*H*L*K**2<WIDE
        assert H*41*10**7*(10**5*N)<WIDE
        assert 14*factorial(d)*(N//4)**(d+2)*A<WIDE
        print('Depth, denominator, positive and negative score bits with final K^2',
              d,N,(3*96*H*L*K**2).bit_length(),(2*H*t*K**2).bit_length())

        # Telescoping range on the short domain with the improved multiplier.
        c=(F(2,15),F(1,15),F(2,45),F(1,45))[K-3]
        nmax=min(N,2000)
        excess=max(F(n,max(2,n*c//7))-50 for n in range(200,nmax+1,200))
        bound=F(2,7)*excess*F(224,1000)**2*F(1792,1000)**(K-2)/factorial(K-2)*F(28,25)**K
        assert bound*10**18<WORD
        assert excess==(F(50,3),F(250,3),150,350)[K-3]
        assert bound<F((602,3019,3635,4256)[K-3],1000)
        # The short terminal index is at least two.
        assert max(F(82*n,70*2*3*(n//50+1)**K) for n in range(200,nmax+1,200))<1
        print('Short excess and row upper bound',d,excess,bound)
    print('PASS')
if __name__=='__main__':main()
