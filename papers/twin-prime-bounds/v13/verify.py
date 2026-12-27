"""Rebuild the latest ledger or repeat all new calculations in an extracted archive."""
import argparse, os, sys, subprocess as sp, tempfile
from hashlib import sha256
from pathlib import Path
from concurrent.futures import ThreadPoolExecutor
from account import earlier, root, calculate, capture, cases
from cross.check_geometry import check

def call(*args,input=None,expected=None):
    r=sp.run(args,input=input,capture_output=True)
    if r.returncode:
        print(r.stdout.decode()[-1024:],r.stderr.decode()[-1024:],file=sys.stderr)
        r.check_returncode()
    if expected is not None:assert r.stdout==expected.read_bytes(),expected
    return r

def py(path,*args,**kwargs):
    return call(sys.executable,'-B',root/path,*args,**kwargs)

def compile_file(src,dest):
    call(os.getenv('CXX','g++'),'-std=c++17','-O3','-fopenmp','-Wno-return-type',
         '-I',earlier(12)/'density',root/src,'-o',dest)

def direct():
    cross=root/'cross'
    with tempfile.TemporaryDirectory() as wd:
        exe=Path(wd)/'direct'
        compile_file('cross/open.cpp',exe)
        for d,n in cases.items():
            call(exe,str(d),str(n),input=selection.read_bytes(),expected=cross/f'grid{d}.txt')
            print('Disjoint cells matched',d,flush=True)

def reverse():
    cross=root/'cross'
    with tempfile.TemporaryDirectory() as wd:
        py('cross/cross.py','--v12',earlier(12),'--v9',earlier(9),'--v6',earlier(6),
           '--output',wd,'--check',cross,expected=cross/'ledger.txt')
        for f in Path(wd).iterdir():assert f.read_bytes()==(cross/f.name).read_bytes(),f.name
        assert len(list(Path(wd).iterdir()))==12
    print('Intersecting cells and geometric counts matched',flush=True)

def withdrawals():
    cross=root/'cross'
    with tempfile.TemporaryDirectory() as wd:
        exe=Path(wd)/'withdraw'
        compile_file('cross/withdraw.cpp',exe)
        stats=b''
        for d,n in cases.items():
            run=call(exe,str(d),str(n),input=selection.read_bytes(),expected=cross/f'orig{d}.txt')
            stats+=run.stderr
        assert stats==(cross/'withdraw.txt').read_bytes()
    print('Old weighted withdrawals matched',flush=True)

def tensor(name):
    py('mass/tensor.py',earlier(9)/'weights.txt',name,expected=root/f'mass/{name}.log')
    print('Density polynomials matched',name,flush=True)

def fine():
    py('mass/fine.py',earlier(9)/'weights.txt',expected=root/'mass/fine.log')
    print('Both fine-section sums matched',flush=True)

def switched(opts):
    a=['--v9',earlier(9),'--full' if opts.full else '--checks']
    if opts.table:a+=['--table',opts.table]
    py('switch/verify.py',*a)
    print('Both stop calculations matched' if opts.full else 'Stop tables matched',flush=True)

selection=earlier(6)/'third/selected.txt'
def main():
    if not __debug__:raise SystemExit('Enable assertions')
    p=argparse.ArgumentParser(description=__doc__)
    for k in ['prior','checks','full','parallel']:p.add_argument('--'+k,action='store_true')
    p.add_argument('--table',type=Path,help='Optional v4 slot table, validated against its SHA-256')
    opts=p.parse_args()
    os.environ.setdefault('OMP_NUM_THREADS','2')
    for row in (root/'SHA256SUMS').read_text().splitlines():
        h,name=row.split('  ',1)
        if sha256((root/name).read_bytes()).hexdigest()!=h:raise ValueError(name)
    z=capture(calculate,'account.txt')
    assert (root/'endpoint.txt').read_text()==str(z)+'\n'
    print('Numerator at scale 10^18',z,flush=True)
    check(selection,root/'cross')
    py('mass/fine.py',expected=root/'mass/fine.log')
    if opts.prior:
        print(py(earlier(12)/'verify.py','--prior').stdout.decode().splitlines()[-1],'prior',flush=True)
    if opts.full or opts.checks:
        with tempfile.TemporaryDirectory() as wd:
            out=Path(wd)/'affine'
            compile_file('switch/affcheck.cpp',out)
            call(out,expected=root/'switch/affcheck.txt')
        print('Affine envelope checked at 120000',flush=True)
        jobs=[lambda: switched(opts)]
        if opts.full:jobs+=[direct,reverse,withdrawals,fine,lambda:tensor('upper'),lambda:tensor('lower')]
        with ThreadPoolExecutor(max_workers=len(jobs) if opts.parallel else 1) as pool:
            for f in [pool.submit(j) for j in jobs]:f.result()
    print('PASS',flush=True)

if __name__=='__main__':main()
