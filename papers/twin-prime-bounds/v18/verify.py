"""Recheck v18 from a fresh archive or from sibling versions."""
import argparse, hashlib, subprocess as sp, sys, os
from reprice import here,version

def run(script,*args,record=None):
    src=here/script
    out=sp.check_output([sys.executable,'-B',src,*args],cwd=src.parent)
    if record is not None:
        assert out==(src.parent/record).read_bytes(),(script,out[-300:])
    print('Matched',script,flush=True)
    return out

def main():
    if not __debug__:sys.exit('Enable assertions')
    a=argparse.ArgumentParser(description=__doc__)
    for name in ('checks','full','prior'):a.add_argument('--'+name,action='store_true')
    opts=a.parse_args()
    os.environ.setdefault('OMP_NUM_THREADS','2')
    for line in (here/'SHA256SUMS').read_text().splitlines():
        d,name=line.split('  ')
        assert hashlib.sha256((here/name).read_bytes()).hexdigest()==d,name
    for file in ('endpoint','reduced'):
        i=int((here/(file+'.txt')).read_text())
        for src in ('README.md','main.md','cover.typ'):
            assert f'{i//10**18}.{i%10**18:018d}' in (here/src).read_text(),src
    w=version(9)/'weights.txt'
    run('account.py',record='account.txt')
    run('paired/ledger.py','--compare','../direct',record='ledger.log')
    run('direct/verify.py','--compare','../paired',record='report.txt')
    run('mixedcheck/verify.py','--compare','../mixed/output.txt',record='verify.log')
    run('adaptive/certificate.py','--weights',w,record='certificate.txt')
    run('adversary/ranges.py',record='ranges.log')
    run('adversary/prior.py','--v15',version(15),record='prior.log')
    run('paired/ranges.py',record='ranges.log')
    run('join/test.py',record='test.log')
    run('erratum.py',record='erratum.log')
    f=['--v17',version(17),'--v18',here,'--weights',w]
    assert run('fused/cross.py',*f,'--ledger-only').endswith(b'PASS\n')
    assert run('faults.py').endswith(b'PASS\n')
    # Final arithmetic of the cited manuscripts. No external bound is used in account.py.
    assert 3196717452116-sum([6722453531,562382771,177635557,214526304,95812853])==3188944641100
    t=15430528360332+3450184851+620769693304-2*(32613540979+11307568449+31272407291+9975512705)+500
    assert 2*t==31768820360278
    if opts.prior:
        assert run(version(17)/'verify.py','--prior').endswith(b'PASS\n')
    if opts.checks:
        run('gridreview/verify.py',record='verify.log')
        run('windowcheck/replay.py','--pilot','--weights',w,record='check.log')
        run('direct/stress.py',record='stress.log')
        run('paired/check.py','--selected',version(6)/'third/selected.txt',record='check.log')
        run('adversary/replay.py','--v15',version(15),'--source',here/'paired/lift.cpp',record='replay.log')
        run('fused/cross.py',*f,'--stride','1',record='thorough.log')
        sp.run(['bash',here/'direct/replay.sh','--test'],check=True)
    if opts.full:
        sp.run([sys.executable,'-B',here/'reprice.py'],check=True)
        for d in ('direct','paired'):
            sp.run(['bash',here/d/'replay.sh'],check=True)
    print('PASS')
if __name__=='__main__':main()
