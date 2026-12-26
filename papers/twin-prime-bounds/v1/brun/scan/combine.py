"""Finite and constellation-assisted Brun bounds with no six-pattern input."""
import sys
from pathlib import Path
from fractions import Fraction as Q
from math import gcd
from decimal import Decimal,getcontext
getcontext().prec=36
here=Path(__file__).resolve().parent
sys.path.insert(0,str(here.parent/'prefix'))
import check_prefix as p

def need(ok,msg):
    if not ok:raise ValueError(msg)
def down(v,nd=25):
    num=v.numerator*10**nd//v.denominator
    return f'{num//(10**nd)}.{num%(10**nd):0{nd}d}'
def term(data):
    A=10**19+6*10**13
    N=2**29
    m=A//30+1
    count=0
    gain=Q(0)
    need(len(data)==10,'number of blocks')
    for j,line in enumerate(data):
        i,lo,hi,n=map(int,line.split())
        need(i==j and 0<=n<=N,'index or count')
        need(lo==30*(m+i*N)-1 and hi==lo+30*(N-1)+2,'production cuts')
        need(A<lo<hi<3163000000**2 and lo%30==29,'range')
        count+=n
        gain+=Q(2*n,hi)
    return count,gain

def run():
    data=(here/'counts.txt').read_text().splitlines()
    count,increment=term(data)
    for bad in (data[1:],data[:1]+data[:9],data[::-1]):
        try:term(bad)
        except ValueError:continue
        raise ValueError('bad input not rejected')
    cells=list(p.segments())
    p.rank_checks(cells)
    base=Q(p.START+sum(sum(p.decade(j)) for j in (0,1)),p.SCALE)
    X=10**19
    U=2**64
    _,fine=p.extension(cells)
    ext=base+Q(fine,p.SCALE)
    new=ext+increment
    old=Q('1.841801705326896121853679977963')
    need(old<ext<new,'comparison')
    print('Pairs counted:',count)
    print('Direct increment:',down(increment))
    print('At 10^19:',down(base))
    print('At 10^19 + 6*10^13:',down(ext))
    print('With ten blocks:',down(new))
    print('New minus previous:',down(new-old))
    # 5b: p,p+4,p+6,p+10,p+12. External cumulative observations.
    D=1_230_287_891_791-716_291_796_622
    H=(0,4,6,10,12)
    need([r for r in range(30) if all(gcd(r+t,30)==1 for t in H)]==[7],'wheel')
    for end in (X,U):
        need(all(k%7==0 for k in range(end-12,end+1) if k%30==7),'cut')
    need({(7+i)%30 for i in H if i+2 in H}=={11,17},'disjoint starts')
    # Regardless of undercounts we may select EXACTLY the credited pairs.
    used=sum(p.TOTALS)
    need(2*D>used,'no residual pairs')
    standalone=Q('1.84180169665638')+Q(4*D,U)+increment
    union=new+Q(2*(2*D-used),U)
    need(union>standalone,'comparison failed')
    print('Using Gu, 5b and ten blocks:',down(standalone))
    print('5b pairs credited outside the selected set:',2*D-used)
    print('With the 5b observation:',down(union))

if __name__=='__main__':run()
