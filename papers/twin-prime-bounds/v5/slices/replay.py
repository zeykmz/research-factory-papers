"""Check the six small computations and the recorded sum. Optional --fine repeats both large grids."""
import argparse, os, subprocess, tempfile, sys
from pathlib import Path
here=Path(__file__).resolve().parent
env=dict(os.environ,OMP_NUM_THREADS=os.getenv('OMP_NUM_THREADS','2'))
def read(name):return (here/name).read_text().strip()
def invoke(exe,*a):
    return subprocess.run([str(exe),*map(str,a)],cwd=here,env=env,text=True,
                          check=True,stdout=subprocess.PIPE).stdout.strip()
def same(actual,expected):
    if actual!=expected:raise ArithmeticError((actual,expected))
def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('--fine',action='store_true')
    args=p.parse_args()
    if not __debug__:raise RuntimeError("keep assertions enabled")
    subprocess.run([sys.executable,"-B","proof_checks.py"],cwd=here,check=True)
    with tempfile.TemporaryDirectory() as tmp:
        def build(name):
            exe=Path(tmp)/name
            subprocess.run(['g++','-O3','-fopenmp','-std=c++17',str(here/(name+'.cpp')),'-o',str(exe)],check=True)
            return exe
        fast=build('slices')
        other=build('independent')
        checks=[(2,3),(4,3),(6,4)]
        expected=read('coarse.txt')
        same('\n'.join(invoke(other,b,k) for b,k in checks),expected)
        same('\n'.join(invoke(fast,d,200,b,k) for b,k in checks for d in (8,9)),expected)
        print('both implementations match at three settings per depth',flush=True)
        total=0
        for d,n,b,k in [(8,1200,7,3),(9,800,12,3)]:
            data=read(f'g{d}.txt')
            parts=list(map(int,data.split()))
            same(parts[:-1],[d,n,b,k])
            if parts[-1]<=0:raise ArithmeticError(parts)
            if args.fine:
                same(invoke(fast,d,n,b,k),data)
                print('matched',d,flush=True)
            total+=parts[-1]
        same(total,int(read('sum.txt')))
        print('new eighth and ninth total at scale 10^18',total)
        if total<=288326756294321:raise ArithmeticError('no improvement')
        print('additional saving over v3',total-288326756294321)
if __name__=='__main__':main()
