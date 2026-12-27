"""Verify the placement decisions and replay the two third-term integrals."""
from pathlib import Path
import tempfile,os,subprocess,sys
root=Path(__file__).resolve().parent
def run(*args):
    subprocess.run([sys.executable,'-B',*args],cwd=root,check=True)
def main(full):
    os.environ.setdefault('OMP_NUM_THREADS','2')
    run('edges.py')
    run('certificate.py')
    run('check.py')
    run('audit_group.py')
    got=subprocess.check_output([sys.executable,'-B','check_lemma.py','240'],cwd=root)
    assert got==(root/'check_lemma.log').read_bytes()
    print(got.decode(),flush=True)
    with tempfile.TemporaryDirectory() as wd:
        for name in ('active','inactive'):
            exe=str(Path(wd)/name)
            subprocess.run(['g++','-O3','-std=c++17','-fopenmp',name+'.cpp','-o',exe],cwd=root,check=True)
            for n in ([1000,4000,16000] if full else [1000]):
                if name=='active':
                    if n==4000:continue
                    expected=(root/f'active{n}.txt').read_bytes()
                else:
                    expected=b''.join(x for x in (root/'inactive.txt').read_bytes().splitlines(True) if x.startswith(str(n).encode()+b' '))
                assert expected and subprocess.check_output([exe,str(n)])==expected
                print('matched',name,n,flush=True)
    if full:run('regroup.py')
    print('Third term checks passed')
if __name__=='__main__':
    if not __debug__: raise RuntimeError('enable assertions')
    main('--full' in sys.argv)
