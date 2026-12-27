"""Check all three bounds, with optional numerical replays."""
from pathlib import Path
import argparse
import contextlib
import hashlib
import io
import os
import subprocess as sp
import sys
import tempfile
from account import here as root, v9, v7, calculate, rows

def run(program,*args):
    p=root/program
    out=sp.check_output([sys.executable,'-B',p,*args],cwd=p.parent)
    print(out.decode().rstrip(),flush=True)
    return out

def verify():
    for s in (root/'SHA256SUMS').read_text().splitlines():
        digest,file=s.split('  ',1)
        if hashlib.sha256((root/file).read_bytes()).hexdigest()!=digest:raise ValueError(file)
    out=io.StringIO()
    with contextlib.redirect_stdout(out):v=calculate()
    assert out.getvalue()==(root/'account.txt').read_text()
    assert [v]==rows('endpoints.txt') and [(v[0],)]==rows('endpoint.txt')
    print(out.getvalue(),end='',flush=True)
    assert run('cross.py')==(root/'endpoints.txt').read_bytes()
    run('moment/verify.py','--depth','4','5','6','7')
    print('both ledgers match',flush=True)

def brief():
    def check(x,file):assert x==(root/file).read_bytes(),file
    weights=v9/'weights.txt'
    assert run('brief/coarse.py',weights)==(root/'brief/coarse.log').read_bytes()
    with tempfile.TemporaryDirectory() as tmp:
        def build(p,name,*extra):
            exe=Path(tmp)/name
            sp.run([os.environ.get('CXX','g++'),'-std=c++17','-O3','-fopenmp',root/p,'-o',exe,*extra],check=True)
            return exe
        x=build('brief/brief.cpp','first')
        check(sp.check_output([x,'5000'],input=weights.read_bytes()),'brief/brief5000.log')
        source=(v7/'grid/by_pair.cpp').read_text()
        assert source.count('N/8-1')==1
        src=Path(tmp)/'truncated.cpp'
        src.write_text(source.replace('N/8-1','3*N/25-1'))
        for exe in [build(src,'old','-I',v7/'grid'),build('moment/reflect.cpp','new')]:
            for d,n in [(4,1000),(5,800)]:
                check(sp.check_output([exe,str(d),str(n)]),f'short/g{d}.txt')
                print('matched',exe.name,d,n,flush=True)
    run('briefcheck/verify.py')

if __name__=='__main__':
    if not __debug__:raise SystemExit('Enable assertions')
    p=argparse.ArgumentParser(description=__doc__)
    for key in ['short','checks','full','prior']:p.add_argument('--'+key,action='store_true')
    o=p.parse_args()
    os.environ.setdefault('OMP_NUM_THREADS','3')
    verify()
    if o.prior:run(v9/'verify.py')
    if o.short or o.checks or o.full:brief()
    if o.checks or o.full:
        run('cost/verify.py',*(['--full'] if o.full else []))
        run('moment/verify.py',*(['--full'] if o.full else ['--coarse','--strips']))
        face=run('face/verify_face.py','--full','--replay')
        assert face==(root/'face/run.log').read_bytes()
    print('PASS')
