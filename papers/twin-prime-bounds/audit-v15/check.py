"""Check that taking the deficit outside the unit-weight estimate preserves all coefficients."""
from pathlib import Path
from tempfile import TemporaryDirectory
from itertools import combinations
from math import prod, factorial
from collections import Counter
from fractions import Fraction as F
import subprocess as sp, sys, os, importlib.util
root=Path(__file__).resolve().parent
def run(base):
    spec=importlib.util.spec_from_file_location('mass',base/'mass/tensor.py')
    mass=importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mass)
    raw=(base/'base/weights.txt').read_bytes()
    D,*values=map(int,raw.split())
    cuts,w=values[::2],values[1:-1:2]
    assert D==100000
    with TemporaryDirectory() as t:
        p=Path(t)/'bins'
        sp.run([os.getenv('CXX','g++'),'-std=c++17','-O3','-fsanitize=undefined','-fno-sanitize-recover=all',root/'profiles.cpp','-o',p],check=True)
        rows=sp.run([p],input=raw,check=True,capture_output=True)
    print('Ordered profiles with positive volume')
    print(rows.stderr.decode(),end='')
    direct={}
    for line in rows.stdout.splitlines():
        r,*t,z,c=map(int,line.split())
        v=tuple(t)
        assert len(t)==r and v not in direct and 0<z<=7*D
        assert c==prod(factorial(k) for k in Counter(t).values())
        direct[v]=(z,c)
    print('Rank, positive, deficit > 1, deficit divided by symmetry > 1, largest numerator')
    for r in range(4,9):
        sub={v:out for v,out in direct.items() if len(v)==r}
        if r in (4,5):
            seen=0
            for v,z in mass.profiles(cuts,w,D,r):
                zd,c=sub.pop(v)
                seen+=1
                assert zd==z
                unit_first=F(zd,D*c)
                before=F(z*(factorial(r)//c),D*factorial(r))
                assert unit_first==before==7*F(z,7*D*c)
            assert seen=={4:29560,5:45796}[r]
        assert not sub
        vals=[(z,c) for v,(z,c) in direct.items() if len(v)==r]
        print(r,len(vals),sum(z>D for z,c in vals),sum(z>D*c for z,c in vals),max((z for z,c in vals),default=0))
    point=(186,196,201,206,211)
    v=tuple(next(i for i in range(len(w)) if cuts[i]<x<cuts[i+1]) for x in point)
    assert sum(point)==1000 and len(set(v))==5
    assert direct[v]==(110931,1)
    assert sum(w[i] for i in v)-D-sum(max(w[i]+w[j]-D,0) for i,j in combinations(v,2))==110931
    print('Distinct bins',v,'deficit',F(110931,D))
    print('Unchanged coefficients',len(direct))
    print('PASS')
if __name__=='__main__':
    if not __debug__:raise SystemExit('Enable assertions')
    run((Path(sys.argv[1]) if len(sys.argv)>1 else root.parent/'v14/compact').resolve())
