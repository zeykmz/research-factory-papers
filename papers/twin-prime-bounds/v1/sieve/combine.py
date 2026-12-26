"""Exact arithmetic check of the published comparisons. No dependencies."""
from pathlib import Path
from fractions import Fraction as Q
import re
here=Path(__file__).resolve().parent
def require(t):
    if not t:raise ArithmeticError('comparison or data format failed')
def rows(p):return [list(map(int,line.split())) for line in (here/p).read_text().splitlines()]
def up(q,n=18):
    a=-((-q.numerator*10**n)//q.denominator)
    return f'{a//10**n}.{a%10**n:0{n}d}'
def gain(p,s,N):
    a=(here/'../count'/p).read_text().strip()
    d=re.fullmatch(f'N = {N}, {s} gain x 1e18 >= ([0-9]+)',a)
    require(d)
    return Q(int(d[1]),10**18)
def calc():
    u=Q('3.237328')
    S=Q('.096948235740')
    initial=Q('3.050858120987723632')+Q('.048138875899514345')+Q('.000010')+S
    g4=gain('gain4b.out','fourth',3200)
    g5=gain('gain5.out','fifth',1200)
    g5=max(g5,gain('gain5b.out','fifth',1600))
    base=initial-g4-g5
    print('After Buchstab terms <=',up(base))
    pen=S*(1-3*u/10)
    for N in (400,1000):
        a,b=rows(f'box{N}.txt')
        require(a[:2]==[4,N] and b[:2]==[5,N] and len(a)==len(b)==6)
        d,p,c=[Q(x+y,10**18) for x,y in zip(a[3:],b[3:])]
        require(0<p<=c<d<S)
        print('Grid',N,'independent <=',up(base-d),'single <=',up(base-pen-p),'separate <=',up(base-pen-c))
        require(base-d<Q('3.176883'))
    require(base-d==Q('3.174338094656696315') and base-pen-c==Q('3.173112103139756006'))
    data=rows('rows.txt')
    require([x[0] for x in data]==list(range(80,500)))
    require(max(row[3] for row in data if 140<=row[0]<280)==3237327252383)
    alt=(Q('15.430528360332')+Q('.003450184851')+u*Q('.192421369233')-
        2*sum(map(Q,['.032613540979','.011307568449','.031272407291','.009975512705'])))/5+Q(1,10**10)
    print('Original mass comparison <=',up(alt-Q('.002161393113')/5))
    for path,N in [('coarse.txt',100),('fine.txt',50)]:
        a,b=rows(path)
        require(a[:2]==[4,N] and b[:2]==[5,2*N] and len(a)==len(b)==6)
        p,c=[Q(x+y,10**18) for x,y in zip(a[4:],b[4:])]
        require(Q('.002161393113')<p<=c<Q('.003'))
        print('Original cuts',N,'single <=',up(alt-p/5),'separate <=',up(alt-c/5))
if __name__=='__main__':calc()
