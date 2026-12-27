"""Replay the two additional gains from scratch. Requires GCC with OpenMP."""
import argparse, os, subprocess, tempfile
from pathlib import Path

root=Path(__file__).resolve().parent
p=argparse.ArgumentParser(description=__doc__)
p.add_argument('--fine',action='store_true',help='Also repeat the large jobs')
args=p.parse_args()
env=dict(os.environ,OMP_NUM_THREADS=os.getenv('OMP_NUM_THREADS','2'))
def launch(exe,*a):
    return subprocess.run([exe,*map(str,a)],cwd=root,check=True,text=True,
                          env=env,stdout=subprocess.PIPE).stdout.strip()
def check(s,name):
    if s!=(root/name).read_text().strip():
        raise ArithmeticError((name,s))
    print('matched',name,flush=True)
with tempfile.TemporaryDirectory() as wd:
    def build(s):
        target=Path(wd)/s
        subprocess.run(['g++','-O3','-std=c++17','-fopenmp',root/(s+'.cpp'),'-o',target],check=True)
        return target
    b=build('deeper')
    r=build('reflect')
    c=build('coarse')
    q=launch(c)
    check(q,'coarse.txt')
    for depth in (6,7):
        for n in (200,400):
            check(launch(b,depth,n),f'g{depth}-{n}.txt')
            u=launch(r,depth,n)
            check(u,f'r{depth}-{n}.txt')
            if n==200 and q.splitlines()[depth-4]!=f'{depth} {n} {u.split()[-1]}':
                raise ArithmeticError(depth)
    if args.fine:
        check(launch(b,6,1000),'g6-1000.txt')
        check(launch(b,7,800),'g7-800.txt')
        check(launch(r,6,1000),'r6-1000.txt')
        check(launch(r,6,1200),'r6-1200.txt')
        check(launch(r,7,800),'r7-800.txt')
