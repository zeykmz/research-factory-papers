"""Verify v4 from stored integers or rebuild the new production grids."""
import argparse,hashlib,os,subprocess,sys,tempfile
from pathlib import Path
root=Path(__file__).resolve().parent
def files():
    for line in (root/'SHA256SUMS').read_text().splitlines():
        digest,name=line.split('  ',1)
        if hashlib.sha256((root/name).read_bytes()).hexdigest()!=digest:raise ValueError(name)
    print('Source hashes match',flush=True)
def run(name,*args):
    path=root/name
    return subprocess.run([sys.executable,'-B',str(path),*args],cwd=path.parent,
                           check=True,stdout=subprocess.PIPE,text=True).stdout.strip()
def calc():
    direct=run('trade/certificate.py')
    optimized=run('trade/edges.py')
    bill=int(direct.splitlines()[-1])
    assert bill==int(optimized.splitlines()[-1])==103213397696283
    print(direct)
    print(optimized)
    print(run('fifth/verify.py'))
    gains=[]
    for d,n,b,k in [(10,800,7,4),(11,600,10,3)]:
        row=list(map(int,(root/f'deep/g{d}.txt').read_text().split()))
        assert len(row)==5 and row[:-1]==[d,n,b,k] and row[-1]>0
        gains.append(row[-1])
    assert sum(gains)==int((root/'deep/sum.txt').read_text())
    print('new terms',*gains)
    sw=run('switch/verify_switch.py')
    print(sw)
    switched=int(sw.splitlines()[-2].split()[-1])
    assert switched==(29020843042*3232508270266+999999)//1000000-354437874638098-37120488783142
    prior=3162421923408093935
    old_switch=93455981933659094
    assert prior==3050622048093882176+47153536343122023+1-28809642962569359+old_switch
    ans=prior-old_switch+switched-bill-sum(gains)
    assert ans==int((root/'endpoint.txt').read_text())==3162251601650749382
    print('decrease',prior-ans)
    print('normalized upper endpoint',str(ans)[0]+'.'+str(ans)[1:],flush=True)
    return ans
def replay(full):
    print(run('trade/check.py'),flush=True)
    print(run('trade/audit_group.py'),flush=True)
    with tempfile.TemporaryDirectory() as wd:
        exe=str(Path(wd)/'active')
        subprocess.run(['g++','-O3','-fopenmp','-std=c++17',str(root/'trade/active.cpp'),'-o',exe],check=True)
        for n,f in ([(1000,'in1000.txt'),(16000,'cells16000.txt')] if full else [(1000,'in1000.txt')]):
            assert subprocess.check_output([exe,str(n)])==(root/'trade'/f).read_bytes()
            print('matched',f,flush=True)
    if full:print(run('trade/regroup.py'),flush=True)
    print(run('fifth/replay.py',*(['--full'] if full else [])),flush=True)
    print(run('deep/replay.py',*(['--fine'] if full else [])),flush=True)
    print(run('switch/verify_switch.py','--full' if full else '--checks'),flush=True)
if __name__=='__main__':
    if not __debug__:raise RuntimeError('enable assertions')
    flags=argparse.ArgumentParser(description=__doc__)
    flags.add_argument('--checks',action='store_true')
    flags.add_argument('--full',action='store_true')
    args=flags.parse_args()
    os.environ.setdefault('OMP_NUM_THREADS','2')
    files()
    calc()
    if args.full or args.checks:replay(args.full)
    print('OK')
