"""Verify the new ledgers, local inequalities and two traversals of each grid."""
from pathlib import Path
from tempfile import TemporaryDirectory
from contextlib import redirect_stdout
from io import StringIO
import argparse,hashlib,shutil,os,sys,subprocess as sp
from account import root,grids,sides,earlier,short,replay,reduced,calculate
import cross

def logged(fn,filename):
    with redirect_stdout(StringIO()) as buf:value=fn()
    assert buf.getvalue()==(root/filename).read_text(),filename
    return value
def py(path,*args,checklog=None):
    s=sp.run([sys.executable,'-B',path,*args],cwd=path.parent,check=True,stdout=sp.PIPE)
    if checklog:assert s.stdout==(path.parent/checklog).read_bytes()
    return s.stdout
def traversal(prod=False):
    selected=(earlier(6)/'third/selected.txt').read_bytes()
    with TemporaryDirectory() as td:
        exe=Path(td)/'test'
        for method in ('direct','layer'):
            for tiny,mode in [(False,'regular'),(True,'short'),(False,'independent')]:
                if prod and mode=='independent':continue
                flags=['-O3'] if prod else ['-O2','-fsanitize=undefined','-fno-sanitize-recover=all']
                if tiny:flags+=['-DSHORT_FINAL']
                if mode=='independent':flags+=['-DINDEPENDENT']
                sp.run([os.environ.get('CXX','g++'),'-std=c++17','-fopenmp',*flags,
                        grids/(method+'.cpp'),'-o',exe],check=True)
                for d,n in (short if tiny and prod else replay.cases).items():
                    n=n if prod else 200
                    stem=('short' if tiny else 'grid') if prod else ('small' if tiny else 'test')
                    stored=(grids/f'{stem}{d}.txt').read_bytes()
                    result=sp.run([exe,str(d),str(n)],input=b'' if mode=='independent' else selected,
                                  capture_output=True,check=True)
                    if mode=='independent':
                        rows=replay.positive(d,n,result.stdout)
                        assert all(a+c==b for i,j,a,b,c in rows)
                        assert [r[:4] for r in rows]==[r[:4] for r in replay.positive(d,n,stored)]
                    else:assert result.stdout==stored,(d,n,method,mode)
                print('Reproduced',method,mode,'production' if prod else 'controls',flush=True)
def main():
    if not __debug__:raise SystemExit('Enable assertions')
    os.environ.setdefault('OMP_NUM_THREADS','2')
    p=argparse.ArgumentParser(description=__doc__)
    for key in ('prior','checks','full'):p.add_argument('--'+key,action='store_true')
    o=p.parse_args()
    for row in (root/'SHA256SUMS').read_text().splitlines():
        h,k=row.split('  ',1)
        assert hashlib.sha256((root/k).read_bytes()).hexdigest()==h,k
    a=logged(calculate,'account.txt')
    b,extra=logged(reduced,'reduced.txt')
    assert logged(cross.calculate,'cross.txt')==(b,a)
    assert (root/'endpoint.txt').read_text()==str(a)+'\n'
    for file in ['README.md','main.md','cover.typ']:
        for value in (a,b):
            assert f'{value//10**18}.{value%10**18:018d}' in (root/file).read_text()
    with TemporaryDirectory() as td:
        d=Path(td)
        shutil.copytree(replay.here,d/'prior/compact')
        for name in ('side','grids'):shutil.copytree(root/name,d/name)
        for path in (d/'grids').glob('short*.txt'):path.unlink()
        shutil.copyfile(root/'account.py',d/'account.py')
        assert py(d/'account.py','--reduced')==(root/'reduced.txt').read_bytes()
        py(sides/'check.py','--later800','--leading',d/'subtotals',checklog='reverse.log')
        assert (d/'subtotals').read_bytes()==(sides/'leading800.txt').read_bytes()
        py(sides/'check.py','--leading',d/'controls')
        assert (d/'controls').read_bytes()==(sides/'leading.txt').read_bytes()
    py(grids/'ranges.py')
    py(sides/'corners.py',checklog='corners.log')
    py(sides/'verify.py','--ledger',checklog='forward.log')
    print('Reduced and extended numerators',b,a,flush=True)
    if o.prior:
        assert py(earlier(14)/'verify.py','--prior').splitlines()[-1]==b'PASS'
        print('Earlier ledgers matched',flush=True)
    if o.checks or o.full:
        py(root/'exact/replay.py',checklog='replay.log')
        for filename in ['check','logic']:
            py(grids/(filename+'.py'),earlier(6)/'third/selected.txt',checklog=filename+'.log')
        py(sides/'verify.py',*(['--full'] if o.full else []),checklog='forward.log')
        if o.full:py(sides/'check.py','--full','--later800',checklog='reverse.log')
        traversal()
    if o.full:traversal(True)
    print('PASS')
if __name__=='__main__':main()
