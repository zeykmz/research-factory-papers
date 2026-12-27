"""Adversarial controls in a throwaway copy. Requires an extracted archive."""
from pathlib import Path
import shutil, sys, tempfile, subprocess as sp
base=Path(__file__).resolve().parent
if not __debug__:raise SystemExit('Enable assertions')
if not (base/'prior').is_dir():raise SystemExit('Extract reproduction.zip before this test.')
def call(*args):
    return sp.run([sys.executable,'-B',*args],cwd=root,capture_output=True)
def reject(file,mutate,entry='account.py',expected=b'AssertionError'):
    p=root/file
    orig=p.read_text()
    new=mutate(orig)
    assert new!=orig
    p.write_text(new)
    try:
        res=call(entry)
        assert res.returncode and expected in res.stderr,(file,res.stderr[-320:])
        print('rejected',file,flush=True)
    finally:p.write_text(orig)
def change(old,new):
    def edit(s):
        assert s.count(old)==1,(old,s.count(old))
        return s.replace(old,new)
    return edit
def remove(s):return s.split('\n',1)[1]
def add(s):return str(int(s)+1)+'\n'
def move(s):
    line,rest=s.split('\n',1)
    a,b,n=map(int,line.split())
    return f'{a} {b} {n+1}\n'+rest
with tempfile.TemporaryDirectory() as trial:
    root=Path(trial)/'package'
    shutil.copytree(base,root)
    assert call('account.py').returncode==0 and call('verify.py').returncode==0
    reject('short/plain.log',change('203282998','203282997'))
    reject('short/mass.log',change('93857359406041217','93857359406041216'))
    reject('short/weights.txt',change('120 90836','120 90835'))
    reject('prior/endpoint.txt',add)
    reject('prior/prior/prior/bonus/ledger.txt',change('90561708500619157','90561708500619156'))
    reject('prior/prior/prior/bonus/sector3.log',change('2422971756890954','2422971756890953'))
    reject('prior/prior/prior/prior/prior/prior/third/selected.txt',remove)
    reject('density/grid6.txt',move)
    reject('switch/ledger.txt',change('14461192861532','14461192861533'))
    reject('density/aligned.cpp',lambda s:s.replace('-4001','-1'),'verify.py',b'ValueError: density/aligned.cpp')
    print('Ten altered inputs rejected')
