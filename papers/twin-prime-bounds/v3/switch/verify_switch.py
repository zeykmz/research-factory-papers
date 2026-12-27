"""Check the switched contribution using the v2 unsieved mass. The --checks
option rebuilds two coarse third-level tables. The --full option replays
all production grids from scratch. Requires GCC with OpenMP for either.
"""
from pathlib import Path
from fractions import Fraction as F
import argparse, os, subprocess, tempfile, math
root=Path(__file__).resolve().parent
def need(t,why):
    if not t:raise ArithmeticError(why)
def read(name):return (root/name).read_text().strip()
def run(*cmd):
    env=dict(os.environ,OMP_NUM_THREADS=os.getenv('OMP_NUM_THREADS','2'))
    return subprocess.run(cmd,text=True,stdout=subprocess.PIPE,check=True,env=env,cwd=root).stdout.strip()
def check(name,s):
    need(s==read(name),name)
    print('matched',name,flush=True)
def replay(full):
    with tempfile.TemporaryDirectory() as tmp:
        def build(s):
            exe=Path(tmp)/s
            run('g++','-O3','-std=c++17','-fopenmp',s+'.cpp','-o',exe)
            return exe
        table=str(Path(tmp)/'table')
        slots=build('slots')
        audit=build('audit')
        check('slots1.log',run(slots,'1000',table))
        check('audit.log',run(audit,table))
        if not full:return
        check('c8.log',run(build('precision'),'8000','2'))
        early=build('early')
        late=build('late')
        for j,n in enumerate([3200,1600,800,600],4):
            check(f'sector{j}.log',run(early if j<6 else late,str(j),str(n)))
        check('slots4.log',run(slots,'4000',table))
        check('result4.log',run(build('price'),table,str(root)))
def total():
    b=3211533703347000000
    need(read('c8.log').splitlines()==['F(12)-f(12) upper x 1e13 = 4000','C 8000 2 54116282346118231'],'third')
    c=54116282346118231
    need(2*1000*(1+6+18)*10**18<math.factorial(100),'cutoff')
    g=0
    for j,n in enumerate([3200,1600,800,600],4):
        entries=[tuple(map(int,l.split())) for l in read(f'sector{j}.log').splitlines()]
        a,d,h=entries[0]
        ids=set()
        s=0
        for i,u,v,t in entries[1:]:
            need(0<=v<=u<=i<20 and v<13 and (i,u,v) not in ids and t>0,'sector')
            ids.add((i,u,v));s+=t
        need(a==j and d==n and s==h and h>0,'sector sum')
        g+=h
    need(0<g<c,'gains')
    k=(b+c+1-g+999999)//1000000
    rows=read('result4.log').splitlines()
    head=rows[0].split()
    need(len(rows)==3 and head==f'base savings {g} upper cap {k} columns {head[-1]}'.split(),'cap')
    credit=0
    for r,expected in [(4,1247838),(5,6538694)]:
        length,count,control,best=map(int,rows[r-3].split())
        need(length==r and count==expected and 0<control<=best,'cells')
        credit+=best
    mass=F(29020843042,10**12)
    v=mass*F(k,10**12)-F(credit,10**18)
    numerator=-(-v.numerator*10**18//v.denominator)
    need(0<numerator<93693214831420125,'improvement')
    return k,credit,numerator
if __name__=='__main__':
    ap=argparse.ArgumentParser(description=__doc__)
    ap.add_argument('--checks',action='store_true')
    ap.add_argument('--full',action='store_true')
    args=ap.parse_args()
    if args.checks or args.full:replay(args.full)
    k,cred,v=total()
    print('Uniform cap x 1e12',k)
    print('Total new credit x 1e18',cred)
    print('New switched upper numerator x 1e18',v)
    print('Improvement from v2 x 1e18',93693214831420125-v)
