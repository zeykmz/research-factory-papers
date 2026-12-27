"""Independent interval quadrature of the elementary integrals, using Arb."""
from pathlib import Path
from flint import acb,arb,ctx
ctx.prec=160
root=Path(__file__).resolve().parent
src=(root/'weights.txt').read_text().splitlines()
den=int(src[0])
rows=[tuple(map(int,s.split())) for s in src[1:]]
cuts=[arb(x)/1000 for x,y in rows]
def integrate(f,l,h):
    z=acb.integral(f,l,h)
    assert z.is_finite() and z.imag.contains(0)
    return z.real
B=arb(16)/5*(1+integrate(lambda x,b:(x-1).log(analytic=b)/x,2,arb(101)/24))
negative=arb(0)
positive=arb(0)
for i,(a,w) in enumerate(rows):
    if not w: continue
    l,h=cuts[i:i+2]
    gap=(lambda t:arb(5)/8-t) if a<250 else (lambda t:1-5*t/2)
    def one(t,analytic):
        d=gap(t)
        return 2*(d/cuts[0]-1).log(analytic=analytic)/(t*d)
    negative-=integrate(one,l,h)*w/den
    for j in range(i+1):
        pair=w+rows[j][1]-den
        if pair<=0:continue
        def two(t,analytic):
            d=gap(t)
            x=cuts[j]
            y=t if i==j else cuts[j+1]
            return 2*(y*(d-x)/(x*(d-y))).log(analytic=analytic)/(t*d)
        positive+=integrate(two,l,h)*pair/den
parts=[B,negative,positive,B+negative+positive]
for name,z,line in zip(('empty','single','pair','sum'),parts,(root/'baseline.txt').read_text().splitlines()):
    a,b=map(int,line.rsplit('(',1)[1].split(')')[0].split(','))
    assert a<z*10**24<b
    print(name,a,b)
print('All four intervals agree at scale 10^24.')
