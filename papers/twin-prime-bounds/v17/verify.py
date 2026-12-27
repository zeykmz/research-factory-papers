"""Verify the two v17 estimates from sibling versions or the isolated archive."""
import argparse,os,subprocess as sp,sys,hashlib
from tempfile import TemporaryDirectory
from pathlib import Path
from account import here,older
def py(src,*args,record=None):
    p=here/src
    out=sp.check_output([sys.executable,'-B',p,*args],cwd=p.parent)
    if record:assert out==(p.parent/record).read_bytes(),src
    return out
def main():
    if not __debug__:sys.exit('Enable assertions')
    ap=argparse.ArgumentParser(description=__doc__)
    for opt in ('prior','checks','full'):ap.add_argument('--'+opt,action='store_true')
    args=ap.parse_args()
    for s in (here/'SHA256SUMS').read_text().splitlines():
        d,name=s.split('  ')
        assert hashlib.sha256((here/name).read_bytes()).hexdigest()==d,name
    # Outward-rounded entries on p. 5 of Henriksson v1. Diagnostic only.
    t=3196717452116-sum([6722453531,562382771,177635557,214526304,95812853])
    assert t==3188944641100 and 3188944642000-t==900 and t-3188910000000==34641100
    w=(older/'prior/prior/compact' if (older/'prior').is_dir() else here.parent/'v14/compact')/'base/weights.txt'
    assert hashlib.sha256(w.read_bytes()).hexdigest()=='5a92b376170dfbb5f405a255277dbf608a3eef4f40b3a01b6a0c9d1f1e96602c'
    a=py('account.py',record='account.txt')
    print(a.decode().strip(),flush=True)
    x,y=[int(a.splitlines()[n].split()[-1]) for n in (3,6)]
    assert x==int((here/'endpoint.txt').read_text()) and y==3176764108751099120
    for p in ('README.md','main.md','cover.typ'):
        for number in (x,y):
            assert f'{number//10**18}.{number%10**18:018d}' in (here/p).read_text()
    py('prices/audit_robust.py',record='robust_checks.log')
    py('four/verify.py',record='verify.log')
    if args.prior:
        assert py(older/'verify.py','--prior').endswith(b'PASS\n')
        print('Previous ledger PASS',flush=True)
    if args.checks or args.full:
        os.environ.setdefault('OMP_NUM_THREADS','2')
        for src,log,opts in [('four/replay.py','samples.log',['--weights',w]),
                             ('probe/trace.py','check.log',[]),
                             ('analytic/check.py','report.txt',[])]:
            py(src,*opts,record=log)
            print(src,'PASS',flush=True)
    if args.full:
        env={**os.environ,'WEIGHTS':str(w)}
        sp.run(['bash',here/'prices/next.sh'],env=env,check=True)
        with TemporaryDirectory() as tmp:
            out=Path(tmp)/'upgrade'
            sp.run([os.getenv('CXX','g++'),'-std=c++17','-O3','-fopenmp',here/'prices/upgrade.cpp','-o',out],check=True)
            assert sp.check_output([out,w])==(here/'prices/main.txt').read_bytes()
        sp.run([sys.executable,'-B',here/'four/isolated.py','--full'],check=True)
    print('PASS')
if __name__=='__main__':main()
