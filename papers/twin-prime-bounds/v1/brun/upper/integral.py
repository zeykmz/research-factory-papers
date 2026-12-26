"""Second evaluation of the new pole majorant using Arb adaptive integration."""
from flint import arb as R, acb as Z, ctx
ctx.prec=230
V=R(43399)/1000
h=R(7)/20
L=V+h
eps=R(1949074)/10**9
C=R(1320324)/10**6
D=4*R(1840943)/10**6/(R(101763)/1000)
eta=R(3068161073455)/10**12
d=R(2037855391111)/10**12
def fun(v):
    E=((V-v)/8).exp()
    return (1+eps*E)*(v+eta-d+D*E)/(v*(v+eta)**2)
ramp=Z.integral(lambda s,a:h*s**2*(3-2*s)*fun(V+h*s),0,1).real
# Integrate the full density through the second cutoff.
U=L+320
main=Z.integral(lambda t,a: 8*fun(L+8*t),0,40).real
bare=(eta-d)/eta**2*(1+eta/U).log()+d/(eta*(U+eta))
# g(v) <= 1/v^2 and H(v) <= 1/v^3, v >= U.
tail=8*((V-U)/8).exp()*(eps/U**2+D*(1+eps)/U**3)
p=8*C*(ramp+main+bare+R(0,tail.upper()))
print('Integrated pole majorant',p.str(28))
if not (p>R('0.22917821463') and p<R('0.22917821464')):raise ValueError('comparison failed')
print('PASS: independent enclosure')
