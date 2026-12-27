"""Stand-alone calculation. Run with assertions enabled. No earlier files used."""
from fractions import Fraction as F
from io import StringIO
from contextlib import redirect_stdout
from hashlib import sha256
from pathlib import Path
from tempfile import TemporaryDirectory
import subprocess as sp
import sys, argparse, os
from mass.fine import aggregate, section_check

here=Path(__file__).resolve().parent
cases={4:4800,5:2000,6:1000,7:800}
grid=here/'grids'
weights=here/'base/weights.txt'

def ints(raw):return [tuple(map(int,line.split())) for line in raw.splitlines()]
def height():
    (den,),*steps=ints(weights.read_bytes())
    assert den==100000 and steps[0]==(120,90836) and steps[-2:]==[(282,0),(1000,0)]
    assert all(a<b and den>=x>=y>=0 for (a,x),(b,y) in zip(steps,steps[1:]))
    assert all(i%5==0 for i,h in steps if i<250)
    return [max([(-1,den)]+[(j,h) for j,h in steps if j<=5*i])[1] for i in range(50)]
def positive(d,n,raw):
    *rows,last=ints(raw)
    assert [v[:2] for v in rows]==sorted(set(v[:2] for v in rows))
    assert last==(d,n,n//50,*(sum(v[p] for v in rows) for p in (2,3,4)))
    assert 0<last[4]<2**63
    for i,j,a,b,c in rows:
        assert n%200==0 and 4<=j<=i<50 and b>0 and a>=0 and 0<=c<=b-a
    return rows

def deficit():
    section_check()
    mass=[]
    for name,d in [('upper',4),('lower',5)]:
        raw=(here/f'mass/{name}.log').read_text().splitlines()
        *terms,total,diagnostic=raw
        assert [(int(r),int(m)) for r,m,_ in map(str.split,terms)]==[(r,m) for r in (4,5) for m in range(d+1)]
        a=sum((-1)**int(m)*F(z) for r,m,z in map(str.split,terms))
        assert total=='mass '+str(a)
        check=StringIO()
        with redirect_stdout(check):b=aggregate(name+'.txt',d)
        assert [s for s in check.getvalue().splitlines() if s.startswith(('4 ','5 '))]==terms
        assert a==b
        mass.append(a)
    assert 0<mass[1]<mass[0]
    return -(-mass[0]*10**19//3)

def section_sum(size,raw):
    *rows,footer=ints(raw)
    assert footer[0]==size and footer[1]>=footer[2]>0 and footer[3]>0
    assert [z[:2] for z in rows]==sorted(set(z[:2] for z in rows))
    assert all(0<=j<=i<50 and x>0 for i,j,x in rows)
    assert sum(x for i,j,x in rows)==footer[-1]<2**63
    w=height()
    cells=sum((size//200-(size//1000 if not i else 0))*
              (size//200-(size//1000 if not j else 0)) if i!=j else
              (size//200-(size//1000 if not i else 0))*(size//200-(size//1000 if not i else 0)+1)//2
              for i in range(50) for j in range(i+1) if w[i]+w[j]>100000)
    assert footer[1]==cells
    return footer[-1]
def section(n):
    return section_sum(n,(here/f'section/f{n}.txt').read_bytes())
def compare_sections(full):
    with TemporaryDirectory() as wd:
        for code in ('face','sections'):
            exe=Path(wd)/code
            build('section/'+code+'.cpp',exe)
            for n in ([1000,20000,60000] if full else [1000]):
                call(exe,str(n),data=weights.read_bytes(),expected=f'section/f{n}.txt')
                print('Rebuilt third integral',code,n,flush=True)
def calculate():
    (main,neg,pos,B),(n,C)=ints((here/'base/brief10000.log').read_bytes())
    assert main-neg+pos==B and n==10000
    assert (here/'base/check.log').read_bytes().startswith((here/'base/brief10000.log').read_bytes())
    m=deficit()
    start=B+C+1+m
    print("B C boundary mass start",B,C,1,m,start)
    w=height()
    prev=new=0
    for d,N in cases.items():
        data=positive(d,N,(grid/f'grid{d}.txt').read_bytes())
        gross=lambda k:sum(row[k]*7*max(0,w[row[0]]+w[row[1]]-100000) for row in data)
        print('depth N rows old new',d,N,len(data),gross(2),gross(3))
        prev+=gross(2)
        new+=gross(3)
    assert new>prev>0
    print("previous whole deduction and endpoint",prev//100000,start-prev//100000)
    print("whole deduction and endpoint",new//100000,start-new//100000)
    fees=[section(size) for size in (1000,20000,60000)]
    assert fees[0]>fees[1]>fees[2]>0 and C>fees[2]
    total=start-C+fees[2]-new//100000
    print("Third integral at 1000, 20000, 60000",*fees)
    print("Stand-alone estimate",total)
    return total

def call(*argv,expected=None,data=b''):
    a=sp.run(argv,input=data,capture_output=True)
    if a.returncode:print(a.stderr.decode()[-1200:],file=sys.stderr)
    a.check_returncode()
    if expected is not None:assert a.stdout==(here/expected).read_bytes(),expected
    return a
def py(name,*args,**kw):return call(sys.executable,'-B',here/name,*args,**kw)
def build(src,exe,*args):
    call(os.getenv('CXX','g++'),'-O3','-fopenmp','-std=c++17',here/src,*args,'-o',exe)

def baseline():
    with TemporaryDirectory() as wd:
        exe=Path(wd)/'get'
        build('base/brief.cpp',exe)
        call(exe,'10000',data=weights.read_bytes(),expected='base/brief10000.log')
        build('base/control.cpp',exe,'-lgmpxx','-lgmp')
        b=call(exe,data=weights.read_bytes(),expected='base/check.log')
        assert b.stderr==(here/'base/count.log').read_bytes()
    print("Both principal sums matched",flush=True)
    py('mass/fine.py',weights,expected='mass/fine.log')
    for u in ('upper','lower'):
        py('mass/tensor.py',weights,u,expected=f'mass/{u}.log')
        print("Mass matched",u,flush=True)

def grids(production=False,selection=None):
    with TemporaryDirectory() as wd:
        for method in ['ordered','cross']:
            exe=Path(wd)/method
            build('grids/'+method+'.cpp',exe,*(['-DINDEPENDENT'] if selection is None else []))
            for d,n in cases.items():
                if not production:n=200
                path=grid/f'{"grid" if production else "test"}{d}.txt'
                raw=call(exe,str(d),str(n),data=selection or b'').stdout
                rows=positive(d,n,raw)
                if selection is None:
                    # No exclusions. Check the two complete payments on every row.
                    assert all(a+c==b for i,j,a,b,c in rows)
                    assert [a[:4] for a in rows]==[a[:4] for a in positive(d,n,path.read_bytes())]
                else:
                    assert raw==path.read_bytes()
                print("Rebuilt",method,d,n,len(rows),flush=True)

def main():
    if not __debug__:raise SystemExit("Enable assertions")
    p=argparse.ArgumentParser(description=__doc__)
    for a in ['checks','full','base','grids']:p.add_argument('--'+a,action='store_true')
    o=p.parse_args()
    os.environ.setdefault('OMP_NUM_THREADS','2')
    for line in (here/'SHA256SUMS').read_text().splitlines():
        h,k=line.split('  ',1)
        assert sha256((here/k).read_bytes()).hexdigest()==h,k
    logs=StringIO()
    with redirect_stdout(logs):result=calculate()
    assert logs.getvalue()==(here/'ledger.txt').read_text()
    assert result==int((here/'endpoint.txt').read_text())
    print('Stand-alone numerator',result,flush=True)
    py('section/check.py','--ledger')
    py('mass/fine.py',expected='mass/fine.log')
    if o.checks or o.full:
        py('section/check.py')
        py('section/overlap.py',expected='section/overlap.log')
        compare_sections(o.full)
        py('checks/algebra.py',expected='checks/algebra.log')
        py('sieve/check.py',expected='sieve/check.txt')
        py('checks/examples.py',expected='checks/examples.log')
        py('checks/mask_check.py',expected='checks/mask.log')
        py('checks/small.py',expected='checks/small.log')
        py('checks/attack.py',grid/'ordered.cpp',expected='checks/attack.log')
        print('Sieve, masks, directed arithmetic and negative controls matched',flush=True)
        grids()
    if o.base or o.full:baseline()
    if o.grids or o.full:grids(True)
    print('PASS')
if __name__=='__main__':main()
