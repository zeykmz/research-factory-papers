"""Recompute the paired ledgers, arithmetic controls and optional production grids."""
from pathlib import Path
from contextlib import redirect_stdout
from io import StringIO
import os, sys, hashlib, argparse, subprocess as sp
from account import calculate, here, version

def run(name,*args,output=None):
    p=here/name
    if output:
        value=sp.check_output([sys.executable,'-B',p,*args],cwd=p.parent)
        assert value==(here/output).read_bytes(),name
        print(value.decode().rstrip(),flush=True)
    else:
        sp.run([sys.executable,'-B',p,*args],cwd=p.parent,check=True)

def verify():
    if not __debug__:raise SystemExit('Enable assertions')
    parser=argparse.ArgumentParser(description=__doc__)
    for key in ['checks','full','prior']:parser.add_argument('--'+key,action='store_true')
    o=parser.parse_args()
    for line in (here/'SHA256SUMS').read_text().splitlines():
        sha,name=line.split('  ',1)
        if hashlib.sha256((here/name).read_bytes()).hexdigest()!=sha:raise ValueError(name)
    out=StringIO()
    with redirect_stdout(out):n=calculate()
    assert out.getvalue()==(here/'account.txt').read_text()
    print(out.getvalue(),end='',flush=True)
    assert (here/'endpoint.txt').read_text()==str(n)+'\n'
    run('sieve/check.py',output='sieve/check.txt')
    run('density/old_ledger.py',output='density/old_ledger.txt')
    run('density/check_bounds.py',*sorted((here/'density').glob('grid*.txt')),*sorted((here/'density').glob('test*.txt')))
    if o.prior:run(version(11)/'verify.py')
    if o.checks or o.full:
        os.environ.setdefault('OMP_NUM_THREADS','2')
        run('switch/verify.py','--v9',version(9),'--full' if o.full else '--checks')
        if o.full:run('short/verify.py','--full')
        run('density/verify.py','--full' if o.full else '--checks')
    print('PASS',flush=True)
if __name__=='__main__':verify()
