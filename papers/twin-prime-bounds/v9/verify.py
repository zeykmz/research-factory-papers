"""Verify the upper estimate in the archive, or in a checkout with earlier releases."""
from pathlib import Path
import argparse,hashlib,io,os,sys,subprocess as sp,tempfile
from contextlib import redirect_stdout
from account import root,prior,calculate,rows

def verify():
    for line in (root/'SHA256SUMS').read_text().splitlines():
        digest,file=line.split('  ',1)
        if hashlib.sha256((root/file).read_bytes()).hexdigest()!=digest:
            raise ValueError(file)
    print('source list verified',flush=True)
    buf=io.StringIO()
    with redirect_stdout(buf):result=calculate()
    assert rows('endpoint.txt')==[(result,)] and buf.getvalue()==(root/'account.txt').read_text()
    print(buf.getvalue(),end='',flush=True)
    cross=sp.check_output([sys.executable,'-B',root/'cross_account.py'])
    assert cross==(root/'cross_account.txt').read_bytes() and int(cross.split()[-1])==result
    print('second ledger matches',flush=True)

def checks(full):
    def run(program,*args):
        p=root/program
        return sp.check_output([sys.executable,'-B',p,*args],cwd=p.parent)
    def compare(output,name):
        assert output==(root/name).read_bytes(),name
        print('matched',name,flush=True)
    def replay(prog,*args):
        print(run(prog,*args).decode().strip(),flush=True)
    compare(run('sections.py'),'sections.txt')
    compare(run('cross_baseline.py'),'arb.txt')
    compare(run('triple/profile_check.py',root),'triple/profile.log')
    compare(run('triple/check.py'),'triple/result.txt')
    with tempfile.TemporaryDirectory() as work:
        def build(name,*flags):
            src=root/'triple'/name
            exe=Path(work)/src.stem
            sp.run(['g++','-std=c++17','-O3',src,'-o',exe,*flags],check=True)
            return exe
        cells=build('cells.cpp')
        for mesh in ([2000,20000,60000] if full else [2000,20000]):
            compare(sp.check_output([cells,str(mesh)]),f'triple/t{mesh}.txt')
        gmp=build('triple_check.cpp','-lgmpxx','-lgmp')
        compare(sp.check_output([gmp,root/'triple']),'triple/cross.log')
    if full:
        for a,b in [('baseline','baseline'),('mass','mass'),('cross_mass','cross_mass')]:
            compare(run(a+'.py'),b+'.txt')
    replay('fourth/verify.py',*(['--full'] if full else []))
    replay('switch/verify.py',*(['--full','--control'] if full else ['--checks']))
    replay('bonus/verify.py','--full' if full else '--checks')
    replay('slab/verify.py',*(['--full'] if full else []))
if __name__=='__main__':
    if not __debug__: raise SystemExit('Assertions required')
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('--checks',action='store_true')
    p.add_argument('--full',action='store_true')
    p.add_argument('--prior',action='store_true',help='also verify the v8 ledger')
    opts=p.parse_args()
    os.environ.setdefault('OMP_NUM_THREADS','3')
    verify()
    if opts.prior:sp.run([sys.executable,'-B',prior/'verify.py'],check=True)
    if opts.checks or opts.full:checks(opts.full)
    print('PASS')
