"""Check the two triple estimates, the dual bound and the updated upper coefficient."""
from pathlib import Path
from contextlib import redirect_stdout
from io import StringIO
import os, sys, hashlib, tempfile, argparse, subprocess as sp
from account import calculate, here, v10, v9

def run(name,*args,output=None):
    p=here/name
    value=sp.check_output([sys.executable,'-B',p,*args],cwd=p.parent)
    if output:assert value==(here/output).read_bytes(),name
    print(value.decode().rstrip(),flush=True)

def replay(full):
    with tempfile.TemporaryDirectory() as folder:
        def build(path,*opts):
            exe=Path(folder)/Path(path).stem
            sp.run([os.getenv('CXX','g++'),'-O3','-std=c++17',here/path,*opts,'-o',exe],check=True)
            return exe
        for name,reference in [('direct','payment'),('ratio','ratio')]:
            exe=build('mass/'+name+'.cpp','-lgmpxx','-lgmp')
            p=sp.run([exe,v9/'weights.txt',here/'coefficients.txt'],capture_output=True,check=True)
            assert p.stderr==(here/'mass/counts.txt').read_bytes()
            rows=sorted(s for s in (here/'mass'/(reference+'.txt')).read_text().splitlines()
                        if s.startswith(('positive slices','mass ','charge ')))
            assert rows==sorted(p.stdout.decode().splitlines())
            if name=='direct':assert p.stdout==(here/'mass/direct.txt').read_bytes()
            print('GMP payment',name,rows[0],flush=True)
        prod=build('secant/secant.cpp')
        ctrl=build('secant/independent.cpp','-lgmpxx','-lgmp')
        for n in ([5000,20000,60000] if full else [5000]):
            f=here/f'secant/s{n}.txt'
            assert sp.check_output([prod,str(n)])==f.read_bytes()
            r=sp.run([ctrl,str(n),f],capture_output=True,check=True)
            assert r.stdout==f.read_bytes() and r.stderr==(here/f'secant/log{n}.txt').read_bytes()
            print('both grids match',n,flush=True)
    if full:run('mass/cross.py',here/'coefficients.txt','--tests',output='mass/test.txt')

def verify():
    if not __debug__:raise SystemExit('Enable assertions')
    parser=argparse.ArgumentParser(description=__doc__)
    for k in ['checks','full','prior']:parser.add_argument('--'+k,action='store_true')
    o=parser.parse_args()
    for line in (here/'SHA256SUMS').read_text().splitlines():
        sha,name=line.split('  ',1)
        if hashlib.sha256((here/name).read_bytes()).hexdigest()!=sha:raise ValueError(name)
    out=StringIO()
    with redirect_stdout(out):n=calculate()
    assert out.getvalue()==(here/'account.txt').read_text()
    print(out.getvalue(),end='',flush=True)
    assert (here/'endpoint.txt').read_text()==str(n)+'\n'
    run('audit/verify.py',output='audit/result.txt')
    run('integral/verify.py','--coefficients',here/'coefficients.txt','--witness',here/'secant/s60000.txt',
        *(['--full'] if o.full else []))
    if o.prior:run(v10/'verify.py')
    if o.checks or o.full:replay(o.full)
    print('PASS',flush=True)

if __name__=='__main__':verify()
