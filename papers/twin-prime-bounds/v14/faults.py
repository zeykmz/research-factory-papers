"""Check plausible errors in a temporary copy, bypassing source checksums deliberately."""
from account import root as base
from pathlib import Path
import shutil,subprocess as sp,sys,tempfile
if not __debug__:raise SystemExit('Enable assertions')
if not (base/'prior').is_dir():raise SystemExit('Extract reproduction.zip before this test.')
def test(path,change,label):
    p=root/path
    old=p.read_text()
    data=change(old)
    assert data!=old
    p.write_text(data)
    try:
        a=sp.run([sys.executable,'-B','-c',
            "import account,io,contextlib\nlog=io.StringIO()\nwith contextlib.redirect_stdout(log):value=account.calculate()\nassert value==int(open('endpoint.txt').read()) and log.getvalue()==open('account.txt').read()"],
            cwd=root,capture_output=True)
        assert a.returncode!=0 and b'AssertionError' in a.stderr,(label,a.stderr[-400:])
        print('rejected',label)
    finally:p.write_text(old)

def tweak(s,field,mode='inc'):
    rows=[list(map(int,r.split())) for r in s.splitlines()]
    if mode=='all':
        for r in rows[:-1]:r[4]=r[3]-r[2]
        rows[-1][5]=sum(r[4] for r in rows[:-1])
    else:
        rows[0][field]+=1
        rows[-1][field+1 if len(rows[0])==5 else -1]+=1
    return ''.join(' '.join(map(str,t))+'\n' for t in rows)
with tempfile.TemporaryDirectory() as wd:
    root=Path(wd)/'archive'
    shutil.copytree(base,root)
    g='compact/grids/grid4.txt'
    for k in range(2,5):
        test(g,lambda s:tweak(s,k),'change column '+str(k+1)+' with balanced footer')
    test(g,lambda s:tweak(s,4,'all'),'count intersecting cells')
    test(g,lambda s:s.splitlines()[0]+'\n'+s,'duplicate row')
    test(g,lambda s:s.replace('4 4800 96 ','4 4800 97 '),'cutoff')
    test('compact/base/weights.txt',lambda s:s.replace('90836','90835'),'weight')
    test('compact/base/brief10000.log',lambda s:s.replace('52447736819282454','52447736819282453'),'base fee')
    test('compact/section/f60000.txt',lambda s:tweak(s,2),'third fee with adjusted total')
    test('compact/mass/upper.log',lambda s:s.replace('mass ','mass 1',1),'upper mass')
    test('compact/mass/lower.log',lambda s:s.replace('mass ','mass 1',1),'lower mass')
    test('prior/endpoint.txt',lambda s:str(int(s)-1)+'\n','prior endpoint')
    test('account.py',lambda s:s.replace('original+extra','original+unrestricted-hist'),'use full change twice')
    test('account.py',lambda s:s.replace('improve=pre-face-fee','improve=pre-fee'),'omit previous face deduction')
    test('compact/replay.py',lambda s:s.replace('new//100000','(new+99999)//100000'),'round the lower deduction up')
print('PASS')
