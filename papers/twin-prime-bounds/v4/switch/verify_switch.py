"""Check the switched contribution and the slice probabilities. The --checks
option rebuilds two coarse third-level tables. The --full option replays
all production grids from scratch. Requires GCC with OpenMP for either.
"""
from pathlib import Path
from fractions import Fraction as F
import argparse, hashlib, sys, os, subprocess, tempfile, math
root=Path(__file__).resolve().parent
def need(t,why):
    if not t:raise ArithmeticError(why)
def read(name):return (root/name).read_text().strip()
def run(*cmd):
    env=dict(os.environ,OMP_NUM_THREADS='2')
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
        reg=build('regional')
        zero=build('inactive')
        for j,n in enumerate([10000,3600,1600,800,600],3):
            check(f'sector{j}.log',run(zero,str(n)) if j==3 else run(reg,str(j),str(n)))
        check('slots4.log',run(slots,'4000',table))
        if sys.byteorder=='little':
            need(hashlib.sha256(Path(table).read_bytes()).hexdigest()=='f7d507c9717a16f7d2a3a040e33a98f229768ae183cab6d42c872fceb194c0ad','table bytes')
        check('result.log',run(build('average'),table,str(root)))
def slices():
    # Inclusion-exclusion across the coordinates exceeding one in a
    # nonnegative slice. After a unit translation of each such coordinate
    # the fraction in a subset has the beta(m,r-m) law.
    from math import comb, factorial
    for r in [4,5]:
        for j in range(1,r):
            for m in range(1,r):
                l=max(0,j-r+m)
                h=min(j,m)
                need(0<=F(m*j,r)-l<=h-l<=2,'slice range')
                if h-l<2:continue
                low=allvol=F(0)
                for a in range(m+1):
                    for b in range(r-m+1):
                        t=j-a-b
                        if t<=0:continue
                        weight=(-1)**(a+b)*comb(m,a)*comb(r-m,b)*t**(r-1)
                        u=min(F(1),max(F(0),F(l+1-a,t)))
                        prob=sum(comb(r-1,i)*u**i*(1-u)**(r-1-i) for i in range(m,r))
                        low+=weight*prob
                        allvol+=weight
                need(allvol==(4 if r==4 else 11),'Eulerian volume')
                need(low/allvol==(F(1,2) if r==4 else F(8 if m==j else 3,11)),'slice split')
                need((126-r+j)>=(124 if r==4 else 123),'density')
def total():
    slices()
    b=3211533703347000000
    need(read('c8.log').splitlines()==['F(12)-f(12) upper x 1e13 = 4000','C 8000 2 54116282346118231'],'third')
    c=54116282346118231
    need(2*1000*(1+6+18)*10**18<math.factorial(100),'cutoff')
    g=0
    for j,n in enumerate([10000,3600,1600,800,600],3):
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
    rows=read('result.log').splitlines()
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
    need(0<numerator<93455981933659094,'improvement')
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
    print('Improvement from v3 x 1e18',93455981933659094-v)
