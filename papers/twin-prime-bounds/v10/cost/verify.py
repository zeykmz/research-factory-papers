"""Reconstruct the v9 third correction and compare all rows with the archived data."""
import argparse
from collections import Counter
from fractions import Fraction
from pathlib import Path
import subprocess
from tempfile import TemporaryDirectory

here=Path(__file__).resolve().parent
def inherited(root,i):
    return root/'prior' if (root/'prior').is_dir() else root.parent/f'v{i}'
v9=inherited(here.parent,9)
v7=inherited(inherited(v9,8),7)

def pairs(lines):
    a=[tuple(map(int,row.split())) for row in lines]
    d=Counter({(x,y):z for x,y,z in a})
    assert len(a)==len(d) and a==sorted(a)
    assert all(0<=y<=x<50 and z>0 for (x,y),z in d.items())
    return d

def old(file):
    first,*rows,tail=file.read_text().splitlines()
    assert first=='F(12)-f(12) upper x 1e13 = 22'
    data=pairs(rows)
    assert list(map(int,tail.split()))==[3,8000,2,sum(data.values())]
    return data

def verify():
    if not __debug__:raise RuntimeError('Assertions required')
    ref=old(v7/'grid'/'C.txt')
    removed=old(v9/'slab'/'C.txt')
    actual=pairs((here/'rows.txt').read_text().splitlines())
    # Counter.subtract preserves nonpositive entries.
    ref.subtract(removed)
    assert all(x>=0 for x in ref.values()) and set(actual)=={p for p,w in ref.items() if w}
    assert all(actual[i,j]==ref[i,j] for i in range(50) for j in range(i+1))
    log=(here/'replay.log').read_text().splitlines()
    assert log[-1]=='total '+str(sum(actual.values()))
    w=(v9/'weights.txt').read_text().splitlines()
    denom=int(w[0])
    def height(k):
        return next((int(l.split()[1]) for l in reversed(w[1:]) if int(l.split()[0])<=5*k),denom)
    def weighted(data):
        return sum(Fraction(7*z*max(0,height(i)+height(j)-denom),denom)
                   for (i,j),z in data.items())
    for j in range(50):
        for i in range(j,50):
            if height(i)+height(j)>denom:assert i+1+4*(j+1)<=200
    assert weighted(ref)+weighted(removed)==weighted(old(v7/'grid'/'C.txt'))
    print('ordered bins 1275, nonzero',len(actual),'matched, sum',sum(actual.values()))
    x=weighted(actual)
    print('weighted correction at 10^18',x,'ceiling',-(-x//1))
    return x

def replay(full):
    with TemporaryDirectory() as tmp:
        for n,name in [(1000,'small')]+([(8000,'rows')] if full else []):
            binary=Path(tmp)/name
            flags=(['-O2','-fsanitize=undefined','-fno-sanitize-recover=all']
                   if n==1000 else ['-O3'])
            subprocess.run(['g++','-std=c++17','-Wall','-Wextra','-fopenmp',*flags,
                            here/'cost.cpp','-o',binary],check=True)
            run=subprocess.run([binary,str(n)],capture_output=True,check=True)
            assert run.stdout==(here/(name+'.txt')).read_bytes()
            assert run.stderr==(here/('small.log' if n==1000 else 'replay.log')).read_bytes()
            print('rebuilt',n,'all terminal cells and diagnostic counts match',flush=True)

if __name__=='__main__':
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--full',action='store_true')
    parser.add_argument('--ledger',action='store_true')
    opts=parser.parse_args()
    verify()
    if not opts.ledger:replay(opts.full)
