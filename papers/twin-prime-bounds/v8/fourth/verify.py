"""Recompute small cells and reweight all grids. Add --full for all enumerations."""
from pathlib import Path
import argparse, os, subprocess, tempfile, sys
sys.dont_write_bytecode=True
import independent

here=Path(__file__).resolve().parent
settings=[(1000,1),(2000,1),(4000,2),(8000,4),(16000,4)]

def rows(text):
    return [tuple(map(int,line.split())) for line in text.splitlines()]

def read(name):
    return rows((here/name).read_text())

def reweight(matrix,path):
    den,*v=map(int,Path(path).read_text().split())
    cuts,weights=v[::2],v[1::2]
    assert len(cuts)==len(weights) and cuts==sorted(set(cuts))
    assert 120<=cuts[0]<=125 and cuts[-1]==1000 and weights[-1]==0
    assert den>0 and all(0<=w<=den for w in weights)
    assert all(x%5==0 or x>=220 for x in cuts)
    def weight(i):
        return next((w for x,w in reversed(list(zip(cuts,weights))) if x<=5*i),den)
    def price(i,j,v):
        return v*max(0,weight(i)+weight(j)-den)//den
    output=[]
    for n,h in settings:
        data=[r[2:] for r in matrix if r[:2]==(n,h)]
        total=sum(price(i,j,v) for i,j,c,v in data)
        outer=sum(price(i,j,v) for i,j,c,v in data if i<36)
        output.append((n,h,len(data),sum(x[2] for x in data),total,outer))
    return output

def main():
    if not __debug__:
        raise SystemExit('Keep assertions enabled.')
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('--full',action='store_true')
    p.add_argument('--weights',type=Path,default=here/'v7.txt')
    args=p.parse_args()
    matrix=read('matrix.txt')
    assert matrix==sorted(matrix) and len({r[:4] for r in matrix})==len(matrix)
    assert all((n,h) in settings and 34<=i<44 and 20<=j<39 and i>=j and c>0 and v>0
               for n,h,i,j,c,v in matrix)
    assert read('result.txt')==reweight(matrix,here/'v7.txt')
    print('Grid, step, bins, positive triples, weighted total, portion below .180')
    for row in reweight(matrix,args.weights): print(*row,flush=True)
    assert independent.compute()==[r for r in matrix if r[0]==1000]
    print('Every coarse count and numerator matches the rational calculation.',flush=True)
    with tempfile.TemporaryDirectory() as tmp:
        for version in ['child','sweep']:
            exe=str(Path(tmp)/version)
            subprocess.run([os.getenv('CXX','g++'),'-O3','-std=c++17','-fopenmp',
                            str(here/(version+'.cpp')),'-o',exe],check=True)
            for n,h in (settings if args.full else settings[:3]):
                a=subprocess.check_output([exe,str(n),str(h)],text=True)
                assert rows(a)==[r for r in matrix if r[0]==n]
                print('Reproduced',version,n,h,flush=True)
if __name__=='__main__':
    main()
