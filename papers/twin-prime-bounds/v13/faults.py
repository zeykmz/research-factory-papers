"""Deliberate errors. Run in a fresh extraction, with assertions enabled."""
from pathlib import Path
import shutil,subprocess as sp,sys,tempfile
base=Path(__file__).resolve().parent
if not __debug__:raise SystemExit('Enable assertions')
if not (base/'prior').is_dir():raise SystemExit('Extract reproduction.zip before this test.')
def test(file,alter,entry='account.py',expected=b'AssertionError'):
    path=root/file
    old=path.read_text()
    changed=alter(old)
    assert changed!=old
    path.write_text(changed)
    try:
        proc=sp.run([sys.executable,'-B',entry],cwd=root,capture_output=True)
        assert proc.returncode and expected in proc.stderr,(file,proc.stderr[-400:])
        print('rejected',file,flush=True)
    finally:path.write_text(old)
def first_row(s):
    x,*t=s.splitlines()
    a,b,c=map(int,x.split())
    return '\n'.join([f'{a} {b} {c+1}',*t])+'\n'
def repeat(s):return s.splitlines()[0]+'\n'+s
def swap_final(s):
    lines=s.splitlines()
    lines[-2],lines[-3]=lines[-3],lines[-2]
    return '\n'.join(lines)+'\n'
def edit(a,b):
    def change(s):
        assert s.count(a)==1
        return s.replace(a,b)
    return change

with tempfile.TemporaryDirectory() as wd:
    root=Path(wd)/'test'
    shutil.copytree(base,root)
    for name in ('account.py','verify.py'):
        sp.run([sys.executable,'-B',name],cwd=root,check=True,stdout=sp.DEVNULL)
    test('prior/endpoint.txt',lambda s:str(int(s)+1)+'\n')
    test('prior/prior/prior/prior/weights.txt',edit('120 90836','120 90837'))
    test('prior/prior/prior/prior/prior/prior/prior/third/selected.txt',repeat)
    test('cross/grid4.txt',first_row)
    test('cross/removed5.txt',repeat)
    test('cross/orig7.txt',edit('32 20 388941 77539 5','32 20 388942 77539 5'))
    test('switch/result.txt',edit('330061483622115','330061483622116'))
    test('mass/upper.txt',swap_final)
    test('mass/lower.txt',swap_final)
    test('mass/upper.log',lambda s:s.replace('4 0 ','4 1 ',1))
    test('cross/hits6.log',edit('8620','8621'),'verify.py',b'ValueError: cross/hits6.log')
    test('mass/tensor.py',edit('Q=1<<48','Q=1<<47'),'verify.py',b'ValueError: mass/tensor.py')
    print('Twelve altered inputs rejected')
