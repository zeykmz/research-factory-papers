"""Difference of floors, weighted once, after a whole-block exclusion."""
from pathlib import Path
from fractions import Fraction as Q
import argparse, os, subprocess as sp, tempfile

here=Path(__file__).resolve().parent
root=here.parent
def version(v):
    if (root/'prior').is_dir():
        return root.joinpath(*(['prior']*(12-v)))
    return root.parent/f'v{v}'
cases={4:4800,5:2000,6:1000,7:800}

def rows(p):
    return [tuple(map(int,t.split())) for t in p.read_text().splitlines()]

def load(p,d,N):
    *tab,last=rows(p)
    out={(i,j):a for i,j,a in tab}
    assert last==(d,N,N//50,sum(out.values()))
    assert len(tab)==len(out) and list(out)==sorted(out)
    assert all(0<=j<=i<50 and 0<a<2**63 for (i,j),a in out.items())
    assert 0<last[-1]<2**63
    return out

def ledger():
    cells=rows(version(6)/'third/selected.txt')
    assert len(cells)==len(set(cells))==3490
    assert all(128<=i<160 and 80<=j<=i and 28<=k<=83 for i,j,k in cells)
    exclude={(i//4,j//4) for i,j,k in cells}
    assert len(exclude)==63
    (den,),*weights=rows(version(9)/'weights.txt')
    assert den==100000 and weights[0]==(120,90836)
    assert [x for x,y in weights if x<=250]==list(range(120,251,5))
    step=[den]*1000
    for x,y in weights:step[x:]=[y]*(1000-x)
    for i in range(50):assert step[5*i:5*i+5]==[step[5*i]]*5
    def price(i,j):return 7*max(0,step[5*i]+step[5*j]-den)
    total=0
    verify=Q(0)
    print('excluded leading blocks',len(exclude))
    print('depth N test_rows rows excluded_rows credited_rows raw weighted_before_exclusion removed retained')
    for d,n in cases.items():
        coarse=load(here/f'test{d}.txt',d,200)
        tab=load(here/f'grid{d}.txt',d,n)
        # Old amounts must reproduce the strip subtraction, with missing rows zero.
        a=load(version(7)/f'grid/g{d}.txt',d,n)
        b=load(version(9)/f'slab/g{d}.txt',d,n)
        c=load(version(10)/f'moment/grid{d}.txt',d,n)
        assert all(a.get(k,0)==b.get(k,0)+c.get(k,0) for k in set(a)|set(b)|set(c))
        gross=sum(price(*k)*v for k,v in tab.items())
        removed=sum(price(*k)*v for k,v in tab.items() if k in exclude)
        value=gross-removed
        assert value>0
        print(d,n,len(coarse),len(tab),len(exclude&tab.keys()),sum(k not in exclude and price(*k)>0 for k in tab),
              sum(tab.values()),Q(gross,den),Q(removed,den),Q(value,den))
        total+=value
        # A second calculation takes each ordered pair that intersects no cube.
        h=lambda i: Q(dict(weights).get(5*i,den),den)
        for i in range(50):
            for j in range(i+1):
                v=tab.get((i,j),0)
                if not v or any(4*i<=x<4*i+4 and 4*j<=y<4*j+4 for x,y,z in cells):continue
                verify+=v*7*max(0,h(i)+h(j)-1)
    assert verify==Q(total,den)
    print('net before final floor',verify)
    print('additional deduction',total//den)
    return total//den

def replay(full=False,chosen=None):
    with tempfile.TemporaryDirectory() as temp:
        for name in ['aligned','cross']:
            exe=Path(temp)/name
            sp.run([os.environ.get('CXX','g++'),'-O3','-std=c++17','-fopenmp',here/(name+'.cpp'),'-o',exe],check=True)
            for d in (chosen or cases):
                for n in ([200,cases[d]] if full else [200]):
                    file=here/f'{"test" if n==200 else "grid"}{d}.txt'
                    data=sp.check_output([exe,str(d),str(n)],env={'OMP_NUM_THREADS':'2',**os.environ})
                    assert data==file.read_bytes(),(name,d,n)
                    print('grid matched',name,d,n,flush=True)

if __name__=='__main__':
    if not __debug__:raise SystemExit('Assertions required')
    p=argparse.ArgumentParser(description=__doc__)
    for key in ('checks','full'):p.add_argument('--'+key,action='store_true')
    p.add_argument('--depth',choices=cases,type=int,nargs='+')
    args=p.parse_args()
    ledger()
    if args.full or args.checks:replay(args.full,args.depth)
