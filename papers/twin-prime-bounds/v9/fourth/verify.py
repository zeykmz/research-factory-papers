"""Check every grid total, repeat two independent C++ sweeps and verify a new weight."""
from pathlib import Path
from subprocess import run,check_output
from tempfile import TemporaryDirectory
import argparse,os
P=Path(__file__).resolve().parent
cases=((1000,1),(2000,1),(4000,2),(8000,4))
def rows(f):
    return [tuple(map(int,s.split())) for s in (P/f).read_text().strip().splitlines()]
def recompute(file):
    d,*s=map(int,file.read_text().split())
    assert d>0 and len(s)%2==0 and s[:1]==[120] and s[-2:]==[1000,0]
    cuts,w=s[::2],s[1::2]
    assert all(x%5==0 or x>=220 for x in cuts) and cuts==sorted(set(cuts))
    assert all(0<=x<=d for x in w)
    def price(i):
        return next((v for a,v in reversed(list(zip(cuts,w))) if a<=5*i),d)
    out=[]
    grid=rows('matrix.txt')
    assert grid==sorted(grid) and len({a[:4] for a in grid})==len(grid)
    assert all((n,h) in cases and 34<=i<44 and 20<=j<39 and i>=j and c>0 and q>0
               for n,h,i,j,c,q in grid)
    for n,h in cases:
        a=[(i,j,c,q) for m,x,i,j,c,q in grid if (m,x)==(n,h)]
        weighted=sum(q*max(0,price(i)+price(j)-d)//d for i,j,c,q in a)
        out.append((n,h,len(a),sum(c for i,j,c,q in a),sum(q for i,j,c,q in a),weighted))
    return out
def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--full',action='store_true')
    parser.add_argument('--weights',type=Path,default=P.parent/'weights.txt')
    args=parser.parse_args()
    tab=rows('matrix.txt')
    answer=recompute(args.weights)
    assert answer==rows('result.txt')
    for row in answer:print(*row,flush=True)
    os.environ.setdefault('OMP_NUM_THREADS','2')
    with TemporaryDirectory() as d:
        for source in ['child','sweep']:
            exe=Path(d)/source
            run([os.environ.get('CXX','g++'),'-std=c++17','-O3','-fopenmp',P/(source+'.cpp'),'-o',exe],check=True)
            for n,h in cases if args.full else cases[:2]:
                b=check_output([exe,str(n),str(h)],text=True)
                assert [tuple(map(int,l.split())) for l in b.splitlines()]==[r for r in tab if r[0]==n]
                print(source,n,h,'verified',flush=True)
if __name__=='__main__':
    if not __debug__:raise SystemExit("Enable assertions")
    main()
