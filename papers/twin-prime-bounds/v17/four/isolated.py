"""Isolate the four-factor proof, compute its ledger and optionally regenerate the data."""
from pathlib import Path
from tempfile import TemporaryDirectory
import argparse,os,shutil,subprocess as sp,sys,contextlib,io
here=Path(__file__).resolve().parent
def version(n):
    old=here.parent.joinpath(*(['prior']*(17-n)))
    return old if old.is_dir() else here.parents[1]/('v'+str(n))
def extract(dest):
    assert not dest.exists()
    def copy(root,paths,out):
        for p in paths:
            dst=dest/out/p
            dst.parent.mkdir(exist_ok=True,parents=True)
            shutil.copyfile(root/p,dst)
    copy(version(14)/'compact',[
        'signed.md','sieve/note.md','base/placement.md','base/principal.md',
        'base/brief.cpp','base/control.cpp','base/brief10000.log','base/weights.txt',
        'base/check.log','base/count.log','section/note.md','section/independent.md',
        'section/f20000.txt','section/face.cpp','section/sections.cpp',
        'mass/upper.txt','mass/upper.log','mass/lower.txt','mass/lower.log',
        'mass/tensor.py','mass/fine.py','mass/fine.md','mass/note.md','mass/fine.log',
        'mass/fine.cpp','mass/center.cpp','mass/center.log','replay.py'],'compact')
    copy(version(16),['brief/first.cpp','brief/first.txt','brief_cross/rows.txt',
        'brief_cross/merged.cpp','brief_cross/note.md','brief_cross/check.py'],'switch')
    copy(here,['isolated.py','direct.cpp','reverse.cpp','proof.md','floor4800.txt','rows4800.txt'],'')
def inside(full):
    sys.path.insert(0,str(here/'compact'))
    import replay
    (x,y,z,B),_=replay.ints((replay.here/'base/brief10000.log').read_bytes())
    assert x-y+z==B
    with contextlib.redirect_stdout(io.StringIO()):mass=replay.deficit()
    C=replay.section(20000)
    start=B+C+1+mass
    def common(a,b,count=0):
        data=(here/a).read_bytes()
        assert data==(here/b).read_bytes()
        rows=replay.ints(data)
        assert not count or count==len(rows)
        return rows
    rates=common('switch/brief/first.txt','switch/brief_cross/rows.txt',710)
    deduction=sum(row[-1] for row in rates)
    assert deduction==2463565713407567
    grid=common('floor4800.txt','rows4800.txt')
    assert [(i,j) for i,j,c,d in grid]==sorted({(i,j) for i,j,c,d in grid})
    assert all(1<=j<=i<50 and min(c,d)>=0 and c+d>0 for i,j,c,d in grid)
    active=sum(r[-2] for r in grid)
    inactive=sum(r[-1] for r in grid)
    print('Principal, third, mass, one-unit boundary',B,C,mass,1)
    print('Start, extraction, fourth, newly active third',start,deduction,active,inactive)
    answer=start-deduction-active-inactive
    print('Four-factor coefficient in 10^-18 units',answer,flush=True)
    if full:
        os.environ.setdefault('OMP_NUM_THREADS','2')
        replay.baseline()
        with TemporaryDirectory() as wd:
            exe=Path(wd)/'test'
            for method in ('face','sections'):
                replay.build('section/'+method+'.cpp',exe)
                replay.call(exe,'20000',expected='section/f20000.txt',data=replay.weights.read_bytes())
            print('Principal, mass and third calculations regenerated',flush=True)
            for source,ref,args,pipe in (
                ('switch/brief/first.cpp','switch/brief/first.txt',[replay.weights],False),
                ('switch/brief_cross/merged.cpp','switch/brief_cross/rows.txt',[],True),
                ('direct.cpp','floor4800.txt',[replay.weights,'4800'],False),
                ('reverse.cpp','rows4800.txt',[replay.weights,'4800'],False)):
                replay.build(here/source,exe)
                actual=sp.check_output([exe,*args],input=replay.weights.read_bytes() if pipe else b'')
                assert actual==(here/ref).read_bytes()
                print('Matched',source,flush=True)
    return answer
if __name__=='__main__':
    if not __debug__:sys.exit('Enable assertions')
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('--full',action='store_true')
    p.add_argument('--extract',type=Path)
    o=p.parse_args()
    if (here/'compact').is_dir():
        assert not o.extract
        inside(o.full)
    elif o.extract:
        extract(o.extract)
    else:
        with TemporaryDirectory() as wd:
            dst=Path(wd)/'four'
            extract(dst)
            sp.run([sys.executable,'-B',dst/'isolated.py',*(['--full'] if o.full else [])],cwd=dst,check=True)
