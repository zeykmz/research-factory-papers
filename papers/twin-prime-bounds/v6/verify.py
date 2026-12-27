"""Verify v6 from stored integers or rebuild the new production grids."""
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
    old=3161560565896611199
    direct=run('third/certificate.py')
    opt=run('third/edges.py')
    bill=int(direct.splitlines()[-1])
    assert bill==int(opt.splitlines()[-1])==152231179881209
    print(direct)
    print(opt)
    def total(path,grids):
        rows=[list(map(int,line.split())) for line in (root/path).read_text().splitlines()]
        assert [x[:2] for x in rows]==[[n,i] for n in grids for i in range(2)]
        assert all(len(x)==4 and x[2]>0 and x[3]>0 for x in rows)
        return sum(x[-1] for x in rows[-2:])
    previous=total('third/previous.txt',(1000,4000,16000))
    inactive=total('third/inactive.txt',(1000,4000,16000,32000))
    wedge=total('third/wedge.txt',(1000,4000,8000,32000))
    assert previous==105661639345892 and inactive>previous
    change=inactive-previous+wedge+bill-126908815148836
    ans=old-change
    gain=29629739363031277-previous-126908815148836+inactive+wedge+bill
    assert 0<gain<47149713539417684
    assert ans==3050622034940289529+47149713539417684+1+93418556779935262-gain
    assert row('endpoint.txt')==[ans] and ans<old
    print('inactive replacement',inactive,'wedge',wedge,'new total deduction',gain)
    print('decrease',show(change))
    print('normalized upper endpoint',show(ans),flush=True)
    if (root/'prior').is_dir():
        assert row('prior/endpoint.txt')==[old]
        for name in ('fine1600.txt','fine3200.txt','cells1600.txt','cells3200.txt',
                     'moments.cpp','coarse.cpp','closure.py','regroup.py'):
            assert (root/'third'/name).read_bytes()==(root/'prior/third'/name).read_bytes()
        assert (root/'third/previous.txt').read_bytes()==(root/'prior/third/inactive.txt').read_bytes()
        assert int(run('prior/third/certificate.py').splitlines()[-1])==126908815148836
        print('previous endpoint and inherited tables checked')
    return ans
def replay(full):
    print(run('third/check.py'),flush=True)
    print(run('third/audit_group.py'),flush=True)
    for source,cert in [('packing/check.py','packing/check.log'),('large/check_extension.py','large/check.log')]:
        got=run(source)
        assert got==(root/cert).read_text().strip()
        print(got,flush=True)
    with tempfile.TemporaryDirectory() as tmp:
        def build(source):
            exe=str(Path(tmp)/Path(source).stem)
            subprocess.run(['g++','-std=c++17','-O3','-fopenmp',str(root/source),'-o',exe],check=True)
            return exe
        test=build('criterion/coverage.cpp')
        assert b''.join(subprocess.check_output([test,str(n)]) for n in (240,400))==(root/'criterion/grid.txt').read_bytes()
        print('exact interval and gap criteria agree',flush=True)
        for name,grids in [('active',[1000,4000,16000]),('inactive',[1000,4000,16000,32000]),('wedge',[1000,4000,8000,32000])]:
            exe=build('third/'+name+'.cpp')
            for n in (grids if full else grids[:1]):
                if name=='active':
                    expected=(root/f'third/active{n}.txt').read_bytes()
                else:
                    expected=b''.join(x for x in (root/f'third/{name}.txt').read_bytes().splitlines(True) if x.startswith(str(n).encode()+b' '))
                assert expected and subprocess.check_output([exe,str(n)])==expected
                print('matched',name,n,flush=True)
    if full:print(run('third/regroup.py'),flush=True)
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
