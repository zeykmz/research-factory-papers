"""Perturb data without consulting SHA256SUMS, on a disposable copy."""
from pathlib import Path
from tempfile import TemporaryDirectory
from contextlib import redirect_stdout
import io,shutil
import account
from reprice import here
if not __debug__:raise SystemExit('Assertions required')
def one(f,col,delta):
    lines=f.read_text().splitlines()
    if col is None:lines[0]=lines[1]
    else:
        row=list(map(int,lines[0].split()))
        row[col]+=delta
        lines[0]=' '.join(map(str,row))
    f.write_text('\n'.join(lines)+'\n')
def attempt(d,paths,col,delta):
    files=[d/name for name in paths]
    old=[f.read_bytes() for f in files]
    for f in files:one(f,col,delta)
    try:
        with redirect_stdout(io.StringIO()):account.main()
    except AssertionError:
        print('Rejected',*paths,col,delta)
    else:raise AssertionError('undetected '+str(paths))
    finally:
        for f,b in zip(files,old):f.write_bytes(b)
with TemporaryDirectory() as root:
    d=Path(root)
    for name in ('window/full.txt','windowcheck/independent.txt','mixed/output.txt','mixedcheck/full.txt','join/join.txt'):
        (d/name).parent.mkdir(exist_ok=True)
        shutil.copy(here/name,d/name)
    for sub in ('direct','paired'):
        (d/sub).mkdir()
        for g in ['grid4','grid5','grid6','grid7','short5','short6','short7']:
            shutil.copy(here/sub/(g+'.txt'),d/sub)
    account.here=d
    with redirect_stdout(io.StringIO()):account.main()
    for col in [None,3,4,5,6,7,8,9,10]:
        attempt(d,['join/join.txt'],col,-10000 if col==10 else 1)
    for path in ['window/full.txt','mixed/output.txt','paired/grid4.txt','direct/short6.txt']:
        attempt(d,[path],-1,1)
    attempt(d,['direct/grid4.txt','paired/grid4.txt'],3,1)
    attempt(d,['window/full.txt','windowcheck/independent.txt'],6,1)
    attempt(d,['mixed/output.txt','mixedcheck/full.txt'],5,1)
    with redirect_stdout(io.StringIO()):account.main()
print('PASS')
