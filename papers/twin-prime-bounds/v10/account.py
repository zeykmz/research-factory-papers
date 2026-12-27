"""Three directed upper bounds. Python standard library."""
from pathlib import Path
from fractions import Fraction as F
from math import factorial
from face.verify_face import ledger as face
from cost.verify import verify as initial
from io import StringIO
from contextlib import redirect_stdout

here=Path(__file__).resolve().parent
v9=here/'prior' if (here/'prior').is_dir() else here.parent/'v9'
v7=v9/'prior/prior' if (v9/'prior').is_dir() else here.parent/'v7'
def read(path):return (here/path).read_text().splitlines()
def rows(path):return [tuple(map(int,s.split())) for s in read(path)]
def fixed(n):return f'{n//10**18}.{n%10**18:018d}'
def up(x):return -((-x)//1)
def heights():
    (d,),*bins=rows(v9/'weights.txt')
    assert d==100000 and bins[0]==(120,90836)
    return [dict(bins).get(i*5,d) for i in range(50)]
def calculate():
    if not __debug__:raise RuntimeError('Assertions required')
    w=heights()
    def price(i,j):return F(7*max(0,w[i]+w[j]-100000),100000)
    # Exactly the C charged in v9, before final rounding.
    c=initial()
    g=face(v9)
    diag=StringIO()
    with redirect_stdout(diag):assert face(v9)==g
    assert read('face/run.log')[:4]==diag.getvalue().splitlines()
    data=rows('face/face32000.txt')
    assert len(data)==83 and sum(count for i,j,count,a in data)==5927178
    loss=sum(price(i,j)*a for i,j,k,a in data)
    assert 0<g==loss//1 and loss<c
    e,=rows(v9/'endpoint.txt')[0]
    assert e==3157477696567040249
    # Check the sign of the inherited strip rounding.
    strip=F(read(v9/'slab/result.txt')[-2].split()[-1])
    assert strip//1==8131487019588
    new=e-g
    print('v9, difference, improved',e,g,fixed(new))

    (empty,negative,positive,B),(n,C)=rows('brief/brief5000.log')
    assert n==5000 and B==empty-negative+positive
    mass=read('brief/coarse.log')
    assert [int(l.split()[-1]) for l in mass[:6]]==[0,29560,45796,0,0,0]
    m=F(mass[6].split()[-1])
    charge=up(m*F(10,3)*10**18)
    assert charge==int(mass[7].split()[-1])
    assert read('briefcheck/check.log')==read('brief/brief5000.log')+mass
    simple=B+C+charge+1
    print('short upper',B,C,charge,1,fixed(simple))
    gain=0
    for d,n in [(4,1000),(5,800)]:
        *blocks,last=rows(f'short/g{d}.txt')
        assert last==(d,n,n//50,sum(r[2] for r in blocks))
        assert all(0<=j<=i<50 and a>0 for i,j,a in blocks)
        assert [r[:2] for r in blocks]==sorted(set(r[:2] for r in blocks))
        add=sum(a*price(i,j) for i,j,a in blocks)//1
        gain+=add
        print('depth, mesh, rows, deduction',d,n,len(blocks),add)
    short=simple-gain
    print('short upper through five',fixed(short))
    assert new<short<3176883000000000000<simple<3202540000000000000
    return new,short,simple
if __name__=='__main__':calculate()
