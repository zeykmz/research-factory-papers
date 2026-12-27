"""Additional integer size checks at the allowed grid denominators."""
from fractions import Fraction as F
from math import factorial

if not __debug__:
    raise SystemExit('Enable assertions')

q, a, C, D = 10**13, 10**8, 2**32, 2**60
for K,limit,c in zip((3,4,5,6),(4800,2000,1000,800),
                     (F(2,15),F(1,15),F(2,45),F(1,45))):
    # All preceding indices are at least 4 and below N/4.
    # The terminal variable has r+1 <= 3N/25 in either regime.
    Y = 4*q*(3*limit//25)
    u = K*limit//4
    d = 64*u
    p = 96*K*K
    x = limit//2
    L = 64**K*factorial(K+1)
    A = 96*(96*K)**K
    z = F(p,64*5*K)
    assert 0<z<=F(9,5) and 1+z/2+z**2/6+z**3/24<3
    assert F(1)/(1-z/(K+2))+F(1,C)+F(1,6)<2
    assert Y<2**55 and L<2**49 and A<2**62
    signed_64 = [
        u**K,K*Y*10,2*K*Y,C*(K+2)*d+(K+2)*d,p*C,8*C,
        3*p*x**3,6*d*x**2,2**24*p*(limit//4),L,A,
        a**2*K,2*a*a,6*a*a,2*D
    ]
    signed_128 = [
        Y*C+C,C*u**K+u**K,3*Y*96*L*K*K,2*Y*A*K*K,
        3*Y*C,(K+1)*Y*Y,2*D*D,3*p*x**3*C,8*C*C,3*a**3,
        3*a*Y*10**5*limit,14*factorial(K+1)*(limit//4)**(K+3)*a
    ]
    assert max(signed_64)<2**63 and max(signed_128)<2**127
    assert F(10,9)**K<2 and F(112,100)**K<2
    # Short rows use the lower bounds for residuals stated in short_ranges.md.
    tail = max(F(N,max(2,N*c//7))-50 for N in range(200,min(limit,2000)+1,200))
    bound = (F(2,7)*tail*F(224,1000)**2*F(1792,1000)**(K-2)*
             F(112,100)**K/factorial(K-2))
    assert bound*10**18<2**63
    print('depth, max 64/128 bits, short tail and row bound',
          K+1,max(signed_64).bit_length(),max(signed_128).bit_length(),tail,bound)
print('PASS')
