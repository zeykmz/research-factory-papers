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
    g='grids/grid4.txt'
    for k in range(2,5):
        test(g,lambda s:tweak(s,k),'alter ordinary column '+str(k+1)+' with balanced footer')
    test(g,lambda s:tweak(s,4,'all'),'credit all intersecting cells')
    test(g,lambda s:s.splitlines()[0]+chr(10)+s,'duplicate ordinary row')
    test(g,lambda s:s.replace('4 4800 96 ','4 4800 97 '),'change ordinary cutoff')
    test('grids/short5.txt',lambda s:tweak(s,3),'invent one short payment')
    test('grids/short6.txt',lambda s:tweak(s,4),'change retained amount')
    test('grids/short7.txt',lambda s:s.replace('7 600 12 ','7 600 11 '),'move the short cutoff')
    test('side/weights.txt',lambda s:s.replace('66720','66719'),'alter the positive support weight')
    test('side/t4-4000.txt',lambda s:s.splitlines()[0]+chr(10)+s,'duplicate side row')
    test('side/t5-2200.txt',lambda s:s.split(chr(10),1)[1],'omit side row')
    test('side/t10-800.txt',lambda _: (root/'side/t10-600.txt').read_text(),'substitute a coarser control')
    test('side/t11-800.txt',lambda s:s+'0 0 0'+chr(10),'insert zero outside the region')
    test('prior/endpoint.txt',lambda s:str(int(s)-1)+chr(10),'change earlier endpoint')
    test('account.py',lambda s:s.replace('F(add+tail','F(total+tail'),'use gross amount')
    test('account.py',lambda s:s.replace('tail+=b','tail+=b+c'),'count short increments twice')
    test('account.py',lambda s:s.replace('charge//1-extra','charge//1-2*extra'),'count the side region twice')
    test('account.py',lambda s:s.replace('before//1-charge//1','before//1+(-charge//1)'),'round a lower bound upwards')
    test('account.py',lambda s:s.replace('start-right//unit','start-(right+unit-1)//unit'),'round up in reduced calculation')
print('PASS')
