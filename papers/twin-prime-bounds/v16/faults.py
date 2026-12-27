"""Exercise the ledger with damaged data, without relying on the file checksums."""
import tempfile,shutil,contextlib,io
from pathlib import Path
import account as a
if not __debug__:raise SystemExit('Enable assertions')
def exercises():
    original=a.root
    oldshort=a.prev(15)
    successes=[]
    with tempfile.TemporaryDirectory() as wd:
        work=Path(wd)
        a.root=work
        a.prev=lambda n: oldshort if n==15 else original.joinpath(*(['prior']*(16-n))) if (original/'prior').is_dir() else original.parent/f'v{n}'
        files=['brief/first.txt','brief_cross/rows.txt','end/terminal.txt','end_cross/full.txt',
               'eight/grid600.txt','eight/control600.txt','eight/grid800.txt','legacy/ledger.log']
        for name in files:
            p=work/name
            p.parent.mkdir(exist_ok=True)
            shutil.copyfile(original/name,p)
        def test(names,fn,field=-1,kind='raise'):
            try:
                for name in names:
                    p=work/name
                    data=p.read_text().splitlines()
                    if kind=='drop':data.pop(0)
                    elif kind=='duplicate':data[1]=data[0]
                    elif kind=='reverse':data=data[::-1]
                    else:
                        row=list(map(int,data[0].split()))
                        row[field]+=1
                        data[0]=' '.join(map(str,row))
                    p.write_text('\n'.join(data)+'\n')
                try:
                    with contextlib.redirect_stdout(io.StringIO()):fn()
                except AssertionError:
                    successes.append((names,field,kind))
                    return
                raise RuntimeError((names,field,kind))
            finally:
                for name in names:shutil.copyfile(original/name,work/name)
        with contextlib.redirect_stdout(io.StringIO()):
            a.short()
            a.extended()
        for n,func in ((0,a.short),(2,a.extended)):
            for k in ('drop','reverse','duplicate','raise'):
                test(files[n:n+2],func,kind=k)
            test([files[n+1]],func)
        for n in (4,5,6):
            for k in ('drop','duplicate','raise'):test([files[n]],a.extended,kind=k)
        a.root=original
    print('Faults rejected',len(successes))
    assert len(successes)==19
if __name__=='__main__':exercises()
