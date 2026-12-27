"""Verify eligibility recovery, block arithmetic and the v7 terminal comparison."""
import argparse
import os
from fractions import Fraction
from pathlib import Path
from subprocess import run
from tempfile import TemporaryDirectory

here=Path(__file__).resolve().parent
src=here.parent if not (here/'face32000.txt').is_file() else here

def rows(file):
    return [tuple(map(int,line.split())) for line in file.read_text().splitlines()]
def prev(v,n):
    for _ in range(n):
        v=v/'prior' if (v/'prior').is_dir() else v.parent/('v'+str(int(v.name[1:])-1))
    return v
def ledger(v9):
    v8=prev(v9,1)
    v7=prev(v9,2)
    def weights(d):
        (den,),*bins=rows(d/'weights.txt')
        return [next((z for a,z in reversed(bins) if a<=5*i),den) for i in range(50)],den
    w,den=weights(v9)
    assert (w,den)==weights(v8)
    assert all((i+1)+4*(j+1)<=200 for i in range(50) for j in range(i+1) if w[i]+w[j]>den)
    c=(v7/'grid/C.txt').read_text().splitlines()
    assert c[0]=='F(12)-f(12) upper x 1e13 = 22'
    assert c[-1].startswith('3 8000 2 ')
    blocks={}
    for line in c[1:-1]:
        i,j,val=map(int,line.split())
        assert (i,j) not in blocks
        blocks[i,j]=val
    assert sum(blocks.values())==int(c[-1].split()[-1])
    def score(d):
        return Fraction(sum(7*max(0,w[i]+w[j]-den)*val for (i,j),val in d.items()),den)
    old=score(blocks)
    assert -((-old)//1)==49937523182154069
    sc=(v9/'slab/C.txt').read_text().splitlines()
    assert sc[0]==c[0] and sc[-1].startswith('3 8000 2 ')
    cut={(i,j):x for i,j,x in (map(int,line.split()) for line in sc[1:-1])}
    for n in (2000,8000,32000):
        data=rows(src/f'face{n}.txt')
        assert [r[:2] for r in data]==sorted(set(r[:2] for r in data))
        assert all(0<=j<=i<50 and z>0 and q>0 for i,j,z,q in data)
        debit={(i,j):q for i,j,z,q in data}
        gain=score(debit)
        pos=sum(z for i,j,z,q in data if w[i]+w[j]>den)
        print('N, blocks, cells, positive-weight cells, raw numerator',n,len(data),sum(r[2] for r in data),pos,sum(debit.values()))
        if n<32000:continue
        assert set(cut).isdisjoint(debit)
        assert all(blocks[key]>=q for key,q in debit.items())
        assert -((-old)//1)-int(gain)>=old-gain
        print('Weighted recovery and lower numerator',gain,int(gain))
    return int(gain)

def rebuild(v9,full,replay):
    raw=sum(r[-1] for r in rows(src/'face32000.txt'))
    assert raw in (4320992810854,4326496055558)
    flags=['-DEXACT_PLANES'] if raw==4326496055558 else []
    v7=prev(v9,2)
    def compile_cpp(source,dest,*opts):
        run([os.getenv('CXX','g++'),'-std=c++17','-O3',source,'-o',dest,*opts],check=True)
    def test(exe,n):
        return run([exe,str(n)],check=True,capture_output=True)
    with TemporaryDirectory() as d:
        tmp=Path(d)
        compile_cpp(here/'planes.cpp',tmp/'other',*flags)
        if replay:compile_cpp(src/'face.cpp',tmp/'main')
        for n in ([2000,8000,32000] if full else [2000,8000]):
            expected=(src/f'face{n}.txt').read_bytes()
            data=test(tmp/'other',n)
            print(data.stderr.decode().strip(),flush=True)
            assert data.stdout==expected
            if replay:assert test(tmp/'main',n).stdout==expected
        if full:
            compile_cpp(here/'planes.cpp',tmp/'audit',*flags,'-DCHECK_V7','-I',v7/'grid','-Wno-return-type')
            out=test(tmp/'audit',32000)
            assert out.stdout==b'F(12)-f(12) upper x 1e13 = 22\n'+expected
            assert out.stderr==data.stderr
            print('All v7 table entries agree. No positive recovery exceeded its v7 terminal price.')

if __name__=='__main__':
    if not __debug__:raise SystemExit('Assertions required.')
    arg=argparse.ArgumentParser(description=__doc__)
    arg.add_argument('--v9',type=Path)
    arg.add_argument('--checks',action='store_true')
    arg.add_argument('--full',action='store_true')
    arg.add_argument('--replay',action='store_true',help='also run face.cpp')
    a=arg.parse_args()
    root=src.parent
    v9=a.v9.resolve() if a.v9 else (root/'prior' if (root/'prior').is_dir() else root/'v9')
    if not (v9/'weights.txt').exists():v9=root.parent/'v9'
    os.environ['OMP_NUM_THREADS']='1'
    ledger(v9)
    if a.checks or a.full:rebuild(v9,a.full,a.replay)
