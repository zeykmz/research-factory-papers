"""Arithmetic safeguards for every denominator actually used."""
from math import factorial
from fractions import Fraction as F
def check():
    if not __debug__:raise SystemExit('Enable assertions')
    for d,n in [(4,200),(5,200),(6,200),(7,200),(5,1600),(6,800),(7,600)]:
        k=d-1
        def estimate(i,j):
            u=(i+j+2+(k-2)*min(24,j+1))*(n//200)
            r=max(2,(4*n-8*u)//56)
            return (F(82*n,70*i*j)*F(9,5)**(k-2)/factorial(k-2)
                    *max(F(1,r)-F(50,n),0))
        x,i,j=max((estimate(i,j),i,j) for i in range(4,40) for j in range(4,i+1))
        assert 0<x<F(5,2)
        assert F(82*n,70*2*3*(n//50+1)**k)<1
        print('Short final bin bound',d,n,x,i,j)
    for d,n in enumerate([4800,2000,1000,800],4):
        k=d-1
        assert (n*k//4)**k<2**62
        assert 96*(96*k)**k<2**62 and 64**k*factorial(k+1)<2**49
        C=4*10**13*(3*n//25)
        assert C<2**55
        assert (C*41*10**7)*(10**5*n)<2**127
        assert 14*factorial(d)*(n//4)**(d+2)*10**8<2**127
        assert F(100*41,70)*F(224,1000)**2*F(18,10)<F(54,10)
        assert F(82*50,70*5*5**k)<1
    print('PASS')
if __name__=='__main__':check()
