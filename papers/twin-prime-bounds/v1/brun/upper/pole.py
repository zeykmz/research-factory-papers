"""Rational secant upper bound for the pole integral in the W_5 sieve.
Input hypotheses are stated in UPPER.md. Python >=3.10, no packages.
"""
from fractions import Fraction as Q
from math import factorial
from decimal import Decimal,getcontext
getcontext().prec=30
def display(x):return str(Decimal(x.numerator)/Decimal(x.denominator))
def up(x,D=10**32):return Q(-((-x.numerator*D)//x.denominator),D)
V,h,C=map(Q,('43.399','.35','1.320324'))
L=V+h
eta=Q('3.068161073455')
d=Q('2.037855391111')
gu=Q(184158884967281558953693,10**23)
mingus=Q('1.841558960942748296898273594209')
def expm(x):
    if not 0<=x<=1:raise ValueError('out of Taylor range')
    return up(sum((-x)**j/factorial(j) for j in range(17)))
def ln1p(x):
    q=x/(2+x)
    if not 0<q<1:raise ValueError('out of log range')
    return 2*(sum(q**j/j for j in range(1,22,2))+q**23/(23*(1-q*q)))
def H(v):return 1/(v*(v+eta)**2)
def G(v):return (v+eta-d)*H(v)
def pole(eps,C2,step=Q(1,64),panels=64):
    if not (V>3*d and eps>0 and C2>0 and 0<step<=1):raise ValueError
    z=Q('101.763')
    if z*z>Q('10355.775155'):raise ValueError('lower bound on sqrt(z0)')
    D=4*C2/z
    def err(v,e):
        return up(e*(eps*G(v)+D*(1+eps*e)*H(v)))
    # Exact area against a secant of the smooth factor on the ramp.
    e0=expm(h/8)
    ramp=Q(0)
    left=G(V)+err(V,Q(1))
    for i in range(panels):
        a,b=Q(i,panels),Q(i+1,panels)
        v=V+h*b
        right=G(v)+err(v,expm(h*b/8))
        A=lambda t:t**3-t**4/2
        M=lambda t:3*t**4/4-2*t**5/5
        mass=A(b)-A(a)
        w=(M(b)-M(a)-a*mass)/(b-a)
        require(0<=w<=mass,'invalid ramp weights')
        ramp+=up(h*((mass-w)*left+w*right))
        left=right
    nonexp=(eta-d)*ln1p(eta/L)/eta**2+d/(eta*(L+eta))
    length=160
    count=int(length/step)
    q=expm(step/8)
    e=e0
    extra=err(L,e0)/2
    for j in range(1,count+1):
        e=up(e*q)
        w=err(L+j*step,e)
        extra+=w if j<count else w/2
    # Beyond the last node the error decreases at least exponentially.
    return 8*C*(ramp+nonexp+step*extra+8*w)

import sys,json
from pathlib import Path
from hashlib import sha256
root=Path(__file__).resolve().parent

def require(cond,msg):
    if not cond:raise ValueError(msg)

params=(Q('0.001949074'),Q('1.840943'),Q('0.005024668'))
def inspect(fine):
    eps,c2,zmax=params
    require(Q(fine['C_half_2'])<c2,'weight error')
    require(Q(fine['z0_lo'])>=Q('10355.775155'),'z scale')
    require(Q(fine['eps'])<eps,'epsilon')
    require(Q(fine['eta0'])==eta and Q(fine['dI0'])==d,'eta or d')
    require(Q(fine['zeros'])<zmax,'zero term')
    require(Q(fine['upper_bound_ceil_12d'])<Q('2.07579810'),'prior to pole step')

def main():
    regen='--regenerate' in sys.argv
    for name,expected in [
        ('verify_c81a_v1.py','d597cee077bf039accdaa9ef9cde4c13f0b52184edc7640b9f8459e8f5065c29'),
        ('verify_c81a_v2.py','e0361d215d2e695728a65e073e4365071cc4d95fccf61536ea472347edac98de'),
        ('c81a_certificate.json','3cb989cc214799db10301dc42cf42b918a2f5d8ba65c3b8b2c1cb31173b0f4b0')]:
        require(sha256((root/name).read_bytes()).hexdigest()==expected,'unexpected file '+name)
    read=lambda f:json.loads((root/f).read_text())
    ref=read('c81a_certificate.json')
    fine=read('refined.json')
    trial=read('c81a_certificate.json')
    trial['parameters'].update(t_grid_num=1003,t_grid_den=1000,M_ramp=512,N_zeta=300,P0_euler=500)
    require(trial==fine,'unexpected witness mutation')
    if regen:
        from verify_c81a_v1 import v1_verify_certificate
        from verify_c81a_v2 import fx_verify_bundle
    for i in [1,2]:
        base=read('base%d.json'%i)['record']
        obs=read('fine%d.json'%i)
        if regen:
            run=v1_verify_certificate if i==1 else fx_verify_bundle
            require(run(ref)==base,'baseline did not reproduce')
            inp=read('refined.json')
            if i==1:inp['target_upper_bound']=[2075803,1000000]
            require(run(inp)==obs,'refinement did not reproduce')
        require(base['upper_bound_ceil_12d']==['2.075814702579','2.075814702560'][i-1],'baseline mismatch')
        inspect(obs)
        print('V%d'%i,('recomputed' if regen else 'saved inputs'),base['upper_bound_ceil_12d'],'->',obs['upper_bound_ceil_12d'])
    for key in ['eps','C_half_2','zeros']:
        try:inspect({**obs,key:'1.99'})
        except ValueError:pass
        else:raise AssertionError('mutated input passed')
    P=pole(*params[:2])
    require(Q('0.2291782146')<P<Q('0.2291782148'),'main term')
    require(gu+P+params[2]<Q('2.07579174'),'Gu total')
    require(mingus+P+params[2]<Q('2.07576185'),'Mingus total')
    print('secant majorant for P0   ',display(P))
    print('Gu complement            ',display(gu+P+params[2]))
    print('Mingus complement        ',display(mingus+P+params[2]))
    print('PASS: arithmetic conditional on the inputs in UPPER.md')

if __name__=='__main__':main()
