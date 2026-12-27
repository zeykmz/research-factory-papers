"""Direct ledger for the normalized twin-prime limsup. Integer units of 10^-18."""
from pathlib import Path
from fractions import Fraction as F
from math import factorial
from io import StringIO
import contextlib
from triple.check import check
from fourth.verify import recompute
from switch.verify import ledger
from slab.check import check as strip
from bonus.verify import ledger as improve

root=Path(__file__).resolve().parent
prior=root/'prior' if (root/'prior').is_dir() else root.parent/'v8'
def lines(file):return (root/file).read_text().splitlines()
def rows(file):return [tuple(map(int,line.split())) for line in lines(file)]
def display(x):return ('-' if x<0 else '')+f'{abs(x)//10**18}.{abs(x)%10**18:018d}'
def checked(func,file,*args):
    s=StringIO()
    with contextlib.redirect_stdout(s):q=func(*args)
    assert s.getvalue()==(root/file).read_text(),file
    return q
def old(label,n=1):
    s,=[t for t in lines(prior/'account.txt') if t.startswith(label)]
    return tuple(map(int,s.split()[-n:])) if n>1 else int(s.split()[-1])
def support():
    d,*t=map(int,(root/'weights.txt').read_text().split())
    cuts=t[::2]; w=t[1::2]
    assert d==100000 and cuts==list(range(120,250,5))+list(range(250,283))+[1000]
    assert w==sorted(w,reverse=True) and w[-2:]==[0,0] and all(0<x<=d for x in w[:-2])
    assert lines('weights.txt')[:27]==lines(prior/'weights.txt')[:27]
    assert all((root/p).read_bytes()==(prior/p).read_bytes() for p in (
        'baseline.py','cross_baseline.py','mass.py','cross_mass.py'))
    bins=[(cuts[i+1],cuts[j+1]) for i in range(len(cuts)-1)
          for j in range(i+1) if w[i]+w[j]>d]
    assert 7*282<2000 and len(bins)==435
    assert max(i+j for i,j in bins)==436
    assert max(i+4*j for i,j in bins if i<=250)==1000
    assert max(5*i+4*j for i,j in bins if i>250)==1995
    assert min(min(1250,2000-3*i)-2*(i+j) for i,j in bins)==375
    assert min(min(1000,2000-3*i)-2*(i+j) for i,j in bins)==128
    assert 2000*(1+6+18)*10**18<factorial(64)
    print('positive rectangles',len(bins))
def calculate():
    support()
    elementary=int(lines('baseline.txt')[-1].split()[-1])
    rb=lines('arb.txt')
    for a,b in zip(lines('baseline.txt')[:4],rb[:4],strict=True):
        lo,hi=map(int,b.split()[-2:])
        assert hi==lo+1 and f'({lo}, {hi})' in a
    assert elementary==-(-hi//10**6)
    delta=int(lines(prior/'analytic/delay.txt')[-1].split()[-1])
    assert delta==old('delay correction',2)[0]
    c=old('C rows')
    print('elementary, delay, third correction, cutoff',elementary,delta,c,1)
    orig=old('moments, inactive',3)
    short=old('first tail')
    high=old('tails and high',2)
    fixed=sum(orig)+short+sum(high)
    assert fixed+old('fourth after inactive')==old('total lower deduction')
    grids=recompute(root/'weights.txt')
    assert grids==rows('fourth/result.txt') and grids[-1][:4]==(8000,4,109,3174138)
    def table(source,n):
        return {(i,j):a for m,h,i,j,c,a in rows(source/'fourth/matrix.txt') if m==n and h==4}
    oldtab=table(prior,16000)
    tab=table(root,8000)
    assert len(tab)==109 and len(oldtab)==111 and set(tab)<=set(oldtab)
    weights=dict(rows('weights.txt')[1:])
    W=lambda i:weights[5*i] if i>=24 else 100000
    selection=[]
    for i,j in sorted(oldtab):
        assert 20<=j<=i<44
        x,y=oldtab[i,j],tab.get((i,j),0)
        val=max(x,y)*max(0,W(i)+W(j)-100000)//100000
        selection.append((i,j,x,y,8+int(y>x),val))
    assert selection==rows('fourth/choice.txt')
    print('new fourth blocks chosen',sum(v[-2]==9 for v in selection))
    fourth=sum(v[-1] for v in selection)
    print('retained, new fourth, gain',fixed,fourth,fourth-old('fourth after inactive'))
    switched=checked(ledger,'switch/ledger.txt',prior,root)
    assert [row[-1] for row in rows('sections.txt')]==[int(s.split()[1]) for s in lines('switch/result.log')[1:]]
    mixed=checked(improve,'bonus/ledger.txt',prior,root)
    assert mixed<=switched
    print('switched before and after regional choice',switched,mixed)
    removed=checked(strip,'slab/result.txt')
    print('net removed strip',removed)
    triple=checked(check,'triple/result.txt')
    print('net triple',triple)
    result=elementary+delta+c+1+mixed-fixed-fourth-triple-removed
    prev,=rows(prior/'endpoint.txt')[0]
    assert 0<result<prev==3157711914716242216
    print('improvement',display(prev-result))
    print('upper bound',display(result))
    return result
if __name__=='__main__':
    if not __debug__:raise SystemExit('Enable assertions')
    calculate()
