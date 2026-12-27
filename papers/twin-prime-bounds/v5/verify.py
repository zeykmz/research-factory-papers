"""Verify v5 from stored integers or rebuild the new production grids."""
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
def row(filename):
    return list(map(int,(root/filename).read_text().split()))
def show(n):
    return f'{n//10**18}.{n%10**18:018d}'
def calc():
    old=3162251601650749382
    print(run('core/run.py'),flush=True)
    b=int((root/'core/baseline.txt').read_text().splitlines()[-2].split()[3])
    c=int((root/'core/final.txt').read_text().split()[-1])
    direct=run('third/certificate.py')
    opt=run('third/edges.py')
    bill=int(direct.splitlines()[-1])
    assert bill==int(opt.splitlines()[-1])==126908815148836
    print(direct)
    print(opt)
    rows=[list(map(int,line.split())) for line in (root/'third/inactive.txt').read_text().splitlines()]
    assert [x[:2] for x in rows]==[[n,i] for n in (1000,4000,16000) for i in range(2)]
    inactive=sum(x[3] for x in rows[-2:])
    assert inactive==105661639345892 and sum(x[2] for x in rows[-2:])==8126466
    print('additional third term',inactive)
    previous=[8770817407,10791652581550,99135499229299,369087640824216,224818387317999,63508368976322]
    new=[]
    for d in range(4,10):
        folder='tails' if d<8 else 'slices'
        vals=row(f'{folder}/g{d}.txt')
        assert len(vals)==5 and vals[0]==d and vals[4]>previous[d-4]
        print('depth, N, B, cut, old, new',*vals[:4],previous[d-4],vals[-1])
        new.append(vals[4])
    assert row('tails/sum.txt')==[sum(previous[:4]),sum(new[:4]),sum(new[:4])-sum(previous[:4])]
    assert row('slices/sum.txt')==[sum(new[4:])]
    placement=386301355657086+3185297498291
    moments=[12533314822768771,11507070752434809,2907783547335708,704636867127901]
    assert placement+sum(moments)+sum(previous)==28809642962569359
    later=19096291412060+10586914512378
    switched=(29020843042*3232508270266+999999)//1000000-354437874638098-37120488783142
    assert switched==93418556779935262
    old_top=3050622048093882176+47153536343122023
    assert old_top+1+switched-28809642962569359-103213397696283-later==old
    gain=placement+sum(moments)+sum(new)+bill+inactive+later
    ans=b+c+1+switched-gain
    decrease=old_top-b-c+bill-103213397696283+inactive+sum(new)-sum(previous)
    assert old-ans==decrease and 0<gain<c and row('endpoint.txt')==[ans]
    print('total principal deductions',gain,'switch',switched)
    print('decrease',show(decrease))
    print('normalized upper endpoint',show(ans),flush=True)
    if (root/'prior').is_dir():
        assert row('prior/endpoint.txt')==[old]
        for name in ('fine1600.txt','fine3200.txt','cells1600.txt','cells3200.txt'):
            assert (root/'third'/name).read_bytes()==(root/'prior/fifth'/name).read_bytes()
        for name in ('moments.cpp','coarse.cpp','closure.py'):
            assert (root/'third'/name).read_bytes()==(root/'prior/trade'/name).read_bytes()
        assert (root/'core/precision.cpp').read_bytes()==(root/'prior/prior/core/precision.cpp').read_bytes()
        assert [row(f'prior/prior/moments/m{d}-{n}.txt')[-1] for d,n in zip(range(4,8),(4800,2000,1000,800))]==moments
        print('previous endpoint and inherited tables checked')
    return ans
def replay(full):
    print(run('third/replay.py',*(['--full'] if full else [])),flush=True)
    print(run('core/run.py','--full' if full else '--checks'),flush=True)
    for path in ('tails/check.py','slices/replay.py'):
        print(run(path,*(['--fine'] if full else [])),flush=True)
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
