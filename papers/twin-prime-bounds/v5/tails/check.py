"""Compare the two low-tail implementations. Use --fine to recompute all production grids."""
from pathlib import Path
from tempfile import TemporaryDirectory
from math import comb, factorial
from fractions import Fraction
import os, argparse, subprocess
root=Path(__file__).resolve().parent
grids=[(4,2400,5,3),(5,1600,4,2),(6,1600,4,2),(7,1800,4,2)]
old=[8770817407,10791652581550,99135499229299,369087640824216]
small=[(2,1),(3,1),(4,2)]
def text(name):
    return (root/name).read_text().strip()
def same(left,right):
    if left!=right:
        raise ArithmeticError((left,right))
def binary(path,*args):
    env=dict(os.environ,OMP_NUM_THREADS=os.getenv('OMP_NUM_THREADS','3'))
    return subprocess.run([str(path),*map(str,args)],check=True,text=True,cwd=root,env=env,
                          stdout=subprocess.PIPE).stdout.strip()
def slice_moments():
    # Integrate 1 and sum(x) by inclusion-exclusion on shifted simplices.
    for m in range(2,6):
        for l in range(m):
            vol=moment=0
            for sign,s in [(1,l+1),(-1,l)]:
                for j in range(s+1):
                    p=sign*(-1)**j*comb(m,j)*Fraction((s-j)**m,factorial(m))
                    vol+=p
                    moment+=p*(j+Fraction(m*(s-j),m+1))
            same(moment/vol,Fraction(m*(l+1),m+1))
            same(vol*factorial(m),sum((-1)**j*comb(m+1,j)*(l+1-j)**m for j in range(l+1)))
def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--fine',action='store_true')
    fine=parser.parse_args().fine
    slice_moments()
    with TemporaryDirectory() as tmp:
        def build(name):
            exe=Path(tmp)/name
            subprocess.run(['g++','-O3','-std=c++17','-fopenmp',str(root/(name+'.cpp')),'-o',str(exe)],check=True)
            return exe
        low=build('low')
        direct=build('direct')
        same('\n'.join(binary(direct,b,c) for b,c in small),text('coarse.txt'))
        same('\n'.join(binary(low,d,200,b,c) for b,c in small for d in range(4,8)),text('coarse.txt'))
        print('Matched all twelve coarse rows and checked all slice means.',flush=True)
        new=[]
        for params in grids:
            d=params[0]
            data=text(f'g{d}.txt')
            vals=list(map(int,data.split()))
            same(vals[:-1],list(params))
            if fine:
                same(binary(low,*params),data)
                print('Matched production depth',d,flush=True)
            new.append(vals[-1])
        if not all(a>b for a,b in zip(new,old)):raise ArithmeticError(new)
        totals=[sum(old),sum(new),sum(new)-sum(old)]
        same(totals,list(map(int,text('sum.txt').split())))
        print('At scale 10^18, previous, replacement and net saving',*totals)
if __name__=='__main__':
    main()
