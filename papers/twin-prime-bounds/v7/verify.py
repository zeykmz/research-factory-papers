"""Verify the upper estimate in the archive, or in a checkout with v4 and v6."""
from pathlib import Path
import argparse,hashlib,io,os,sys,subprocess as sp,tempfile
from contextlib import redirect_stdout
from account import root,v6,v4,calculate,rows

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
    def replay(path):
        print(run(path,*(['--full'] if full else [])).decode().strip(),flush=True)
    flags=['g++','-std=c++17','-O3','-fopenmp']
    with tempfile.TemporaryDirectory() as d:
        def compile(name):
            p=root/name
            exe=Path(d)/p.stem
            sp.run([*flags,p,'-o',exe],check=True)
            return exe
        compare(sp.check_output([compile('gaps/check.cpp'),'160']),'gaps/check.log')
        compare(run('active/verify.py',v6/'third'),'active/verify.log')
        compare(sp.check_output([compile('grid/direct.cpp')]),'grid/coarse.txt')
        exe=compile('grid/by_pair.cpp')
        summed=[]
        for level in range(4,8):
            data=sp.check_output([exe,str(level),'200']).splitlines()
            assert sum(int(l.split()[-1]) for l in data[:-1])==int(data[-1].split()[-1])
            summed.extend(str(level).encode()+b' '+line+b'\n' for line in data[:-1])
        compare(b''.join(summed),'grid/coarse.txt')
        compare(run('sections.py'),'sections.txt')
        compare(run('cross_baseline.py'),'arb.txt')
        replay('tails/verify.py')
        replay('weighted/verify.py')
        replay('first/verify.py')
        if not full:return
        compare(run('transfer/model.py'),'transfer/test.log')
        compare(run('baseline.py'),'baseline.txt')
        compare(run('mass.py'),'mass.txt')
        compare(run('cross_mass.py'),'cross_mass.txt')
        compare(run('switch/replay.py',v4/'switch','--weights',root/'weights.txt','--original','--scale'),'switch/result.log')
        x=sp.run([compile('active/replay.cpp')],cwd=root/'active',capture_output=True,check=True)
        compare(x.stdout,'active/revised.txt')
        compare(x.stderr,'active/replay.log')
        compare(sp.check_output([compile(v6/'third/wedge.cpp'),'16000']),'grid/control.txt')
        for label in ('zero','inactive','wedge'):
            compare(sp.check_output([compile(f'grid/{label}.cpp'),'16000']),f'grid/{label}.txt')
        c=compile('grid/penalty.cpp')
        compare(sp.check_output([c,'2000','1']),'search/probe.txt')
        compare(sp.check_output([c,'8000','2']),'grid/C.txt')
        for j,n in enumerate([4800,2000,1000,800],4):
            compare(sp.check_output([exe,str(j),str(n)]),f'grid/g{j}.txt')
if __name__=='__main__':
    if not __debug__: raise SystemExit('Assertions required')
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('--checks',action='store_true')
    p.add_argument('--full',action='store_true')
    opts=p.parse_args()
    os.environ.setdefault('OMP_NUM_THREADS','3')
    verify()
    if opts.checks or opts.full:checks(opts.full)
    print('PASS')
