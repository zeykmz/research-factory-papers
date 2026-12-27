"""Reweight the first-tail lower sum by cells. Use --full to re-enumerate the fine grid."""
import argparse, os, subprocess, tempfile
from pathlib import Path
from fractions import Fraction as Q
from itertools import product
from math import ceil, floor
from collections import defaultdict

here=Path(__file__).resolve().parent

def small():
    # Independent corner evaluation, no common denominator for the affine forms.
    def levels(t,u,v):
        D=t+u+3*v
        if D<max((1+t)/2,1-2*t,(5-3*v)/8,1-3*(t+v)/2):
            return None
        Y=max(D,(17+6*v)/29,(7+6*u)/13,1-2*(u+v))
        J=min(1-t-2*v,(7+3*(t+u))/13,(5-3*(u-v))/8,
              (11-6*t+6*u)/17,(8+3*t)/14,Q(5,8))
        return D,Y,J
    F=10**9
    bins=defaultdict(lambda:[0,0])
    r=[Q(t,1000) for t in range(231)]
    for k,j,i in product(range(75,110),range(95,150),range(180,230)):
        if k>=j or not 600<=i+j+3*k<620:
            continue
        pts=[levels(*p) for p in product(r[i:i+2],r[j:j+2],r[k:k+2])]
        if None in pts:
            continue
        low,high,best=(op(z) for op,z in zip((min,max,min),zip(*pts)))
        if high>=best:
            continue
        a=Q(ceil(F*(high-low)/r[k]),F)
        b=Q(floor(F*(best-high)/r[k+1]),F)
        mass=Q(4-(i>=200)-(j>=125),7*1000**2)/(r[i+1]*r[j+1])
        mass*=1/r[k]-1/r[k+1]
        val=floor(10**18*mass*((a+b)-(a+b)**2-a+a**2))
        if val>0:
            cell=bins[5*(i//5),5*(j//5)]
            cell[0]+=1
            cell[1]+=val
    return [(1000,*p,*bins[p]) for p in sorted(bins)]

def rows(s):
    return [tuple(map(int,line.split())) for line in s.splitlines()]

def compute(root):
    den,*v=map(int,(root/'weights.txt').read_text().split())
    cuts,values=v[::2],v[1::2]
    assert cuts==sorted(set(cuts)) and len(cuts)==len(values)
    assert cuts[0]==125 and cuts[-1]==1000 and den>0
    assert all(x%5==0 or x>=250 for x in cuts)
    def w(a):
        return next((b for c,b in reversed(list(zip(cuts,values))) if c<=a),den)
    matrix=rows((here/'matrix.txt').read_text())
    original=rows((root/'first'/'first.txt').read_text())
    assert len(matrix)==len(set(r[:3] for r in matrix))
    assert all(n in (1000,128000) and t in range(180,230,5) and u in range(95,150,5)
               and c>0 and q>0 for n,t,u,c,q in matrix)
    out=[]
    for n in (1000,128000):
        for side in (0,1):
            cells=[row for row in matrix if row[0]==n and (row[1]>=200)==side]
            counts=sum(row[3] for row in cells)
            old=sum(row[4] for row in cells)
            assert (n,side,counts,old) in original
            value=sum(q*7*max(0,w(t)+w(u)-den)//(den*(4-side-(u>=125)))
                      for _,t,u,_,q in cells)
            out.append((n,side,counts,old,value))
    return out

def main():
    if not __debug__: raise SystemExit('Keep assertions enabled.')
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('--root',type=Path,default=here.parent)
    p.add_argument('--full',action='store_true')
    a=p.parse_args()
    out=compute(a.root)
    assert out==rows((here/'result.txt').read_text())
    print('Fine weighted numerator',sum(row[-1] for row in out[2:]),flush=True)
    data=rows((here/'matrix.txt').read_text())
    assert small()==[r for r in data if r[0]==1000]
    print('Independent corner calculation matches all coarse cells.',flush=True)
    with tempfile.TemporaryDirectory() as tmp:
        exe=str(Path(tmp)/'matrix')
        subprocess.run([os.getenv('CXX','g++'),'-O3','-std=c++17','-fopenmp',
                        str(here/'matrix.cpp'),'-o',exe],check=True)
        for n in ((1000,128000) if a.full else (1000,)):
            s=subprocess.check_output([exe,str(n)],text=True)
            assert rows(s)==[r for r in data if r[0]==n]
            print('Matched all grouped cells at N =',n,flush=True)

if __name__=='__main__':
    main()
