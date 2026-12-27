"""Check the two estimates and the saved tables. No network access required."""
from pathlib import Path
from tempfile import TemporaryDirectory
import os,hashlib,sys,subprocess as sp,argparse,shutil
from account import prev,root,w
def py(path,*args,saved=None):
    path=root/path
    data=sp.check_output([sys.executable,'-B',path,*args],cwd=path.parent)
    if saved:
        assert data==(path.parent/saved).read_bytes(),path
    return data
def short_only():
    with TemporaryDirectory() as td:
        d=Path(td)
        for name in ('brief/first.txt','brief_cross/rows.txt','account.py'):
            (d/name).parent.mkdir(exist_ok=True,parents=True)
            shutil.copyfile(root/name,d/name)
        p=d/'prior'
        shutil.copytree(prev(14)/'compact',p/'prior/compact')
        for folder in ('grids','side'):shutil.copytree(prev(15)/folder,p/folder)
        for path in (p/'grids').glob('short*.txt'):path.unlink()
        for name in ('account.py','reduced.txt'):shutil.copyfile(prev(15)/name,p/name)
        assert py(d/'account.py','--reduced')==(root/'reduced.txt').read_bytes()
def production():
    with TemporaryDirectory() as td:
        q=Path(td)/'replay'
        for src,standard,args,byfile in [
            ('brief/first','brief/first',[w],False),('brief_cross/merged','brief/first',[],True),
            ('end/terminal','end/terminal',[w],False),
            ('end_cross/independent','end/terminal',[w,'full'],False)]:
            sp.run([os.environ.get('CXX','g++'),'-std=c++17','-O3','-fopenmp',
                    root/(src+'.cpp'),'-o',q],check=True)
            actual=sp.check_output([q,*args],input=w.read_bytes() if byfile else b'')
            assert actual==(root/(standard+'.txt')).read_bytes()
            if src=='end_cross/independent':
                assert sp.check_output([q,w,'pilot'])==(root/'end_cross/pilot.txt').read_bytes()
            print(src,'PASS',flush=True)
def check(mode):
    if not __debug__:sys.exit('Enable assertions')
    os.environ.setdefault('OMP_NUM_THREADS','2')
    for line in (root/'SHA256SUMS').read_text().splitlines():
        dig,name=line.split('  ')
        assert hashlib.sha256((root/name).read_bytes()).hexdigest()==dig,name
    out=py('account.py',saved='account.txt')
    assert out.splitlines()[-2].split()[-1]+b'\n'==(root/'endpoint.txt').read_bytes()
    for path in ('main.md','README.md','cover.typ'):
        for i in (2,-2):
            v=int(out.splitlines()[i].split()[-1])
            assert f'{v//10**18}.{v%10**18:018d}' in (root/path).read_text()
    assert py('brief_cross/check.py','--weights',w).endswith(b'PASS\n')
    py('end_cross/check.py')
    py('eight/eight.py')
    py('eight/example.py')
    for task in ('guards','ledger'):
        py('legacy/'+task+'.py',saved=task+'.log')
    short_only()
    print(out.decode().strip(),flush=True)
    if mode.prior:
        assert py(prev(15)/'verify.py','--prior').endswith(b'PASS\n')
        print('Prior ledgers PASS',flush=True)
    if mode.checks or mode.full:
        for task in ('points','verify'):
            py('end_review/'+task+'.py','--weights',w,saved=task+'.log')
        py('eight/oracle.py')
        py('eight/eight.py','--checks')
        print('Price, delay, and cell controls PASS',flush=True)
    if mode.legacy or mode.full:
        for task in ('profiles','tetra','reprice'):
            py('legacy/'+task+'.py',saved=task+'.log')
            print(task,'PASS',flush=True)
    if mode.full:
        production()
        py('eight/eight.py','--full',saved='production.log')
    print('PASS')
if __name__=='__main__':
    ap=argparse.ArgumentParser(description=__doc__)
    for option in ('checks','legacy','full','prior'):ap.add_argument('--'+option,action='store_true')
    check(ap.parse_args())
