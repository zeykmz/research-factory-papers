"""Exact arithmetic, integrity checks, small independent tests and full replay."""
from pathlib import Path
from fractions import Fraction
import argparse, hashlib, subprocess, os, sys, tempfile, math
base=Path(__file__).resolve().parent
env=dict(os.environ,OMP_NUM_THREADS=os.getenv('OMP_NUM_THREADS','4'))
def need(ok,why):
    if not ok:raise ValueError(why)
def read(name):return (base/name).read_text().strip()
def run(*args,cwd=base):
    return subprocess.run(list(map(str,args)),cwd=cwd,env=env,check=True,stdout=subprocess.PIPE,text=True).stdout.strip()
def up(x,d):return -(-x//d)
def fmt(x):return f'{x//10**18}.{x%10**18:018d}'
def integrity():
    rows=read('SHA256SUMS').splitlines()
    for row in rows:
        key,name=row.split('  ',1)
        need(hashlib.sha256((base/name).read_bytes()).hexdigest()==key,name)
    print('SHA-256 matches',len(rows),'files')
def tally():
    b=read('weights/baseline.txt').splitlines()
    c=read('quadrature/final.txt').splitlines()
    need(b[0]==c[0]=='F(12)-f(12) upper x 1e13 = 4000','tables')
    need(b[1].split()[:2]==['B','60000'] and c[2].split()[:3]==['C','8000','2'],'grids')
    B=int(b[1].split()[-1]);C=int(c[2].split()[-1])
    need(2*1000*(1+6+18)*10**18<math.factorial(70),'cutoff')
    G=[]
    for j,n,key in [(4,6000,'finest'),(5,2600,'finest')]:
        a,k,g=map(int,read(f'direct/{j}-{key}.txt').split())
        need((a,k)==(j,n) and g>0,'fourth or fifth')
        G.append(g)
    for j,n in [(6,1200),(7,800)]:
        line=read(f'levels/r{j}-{n}.txt')
        need(line.startswith(f'reflected depth {j} grid {n} min {n//50} gain * 10^18 >= '),'sixth or seventh')
        G.append(int(line.split()[-1]))
    need(min(G)>0 and sum(G)<C,'excess correction')
    cap=int(run(sys.executable,'switch/verify_switch.py','--cap'))
    need(cap==3238255534401,'switch cap')
    data=read('weights/mass.txt').splitlines()
    need([tuple(map(int,l.split()[:2])) for l in data[:5]]==[(3,0),(4,44),(5,56),(6,0),(7,0)],'profiles')
    mass=Fraction(data[5].split()[-1])
    M=up(mass.numerator*10**12,mass.denominator)
    need(0<M==int(data[6].split()[-1])==29020843042,'mass')
    need(read('weights/recount.txt')==read('weights/credit.txt'),'two tallies disagree')
    rows=[list(map(int,l.split())) for l in read('weights/credit.txt').splitlines()]
    need(len(rows)==2,'two sections')
    for row,r,hits in zip(rows,[4,5],[1247838,6538694]):
        need(len(row)==6 and row[:4]==[r,1000,cap,hits] and 0<row[4]<=row[5],'credit')
    gain=sum(row[-1] for row in rows)
    S=up(M*cap,10**6)-gain
    need(0<S<10**17,'switch budget')
    value=B+C+1-sum(G)+S
    print('B, C, cutoff',B,C,1)
    print('G4 through G7',*G)
    print('mass and cap at scale 10^12',M,cap)
    print('section count',sum(row[3] for row in rows),'credit',gain,'S',fmt(S))
    print('upper coefficient <=',fmt(value))
    for name,old in [('v1 direct',3174338094656696315),('v1 alternative',3173112103139756006)]:
        need(value<old,'comparison')
        print('decrease from',name,fmt(old-value))
    return value
def repeat(full):
    with tempfile.TemporaryDirectory() as td:
        built=set()
        def check(src,args,log=None):
            exe=Path(td)/Path(src).stem
            if src not in built:
                run('g++','-O3','-fopenmp','-std=c++17',base/src,'-o',exe)
                built.add(src)
            out=run(exe,*args)
            if log:
                need(out==read(log),log)
                print('matched',log,flush=True)
            return out
        def py(src,*args):
            path=base/src
            return run(sys.executable,path.name,*args,cwd=path.parent)
        need(py('quadrature/audit.py')==read('quadrature/audit.txt'),'sampled quadrature')
        print('matched decimal checks',flush=True)
        print(py('levels/replay_deeper.py'),flush=True)
        for j in (4,5):
            need(check('direct/reflection.cpp',[j,200])==read('levels/coarse.txt').splitlines()[j-4],'coarse')
        need(py('switch/sections.py',3238255534401)==read('switch/independent.log')==read('switch/cells400.log'),'independent sections')
        need(py('switch/verify_switch.py')==read('switch/result.log'),'control')
        print('matched all four coarse gains and original-weight controls',flush=True)
        if not full:return
        check('weights/baseline.cpp',[60000],'weights/baseline.txt')
        vals=py('weights/mass.py',6000).splitlines()
        need(vals[-2:]==read('weights/mass.txt').splitlines()[-2:],'exact mass')
        need([row.split()[:2] for row in vals[:5]]==[row.split()[:2] for row in read('weights/mass.txt').splitlines()[:5]],'counts')
        need(py('weights/cross_mass.py')==read('weights/cross_mass.txt'),'Newton mass')
        print('matched both exact mass calculations',flush=True)
        check('weights/credit.cpp',[1000,3238255534401],'weights/credit.txt')
        check('weights/recount.cpp',[],'weights/recount.txt')
        check('quadrature/precision.cpp',[8000,2,100000],'quadrature/final.txt')
        check('switch/sift.cpp',[8000,3200,1600],'switch/fine.log')
        for j,n in [(4,2400),(5,1400)]:
            check('switch/mirror.cpp',[j,n],f'switch/m{j}.log')
        for j,n in [(6,1000),(7,600)]:
            check('switch/deepsift.cpp',[j,n],f'switch/g{j}.log')
        for j,n,name in [(4,6000,'finest'),(5,2600,'finest')]:
            check('direct/reflection.cpp',[j,n],f'direct/{j}-{name}.txt')
        for j,n in [(6,1200),(7,800)]:
            check('levels/reflect.cpp',[j,n],f'levels/r{j}-{n}.txt')
if __name__=='__main__':
    need(__debug__,'run without -O')
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--checks',action='store_true',help='also recompile and run independent small tests')
    parser.add_argument('--full',action='store_true',help='also regenerate the large integer bounds (expensive)')
    args=parser.parse_args()
    integrity()
    need(tally()==int(read('endpoint.txt')),'final integer')
    if args.checks or args.full:repeat(args.full)
    print('OK')
