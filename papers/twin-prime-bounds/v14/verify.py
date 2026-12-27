"""Verify the two upper estimates in the unpacked release."""
from hashlib import sha256
from fractions import Fraction as F
from contextlib import redirect_stdout
from io import StringIO
from account import root, earlier, calculate, replay
from pathlib import Path
from tempfile import TemporaryDirectory
import os, sys, argparse, subprocess as sp, shutil
def main():
    if not __debug__:raise SystemExit('Enable assertions')
    p=argparse.ArgumentParser(description=__doc__)
    for a in ('prior','checks','full','base'):p.add_argument('--'+a,action='store_true')
    o=p.parse_args()
    os.environ.setdefault('OMP_NUM_THREADS','2')
    for row in (root/'SHA256SUMS').read_text().splitlines():
        h,name=row.split('  ',1)
        assert sha256((root/name).read_bytes()).hexdigest()==h,name
    logs=StringIO()
    with redirect_stdout(logs):a=calculate()
    assert logs.getvalue()==(root/'account.txt').read_text()
    assert (root/'endpoint.txt').read_text()==str(a)+'\n'
    extension=(root/'extension.md').read_text()
    summary=(root/'main.md').read_text()
    for row in logs.getvalue().splitlines()[1:5]:
        d,n,k,x,y,add,drop=row.split()
        assert f'| {d} | {n} | {k} | {F(add)*100000} |' in extension
    for table in [summary,(root/'README.md').read_text(),(root/'cover.typ').read_text()]:
        for value in (a,int((replay.here/'endpoint.txt').read_text())):
            assert f'{value//10**18}.{value%10**18:018d}' in table
    print('Extended numerator',a,flush=True)
    def py(path,*args):
        sp.run([sys.executable,'-B',path,*args],cwd=path.parent,check=True)
    # Demonstrate that the short version really is self-contained.
    with TemporaryDirectory() as wd:
        d=Path(wd)/'compact'
        shutil.copytree(replay.here,d)
        py(d/'replay.py',*(['--checks'] if o.checks or o.full else []))
    if o.prior:
        print('Checking the nested ledgers',flush=True)
        s=sp.run([sys.executable,'-B',earlier(13)/'verify.py','--prior'],cwd=earlier(13),
                 check=True,stdout=sp.PIPE)
        assert s.stdout.splitlines()[-1]==b'PASS'
        print('Earlier ledgers matched',flush=True)
    selection=(earlier(6)/'third/selected.txt').read_bytes()
    if o.full or o.checks:
        replay.grids(False,selection)
    if o.base:replay.baseline()
    if o.full:
        replay.compare_sections(True)
        replay.grids(True,selection)
    print('PASS')
if __name__=='__main__':main()
