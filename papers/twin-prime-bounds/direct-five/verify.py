"""Check stored sums, or regenerate the two independent calculations."""
import argparse
import hashlib
import os
import subprocess
import sys
from pathlib import Path
from tempfile import TemporaryDirectory
root=Path(__file__).resolve().parent
def read(name):
    return (root/name).read_bytes()
def ints(name):
    return [tuple(map(int,r.split())) for r in read(name).splitlines()]
def account():
    assert hashlib.sha256(read('base/weights.txt')).hexdigest()=='5a92b376170dfbb5f405a255277dbf608a3eef4f40b3a01b6a0c9d1f1e96602c'
    assert read('base/sums.txt')+read('slices.txt')==read('check/joint.txt')
    (x,y,z,B),(m,C)=ints('base/sums.txt')
    assert x-y+z==B==3049112845227181922 and m==10000 and C==52447736819282454
    slices=ints('slices.txt')
    assert [r[:2] for r in slices]==[(r,j) for r in (4,5) for j in range(1,r)]
    assert sum(r[2] for r in slices)==8650910
    cost=sum(r[3] for r in slices)
    assert cost==93857359358271711
    for n,size,target in ((200,363,1806044350172384),(1000,567,16314402763594651),(1400,571,18683784612649955)):
        *rows,footer=ints(f'g{n}.txt')
        assert rows==ints(f'check/r{n}.txt') and len(rows)==size
        assert [r[:2] for r in rows]==sorted(set(r[:2] for r in rows))
        assert all(4<=j<=i<50 and g>0 for i,j,g in rows)
        gain=sum(r[2] for r in rows)
        assert footer==(n,gain) and gain==target
        print('Mesh, rows, fifth deduction',n,size,gain)
    total=B+C+cost+1-gain
    print('B, C, product, boundary, deduction',B,C,cost,1,gain)
    print('Result at scale 10^18',total)
    assert total==3176734156792086133
    assert 3176883000000000000-total==148843207913867
def run(*args,expected,data=b''):
    p=subprocess.run(list(args),input=data,stdout=subprocess.PIPE,check=True)
    assert p.stdout==read(expected),expected
    print('Matched',expected,flush=True)
def regen(mode):
    full=mode=='full'
    weights=read('base/weights.txt')
    os.environ.setdefault('OMP_NUM_THREADS','2')
    with TemporaryDirectory() as folder:
        exe=Path(folder)/'calc'
        cells=Path(folder)/'cells'
        def build(src):
            subprocess.run(['g++','-O3','-std=c++17','-fopenmp',root/src,'-o',exe],check=True)
        if mode!='main':
            run(sys.executable,'-B',root/'sieve/check.py',expected='sieve/check.txt')
        if mode!='check':
            build('base/brief.cpp')
            run(exe,'10000',data=weights,expected='base/sums.txt')
        build('shortmass.cpp')
        run(exe,data=weights,expected='slices.txt')
        if full:
            build('check/separate.cpp')
            run(exe,data=weights,expected='check/joint.txt')
        sizes=(200,1000,1400) if full else (200,) if mode=='check' else (1400,)
        build('only.cpp')
        for n in sizes:
            run(exe,str(n),data=weights,expected=f'g{n}.txt')
        if mode!='main':
            build('check/reverse.cpp')
            for n in sizes:
                run(exe,str(n),root/'base/weights.txt',*([cells] if n==200 else []),expected=f'check/r{n}.txt')
            run(sys.executable,'-B',root/'check/trace.py','--cells',cells,expected='check/trace.log')
if __name__=='__main__':
    if not __debug__:sys.exit('Enable assertions')
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('mode',nargs='?',choices=('main','check','full'))
    mode=p.parse_args().mode
    files=read('SHA256SUMS').decode().splitlines()
    assert len(files)>=20 and len(set(files))==len(files)
    for line in files:
        digest,name=line.split('  ')
        assert hashlib.sha256(read(name)).hexdigest()==digest,name
    account()
    if mode:regen(mode)
    print('PASS')
